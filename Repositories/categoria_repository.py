from modelos.categoria import Categoria
from base_datos import db


class CategoriaRepository:

    @staticmethod
    def obtener_todos():
        return Categoria.query.all()

    @staticmethod
    def obtener_por_id(id):
        return Categoria.query.get(id)

    @staticmethod
    def crear(categoria):
        db.session.add(categoria)
        db.session.commit()

    @staticmethod
    def actualizar():
        db.session.commit()

    @staticmethod
    def eliminar(categoria):
        db.session.delete(categoria)
        db.session.commit()