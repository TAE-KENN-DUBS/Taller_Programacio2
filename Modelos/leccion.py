from . import db

class Leccion(db.Model):

    __tablename__ = 'lecciones'

    id = db.Column(db.Integer, primary_key=True)

    titulo = db.Column(
        db.String(100),
        nullable=False
    )

    contenido = db.Column(
        db.Text,
        nullable=False
    )

    video_url = db.Column(
        db.String(300)
    )

    curso_id = db.Column(
        db.Integer,
        db.ForeignKey('cursos.id'),
        nullable=False
    )