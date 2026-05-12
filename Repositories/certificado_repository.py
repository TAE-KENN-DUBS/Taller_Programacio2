from modelos.certificado import Certificado
from base_datos import db


class CertificadoRepository:

    @staticmethod
    def obtener_todos():
        return Certificado.query.all()

    @staticmethod
    def obtener_por_id(id):
        return Certificado.query.get(id)

    @staticmethod
    def crear(certificado):
        db.session.add(certificado)
        db.session.commit()

    @staticmethod
    def actualizar():
        db.session.commit()

    @staticmethod
    def eliminar(certificado):
        db.session.delete(certificado)
        db.session.commit()