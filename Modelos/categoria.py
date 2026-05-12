from . import db

class Categoria(db.Model):

    __tablename__ = 'categorias'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    descripcion = db.Column(
        db.String(200)
    )

    cursos = db.relationship(
        'Curso',
        backref='categoria',
        lazy=True
    )