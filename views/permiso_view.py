# views/permiso_view.py
from flask import render_template

def list(permisos):
    return render_template("permisos/index.html", permisos=permisos)

def create(roles):
    return render_template("permisos/create.html", roles=roles)

def edit(permiso, roles):
    return render_template("permisos/edit.html", permiso=permiso, roles=roles)
