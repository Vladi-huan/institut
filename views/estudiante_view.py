# views/estudiante_view.py
from flask import render_template

def list(estudiantes):
    return render_template("estudiantes/index.html", estudiantes=estudiantes)

def create(usuarios):
    # se requiere usuarios para vincular estudiante con usuario
    return render_template("estudiantes/create.html", usuarios=usuarios)

def edit(estudiante, usuarios):
    return render_template("estudiantes/edit.html", estudiante=estudiante, usuarios=usuarios)
