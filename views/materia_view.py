# views/materia_view.py
from flask import render_template

def list(materias):
    return render_template("materias/index.html", materias=materias)

def create(carreras):
    # se requiere carreras para asignar materia
    return render_template("materias/create.html", carreras=carreras)

def edit(materia, carreras):
    return render_template("materias/edit.html", materia=materia, carreras=carreras)
