from database import db
from sqlalchemy import UniqueConstraint

class Inscripcion(db.Model):
    __tablename__ = "inscripciones"

    id_inscripcion = db.Column(db.Integer, primary_key=True)
    fecha_inscripcion = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())
    estado = db.Column(db.String(20), nullable=False, default='inscrito')

    # 🔑 Relación con Estudiante
    id_estudiante = db.Column(db.Integer, db.ForeignKey("estudiantes.id_estudiante", ondelete="CASCADE"), nullable=False)
    estudiante = db.relationship("Estudiante", back_populates="inscripciones")

    # 🔑 Relación con Oferta
    id_oferta = db.Column(db.Integer, db.ForeignKey("ofertas.id_oferta", ondelete="CASCADE"), nullable=False)
    oferta = db.relationship("Oferta", back_populates="inscripciones")

    # 🔑 Relación con Calificación
    calificacion = db.relationship("Calificacion", back_populates="inscripcion", uselist=False, cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint('id_estudiante', 'id_oferta', name='uq_estudiante_oferta'),
    )

    def __init__(self, id_estudiante, id_oferta, fecha_inscripcion=None, estado='inscrito'):
        self.id_estudiante = id_estudiante
        self.id_oferta = id_oferta
        self.fecha_inscripcion = fecha_inscripcion
        self.estado = estado

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Inscripcion.query.all()

    @staticmethod
    def get_by_id(id_inscripcion):
        return Inscripcion.query.get(id_inscripcion)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if value is not None:
                setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
