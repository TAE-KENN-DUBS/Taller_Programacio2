from . import db

class Inscripcion(db.Model):

    __tablename__ = 'inscripciones'

    id = db.Column(db.Integer, primary_key=True)

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey('usuarios.id'),
        nullable=False
    )

    curso_id = db.Column(
        db.Integer,
        db.ForeignKey('cursos.id'),
        nullable=False
    )

    progreso = db.Column(
        db.Integer,
        default=0
    )