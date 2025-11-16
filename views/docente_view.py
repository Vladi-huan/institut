# views/docente_view.py
from flask import render_template

def list(docentes):
    return render_template("docentes/index.html", docentes=docentes)

def create(usuarios):
    return render_template("docentes/create.html", usuarios=usuarios)

def edit(docente, usuarios):
    return render_template("docentes/edit.html", docente=docente, usuarios=usuarios)
