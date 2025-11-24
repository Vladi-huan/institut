from database import db
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id_usuario = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    apellido = db.Column(db.String(80), nullable=False)
    correo = db.Column(db.String(120), unique=True, nullable=False, index=True)
    usuario = db.Column(db.String(50), unique=True, nullable=False, index=True)
    contraseña = db.Column(db.String(255), nullable=False)
    activo = db.Column(db.Boolean, default=True, nullable=False)
    fecha_registro = db.Column(db.DateTime, default=db.func.current_timestamp())

    id_rol = db.Column(db.Integer, db.ForeignKey("roles.id_rol", ondelete="RESTRICT"), nullable=False)
    rol = db.relationship("Rol", back_populates="usuarios")

    estudiante = db.relationship("Estudiante", back_populates="usuario", uselist=False, cascade="all, delete-orphan")
    docente = db.relationship("Docente", back_populates="usuario", uselist=False, cascade="all, delete-orphan")

    def __init__(self, nombre, apellido, correo, usuario, contraseña, id_rol, activo=True):
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.usuario = usuario
        self.contraseña = self.hash_password(contraseña)
        self.id_rol = id_rol
        self.activo = activo

    @staticmethod
    def hash_password(password):
        return generate_password_hash(password)

    def verify_password(self, password):
        return check_password_hash(self.contraseña, password)

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Usuario.query.all()

    @staticmethod
    def get_by_id(id_usuario):
        return Usuario.query.get(id_usuario)
    
    @staticmethod
    def get_by_username(username):
        return Usuario.query.filter_by(usuario=username).first()

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if value is not None:
                if key == 'contraseña':
                    setattr(self, key, self.hash_password(value))
                else:
                    setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()