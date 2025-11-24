from database import db

class Materia(db.Model):
    __tablename__ = "materias"

    id_materia = db.Column(db.Integer, primary_key=True)
    nombre_materia = db.Column(db.String(100), nullable=False)
    codigo_materia = db.Column(db.String(20), unique=True, nullable=False)

    id_carrera = db.Column(db.Integer, db.ForeignKey("carreras.id_carrera"), nullable=False)
    carrera = db.relationship("Carrera", back_populates="materias")
    ofertas = db.relationship("Oferta", back_populates="materia")

    def __init__(self, nombre_materia, codigo_materia, id_carrera):
        self.nombre_materia = nombre_materia
        self.codigo_materia = codigo_materia
        self.id_carrera = id_carrera

    @property
    def todas_inscripciones(self):
        inscripciones = []
        for oferta in self.ofertas:
            try:
                ins = oferta.inscripciones.all()
            except Exception:
                ins = oferta.inscripciones or []
            inscripciones.extend(ins)
        return inscripciones

    
    @staticmethod
    def get_all():
        return Materia.query.all()

    @staticmethod
    def get_by_id(id_materia):
        return Materia.query.get(id_materia)

    def save(self):
        db.session.add(self)
        db.session.commit()

    def update(self, nombre_materia=None):
        if nombre_materia:
            self.nombre_materia = nombre_materia
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
