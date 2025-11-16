# models/panel_model.py
from database import db

class PanelInformativo(db.Model):
    __tablename__ = "panel_informativo"

    id_panel = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    contenido = db.Column(db.Text, nullable=False)
    fecha_publicacion = db.Column(db.DateTime, nullable=False)
    visible = db.Column(db.Boolean, default=True, nullable=False)

    def __init__(self, titulo, contenido, fecha_publicacion, visible=True):
        self.titulo = titulo
        self.contenido = contenido
        self.fecha_publicacion = fecha_publicacion
        self.visible = visible

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return PanelInformativo.query.all()
    @staticmethod
    def get_by_id(id_panel): return PanelInformativo.query.get(id_panel)
    def update(self, titulo=None, contenido=None, fecha_publicacion=None, visible=None):
        if titulo: self.titulo = titulo
        if contenido: self.contenido = contenido
        if fecha_publicacion: self.fecha_publicacion = fecha_publicacion
        if visible is not None: self.visible = visible
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
