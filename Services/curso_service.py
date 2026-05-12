from repositories.curso_repository import CursoRepository


class CursoService:

    @staticmethod
    def obtener_cursos():
        return CursoRepository.obtener_todos()

    @staticmethod
    def obtener_curso(id):
        return CursoRepository.obtener_por_id(id)

    @staticmethod
    def crear_curso(curso):
        return CursoRepository.crear(curso)

    @staticmethod
    def eliminar_curso(curso):
        return CursoRepository.eliminar(curso)