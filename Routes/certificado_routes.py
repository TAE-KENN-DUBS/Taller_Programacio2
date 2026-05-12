# pyrefly: ignore [missing-import]
from flask import Blueprint

certificado_bp = Blueprint(
    'certificado_bp',
    __name__
)

@certificado_bp.route('/certificados')
def obtener_certificados():
    return "Lista de certificados"