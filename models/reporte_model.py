# models/reporte_model.py
from database import db

class Reporte(db.Model):
    __tablename__ = "reportes"

    id_reporte = db.Column(db.Integer, primary_key=True)
    tipo_reporte = db.Column(db.String(50), nullable=False)  # historial_academico, aprobados, etc.
    fecha_reporte = db.Column(db.DateTime, nullable=False)
    descripcion = db.Column(db.String(200))
    archivo_pdf = db.Column(db.String(200))  # ruta del archivo generado (opcional)

    id_usuario = db.Column(db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False)
    usuario = db.relationship("Usuario", backref="reportes")

    def __init__(self, tipo_reporte, fecha_reporte, id_usuario, descripcion=None, archivo_pdf=None):
        self.tipo_reporte = tipo_reporte
        self.fecha_reporte = fecha_reporte
        self.id_usuario = id_usuario
        self.descripcion = descripcion
        self.archivo_pdf = archivo_pdf

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return Reporte.query.all()
    @staticmethod
    def get_by_id(id_reporte): return Reporte.query.get(id_reporte)
    def update(self, tipo_reporte=None, fecha_reporte=None, descripcion=None, archivo_pdf=None):
        if tipo_reporte: self.tipo_reporte = tipo_reporte
        if fecha_reporte: self.fecha_reporte = fecha_reporte
        if descripcion is not None: self.descripcion = descripcion
        if archivo_pdf is not None: self.archivo_pdf = archivo_pdf
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
