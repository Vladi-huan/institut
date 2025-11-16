from flask import request, redirect, url_for, Blueprint
from models.reporte_model import Reporte
from models.usuario_model import Usuario
from views import reporte_view
from datetime import datetime

reporte_dp = Blueprint('reporte', __name__, url_prefix="/reportes")

@reporte_dp.route("/")
def index():
    reportes = Reporte.get_all()
    return reporte_view.list(reportes)

@reporte_dp.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'POST':
        fecha = datetime.strptime(request.form['fecha_reporte'], '%Y-%m-%d')
        reporte = Reporte(
            tipo_reporte=request.form['tipo_reporte'],
            fecha_reporte=fecha,
            id_usuario=int(request.form['id_usuario']),
            descripcion=request.form['descripcion'],
            archivo_pdf=request.form['archivo_pdf']
        )
        reporte.save()
        return redirect(url_for('reporte.index'))
    usuarios = Usuario.get_all()
    return reporte_view.create(usuarios)

@reporte_dp.route("/edit/<int:id>", methods=['GET','POST'])
def edit(id):
    reporte = Reporte.get_by_id(id)
    if request.method == 'POST':
        fecha = datetime.strptime(request.form['fecha_reporte'], '%Y-%m-%d')
        reporte.update(
            tipo_reporte=request.form['tipo_reporte'],
            fecha_reporte=fecha,
            descripcion=request.form['descripcion'],
            archivo_pdf=request.form['archivo_pdf']
        )
        return redirect(url_for('reporte.index'))
    usuarios = Usuario.get_all()
    return reporte_view.edit(reporte, usuarios)

@reporte_dp.route("/delete/<int:id>")
def delete(id):
    reporte = Reporte.get_by_id(id)
    reporte.delete()
    return redirect(url_for('reporte.index'))
