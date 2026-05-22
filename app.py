import streamlit as st

from ai_engine import responder_cliente

from database import SessionLocal

from models import Cliente

st.set_page_config(
    page_title="Nail AI Assistant",
    page_icon="💅",
    layout="centered"
)

st.title("💅 Nail AI Assistant")

st.write("Atendimento Inteligente para Nail Designers")

nome = st.text_input("Nome da Cliente")

telefone = st.text_input("Telefone")

mensagem = st.text_area("Mensagem")

if st.button("Responder Cliente"):

    resultado = responder_cliente(mensagem)

    resposta = resultado["resposta"]

    categoria = resultado["categoria"]

    data = resultado["data"]

    db = SessionLocal()

    novo_cliente = Cliente(

        nome=nome,

        telefone=telefone,

        mensagem=mensagem,

        categoria=categoria,

        resposta=resposta,

        data=data
    )

    db.add(novo_cliente)

    db.commit()

    st.success("Resposta Gerada!")

    st.info(resposta)

    st.write(f"Categoria: {categoria}")

st.divider()

st.subheader("📋 Histórico de Clientes")

db = SessionLocal()

clientes = db.query(Cliente).all()

for cliente in clientes:

    st.card = st.container()

    with st.card:

        st.write(f"👩 Cliente: {cliente.nome}")

        st.write(f"📱 Telefone: {cliente.telefone}")

        st.write(f"💬 Mensagem: {cliente.mensagem}")

        st.write(f"🤖 Resposta: {cliente.resposta}")

        st.write(f"🏷 Categoria: {cliente.categoria}")

        st.write("---")