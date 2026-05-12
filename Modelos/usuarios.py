from . import db

class Usuario(db.Model):

    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(50), nullable=False)

    email = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    contrasena = db.Column(
        db.String(100),
        nullable=False
    )

    rol = db.Column(
        db.String(50),
        nullable=False
    )

    inscripciones = db.relationship(
        'Inscripcion',
        backref='usuario',
        lazy=True
    )

    pagos = db.relationship(
        'Pago',
        backref='usuario',
        lazy=True
    )

    certificados = db.relationship(
        'Certificado',
        backref='usuario',
        lazy=True
    )