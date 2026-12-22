# ----------------------- Librerías --------------------------------- # 

import numpy as np
import streamlit as st
import pandas as pd
import psycopg2
from datetime import datetime
import pytz
import plotly.graph_objects as go
import plotly.express as px
from urllib.parse import urlparse

import pandas as pd
import streamlit as st

def Edicion(nombre):
    
# --------------------------------- Conexión, Botones y Memoria --------------------------------- #
  uri = st.secrets.db_credentials.URI
  result = urlparse(uri)
  con = psycopg2.connect(
      host=result.hostname,
      dbname=result.path[1:],
      user=result.username,
      password=result.password,
      port=result.port,)

  placeholder1_4 = st.sidebar.empty()
  titulo = placeholder1_4.title("Menú")

  placeholder2_4 = st.sidebar.empty()
  ingresos_4 = placeholder2_4.button("Ingresos", key="ingresos_4", use_container_width=True)

  placeholder3_4 = st.sidebar.empty()
  gastos_4 = placeholder3_4.button("Gastos", key="gastos_4", use_container_width=True)

  placeholder4_4 = st.sidebar.empty()
  historial_4 = placeholder4_4.button("Historial", key="edicion_4", use_container_width=True)

  placeholder5_4 = st.sidebar.empty()
  salir_4 = placeholder5_4.button("Salir", key="salir_4", use_container_width=True)

  # --------------------------------- Carga de datos en memoria (Cache) --------------------------------- #

  if "df_cuentas_4" not in st.session_state:   # Solo consulta la base de datos la primera vez que entras o después de guardar #
    st.session_state.df_cuentas_4 = pd.read_sql("SELECT CAST(id AS INTEGER) AS id, cuenta, moneda, estado FROM cuentas",con,)

  if "df_categorias_4" not in st.session_state:
    st.session_state.df_categorias_4 = pd.read_sql("SELECT CAST(id AS INTEGER) AS id, categoria, sub_categoria, estado,"" tipo FROM categorias",con,)

  if "df_registros_4" not in st.session_state:
    st.session_state.df_registros_4 = pd.read_sql("SELECT CAST(id AS INTEGER) as id, marca, nombre, fecha, cuenta,"" moneda, categoria, sub_categoria, CAST(monto AS FLOAT), observaciones,"" tipo FROM registros",con,)

  # --------------------------------- Formulario Único (Evita recargas al editar) --------------------------------- #
  placeholder_form_4 = st.empty()

  with placeholder_form_4.form("form_edicion_general"):
    st.title("Cuentas")
    st.data_editor(st.session_state.df_cuentas_4,num_rows="dynamic",disabled=["id"],hide_index=True,use_container_width=True,key="data_editado_cuentas_4",  # Corregido: sin espacio al inicio)

    st.title("Categorías")
    st.data_editor(st.session_state.df_categorias_4,num_rows="dynamic",disabled=["id"],hide_index=True,use_container_width=True,key="data_editado_categorias_4",)

    st.title("Registros")
    st.data_editor(st.session_state.df_registros_4,num_rows="fixed",disabled=["id", "marca"],hide_index=True,use_container_width=True,key="data_editado_registros_4",)

    # Botón especial de formulario (no recarga la app hasta hacer clic aquí)
    boton_guardar_4 = st.form_submit_button("Guardar todos los cambios")

  # --------------------------------- Procesar Guardado --------------------------------- #
  if boton_guardar_4:
    try:
      sincronizar_tabla_sql(
          con=con,
          nombre_tabla="cuentas",
          df_original=st.session_state.df_cuentas_4,
          key_editor="data_editado_cuentas_4",
          columnas_editables=["cuenta", "moneda", "estado"],
      )
      sincronizar_tabla_sql(
          con=con,
          nombre_tabla="categorias",
          df_original=st.session_state.df_categorias_4,
          key_editor="data_editado_categorias_4",
          columnas_editables=["categoria", "sub_categoria", "estado", "tipo"],
      )
      sincronizar_tabla_sql(
          con=con,
          nombre_tabla="registros",
          df_original=st.session_state.df_registros_4,
          key_editor="data_editado_registros_4",
          columnas_editables=[
              "marca",
              "nombre",
              "fecha",
              "cuenta",
              "moneda",
              "categoria",
              "sub_categoria",
              "monto",
              "observaciones",
              "tipo",
          ],
      )

      # Limpiamos los DataFrames en memoria para que se vuelvan a descargar actualizados desde SQL
      del st.session_state["df_cuentas_4"]
      del st.session_state["df_categorias_4"]
      del st.session_state["df_registros_4"]

      st.success("Todos los cambios han sido guardados en la base de datos")
      st.rerun()

    except Exception as e:
      con.rollback()
      st.error(f"Error al guardar en la base de datos: {e}")

  # --------------------------------- Cambio de Ventana --------------------------------- #
  if ingresos_4 or gastos_4 or historial_4 or salir_4:
    placeholder1_4.empty()
    placeholder2_4.empty()
    placeholder3_4.empty()
    placeholder4_4.empty()
    placeholder5_4.empty()
    placeholder_form_4.empty()

    # Limpiamos memoria al salir de la pantalla de edición para que siempre cargue fresco al volver
    for k in ["df_cuentas_4", "df_categorias_4", "df_registros_4"]:
      if k in st.session_state:
        del st.session_state[k]

    if ingresos_4:
      st.session_state.opcion_menu = "Ingresos"
      st.rerun()
    elif gastos_4:
      st.session_state.opcion_menu = "Gastos"
      st.rerun()
    elif historial_4:
      st.session_state.opcion_menu = "Historial"
      st.rerun()
    elif salir_4:
      st.session_state.opcion_menu = None
      st.rerun()
