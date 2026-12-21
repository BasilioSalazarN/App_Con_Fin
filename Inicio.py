# --------------------------------- Librerías --------------------------------- #

import streamlit as st
import pandas as pd
from PIL import Image
import Ingresos, Gastos, Historias, Edicion

# --------------------------------- Formato General --------------------------------- #

img=Image.open('logoicon.png')

st.set_page_config(page_title="Aplicación Control Financiero", page_icon=img,layout="wide",initial_sidebar_state="expanded")

hide_streamlit_style = """
                <style>
                div[data-testid="stToolbar"] {
                visibility: hidden;
                height: 0%;
                position: fixed;
                }
                div[data-testid="stDecoration"] {
                visibility: hidden;
                height: 0%;
                position: fixed;
                }
                div[data-testid="stStatusWidget"] {
                visibility: Visible;
                height: 0%;
                position: fixed;
                }
                #MainMenu {
                visibility: hidden;
                height: 0%;
                }
                header {
                visibility: hidden;
                height: 0%;
                }
                footer {
                visibility: hidden;
                height: 0%;
                }
                </style>
                """ # Quita Encabezado de Streamlit # 
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# --------------------------------- Conexión, Botones y Memoria --------------------------------- #

uri=st.secrets.db_credentials.URI

pivot=0 # Se requiere para mantener las indicaciones generales #

placeholder1_1= st.sidebar.empty()
titulo_1= placeholder1_1.title("Menú")

placeholder2_1 = st.sidebar.empty()
ingresos_1 = placeholder2_1.button("Ingresos",key="ingresos_1",use_container_width=True)

placeholder3_1 = st.sidebar.empty()
gastos_1 = placeholder3_1.button("Gastos",key="gastos_1",use_container_width=True)

placeholder4_1 = st.sidebar.empty()
historial_1 = placeholder4_1.button("Historial",key="historial_1",use_container_width=True)

placeholder5_1 = st.sidebar.empty()
edicion_1 = placeholder5_1.button("Edición",key="edicion_1",use_container_width=True)

if "opcion_menu" not in st.session_state:
    st.session_state.opcion_menu = None

elif ingresos_1:
    st.session_state.opcion_menu = "Ingresos"

elif gastos_1:
    st.session_state.opcion_menu = "Gastos"
  
elif historial_1:
    st.session_state.opcion_menu = "Historial"
  
elif edicion_1:
    st.session_state.opcion_menu = "Edicion"

if st.session_state.opcion_menu is not None:

    st.session_state.Inicio=True

    placeholder1_1.empty()
    placeholder2_1.empty()
    placeholder3_1.empty()
    placeholder4_1.empty()
    placeholder5_1.empty()

    pivot= pivot + 1
    
    if st.session_state.opcion_menu == "Ingresos": 
                     
        Ingresos.Ingresos("Ismael de Jesús Salazar Núñez")

    elif st.session_state.opcion_menu == "Gastos": 
                     
        Gastos.Gastos("Ismael de Jesús Salazar Núñez")
    
    elif st.session_state.opcion_menu == "Historial": 
        
        Historial.Historial("Ismael de Jesús Salazar Núñez")
        
    elif st.session_state.opcion_menu == "Edicion": 

        Edicion.Edicion("Ismael de Jesús Salazar Núñez")

# --------------------------------- Mensaje General --------------------------------- #
     
if pivot!=1:
    
     st.title("Aplicación de Control Financiero")
    
     st.image(Image.open("logo.png"))
  
# --------------------------------- Pie de Página --------------------------------- #

footer = """
    <style>
    .footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: #f1f1f1;
        text-align: center;
        padding: 2px;
        font-size: 12px;
        color: #555;
     }
     .footer a {
        color: tomato;
        text-decoration: none;
        font-weight: bold;
     }

    </style>
    <div class="footer">
        <p>V.1.1 © 2026 Basilio Antonio Salazar Núñez | <a href="https://linkedin.com" target="_blank">Contacto del autor</a></p>
    </div>
"""
st.markdown(footer, unsafe_allow_html=True)
