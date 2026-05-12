from modelos.usuarios import Usuario
from base_datos import db


class UsuarioRepository:

    @staticmethod
    def obtener_todos():
        return Usuario.query.all()

    @staticmethod
    def obtener_por_id(id):
        return Usuario.query.get(id)

    @staticmethod
    def crear(usuario):
        db.session.add(usuario)
        db.session.commit()

    @staticmethod
    def actualizar():
        db.session.commit()

    @staticmethod
    def eliminar(usuario):
        db.session.delete(usuario)
        db.session.commit()