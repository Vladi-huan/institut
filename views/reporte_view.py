# views/reporte_view.py
from flask import render_template

def list(reportes):
    return render_template("reportes/index.html", reportes=reportes)

def create(usuarios):
    return render_template("reportes/create.html", usuarios=usuarios)

def edit(reporte, usuarios):
    return render_template("reportes/edit.html", reporte=reporte, usuarios=usuarios)
