# pyrefly: ignore [missing-import]
from flask import Blueprint

leccion_bp = Blueprint(
    'leccion_bp',
    __name__
)

@leccion_bp.route('/lecciones')
def obtener_lecciones():
    return "Lista de lecciones"