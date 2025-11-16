from flask import request, redirect, url_for, Blueprint
from models.inscripcion_model import Inscripcion
from models.estudiante_model import Estudiante
from models.oferta_model import Oferta
from views import inscripcion_view
from datetime import datetime

inscripcion_dp = Blueprint('inscripcion', __name__, url_prefix="/inscripciones")

@inscripcion_dp.route("/")
def index():
    inscripciones = Inscripcion.get_all()
    return inscripcion_view.list(inscripciones)

@inscripcion_dp.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'POST':
        fecha = datetime.strptime(request.form['fecha_inscripcion'], '%Y-%m-%d')
        inscripcion = Inscripcion(
            id_estudiante=int(request.form['id_estudiante']),
            id_oferta=int(request.form['id_oferta']),
            fecha_inscripcion=fecha,
            estado=request.form['estado']
        )
        inscripcion.save()
        return redirect(url_for('inscripcion.index'))
    estudiantes = Estudiante.get_all()
    ofertas = Oferta.get_all()
    return inscripcion_view.create(estudiantes, ofertas)

@inscripcion_dp.route("/edit/<int:id>", methods=['GET','POST'])
def edit(id):
    inscripcion = Inscripcion.get_by_id(id)
    if request.method == 'POST':
        fecha = datetime.strptime(request.form['fecha_inscripcion'], '%Y-%m-%d')
        inscripcion.update(
            fecha_inscripcion=fecha,
            estado=request.form['estado'],
            id_oferta=int(request.form['id_oferta'])
        )
        return redirect(url_for('inscripcion.index'))
    estudiantes = Estudiante.get_all()
    ofertas = Oferta.get_all()
    return inscripcion_view.edit(inscripcion, estudiantes, ofertas)

@inscripcion_dp.route("/delete/<int:id>")
def delete(id):
    inscripcion = Inscripcion.get_by_id(id)
    inscripcion.delete()
    return redirect(url_for('inscripcion.index'))
