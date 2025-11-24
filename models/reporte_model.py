from database import db
from datetime import datetime

class Reporte(db.Model):
    __tablename__ = "reportes"

    id_reporte = db.Column(db.Integer, primary_key=True)
    tipo_reporte = db.Column(db.String(50), nullable=False)  # Ej: historial_academico, inscripciones
    fecha_reporte = db.Column(db.DateTime, nullable=False, default=datetime.now)
    descripcion = db.Column(db.String(300))
    archivo_pdf = db.Column(db.String(200))   # nombre del archivo PDF generado
    archivo_excel = db.Column(db.String(200)) # nombre del archivo Excel generado

    id_usuario = db.Column(db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False)
    usuario = db.relationship("Usuario", backref="reportes")

    def __init__(self, tipo_reporte, fecha_reporte, id_usuario, descripcion=None, archivo_pdf=None, archivo_excel=None):
        self.tipo_reporte = tipo_reporte
        self.fecha_reporte = self._to_datetime(fecha_reporte)
        self.id_usuario = id_usuario
        self.descripcion = descripcion
        self.archivo_pdf = archivo_pdf
        self.archivo_excel = archivo_excel

    def _to_datetime(self, value):
        """Convierte string 'YYYY-MM-DD' o 'YYYY-MM-DD HH:MM' a datetime si es necesario"""
        if isinstance(value, str):
            try:
                return datetime.strptime(value, "%Y-%m-%d %H:%M")
            except ValueError:
                return datetime.strptime(value, "%Y-%m-%d")
        return value

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Reporte.query.order_by(Reporte.fecha_reporte.desc()).all()

    @staticmethod
    def get_by_id(id_reporte):
        return Reporte.query.get(id_reporte)

    def update(self, tipo_reporte=None, fecha_reporte=None, descripcion=None, archivo_pdf=None, archivo_excel=None):
        if tipo_reporte:
            self.tipo_reporte = tipo_reporte
        if fecha_reporte:
            self.fecha_reporte = self._to_datetime(fecha_reporte)
        if descripcion is not None:
            self.descripcion = descripcion
        if archivo_pdf is not None:
            self.archivo_pdf = archivo_pdf
        if archivo_excel is not None:
            self.archivo_excel = archivo_excel
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
