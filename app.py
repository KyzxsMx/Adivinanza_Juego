import streamlit as st
import random

st.set_page_config(page_title="Adivina un numero entre 1 y 100")
st.title("Adivina el numero")
st.write("Estoy pensando en la prima de zklop. Cuantos años tendra del **1 al 100**. Tienes **10 intentos pibe**.")

# Guardamos el estado del juego en la sesion
if "numero_secreto" not in st.session_state:
    st.session_state.numero_secreto = random.randint(1,100)
    st.session_state.intentos_restantes = 10
    st.session_state.intentos_usados = 0
    st.session_state.mensaje = ""
    st.session_state.terminado = False
def reinicar():
    st.session_state.numero_secreto = random.randint(1,100)
    st.session_state.intentos_restantes = 10
    st.session_state.intentos_usados = 0
    st.session_state.mensaje = ""
    st.session_state.terminado = False
# Ingresar el numero
if not st.session_state.terminado:
    with st.form("Adivina"):
        intento = st.number_input("Tu numero: ", min_value=1, max_value=100, step=1)
        enviar = st.form_submit_button("Adivinar")
        if enviar:
            st.session_state.intentos_usados += 1
            st.session_state.intentos_restantes -= 1
            if intento == st.session_state.numero_secreto:
                st.session_state.mensaje = f"Felicidades pibe, que lo haz logrado jeje, solo te tomaron {st.session_state.intentos_usados} intento(s)"
                st.session_state.terminado = True
            elif st.session_state.intentos_restantes == 0:
                st.session_state.mensaje = f"Se te acabaron los intentos pibe, que fraca nisiquiera adivinar un numero podes. El numero era **{st.session_state.numero_secreto}**."
                st.session_state.terminado = True
            elif intento < st.session_state.numero_secreto:
                st.session_state.mensaje = f"El numero es **MAS ALTO pibe**. Te quedan {st.session_state.intentos_restantes} intento(s)"
            else:
                st.session_state.mensaje = f"El numero es **MAS BAJO pibe**. Te quedan {st.session_state.intentos_restantes} intento(s)"
# Resultado y Reinicio
if st.session_state.mensaje:
    if st.session_state.terminado and "Felicidades pibe" in st.session_state.mensaje:
        st.success(st.session_state.mensaje)
        st.balloons()
    elif st.session_state.terminado:
        st.error(st.session_state.mensaje)
    else:
        st.info(st.session_state.mensaje)
if st.session_state.terminado:
    st.button("Quieres jugar otra vez, adelante pibe dale click al boton", on_click=reinicar)
