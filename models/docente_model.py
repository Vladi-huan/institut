from database import db

class Docente(db.Model):
    __tablename__ = "docentes"

    id_docente = db.Column(db.Integer, primary_key=True)
    ci = db.Column(db.String(20), unique=True, nullable=False)
    direccion = db.Column(db.String(120))
    telefono = db.Column(db.String(20))
    correo = db.Column(db.String(120))
    categoria_docente = db.Column(db.String(50))

    id_usuario = db.Column(db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False)
    usuario = db.relationship("Usuario", back_populates="docente")

    ofertas = db.relationship("Oferta", back_populates="docente")

    def __init__(self, ci, direccion, telefono, correo, categoria_docente, id_usuario):
        self.ci = ci; self.direccion = direccion; self.telefono = telefono; self.correo = correo
        self.categoria_docente = categoria_docente; self.id_usuario = id_usuario

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return Docente.query.all()
    @staticmethod
    def get_by_id(id_docente): return Docente.query.get(id_docente)
    def update(self, **kwargs):
        for key, value in kwargs.items():
            if value is not None: setattr(self, key, value)
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
