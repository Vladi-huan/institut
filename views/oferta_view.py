# views/oferta_view.py
from flask import render_template

def list(ofertas):
    return render_template("ofertas/index.html", ofertas=ofertas)

def create(materias, docentes, paralelos, gestiones):
    return render_template("ofertas/create.html", materias=materias, docentes=docentes, paralelos=paralelos, gestiones=gestiones)

def edit(oferta, materias, docentes, paralelos, gestiones):
    return render_template("ofertas/edit.html", oferta=oferta, materias=materias, docentes=docentes, paralelos=paralelos, gestiones=gestiones)
