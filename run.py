from flask import Flask, request, render_template
from database import db

# Importar todos los blueprints desde controllers
from controllers import usuario_controller
from controllers import rol_controller
from controllers import estudiante_controller
from controllers import docente_controller
from controllers import carrera_controller
from controllers import materia_controller
from controllers import gestion_controller
from controllers import paralelo_controller
from controllers import oferta_controller
from controllers import inscripcion_controller
from controllers import calificacion_controller
from controllers import reporte_controller
from controllers import panel_controller
from controllers import permiso_controller

app=Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///instituto.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Registrar todos los blueprints
app.register_blueprint(usuario_controller.usuario_dp)
app.register_blueprint(rol_controller.rol_dp)
app.register_blueprint(estudiante_controller.estudiante_dp)
app.register_blueprint(docente_controller.docente_dp)
app.register_blueprint(carrera_controller.carrera_dp)
app.register_blueprint(materia_controller.materia_dp)
app.register_blueprint(gestion_controller.gestion_dp)
app.register_blueprint(paralelo_controller.paralelo_dp)
app.register_blueprint(oferta_controller.oferta_dp)
app.register_blueprint(inscripcion_controller.inscripcion_dp)
app.register_blueprint(calificacion_controller.calificacion_dp)
app.register_blueprint(reporte_controller.reporte_dp)
app.register_blueprint(panel_controller.panel_dp)
app.register_blueprint(permiso_controller.permiso_dp)

# Activador de rutas en el menú
@app.context_processor
def inject_active_path():
    def is_active(path):
        return 'active' if request.path == path else ''
    return dict(is_active=is_active)

# Ruta principal
@app.route("/")
def home():
    return render_template("base.html")

# Inicializar base de datos y ejecutar
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
