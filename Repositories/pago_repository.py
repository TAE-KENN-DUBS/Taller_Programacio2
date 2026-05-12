from modelos.pago import Pago
from base_datos import db


class PagoRepository:

    @staticmethod
    def obtener_todos():
        return Pago.query.all()

    @staticmethod
    def obtener_por_id(id):
        return Pago.query.get(id)

    @staticmethod
    def crear(pago):
        db.session.add(pago)
        db.session.commit()

    @staticmethod
    def actualizar():
        db.session.commit()

    @staticmethod
    def eliminar(pago):
        db.session.delete(pago)
        db.session.commit()