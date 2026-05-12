from repositories.pago_repository import PagoRepository


class PagoService:

    @staticmethod
    def obtener_pagos():
        return PagoRepository.obtener_todos()

    @staticmethod
    def obtener_pago(id):
        return PagoRepository.obtener_por_id(id)

    @staticmethod
    def crear_pago(pago):
        return PagoRepository.crear(pago)

    @staticmethod
    def eliminar_pago(pago):
        return PagoRepository.eliminar(pago)