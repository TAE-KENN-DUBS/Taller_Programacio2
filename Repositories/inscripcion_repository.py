from modelos.inscripcion import Inscripcion
from base_datos import db


class InscripcionRepository:

    @staticmethod
    def obtener_todos():
        return Inscripcion.query.all()

    @staticmethod
    def obtener_por_id(id):
        return Inscripcion.query.get(id)

    @staticmethod
    def crear(inscripcion):
        db.session.add(inscripcion)
        db.session.commit()

    @staticmethod
    def actualizar():
        db.session.commit()

    @staticmethod
    def eliminar(inscripcion):
        db.session.delete(inscripcion)
        db.session.commit()