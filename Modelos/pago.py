from . import db

class Pago(db.Model):

    __tablename__ = 'pagos'

    id = db.Column(db.Integer, primary_key=True)

    monto = db.Column(
        db.Float,
        nullable=False
    )

    metodo_pago = db.Column(
        db.String(50),
        nullable=False
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey('usuarios.id'),
        nullable=False
    )