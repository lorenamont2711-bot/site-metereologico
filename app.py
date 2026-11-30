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



st.markdown("---")

st.markdown("""
<div style="font-family: sans-serif; line-height: 1.6;">
    <h2>🌿 Guia Ecológico: Classificação de Desastres Meteorológicos e Prevenção</h2>
    <p>O monitoramento contínuo de <strong>temperatura, umidade e velocidade do vento</strong> ajuda a identificar sinais antecipados de eventos climáticos extremos e reduzir impactos ambientais e humanos.</p>

    <h3>1. Ondas de Calor e Seca Extrema (Temperatura Alta + Baixa Umidade)</h3>
    </ul>
        <li><strong>Sinais de alerta:</strong> Temperaturas acima de 32 °C combinadas com umidade relativa do ar abaixo de 30%.</li>
        <li><strong>Riscos ecológicos:</strong> Queimadas em matas e áreas rurais, estresse hídrico na vegetação, perda de biodiversidade e queda na qualidade do ar.</li>
        <li><strong>Formas de prevenção:</strong> Evitar queimadas de lixo ou folhagens, preservar matas ciliares, economizar água e manter pontos de hidratação para fauna e população.</li>
    </ul>

    <h3>2. Tempestades Severas e Vendavais (Queda de Pressão + Ventos Fortes)</h3>
    <ul>
        <li><strong>Sinais de alerta:</strong> Rajadas de vento acima de 50 km/h, aumento rápido da umidade e formação de nuvens carregadas.</li>
        <li><strong>Riscos ecológicos:</strong> Queda de árvores, erosão do solo, danos à rede elétrica e assoreamento de rios.</li>
        <li><strong>Formas de prevenção:</strong> Realizar poda preventiva de árvores em risco, manter calhas e bueiros desobstruídos e buscar abrigo longe de áreas arborizadas durante rajadas.</li>
    </ul>

    <h3>3. Enchentes e Deslizamentos (Chuvas Intensas + Solo Saturado)</h3>
    <ul>
        <li><strong>Sinais de alerta:</strong> Umidade elevada persistente (acima de 85%) associada a chuvas contínuas e volumosas.</li>
        <li><strong>Riscos ecológicos:</strong> Contaminação de cursos d'água, perda de solo fértil e destruição de habitats ribeirinhos.</li>
        <li><strong>Formas de prevenção:</strong> Não descartar lixo em ruas ou córregos, preservar a cobertura vegetal em encostas e acompanhar alertas da Defesa Civil (SMS 40199).</li>
    </ul>
</div>
""", unsafe_allow_html=True)
