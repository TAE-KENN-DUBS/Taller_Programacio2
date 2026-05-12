from modelos.curso import Curso
from base_datos import db


class CursoRepository:

    @staticmethod
    def obtener_todos():
        return Curso.query.all()

    @staticmethod
    def obtener_por_id(id):
        return Curso.query.get(id)

    @staticmethod
    def crear(curso):
        db.session.add(curso)
        db.session.commit()

    @staticmethod
    def actualizar():
        db.session.commit()

    @staticmethod
    def eliminar(curso):
        db.session.delete(curso)
        db.session.commit()