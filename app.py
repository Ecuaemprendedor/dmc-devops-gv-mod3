from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/saludo/<nombre>", methods=["GET"])
def saludo(nombre):
    return jsonify(mensaje=f"Hola {nombre}")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)