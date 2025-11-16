# models/paralelo_model.py
from database import db

class Paralelo(db.Model):
    __tablename__ = "paralelos"

    id_paralelo = db.Column(db.Integer, primary_key=True)
    nombre_paralelo = db.Column(db.String(20), nullable=False)

    id_carrera = db.Column(db.Integer, db.ForeignKey("carreras.id_carrera"), nullable=False)
    carrera = db.relationship("Carrera", back_populates="paralelos")

    ofertas = db.relationship("Oferta", back_populates="paralelo")

    def __init__(self, nombre_paralelo, id_carrera):
        self.nombre_paralelo = nombre_paralelo
        self.id_carrera = id_carrera

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return Paralelo.query.all()
    @staticmethod
    def get_by_id(id_paralelo): return Paralelo.query.get(id_paralelo)
    def update(self, nombre_paralelo=None, id_carrera=None):
        if nombre_paralelo: self.nombre_paralelo = nombre_paralelo
        if id_carrera: self.id_carrera = id_carrera
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
