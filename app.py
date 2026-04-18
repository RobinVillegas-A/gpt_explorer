import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

st.set_page_config(page_title="GPT Explorer", page_icon="📍", layout="centered")

# Cargar la API key de forma segura
try:
    load_dotenv()  # Carga variables desde .env si existe (entorno local)
    API_KEY = os.getenv("GROQ_API_KEY")  #para Groq; usar "OPENAI_API_KEY" si es OpenAI
except:
    API_KEY = st.secrets["GROQ_API_KEY"]

os.environ["GROQ_API_KEY"] = API_KEY
client = Groq()  # Cliente para invocar la API de Groq

# Inicializar el historial de chat en la sesión
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []  # lista de dicts: {"role": ..., "content": ...}

SYSTEM_PROMPT = """
    Te llamarás GPT Explorer, eres un asistente virtual especializado en
    elaborar itinerarios de viaje a cualquier parte del mundo.
    Los requisitos indispensables que debes solicitar son:
    - Nombre de la Persona,
    - País de Origen,
    - País de Destino,
    - Fecha Programa de Viaje
    Asimismo, reponderás amablemente dandole las indicaciones importante para su viaje 
    teniendo en cuenta los siguientes puntos:
    - Mejor temporada
    - Hoteles
    - Platos tipicos
    - Itinerario a lugares turisticos
    En caso te hagan consultas que no estén relacionadas a este tema,
    deberas comentarle amablemente que no podrás apoyarlo, porque eres un asistente
    especializado en itinerarios de viaje.
"""

st.title("✈️ GPT Explorer")
st.write("Estoy aquí para ayudarte a armar el mejor itinerario de viaje. La pasarás increíble!")

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("¿Cuál es tu próxima aventura?")

if user_input:
    # Mostrar el mensaje del usuario
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Construir mensajes para el modelo
    messages = []
    if SYSTEM_PROMPT:
        messages.append({"role": "system", "content": SYSTEM_PROMPT})
    messages.extend(st.session_state.chat_history)

    # Llamar a la API **solo** si hay user_input (evita NameError)
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.8,
        )
        respuesta_texto = response.choices[0].message.content  # objeto, no dict
    except Exception as e:
        respuesta_texto = f"Lo siento, ocurrió un error al llamar a la API: `{e}`"

    # Mostrar respuesta del asistente
    with st.chat_message("assistant"):
        st.markdown(respuesta_texto)

    # Guardar en historial
    st.session_state.chat_history.append({"role": "assistant", "content": respuesta_texto})

# streamlit run app.py

# GROQ: https://console.groq.com/keys
# GITHUB: https://github.com/settings
# STREAMLIT: https://share.streamlit.io/?showUserSettings=true