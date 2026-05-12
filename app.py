# pyrefly: ignore [missing-import]

# pyrefly: ignore [missing-import]
from flask import Flask
from base_datos import init_db

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = (
    'postgresql://postgres:Virgo2006@localhost/cursos_en_linea'
)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


init_db(app)


@app.route("/")
def inicio():
    return "Sistema Cursos En Línea"


if __name__ == "__main__":
    app.run(debug=True)


    