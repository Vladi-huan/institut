from database import db

class Calificacion(db.Model):
    __tablename__ = "calificaciones"

    id_calificacion = db.Column(db.Integer, primary_key=True)
    nota1 = db.Column(db.Float)
    nota2 = db.Column(db.Float)
    nota_final = db.Column(db.Float)
    estado_academico = db.Column(db.String(20))

    id_inscripcion = db.Column(db.Integer, db.ForeignKey("inscripciones.id_inscripcion"), nullable=False)
    inscripcion = db.relationship("Inscripcion", back_populates="calificacion", uselist=False) 

    def __init__(self, id_inscripcion, nota1, nota2, nota_final, estado_academico):
        self.id_inscripcion = id_inscripcion; self.nota1 = nota1; self.nota2 = nota2
        self.nota_final = nota_final; self.estado_academico = estado_academico

    def save(self): db.session.add(self); db.session.commit()
    @staticmethod
    def get_all(): return Calificacion.query.all()
    @staticmethod
    def get_by_id(id_calificacion): return Calificacion.query.get(id_calificacion)
    def update(self, **kwargs):
        for key, value in kwargs.items():
            if value is not None: setattr(self, key, value)
        db.session.commit()
    def delete(self): db.session.delete(self); db.session.commit()
