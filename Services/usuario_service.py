from repositories.usuario_repository import UsuarioRepository


class UsuarioService:

    @staticmethod
    def obtener_usuarios():
        return UsuarioRepository.obtener_todos()

    @staticmethod
    def obtener_usuario(id):
        return UsuarioRepository.obtener_por_id(id)

    @staticmethod
    def crear_usuario(usuario):
        return UsuarioRepository.crear(usuario)

    @staticmethod
    def eliminar_usuario(usuario):
        return UsuarioRepository.eliminar(usuario)