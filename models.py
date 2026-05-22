from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime

Base = declarative_base()

class Cliente(Base):

    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)

    nome = Column(String)
    telefone = Column(String)

    mensagem = Column(String)

    categoria = Column(String)

    resposta = Column(String)

    data = Column(DateTime)