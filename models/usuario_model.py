from database import db
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id_usuario = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    apellido = db.Column(db.String(80), nullable=False)
    correo = db.Column(db.String(120), unique=True, nullable=False)
    usuario = db.Column(db.String(50), unique=True, nullable=False)
    contraseña = db.Column(db.String(128), nullable=False)
    activo = db.Column(db.Boolean, default=True, nullable=False)

    # Relación con Rol
    id_rol = db.Column(db.Integer, db.ForeignKey("roles.id_rol"), nullable=False)
    rol = db.relationship("Rol", back_populates="usuarios")

    # Relación 1:1 con Estudiante y Docente
    estudiante = db.relationship("Estudiante", back_populates="usuario", uselist=False)
    docente = db.relationship("Docente", back_populates="usuario", uselist=False)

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

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Usuario.query.all()

    @staticmethod
    def get_by_id(id_usuario):
        return Usuario.query.get(id_usuario)

    def update(self, nombre=None, apellido=None, correo=None, usuario=None, contraseña=None, id_rol=None, activo=None):
        if nombre: self.nombre = nombre
        if apellido: self.apellido = apellido
        if correo: self.correo = correo
        if usuario: self.usuario = usuario
        if contraseña: self.contraseña = self.hash_password(contraseña)
        if id_rol: self.id_rol = id_rol
        if activo is not None: self.activo = activo
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
