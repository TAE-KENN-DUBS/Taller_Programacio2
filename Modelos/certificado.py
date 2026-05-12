from . import db

class Certificado(db.Model):

    __tablename__ = 'certificados'

    id = db.Column(db.Integer, primary_key=True)

    codigo = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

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