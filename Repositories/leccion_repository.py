from modelos.leccion import Leccion
from base_datos import db


class LeccionRepository:

    @staticmethod
    def obtener_todos():
        return Leccion.query.all()

    @staticmethod
    def obtener_por_id(id):
        return Leccion.query.get(id)

    @staticmethod
    def crear(leccion):
        db.session.add(leccion)
        db.session.commit()

    @staticmethod
    def actualizar():
        db.session.commit()

    @staticmethod
    def eliminar(leccion):
        db.session.delete(leccion)
        db.session.commit()