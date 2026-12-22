# ----------------------- Librerías --------------------------------- #
from datetime import datetime
from urllib.parse import urlparse
import numpy as np
import pandas as pd
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import psycopg2
import pytz
import streamlit as st
import streamlit as st


# ----------------------- Función de Sincronización ----------------------- #

def sincronizar_tabla_sql(
    con, nombre_tabla, df_original, key_editor, columnas_editables
):
  cambios = st.session_state.get(key_editor, {})
  if not cambios:
    return
  cursor = con.cursor()
  # 1. ELIMINAR filas borradas
  for idx in cambios.get("deleted_rows", []):
    row_id = int(df_original.loc[idx, "id"])
    cursor.execute(f"DELETE FROM {nombre_tabla} WHERE id = %s", (row_id,))
  # 2. ACTUALIZAR filas editadas
  for idx_str, valores in cambios.get("edited_rows", {}).items():
    idx = int(idx_str)
    row_id = int(df_original.loc[idx, "id"])
    cols = [col for col in valores.keys() if col in columnas_editables]
    if cols:
      set_clause = ", ".join([f"{col} = %s" for col in cols])
      params = [valores[col] for col in cols] + [row_id]
      cursor.execute(
          f"UPDATE {nombre_tabla} SET {set_clause} WHERE id = %s", params
      )
  # 3. INSERTAR filas nuevas
  for nueva_fila in cambios.get("added_rows", []):
    cols = [
        col
        for col in columnas_editables
        if col in nueva_fila and pd.notna(nueva_fila[col])
    ]
    if cols:
      columnas_str = ", ".join(cols)
      placeholders = ", ".join(["%s"] * len(cols))
      params = [nueva_fila[col] for col in cols]
      cursor.execute(
          f"INSERT INTO {nombre_tabla} ({columnas_str}) VALUES"
          f" ({placeholders})",
          params,
      )
  con.commit()
  cursor.close()


def Edicion(nombre):
    
# --------------------------------- Conexión, Botones y Memoria --------------------------------- #
    
  uri = st.secrets.db_credentials.URI
  result = urlparse(uri)
  hostname = result.hostname
  database = result.path[1:]
  username = result.username
  pwd = result.password
  port_id = result.port
  con = psycopg2.connect(
      host=hostname, dbname=database, user=username, password=pwd, port=port_id
  )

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

  # --------------------------------- Cuentas --------------------------------- #
    
  placeholder6_4 = st.empty()
  cuentas_4 = placeholder6_4.title("Cuentas")
  data_cuentas_4 = pd.read_sql("SELECT CAST(id AS INTEGER) AS id, cuenta, moneda, estado FROM cuentas",con,)

  placeholder7_4 = st.empty()
  data_editado_cuentas_4 = placeholder7_4.data_editor(data_cuentas_4,num_rows="dynamic",disabled=["id"],hide_index=True,use_container_width=True,key=" data_editado_cuentas_4",)

  # --------------------------------- Categorías --------------------------------- #
  placeholder8_4 = st.empty()
  categorias_4 = placeholder8_4.title("Categorías")
  data_categorias_4 = pd.read_sql("SELECT CAST(id AS INTEGER) AS id, categoria, sub_categoria, estado,"" tipo FROM categorias",con,)

  placeholder9_4 = st.empty()
  data_editado_categorias_4 = placeholder9_4.data_editor(data_categorias_4,num_rows="dynamic",disabled=["id"],hide_index=True,use_container_width=True,key="data_editado_categorias_4",)

  # --------------------------------- Registros --------------------------------- #
  placeholder10_4 = st.empty()
  registros_4 = placeholder10_4.title("Registros")
  data_registros_4 = pd.read_sql("SELECT CAST(id AS INTEGER) as id, marca, nombre, fecha, cuenta, moneda,"" categoria, sub_categoria, CAST(monto AS FLOAT), observaciones, tipo"" FROM registros",con,)

  placeholder11_4 = st.empty()
  data_editado_registros_4 = placeholder11_4.data_editor(data_registros_4,num_rows="fixed",disabled=["id", "marca"],hide_index=True,use_container_width=True,key="data_editado_registros_4",)

  # --------------------------------- Botón Único --------------------------------- #
  placeholder12_4 = st.empty()
  boton_guardar_4 = placeholder12_4.button("Guardar todos los cambios", key="boton_guardar_4")

  if boton_guardar_4:
    try:
      sincronizar_tabla_sql(
          con=con,
          nombre_tabla="cuentas",
          df_original=data_cuentas_4,
          key_editor="data_editado_cuentas_4",
          columnas_editables=["cuenta", "moneda", "estado"],
      )
      sincronizar_tabla_sql(
          con=con,
          nombre_tabla="categorias",
          df_original=data_categorias_4,
          key_editor="data_editado_categorias_4",
          columnas_editables=["categoria", "sub_categoria", "estado", "tipo"],
      )
      sincronizar_tabla_sql(
          con=con,
          nombre_tabla="registros",
          df_original=data_registros_4,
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
      st.success("Todos los cambios han sido guardados en la base de datos")
      st.rerun()  # Recarga las tablas limpiando el estado de edición y trayendo los nuevos IDs #
    except Exception as e:
      con.rollback()  # Revierte cambios si ocurre algún error en SQL
      st.error(f"Error al guardar en la base de datos: {e}")

  # --------------------------------- Cambio de Ventana --------------------------------- #
  if ingresos_4 or gastos_4 or historial_4 or salir_4:
      
    placeholder1_4.empty()
    placeholder2_4.empty()
    placeholder3_4.empty()
    placeholder4_4.empty()
    placeholder5_4.empty()
    placeholder6_4.empty()
    placeholder7_4.empty()
    placeholder8_4.empty()
    placeholder9_4.empty()
    placeholder10_4.empty()
    placeholder11_4.empty()
    placeholder12_4.empty()
      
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
