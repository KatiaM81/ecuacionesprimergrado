import streamlit as st
import random

st.set_page_config(page_title="Ecuaciones de Primer Grado", page_icon="🧮")

st.title("🧮 Práctica: Ecuaciones de Primer Grado")

# Inicializar valores en session_state
if "a" not in st.session_state:
    st.session_state.a = random.randint(1, 9)
if "b" not in st.session_state:
    st.session_state.b = random.randint(1, 20)
if "respuesta" not in st.session_state:
    st.session_state.respuesta = None

# Función para generar un nuevo ejercicio
def nuevo_ejercicio():
    st.session_state.a = random.randint(1, 9)
    st.session_state.b = random.randint(1, 20)
    st.session_state.respuesta = None

# Mostrar la ecuación
st.write("Resuelve la siguiente ecuación para **x**:")
st.latex(f"{st.session_state.a}x + {st.session_state.b} = 0")

# Caja de texto para la respuesta del usuario
respuesta_usuario = st.text_input("Tu respuesta para x:")

# Botón para verificar
if st.button("Verificar respuesta"):
    try:
        x_correcto = -st.session_state.b / st.session_state.a
        if abs(float(respuesta_usuario) - x_correcto) < 0.01:
            st.success(f"✅ ¡Correcto! La solución es x = {x_correcto:.2f}")
        else:
            st.error(f"❌ Incorrecto. La solución correcta es x = {x_correcto:.2f}")
    except:
        st.warning("⚠️ Por favor ingresa un número válido.")

# Botón para generar nuevo ejercicio
if st.button("Nuevo ejercicio"):
    nuevo_ejercicio()
    st.experimental_rerun()
