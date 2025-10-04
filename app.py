from flask import Flask , render_template
codigo = Flask(__name__)



@codigo.route("/")
def hello_wordl():
    return '<a href="/hola">jeronimo la cabra </a>'

@codigo.route("/hola")
def hola():
    return '<a href="/">regresar </a>'

@codigo.route("/hello")
def hello():
    return "mi tercera ruta"

@codigo.route("/<edad>")
def ruta_dinamica(edad):
    edad = int(edad)
    if edad <= 18:
        return " Eres menor de edad"
    else:
        return " Eres mayor de edad"

@codigo.route("/coneccion")
def concet():
    return render_template("DESROLLOWEB.HTML")








codigo.run(debug=True)