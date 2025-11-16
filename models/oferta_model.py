# models/oferta_model.py
from database import db

class Oferta(db.Model):
    __tablename__ = "ofertas"

    id_oferta = db.Column(db.Integer, primary_key=True)

    id_materia = db.Column(db.Integer, db.ForeignKey("materias.id_materia"), nullable=False)
    materia = db.relationship("Materia", back_populates="ofertas")

    id_docente = db.Column(db.Integer, db.ForeignKey("docentes.id_docente"), nullable=False)
    docente = db.relationship("Docente", back_populates="ofertas")

    id_paralelo = db.Column(db.Integer, db.ForeignKey("paralelos.id_paralelo"), nullable=False)
    paralelo = db.relationship("Paralelo", back_populates="ofertas")

    id_gestion = db.Column(db.Integer, db.ForeignKey("gestiones_academicas.id_gestion"), nullable=False)
    gestion = db.relationship("GestionAcademica", back_populates="ofertas")

    inscripciones = db.relationship("Inscripcion", back_populates="oferta")

    def __init__(self, id_materia, id_docente, id_paralelo, id_gestion):
        self.id_materia = id_materia
        self.id_docente = id_docente
        self.id_paralelo = id_paralelo
        self.id_gestion = id_gestion

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return Oferta.query.all()
    @staticmethod
    def get_by_id(id_oferta): return Oferta.query.get(id_oferta)
    def update(self, id_materia=None, id_docente=None, id_paralelo=None, id_gestion=None):
        if id_materia: self.id_materia = id_materia
        if id_docente: self.id_docente = id_docente
        if id_paralelo: self.id_paralelo = id_paralelo
        if id_gestion: self.id_gestion = id_gestion
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
