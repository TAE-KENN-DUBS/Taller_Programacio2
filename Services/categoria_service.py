from repositories.categoria_repository import CategoriaRepository


class CategoriaService:

    @staticmethod
    def obtener_categorias():
        return CategoriaRepository.obtener_todos()

    @staticmethod
    def obtener_categoria(id):
        return CategoriaRepository.obtener_por_id(id)

    @staticmethod
    def crear_categoria(categoria):
        return CategoriaRepository.crear(categoria)

    @staticmethod
    def eliminar_categoria(categoria):
        return CategoriaRepository.eliminar(categoria)