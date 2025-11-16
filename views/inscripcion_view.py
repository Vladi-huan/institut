# views/inscripcion_view.py
from flask import render_template

def list(inscripciones):
    return render_template("inscripciones/index.html", inscripciones=inscripciones)

def create(estudiantes, ofertas):
    return render_template("inscripciones/create.html", estudiantes=estudiantes, ofertas=ofertas)

def edit(inscripcion, estudiantes, ofertas):
    return render_template("inscripciones/edit.html", inscripcion=inscripcion, estudiantes=estudiantes, ofertas=ofertas)
