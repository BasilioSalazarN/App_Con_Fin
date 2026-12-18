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

  data_cuentas_3 = pd.read_sql("SELECT CAST(id AS INTEGER), cuenta, moneda, estado FROM cuentas ,con,)

  df_editado = st.data_editor(data_cuentas_3,num_rows="dynamic", disabled=["id"], hide_index=True,use_container_width=True,key="editor_registros",)

# 3. Botón para guardar los cambios en la base de datos
if st.button("Guardar cambios"):
  # Aquí va la lógica para actualizar la tabla 'registros' en SQL usando df_editado
  st.success("Cambios listos para guardar.")
  
  data_cuentas_3 = pd.read_sql(
          "SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda,"
          " categoria, sub_categoria, CAST(monto AS FLOAT), observaciones FROM"
          f" registros WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <="
          f" '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3})"
          f" AND sub_categoria IN ({sub_categorias_validas_3})",
          con,
      )






# Muestra la tabla editable y guarda los cambios en 'df_editado'
df_editado = st.data_editor(
    df,
    num_rows="dynamic",  # Permite agregar y eliminar filas
    disabled=["ID"],  # Bloquea columnas que no quieres que se editen
    use_container_width=True,
    key="editor_datos",
)

# Botón para confirmar y procesar los cambios (por ejemplo, guardar en SQL)
if st.button("Guardar cambios"):
  st.write("Datos actualizados:")
  st.dataframe(df_editado)

  
# --------------------------------- Registros --------------------------------- #


# --------------------------------- Resumen por Fecha --------------------------------- #

      
# --------------------------------- Resumen por Cuenta --------------------------------- #


# --------------------------------- Resumen por Categoría --------------------------------- #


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

