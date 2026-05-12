from repositories.certificado_repository import CertificadoRepository


class CertificadoService:

    @staticmethod
    def obtener_certificados():
        return CertificadoRepository.obtener_todos()

    @staticmethod
    def obtener_certificado(id):
        return CertificadoRepository.obtener_por_id(id)

    @staticmethod
    def crear_certificado(certificado):
        return CertificadoRepository.crear(certificado)

    @staticmethod
    def eliminar_certificado(certificado):
        return CertificadoRepository.eliminar(certificado)