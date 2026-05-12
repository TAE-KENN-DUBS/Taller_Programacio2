# pyrefly: ignore [missing-import]
from flask import Blueprint

curso_bp = Blueprint(
    'curso_bp',
    __name__
)

@curso_bp.route('/cursos')
def obtener_cursos():
    return "Lista de cursos"