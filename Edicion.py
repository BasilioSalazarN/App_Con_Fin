----------------------- Librerías --------------------------------- # 

import numpy as np
import streamlit as st
import pandas as pd
import psycopg2
from datetime import datetime
import pytz
import plotly.graph_objects as go
import plotly.express as px
from urllib.parse import urlparse
import Registro,Edicion

def Historial(nombre):

# --------------------------------- Conexión, Botones y Memoria --------------------------------- #

  uri=st.secrets.db_credentials.URI
  result = urlparse(uri)
  hostname = result.hostname
  database = result.path[1:]
  username = result.username
  pwd = result.password
  port_id = result.port
  con = psycopg2.connect(host=hostname,dbname= database,user= username,password=pwd,port= port_id)

  placeholder1_4= st.sidebar.empty()
  titulo= placeholder1_4.title("Menú")

  placeholder2_4 = st.sidebar.empty()
  registro_4 = placeholder2_4.button("Registro",key="registro_3",use_container_width=True)

  placeholder3_4 = st.sidebar.empty()
  historial_4 = placeholder3_4.button("Historial",key="edicion_4",use_container_width=True)

  placeholder4_4 = st.sidebar.empty()
  salir_4 = placeholder4_4.button("Salir",key="salir_3",use_container_width=True)

  # --------------------------------- Cuentas --------------------------------- #
  
  placeholder5_4 = st.empty()
  cuentas_4 = placeholder5_4.title("Cuentas")

  data_cuentas_4 = pd.read_sql("SELECT CAST(id AS INTEGER) AS id, cuenta, moneda, estado FROM cuentas", con)
  
  placeholder6_4 = st.empty()
  data_editado_cuentas_4 = placeholder6_4.data_editor(data_cuentas_4, num_rows="dynamic",disabled=["id"],hide_index=True,use_container_width=True,key="  data_editado_cuentas_4",)

  # --------------------------------- Categorías --------------------------------- #

  placeholder7_4 = st.empty()
  categorias_4 = placeholder7_4.title("Categorías")

  data_categorias_4 = pd.read_sql("SELECT CAST(id AS INTEGER) AS id, categoria, sub_categoria, estado FROM categorias", con)

  placeholder8_4 = st.empty()
  data_editado_categorias_4 = placeholder8_4.data_editor(data_categorias_4, num_rows="dynamic",disabled=["id"],hide_index=True,use_container_width=True,key="data_editado_categorias_4",)
  
# --------------------------------- Registros --------------------------------- #

  placeholder9_4 = st.empty()
  registros_4 = placeholder9_4.title("Registros")

  data_registros_4 = pd.read_sql("SELECT CAST(id AS INTEGER) as id, marca, nombre, fecha, cuenta, moneda,categoria, sub_categoria, CAST(monto AS FLOAT), observaciones FROM registros", con)

  placeholder10_4 = st.empty()
  data_editado_registros_4 = placeholder10_4.data_editor(data_registros_4, num_rows="fixed",disabled=["id","marca"],hide_index=True,use_container_width=True,key="data_editado_registros_4",)
  
    if st.button("Guardar cambios", key="btn_guardar_cuentas"):
    st.write("Datos actualizados:")
    st.dataframe(data_editado_cuentas_4)

# --------------------------------- Botón Único --------------------------------- #
placeholder11_4 = st.empty()
boton_guardar_4 =placeholder11_4.button("Guardar todos los cambios", key="boton_guardar_4")

if boton_guardar_4:

st.write("Datos actualizados:")
  st.dataframe(df_editado)
  # Aquí ejecutas el guardado en SQL para las 3 tablas usando:
  # - data_editado_cuentas_4
  # - data_editado_categorias_4
  # - data_editado_registros_4

  st.success("Todos los cambios han sido guardados.")


# --------------------------------- Cambio de Ventana --------------------------------- #




    
  if registro_3 or edicion_3 or salir_3 :
    
    placeholder1_3.empty()
    placeholder2_3.empty()
    placeholder3_3.empty()
    placeholder4_3.empty()
    placeholder5_3.empty()   
    placeholder6_3.empty()
    placeholder7_3.empty()
    placeholder8_3.empty()
    placeholder9_3.empty()
    placeholder10_3.empty()
    placeholder11_3.empty()
    placeholder12_3.empty()
    placeholder15_3.empty()
    placeholder18_3.empty()
    placeholder21_3.empty()
    
    if pivot_3==0:
      
      placeholder13_3.empty()
      placeholder16_3.empty()
      placeholder19_3.empty()
      placeholder22_3.empty()   
          
    else: 
      
      placeholder14_3.empty()   
      placeholder17_3.empty()  
      placeholder20_3.empty()         
      placeholder23_3.empty()   
     
    if registro_3: 

        st.session_state.opcion_menu = "Registro"
        st.rerun()
    
    elif edicion_3: 
    
        st.session_state.opcion_menu = "Edicion"
        st.rerun()
      
    elif salir_3: 

        st.session_state.opcion_menu = None
        st.rerun()

