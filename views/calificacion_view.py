# views/calificacion_view.py
from flask import render_template

def list(calificaciones):
    return render_template("calificaciones/index.html", calificaciones=calificaciones)

def create(inscripciones):
    return render_template("calificaciones/create.html", inscripciones=inscripciones)

def edit(calificacion, inscripciones):
    return render_template("calificaciones/edit.html", calificacion=calificacion, inscripciones=inscripciones)
