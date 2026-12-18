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
import Registro,Edicion

def Edicion(nombre):



  import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "ID": [1, 2, 3],
    "Categoría": ["Alimentación", "Transporte", "Servicios"],
    "Monto": [15000.0, 5000.0, 22000.0],
    "Activo": [True, True, False],
})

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
  registro_3 = placeholder2_3.button("Registro",key="registro_3")

  placeholder3_3 = st.sidebar.empty()
  edicion_3 = placeholder3_3.button("Edición",key="edicion_3")

  placeholder4_3 = st.sidebar.empty()
  salir_3 = placeholder4_3.button("Salir",key="salir_3")

  placeholder5_3 = st.empty()
  historial_3 = placeholder5_3.title("Historial")
  
  default_date_3 = datetime.now(pytz.timezone('America/Guatemala'))

  placeholder6_3 = st.empty()
  fecha_de_inicio_3 = placeholder6_3.date_input("Fecha de Inicio",value=default_date_3,key="fecha_de_inicio_3")

  placeholder7_3 = st.empty()
  fecha_de_finalizacion_3 = placeholder7_3.date_input("Fecha de Finalización",value=default_date_3,key="fecha_de_finalizacion_3")

  placeholder8_3 = st.empty()
  estado_3 = placeholder8_3.selectbox("Estado Categorías",options=("Activo","Inactivo","Ambas"),default=["Activo"],key="estado_3")

  if estado_3 == "Ambas": # Condicional según el estado #
    
    cuentas_3 = ["Todas"] + list(pd.read_sql("SELECT DISTINCT cuenta FROM cuentas", con).iloc[:, 0])
    categorias_3 = ["Todas"] + list(pd.read_sql("SELECT DISTINCT categoria FROM categorias", con).iloc[:, 0])

  else: 
    
    cuentas_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT cuenta FROM cuentas WHERE estado='{estado_3}'", con).iloc[:, 0])
    categorias_3 = ["Todas"] + list(pd.read_sql(f"SELECT DISTINCT categoria FROM categorias WHERE estado='{estado_3}'", con).iloc[:, 0])

  placeholder9_3 = st.empty() 
  cuenta_3 = placeholder9_3.multiselect("Cuenta",options=cuentas_3,default=["Todas"],key="cuenta_3")
  
  placeholder10_3 = st.empty() 
  categoria_3 = placeholder10_3.multiselect("Categoría",options=categoria_3,default=["Todas"],key="categoria_3")

  if "Todas" in categoria_3:  # Toma todas las categorías de lista_categorias (quitando "Todas" de la lista) #
   
    categorias_validas_3 = [c for c in categorias_3 if c != "Todas"]
    
  else:
    
    categorias_validas_3 = categoria_3 # Toma únicamente las que el usuario marcó en el multiselect #

  sub_categorias_3 = ["Todas"] + list(pd.read_sql(f"""SELECT DISTINCT sub_categoria FROM categorias WHERE categoria IN ({', '.join([f"'{c}'" for c in categorias_validas_3])})""", con).iloc[:, 0])
  placeholder11_3 = st.empty() 
  sub_categoria_3 = placeholder11_3.multiselect("Subcategoría",options=sub_categorias_3,default=["Todas"],key="sub_categoria_3")

  if "Todas" in cuenta_3 and "Todas" in categoria_3:
  
    cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuentas_3 if q != "Todas"]])   
    sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categorias_3 if s != "Todas"]])
    data_3 = pd.read_sql(f"""SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda, categoria, sub_categoria, CAST(monto AS FLOAT), observaciones FROM registro WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <= '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3}) AND sub_categoria IN ({sub_categorias_validas_3})""", con)

  elif "Todas" in cuenta_3 and "Todas" not in sub_categoria_3:

    cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuentas_3 if q != "Todas"]])   
    sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categorias_3]])
    data_3 = pd.read_sql(f"""SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda, categoria, sub_categoria, CAST(monto AS FLOAT), observaciones FROM registro WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <= '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3}) AND sub_categoria IN ({sub_categorias_validas_3})""", con)

  elif "Todas" not in cuenta_3 and "Todas" in sub_categoria_3:

    cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuentas_3]])   
    sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categorias_3 if s != "Todas"]])
    data_3 = pd.read_sql(f"""SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda, categoria, sub_categoria, CAST(monto AS FLOAT), observaciones FROM registro WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <= '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3}) AND sub_categoria IN ({sub_categorias_validas_3})""", con)

  elif "Todas" not in cuenta_3 and "Todas" not in sub_categoria_3:

    cuentas_validas_3 = ", ".join([f"'{p}'" for p in [q for q in cuentas_3]])   
    sub_categorias_validas_3 = ", ".join([f"'{r}'" for r in [s for s in sub_categorias_3]])
    data_3 = pd.read_sql(f"""SELECT CAST(id AS INTEGER), marca, nombre, fecha, cuenta, moneda, categoria, sub_categoria, CAST(monto AS FLOAT), observaciones FROM registro WHERE fecha >= '{fecha_de_inicio_3}' AND fecha <= '{fecha_de_finalizacion_3}' AND cuenta IN ({cuentas_validas_3}) AND sub_categoria IN ({sub_categorias_validas_3})""", con)

# --------------------------------- Registros --------------------------------- #

  placeholder12_3 = st.empty()
  registros_3=placeholder12_3.subheader("Registros")   

  pivot_3=len(data_3.iloc[:,0])

  if pivot_3==0:
       
    placeholder13_3 = st.empty()
    error_registros_3= placeholder13_3.error('No existen registros para mostrar')

  else:

    placeholder14_3 = st.empty()
    historial_registros_3=placeholder14_3.dataframe(data=data_3)
    
# --------------------------------- Resumen por Fecha --------------------------------- #

    placeholder15_3 = st.empty()
    resumen_fecha_3=placeholder15_3.subheader("Resumen por Fecha")  

    data_resumen_fecha_3 = data_3.groupby(["fecha"], as_index=False)["monto"].sum()

    if pivot_3 == 0 :
       
      placeholder16_3 = st.empty()
      error_resumen_fecha_3= placeholder16_3.error('No existen registros para mostrar')

    else:
                   
      fig_cuenta = px.bar(data_resumen_fecha_3, x="fecha", y="monto", text="monto", color="cuenta", barmode="group")
      fig_cuenta.update_traces(textposition="outside")
      placeholder17_3 = st.empty()
      grafico_cuenta= placeholder17_3.plotly_chart(fig_cuenta)
      
# --------------------------------- Resumen por Cuenta --------------------------------- #

    placeholder18_3 = st.empty()
    resumen_cuenta_3=placeholder18_3.subheader("Resumen por Cuenta")  

    data_resumen_cuenta_3 = data_3.groupby(["cuenta"], as_index=False)["monto"].sum()

    if pivot_3 == 0 :
       
      placeholder19_3 = st.empty()
      error_resumen_cuenta_3= placeholder19_3.error('No existen registros para mostrar')

    else:
         
      total_cuenta = pd.DataFrame({"cuenta": ["Total"],"monto": [data_resumen_cuenta_3["monto"].sum()]})
   
      fig_cuenta = px.bar(pd.concat([data_resumen_cuenta_3, total_cuenta], ignore_index=True), x="monto", y="cuenta", text="monto", color="cuenta")
      fig_cuenta.update_traces(textposition="outside")
      placeholder20_3 = st.empty()
      grafico_cuenta= placeholder20_3.plotly_chart(fig_cuenta)

# --------------------------------- Resumen por Categoría --------------------------------- #

    placeholder21_3 = st.empty()
    resumen_categoria_3=placeholder18_3.subheader("Resumen por Categoría")  

    data_resumen_categoria_3 = data_3.groupby(["categoria"], as_index=False)["monto"].sum()

    if pivot_3 == 0 :
       
      placeholder22_3 = st.empty()
      error_resumen_categoria_3= placeholder22_3.error('No existen registros para mostrar')

    else:
         
      total_categoria = pd.DataFrame({"categoria": ["Total"],"monto": [data_resumen_cuenta_3["monto"].sum()]})
   
      fig_categoria = px.bar(pd.concat([data_resumen_categoria_3, total_categoria], ignore_index=True), x="monto", y="categoria", text="monto", color="categoria")
      fig_categoria.update_traces(textposition="outside")
      placeholder23_3 = st.empty()
      grafico_categoria= placeholder23_3.plotly_chart(fig_categoria)

          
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
      
    st.session_state.Historial=False
     
    if registro_3: 
                     
        Registro.Registro("Ismael de Jesús Salazar Núñez")
    
    elif edicion_3: 
        
        Edicion.Edicion("Ismael de Jesús Salazar Núñez")
        
    elif salir_3: 

      st.session_state.Ingreso = False
      st.switch_page("Inicio.py")
       
