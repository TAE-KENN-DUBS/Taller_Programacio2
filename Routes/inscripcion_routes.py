# pyrefly: ignore [missing-import]
from flask import Blueprint

inscripcion_bp = Blueprint(
    'inscripcion_bp',
    __name__
)

@inscripcion_bp.route('/inscripciones')
def obtener_inscripciones():
    return "Lista de inscripciones"