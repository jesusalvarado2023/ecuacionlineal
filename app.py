import streamlit as st
import random

st.set_page_config(page_title="Práctica de Ecuaciones Lineales", layout="centered")

st.title("🧮 Práctica de Ecuaciones Lineales")

# Generamos ecuación nueva solo si no existe en la sesión
if "a" not in st.session_state:
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.x = random.randint(-10, 10)
    st.session_state.c = st.session_state.a * st.session_state.x + st.session_state.b

def generar_nueva_ecuacion():
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.x = random.randint(-10, 10)
    st.session_state.c = st.session_state.a * st.session_state.x + st.session_state.b

# Mostrar la ecuación
st.markdown(f"Resuelve para **x**: \n\n **{st.session_state.a}·x + {st.session_state.b} = {st.session_state.c}**")

# Entrada del usuario
respuesta = st.number_input("Tu respuesta para x:", step=1)

# Botón para verificar respuesta
if st.button("Verificar"):
    if respuesta == st.session_state.x:
        st.success("✅ ¡Correcto!")
    else:
        st.error(f"❌ Incorrecto. La respuesta correcta era: {st.session_state.x}")

# Botón para nuevo ejercicio
if st.button("Nuevo ejercicio"):
    generar_nueva_ecuacion()
    st.experimental_rerun()
