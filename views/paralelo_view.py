# views/paralelo_view.py
from flask import render_template

def list(paralelos):
    return render_template("paralelos/index.html", paralelos=paralelos)

def create(carreras):
    return render_template("paralelos/create.html", carreras=carreras)

def edit(paralelo, carreras):
    return render_template("paralelos/edit.html", paralelo=paralelo, carreras=carreras)
