from database import db
from datetime import datetime

class GestionAcademica(db.Model):
    __tablename__ = "gestiones_academicas"

    id_gestion = db.Column(db.Integer, primary_key=True)
    nombre_gestion = db.Column(db.String(50), nullable=False)
    fecha_inicio = db.Column(db.Date, nullable=False)
    fecha_fin = db.Column(db.Date, nullable=False)
    fecha_inicio_inscripcion = db.Column(db.Date, nullable=False)
    fecha_fin_inscripcion = db.Column(db.Date, nullable=False)

    ofertas = db.relationship("Oferta", back_populates="gestion")

    def __init__(self, nombre_gestion, fecha_inicio, fecha_fin, fecha_inicio_inscripcion, fecha_fin_inscripcion):
        self.nombre_gestion = nombre_gestion
        self.fecha_inicio = self._to_date(fecha_inicio)
        self.fecha_fin = self._to_date(fecha_fin)
        self.fecha_inicio_inscripcion = self._to_date(fecha_inicio_inscripcion)
        self.fecha_fin_inscripcion = self._to_date(fecha_fin_inscripcion)

    def _to_date(self, value):
        """Convierte string 'YYYY-MM-DD' a datetime.date si es necesario"""
        if isinstance(value, str):
            return datetime.strptime(value, "%Y-%m-%d").date()
        return value

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return GestionAcademica.query.all()

    @staticmethod
    def get_by_id(id_gestion):
        return GestionAcademica.query.get(id_gestion)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if value is not None:
                if key.startswith("fecha"):  # convertir fechas automáticamente
                    value = self._to_date(value)
                setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
