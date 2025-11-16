# views/panel_view.py
from flask import render_template

def list(paneles):
    return render_template("paneles/index.html", paneles=paneles)

def create():
    return render_template("paneles/create.html")

def edit(panel):
    return render_template("paneles/edit.html", panel=panel)
