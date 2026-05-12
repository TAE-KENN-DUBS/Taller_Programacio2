# pyrefly: ignore [missing-import]
from flask import Blueprint

usuario_bp = Blueprint(
    'usuario_bp',
    __name__
)

@usuario_bp.route('/usuarios')
def obtener_usuarios():
    return "Lista de usuarios"