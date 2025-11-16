from flask import request, redirect, url_for, Blueprint
from models.materia_model import Materia
from models.carrera_model import Carrera
from views import materia_view

materia_dp = Blueprint('materia', __name__, url_prefix="/materias")

@materia_dp.route("/")
def index():
    materias = Materia.get_all()
    return materia_view.list(materias)

@materia_dp.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'POST':
        materia = Materia(
            nombre_materia=request.form['nombre_materia'],
            codigo_materia=request.form['codigo_materia'],
            id_carrera=int(request.form['id_carrera'])
        )
        materia.save()
        return redirect(url_for('materia.index'))
    carreras = Carrera.get_all()
    return materia_view.create(carreras)

@materia_dp.route("/edit/<int:id>", methods=['GET','POST'])
def edit(id):
    materia = Materia.get_by_id(id)
    if request.method == 'POST':
        materia.update(
            nombre_materia=request.form['nombre_materia'],
            codigo_materia=request.form['codigo_materia'],
            id_carrera=int(request.form['id_carrera'])
        )
        return redirect(url_for('materia.index'))
    carreras = Carrera.get_all()
    return materia_view.edit(materia, carreras)

@materia_dp.route("/delete/<int:id>")
def delete(id):
    materia = Materia.get_by_id(id)
    materia.delete()
    return redirect(url_for('materia.index'))
