from database import db
class Estudiante(db.Model):
    __tablename__ = "estudiantes"

    id_estudiante = db.Column(db.Integer, primary_key=True)
    ci = db.Column(db.String(20), unique=True, nullable=False)
    direccion = db.Column(db.String(120))
    telefono = db.Column(db.String(20))
    correo = db.Column(db.String(120))

    # Relación 1:1 con Usuario
    id_usuario = db.Column(db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False)
    usuario = db.relationship("Usuario", back_populates="estudiante")

    # Relación N:M con Materias vía Inscripciones
    inscripciones = db.relationship("Inscripcion", back_populates="estudiante")

    def __init__(self, ci, direccion, telefono, correo, id_usuario):
        self.ci = ci
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo
        self.id_usuario = id_usuario

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Estudiante.query.all()

    @staticmethod
    def get_by_id(id_estudiante):
        return Estudiante.query.get(id_estudiante)

    def update(self, direccion=None, telefono=None, correo=None):
        if direccion: self.direccion = direccion
        if telefono: self.telefono = telefono
        if correo: self.correo = correo
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
