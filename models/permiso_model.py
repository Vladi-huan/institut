# models/permiso_model.py
from database import db

class Permiso(db.Model):
    __tablename__ = "permisos"

    id_permiso = db.Column(db.Integer, primary_key=True)
    modulo = db.Column(db.String(50), nullable=False)  # estudiantes, docentes, materias, etc.
    puede_ver = db.Column(db.Boolean, default=True, nullable=False)
    puede_agregar = db.Column(db.Boolean, default=False, nullable=False)
    puede_eliminar = db.Column(db.Boolean, default=False, nullable=False)
    puede_actualizar = db.Column(db.Boolean, default=False, nullable=False)

    id_rol = db.Column(db.Integer, db.ForeignKey("roles.id_rol"), nullable=False)
    rol = db.relationship("Rol", backref="permisos")

    def __init__(self, id_rol, modulo, puede_ver=True, puede_agregar=False, puede_eliminar=False, puede_actualizar=False):
        self.id_rol = id_rol
        self.modulo = modulo
        self.puede_ver = puede_ver
        self.puede_agregar = puede_agregar
        self.puede_eliminar = puede_eliminar
        self.puede_actualizar = puede_actualizar

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return Permiso.query.all()
    @staticmethod
    def get_by_id(id_permiso): return Permiso.query.get(id_permiso)
    def update(self, modulo=None, puede_ver=None, puede_agregar=None, puede_eliminar=None, puede_actualizar=None):
        if modulo: self.modulo = modulo
        if puede_ver is not None: self.puede_ver = puede_ver
        if puede_agregar is not None: self.puede_agregar = puede_agregar
        if puede_eliminar is not None: self.puede_eliminar = puede_eliminar
        if puede_actualizar is not None: self.puede_actualizar = puede_actualizar
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
