from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

import joblib

dados = [

    ("Quanto custa unha em gel?", "preco"),

    ("Qual valor do banho de gel?", "preco"),

    ("Quero agendar amanhã", "agendamento"),

    ("Tem horário sexta?", "agendamento"),

    ("Preciso cancelar meu horário", "cancelamento"),

    ("Vocês atendem domingo?", "duvida"),

    ("Onde fica o studio?", "duvida")
]

X = [x[0] for x in dados]

y = [x[1] for x in dados]

modelo = Pipeline([

    ("tfidf", TfidfVectorizer()),

    ("clf", LogisticRegression())

])

modelo.fit(X, y)

joblib.dump(modelo, "models/modelo_nail_ai.pkl")

print("Modelo treinado!")