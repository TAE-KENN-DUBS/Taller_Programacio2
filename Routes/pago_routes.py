# pyrefly: ignore [missing-import]
from flask import Blueprint

pago_bp = Blueprint(
    'pago_bp',
    __name__
)

@pago_bp.route('/pagos')
def obtener_pagos():
    return "Lista de pagos"