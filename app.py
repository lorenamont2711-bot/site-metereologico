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

aba_inicio, aba_painel, aba_conteudo1 = st.tabs(["🏠Página Inicial", "🍀Guia Ecológico","🌪️Tipos de desastres"])

with aba_inicio:
    st.markdown("""
<div style="font-family: sans-serif; line-height: 1.6;">
<h1>🌦️Meteorológia o que precisa saber<h1>

<p>Esse site contém curiosidades de desastres meteológicos, formas de prevenção e como são formados<p>
</ul>
<p>A mateológia é o estudo da atmosfera, seus eventos, e muitas coisas na natureza estão ligadas<p>
""", unsafe_allow_html=True)

with aba_painel:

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

with aba_conteudo1:

 st.markdown("---")
st.markdown("""
<div style="font-family: sans-serif; line-height: 1.6;">
<h4>🌩️Tipos de desastres e como são formados🌪️<h4>

<h4>1. Tornados🌪️<h4>
<ul>
<li><strong>Como São Formados:</strong>São formados apartir de um encontro de uma corrente de frente fria com uma frente quente, onde:</li>
<ul>
 <p style="font-size: 20px; margin-top: 25px;">☁️ Uma nuvem chamada Super célula segura a corrente fria em cima e a quente embaixo;</p>
 <p style="font-size: 20px; margin-top: 25px;">🔥❄️ O ar frio é pesado ou seja, desce, enquanto o ar quente é leve e quer subir;</p>
 <p style="font-size: 20px; margin-top: 25px;">💨 A tampa(Nuvem Super Célula) rompe, e essas duas massar de ar se encontram, o ar frio decendo com força bruta, e o ar quente subindo com a mesma intensidade;</p>
 <p style="font-size: 20px; margin-top: 25px;">🌪️ O tornado é formado assim que as duas correntes se encontram, além de que os ventos de ambas sobravam em direções diferentes o qu auxilia o come a girar.</p>
 <h4>Classificações: Escala Fujita<h4>
 <li><strong>F0/EF0:<strong>
""", unsafe_allow_html=True)

