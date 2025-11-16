# views/usuario_view.py
from flask import render_template

def list(usuarios):
    return render_template("usuarios/index.html", usuarios=usuarios)

def create(roles):
    # se requiere roles para asignar al usuario
    return render_template("usuarios/create.html", roles=roles)

def edit(usuario, roles):
    # se requiere usuario y roles
    return render_template("usuarios/edit.html", usuario=usuario, roles=roles)

