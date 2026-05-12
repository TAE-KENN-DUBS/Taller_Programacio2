# pyrefly: ignore [missing-import]
from flask import Blueprint

categoria_bp = Blueprint(
    'categoria_bp',
    __name__
)

@categoria_bp.route('/categorias')
def obtener_categorias():
    return "Lista de categorias"