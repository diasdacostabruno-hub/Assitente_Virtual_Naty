import joblib

from datetime import datetime

modelo = joblib.load("models/modelo_nail_ai.pkl")

def responder_cliente(mensagem):

    categoria = modelo.predict([mensagem])[0]

    respostas = {

        "preco":
        "Olá linda 💅 Nossa esmaltação em gel custa R$80.",

        "agendamento":
        "Perfeito 💖 Qual melhor horário para você?",

        "cancelamento":
        "Tudo bem 😊 Seu cancelamento foi realizado.",

        "duvida":
        "Claro 💕 Como posso ajudar?"
    }

    resposta = respostas.get(
        categoria,
        "Olá 😊"
    )

    return {

        "categoria": categoria,

        "resposta": resposta,

        "data": datetime.now()
    }