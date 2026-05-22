from flask import Flask, request, jsonify

from ai_engine import responder_cliente

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])

def webhook():

    dados = request.json

    mensagem = dados["mensagem"]

    resultado = responder_cliente(mensagem)

    return jsonify(resultado)

if __name__ == "__main__":

    app.run(debug=True)