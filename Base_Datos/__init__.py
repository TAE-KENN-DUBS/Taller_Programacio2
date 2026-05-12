import os
# pyrefly: ignore [missing-import]
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_db(app):

    db.init_app(app)

    with app.app_context():

        print("INICIALIZANDO BD...")

        from .models import (
            Usuario,
            Categoria,
            Curso,
            Leccion,
            Inscripcion,
            Certificado,
            Pago
        )

        db.drop_all()

        db.create_all()

        print("TABLAS CREADAS CON EXITO")

        print("TABLAS:")
        print("- usuarios")
        print("- categorias")
        print("- cursos")
        print("- lecciones")
        print("- inscripciones")
        print("- certificados")
        print("- pagos")