from flask import Flask, render_template, request, redirect

from usuarios import Usuario

app = Flask(__name__)

@app.route ("/") # dirección inicial por defecto

def index():
    usuario = Usuario.get_all()

    return render_template("usuarios.html", todos_los_usuario = usuario)

@app.route("/crear_usuario", methods = ["POST"]) #no olvidarse del metodo 1!!

def nuevo_usuario():
    datos = {
        "nombre": request.form["nombre"],
        "apellido": request.form["apellido"],
        "email": request.form["email"]
    }
    Usuario.save(datos)

    return redirect("/")

@app.route("/formulario") 
def formulario():
    return render_template("formulario_usuarios.html")
if __name__ == "__main__":
    app.run(debug = True)