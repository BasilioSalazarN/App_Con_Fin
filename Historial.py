# --------------------------------- Librerías --------------------------------- # 

import numpy as np
import streamlit as st
import pandas as pd
import psycopg2
from datetime import datetime
import pytz
import plotly.graph_objects as go
import plotly.express as px
from urllib.parse import urlparse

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

  placeholder1_3= st.sidebar.empty()
  titulo= placeholder1_3.title("Menú")

  placeholder2_3 = st.sidebar.empty()
  ingresos_3 = placeholder2_3.button("Ingresos",key="ingresos_3",use_container_width=True)

  placeholder3_3 = st.sidebar.empty()
  gastos_3 = placeholder3_3.button("Gastos",key="gastos_3",use_container_width=True)

  placeholder4_3 = st.sidebar.empty()
  edicion_3 = placeholder4_3.button("Edición",key="edicion_3",use_container_width=True)

  placeholder4_3 = st.sidebar.empty()
  salir_3 = placeholder4_3.button("Salir",key="salir_3",use_container_width=True)

  placeholder5_3 = st.empty()
  historial_3 = placeholder5_3.title("Historial")
  
  default_date_3 = datetime.now(pytz.timezone('America/Guatemala'))

  placeholder6_3 = st.empty()
  fecha_de_inicio_3 = placeholder6_3.date_input("Fecha de Inicio",value=default_date_3,key="fecha_de_inicio_3")

  placeholder7_3 = st.empty()
  fecha_de_finalizacion_3 = placeholder7_3.date_input("Fecha de Finalización",value=default_date_3,key="fecha_de_finalizacion_3")

  placeholder8_3 = st.empty()
  estado_3 = placeholder8_3.selectbox("Estados",options=("Activo","Inactivo","Ambas"),index=0,key="estado_3")

  placeholder9_3 = st.empty()
  tipo_3 = placeholder9_3.selectbox("Tipo",options=("Ingresos","Gastos","Ambas"),index=0,key="tipo_3")

  if estado_3 == "Ambas" and tipo_3 == "Ambas":  # Condicional según el estado y tipo #

    cuentas_3 = ["Todas"] + list(pd.read_sql("SELECT DISTINCT cuenta FROM cuentas", con).iloc[:, 0])
    categorias_3 = ["Todas"] + list(pd.read_sql("SELECT DISTINCT categoria FROM categorias", con).iloc[:, 0])

  elif estado_3 == "Ambas" and tipo_3 != "Ambas":
    
    cuentas_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT cuenta FROM cuentas WHERE estado='{estado_3}'", con).iloc[:, 0])
    categorias_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT categoria FROM categorias WHERE tipo='{tipo_3}'", con).iloc[:, 0])

  
  elif estado_3 != "Ambas" and tipo_3 == "Ambas":
    
    cuentas_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT cuenta FROM cuentas WHERE estado='{estado_3}'", con).iloc[:, 0])
    categorias_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT categoria FROM categorias WHERE estado='{estado_3}'", con).iloc[:, 0])

  else: 
    
    cuentas_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT cuenta FROM cuentas WHERE estado='{estado_3}'", con).iloc[:, 0])
    categorias_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT categoria FROM categorias WHERE estado='{estado_3}' AND tipo='{tipo_3}'", con).iloc[:, 0])

  placeholder10_3 = st.empty() 
  cuenta_3 = placeholder10_3.multiselect("Cuenta",options=cuentas_3,key="cuenta_3")
  
  placeholder11_3 = st.empty() 
  categoria_3 = placeholder11_3.multiselect("Categoría",options=categorias_3,key="categoria_3")

  if "Todas" in categoria_3:  # Toma todas las categorías de lista_categorias (quitando "Todas" de la lista) #
   
    categorias_validas_3 = [c for c in categorias_3 if c != "Todas"]
    
  else:
    
    categorias_validas_3 = categoria_3 # Toma únicamente las que el usuario marcó en el multiselect #

  if categorias_validas_3:
  
    cat_sql = ", ".join([f"'{c}'" for c in categorias_validas_3])
    sub_categorias_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT sub_categoria FROM categorias WHERE categoria IN"f" ({cat_sql})",con,).iloc[:, 0])
  
  else:
    
    sub_categorias_3 = ["Todas"]

  placeholder12_3 = st.empty()
  sub_categoria_3 = placeholder12_3.multiselect("Subcategoría", options=sub_categorias_3, key="sub_categoria_3")

  if cuenta_3 and sub_categoria_3:

    if "Todas" in cuenta_3 and "Todas" in sub_categoria_3:
      cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuentas_3 if q != "Todas"]])
      sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categorias_3 if s != "Todas"]])
      data_3 = pd.read_sql(
          "SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda,"
          " categoria, sub_categoria, CAST(monto AS FLOAT), observaciones, tipo FROM"
          f" registros WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <="
          f" '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3})"
          f" AND sub_categoria IN ({sub_categorias_validas_3})",
          con,
      )

    elif "Todas" in cuenta_3 and "Todas" not in sub_categoria_3:
      cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuentas_3 if q != "Todas"]])
      sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categoria_3]])
      data_3 = pd.read_sql(
          "SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda,"
          " categoria, sub_categoria, CAST(monto AS FLOAT), observaciones, tipo FROM"
          f" registros WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <="
          f" '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3})"
          f" AND sub_categoria IN ({sub_categorias_validas_3})",
          con,
      )

    elif "Todas" not in cuenta_3 and "Todas" in sub_categoria_3:
      cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuenta_3]])
      sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categorias_3 if s != "Todas"]])
      data_3 = pd.read_sql(
          "SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda,"
          " categoria, sub_categoria, CAST(monto AS FLOAT), observaciones, tipo FROM"
          f" registros WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <="
          f" '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3})"
          f" AND sub_categoria IN ({sub_categorias_validas_3})",
          con,
      )

    elif "Todas" not in cuenta_3 and "Todas" not in sub_categoria_3:
      cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuenta_3]])
      sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categoria_3]])

      query = f"""
            SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda,
                   categoria, sub_categoria, CAST(monto AS FLOAT), observaciones, tipo
            FROM registros 
            WHERE fecha >= '{fecha_de_inicio_3}' 
              AND fecha <= '{fecha_de_finalizacion_3}' 
              AND cuenta IN ({cuentas_validas_3}) 
              AND sub_categoria IN ({sub_categorias_validas_3})
        """
      st.code(query)  # Muestra la consulta exacta en pantalla para ver el fallo
      data_3 = pd.read_sql(query, con)
  
  else:
    data_3 = pd.DataFrame(
        columns=["id","marca","nombre","fecha","cuenta","moneda","categoria","sub_categoria","monto","observaciones","tipo",])
  
# --------------------------------- Registros --------------------------------- #

  placeholder13_3 = st.empty()
  registros_3=placeholder13_3.subheader("Registros")   
  pivot_3=len(data_3.iloc[:,0])

  if pivot_3==0:
       
    placeholder14_3 = st.empty()
    error_registros_3= placeholder14_3.error('No existen registros para mostrar')

  else:

    placeholder15_3 = st.empty()
    historial_registros_3=placeholder15_3.dataframe(data=data_3)
    
# --------------------------------- Resumen por Fecha --------------------------------- #

  placeholder16_3 = st.empty()
  resumen_fecha_3=placeholder16_3.subheader("Resumen por Fecha")  

  data_resumen_fecha_3 = data_3.groupby(["fecha","tipo"], as_index=False)["monto"].sum()

  if pivot_3 == 0 :
       
    placeholder17_3 = st.empty()
    error_resumen_fecha_3= placeholder17_3.error('No existen registros para mostrar')

  else:
                   
    fig_fecha= px.bar(data_resumen_fecha_3, x="fecha", y="monto", color="tipo", text="monto", barmode="group")
    fig_fecha.update_traces(textposition="outside")
    placeholder18_3 = st.empty()
    grafico_fecha= placeholder18_3.plotly_chart(fig_fecha)

# --------------------------------- Resumen por Mes --------------------------------- #

  placeholder19_3 = st.empty()
  resumen_mes_3=placeholder19_3.subheader("Resumen por Mes")  

  if pivot_3 == 0 :
       
    placeholder20_3 = st.empty()
    error_resumen_fecha_3= placeholder20_3.error('No existen registros para mostrar')

  else:
          
    df_mes = data_3.copy() # Creamos una copia para no alterar el DataFrame original y extraemos Año-Mes #
    df_mes["mes"] = pd.to_datetime(df_mes["fecha"]).dt.to_period("M").astype(str)

    data_resumen_mes_3 = (df_mes.groupby(["mes", "tipo"], as_index=False)["monto"].sum().sort_values("mes"))

    fig_cuenta = px.bar(data_resumen_mes_3, x="mes", y="monto", color="tipo", text="monto", barmode="group")
    fig_cuenta.update_traces(textposition="outside")
    fig_cuenta.update_xaxes(type="category") # Evita que Plotly agregue decimales o días al eje X # 

    placeholder21_3 = st.empty()
    grafico_cuenta = placeholder21_3.plotly_chart(fig_cuenta)

# --------------------------------- Resumen por Cuenta --------------------------------- #

  placeholder22_3 = st.empty()
  resumen_cuenta_3 = placeholder22_3.subheader("Resumen por Cuenta")
  
  if pivot_3 == 0:
      placeholder23_3 = st.empty()
      error_resumen_cuenta_3 = placeholder23_3.error('No existen registros para mostrar')
  
  else:

      tabla_pivote_cuenta = pd.pivot_table(data_3,values="monto",index="cuenta",columns="tipo",aggfunc="sum",fill_value=0,margins=True,margins_name="Total").drop(columns=["Total"]) # Agrupar por cuenta con columnas diferentes por tipo y fila de Total por tipo #
  
      df_grafico_cuenta = tabla_pivote_cuenta.reset_index().melt(id_vars="cuenta", var_name="tipo", value_name="monto") # Pasar a formato largo para que Plotly grafique barras agrupadas por tipo #
  
      fig_cuenta = px.bar(df_grafico_cuenta, x="monto",y="cuenta", text="monto", color="tipo", barmode="group", orientation="h")
      fig_cuenta.update_traces(textposition="outside")    
      placeholder24_3 = st.empty()
      grafico_cuenta = placeholder24_3.plotly_chart(fig_cuenta)

# --------------------------------- Resumen por Categoría --------------------------------- #
  placeholder25_3 = st.empty()
  resumen_categoria_3 = placeholder25_3.subheader("Resumen por Categoría")  
  
  if pivot_3 == 0:
      placeholder26_3 = st.empty()
      error_resumen_categoria_3 = placeholder26_3.error('No existen registros para mostrar')
      
  else:
  
      data_resumen_categoria_3 = data_3.groupby(["categoria"], as_index=False)["monto"].sum() # Agrupar cada categoría sola #
  
      totales_tipo_categoria = data_3.groupby(["tipo"], as_index=False)["monto"].sum() # Calcular los totales separados por tipo y los renombramos en la columna "categoria" # 
      totales_tipo_categoria["categoria"] = "Total " + totales_tipo_categoria["tipo"].astype(str)
      totales_tipo_categoria = totales_tipo_categoria[["categoria", "monto"]]
  
      df_final_categoria = pd.concat([data_resumen_categoria_3, totales_tipo_categoria], ignore_index=True) # Unir las categorías individuales con los totales por tipo # 
     
      fig_categoria = px.bar(df_final_categoria, x="monto", y="categoria", text="monto", color="categoria")
      fig_categoria.update_traces(textposition="outside")
      
      placeholder27_3 = st.empty()
      grafico_categoria = placeholder27_3.plotly_chart(fig_categoria)

# --------------------------------- Resumen por Sub_Categoría --------------------------------- #

  placeholder28_3 = st.empty()
  resumen_sub_categoria_3 = placeholder28_3.subheader("Resumen por Subcategoría")  
  
  if pivot_3 == 0:
      placeholder29_3 = st.empty()
      error_resumen_sub_categoria_3 = placeholder29_3.error('No existen registros para mostrar')
      
  else:
  
      data_resumen_sub_categoria_3 = data_3.groupby(["sub_categoria"], as_index=False)["monto"].sum() # Agrupar cada categoría sola #
  
      totales_tipo_sub_categoria = data_3.groupby(["tipo"], as_index=False)["monto"].sum() # Calcular los totales separados por tipo y los renombramos en la columna "categoria" # 
      totales_tipo_sub_categoria["sub_categoria"] = "Total " + totales_tipo_sub_categoria["tipo"].astype(str)
      totales_tipo_sub_categoria = totales_tipo_sub_categoria[["sub_categoria", "monto"]]
  
      df_final_sub_categoria = pd.concat([data_resumen_sub_categoria_3, totales_tipo_sub_categoria], ignore_index=True) # Unir las categorías individuales con los totales por tipo # 
     
      fig_sub_categoria = px.bar(df_final_sub_categoria, x="monto", y="sub_categoria", text="monto", color="sub_categoria")
      fig_sub_categoria.update_traces(textposition="outside")
      
      placeholder30_3 = st.empty()
      grafico_sub_categoria = placeholder30_3.plotly_chart(fig_sub_categoria)

# --------------------------------- Cambio de Ventana --------------------------------- #
    
  if ingresos_3 or gastos_3 or edicion_3 or salir_3:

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
    placeholder13_3.empty()
    placeholder16_3.empty()
    placeholder19_3.empty()
    placeholder22_3.empty()
    placeholder25_3.empty()
    placeholder28_3.empty()
    
    if pivot_3==0:
      
      placeholder14_3.empty()
      placeholder17_3.empty()
      placeholder20_3.empty()
      placeholder23_3.empty()   
      placeholder26_3.empty()
      placeholder29_3.empty()        
          
    else: 
      
      placeholder15_3.empty()   
      placeholder18_3.empty()  
      placeholder21_3.empty()         
      placeholder24_3.empty()
      placeholder27_3.empty()
      placeholder30_3.empty()          
     
    if ingresos_3: 

        st.session_state.opcion_menu = "Ingresos"
        st.rerun()

    elif gastos_3: 
    
        st.session_state.opcion_menu = "Gastos"
        st.rerun()
      
    elif edicion_3: 
    
        st.session_state.opcion_menu = "Edicion"
        st.rerun()
      
    elif salir_3: 

        st.session_state.opcion_menu = None
        st.rerun()
