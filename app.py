import streamlit as st
import requests
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime
import json

st.set_page_config(page_title="Monitor Meteorológico", page_icon="🌦️")

# 1. Conectar ao Firebase usando os "Secrets" do Streamlit
if not firebase_admin._apps:
    cred_dict = json.loads(st.secrets["firebase_json"])
    cred = credentials.Certificate(cred_dict)
    firebase_admin.initialize_app(cred)

db = firestore.client()

st.title("🌦️ Painel de Meteorologia")

# 2. Buscar dados na API gratuita Open-Meteo (Exemplo: Araçariguama/SP)
lat, lon = -23.4386, -47.0614
url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

resposta = requests.get(url).json()
clima_atual = resposta["current"]

# Exibir cartões com os dados na tela
col1, col2, col3 = st.columns(3)
col1.metric("Temperatura", f"{clima_atual['temperature_2m']} °C")
col2.metric("Umidade", f"{clima_atual['relative_humidity_2m']}%")
col3.metric("Vento", f"{clima_atual['wind_speed_10m']} km/h")

# 3. Salvar registro no Firebase ao clicar no botão
if st.button("Salvar leitura no banco de dados"):
    db.collection("historico_clima").add({
        "temperatura": clima_atual["temperature_2m"],
        "umidade": clima_atual["relative_humidity_2m"],
        "vento": clima_atual["wind_speed_10m"],
        "data_hora": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    })
    st.success("Dados salvos no Firebase com sucesso!")

# 4. Ler e mostrar o histórico salvo no Firebase
st.subheader("Histórico de Registros")
docs = db.collection("historico_clima").stream()
dados = [doc.to_dict() for doc in docs]

if dados:
    st.dataframe(dados)
else:
    st.info("Nenhum registro salvo ainda.")
