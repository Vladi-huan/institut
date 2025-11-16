# models/inscripcion_model.py
from database import db
from sqlalchemy import UniqueConstraint

class Inscripcion(db.Model):
    __tablename__ = "inscripciones"

    id_inscripcion = db.Column(db.Integer, primary_key=True)
    fecha_inscripcion = db.Column(db.DateTime, nullable=False)
    estado = db.Column(db.String(20), nullable=False)  # inscrito, retirado

    id_estudiante = db.Column(db.Integer, db.ForeignKey("estudiantes.id_estudiante"), nullable=False)
    estudiante = db.relationship("Estudiante", back_populates="inscripciones")

    id_oferta = db.Column(db.Integer, db.ForeignKey("ofertas.id_oferta"), nullable=False)
    oferta = db.relationship("Oferta", back_populates="inscripciones")

    id_materia = db.Column(db.Integer, db.ForeignKey('materias.id_materia'), nullable=False)
    materia = db.relationship('Materia', back_populates='inscripciones')


    calificacion = db.relationship("Calificacion", back_populates="inscripcion", uselist=False)

    __table_args__ = (
        UniqueConstraint('id_estudiante', 'id_oferta', name='uq_estudiante_oferta'),
    )

    def __init__(self, id_estudiante, id_oferta, fecha_inscripcion, estado):
        self.id_estudiante = id_estudiante
        self.id_oferta = id_oferta
        self.fecha_inscripcion = fecha_inscripcion
        self.estado = estado

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return Inscripcion.query.all()
    @staticmethod
    def get_by_id(id_inscripcion): return Inscripcion.query.get(id_inscripcion)
    def update(self, fecha_inscripcion=None, estado=None, id_oferta=None):
        if fecha_inscripcion: self.fecha_inscripcion = fecha_inscripcion
        if estado: self.estado = estado
        if id_oferta: self.id_oferta = id_oferta
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
