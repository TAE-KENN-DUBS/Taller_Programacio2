from repositories.leccion_repository import LeccionRepository


class LeccionService:

    @staticmethod
    def obtener_lecciones():
        return LeccionRepository.obtener_todos()

    @staticmethod
    def obtener_leccion(id):
        return LeccionRepository.obtener_por_id(id)

    @staticmethod
    def crear_leccion(leccion):
        return LeccionRepository.crear(leccion)

    @staticmethod
    def eliminar_leccion(leccion):
        return LeccionRepository.eliminar(leccion)