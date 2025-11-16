from database import db
class Carrera(db.Model):
    __tablename__ = "carreras"

    id_carrera = db.Column(db.Integer, primary_key=True)
    nombre_carrera = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200))

    materias = db.relationship("Materia", back_populates="carrera")
    paralelos = db.relationship("Paralelo", back_populates="carrera")

    def __init__(self, nombre_carrera, descripcion):
        self.nombre_carrera = nombre_carrera
        self.descripcion = descripcion

    # Métodos utilitarios
    @staticmethod
    def get_all():
        return Carrera.query.all()

    @staticmethod
    def get_by_id(id_carrera):
        return Carrera.query.get(id_carrera)

    def save(self):
        db.session.add(self)
        db.session.commit()

    def update(self, nombre_carrera=None):
        if nombre_carrera:
            self.nombre_carrera = nombre_carrera
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()