from repositories.inscripcion_repository import InscripcionRepository


class InscripcionService:

    @staticmethod
    def obtener_inscripciones():
        return InscripcionRepository.obtener_todos()

    @staticmethod
    def obtener_inscripcion(id):
        return InscripcionRepository.obtener_por_id(id)

    @staticmethod
    def crear_inscripcion(inscripcion):
        return InscripcionRepository.crear(inscripcion)

    @staticmethod
    def eliminar_inscripcion(inscripcion):
        return InscripcionRepository.eliminar(inscripcion)