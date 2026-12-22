# --------------------------------- Librerías --------------------------------- # 

import streamlit as st
import pandas as pd
import psycopg2
from datetime import datetime
from urllib.parse import urlparse
import pytz

def Gastos(nombre):
  
# --------------------------------- Conexión, Botones y Memoria --------------------------------- #

  uri=st.secrets.db_credentials.URI
  result = urlparse(uri)
  hostname = result.hostname
  database = result.path[1:]
  username = result.username
  pwd = result.password
  port_id = result.port
  con = psycopg2.connect(host=hostname,dbname= database,user= username,password=pwd,port= port_id)

  placeholder1_2= st.sidebar.empty()
  titulo= placeholder1_2.title("Menú")

  placeholder2_2 = st.sidebar.empty()
  ingresos_2 = placeholder2_2.button("Ingresos",key="ingresos_2", use_container_width=True)

  placeholder3_2 = st.sidebar.empty()
  historial_2 = placeholder3_2.button("Historial",key="historial_2", use_container_width=True)

  placeholder4_2 = st.sidebar.empty()
  edicion_2 = placeholder4_2.button("Edición",key="edicion_2",use_container_width=True)

  placeholder5_2 = st.sidebar.empty()
  salir_2 = placeholder5_2.button("Salir",key="salir_2",use_container_width=True)
  
  placeholder6_2 = st.empty()
  gastos_2 = placeholder6_2.title("Gastos")

  default_date_2=datetime.now(pytz.timezone('America/Guatemala'))
    
  placeholder7_2= st.empty()
  fecha_2= placeholder7_2.date_input("Fecha",value=default_date_2,key="fecha_2")
  
  cuentas_2 = pd.read_sql(f"select cuenta from cuentas where estado='Activo'", con)
  placeholder8_2 = st.empty()
  cuenta_2= placeholder8_2.selectbox("Cuenta",cuentas_2,key="cuenta_2")
  
  categorias_2 = pd.read_sql("SELECT DISTINCT categoria FROM categorias WHERE estado='Activo' AND tipo='Gastos'"", con)
  placeholder9_2 = st.empty()
  categoria_2= placeholder9_2.selectbox("Categoría",categorias_2,key="categoria_2")
  
  sub_categorias_2 = pd.read_sql(f"SELECT sub_categoria FROM categorias WHERE estado='Activo' AND categoria='{categoria_2}'", con)
  placeholder10_2 = st.empty()
  sub_categoria_2= placeholder10_2.selectbox("Subcategoría",sub_categorias_2,key="sub_categoria_2")
  
  placeholder11_2= st.empty()
  monto_2= placeholder11_2.number_input("Monto",min_value=0.0,key="monto_2")

  placeholder12_2 = st.empty()
  observaciones_2 = placeholder12_2.text_input("Observaciones",max_chars=60,key="observaciones_2")

  placeholder13_2 = st.empty()
  registro_2 = placeholder13_2.button("Generar Registro",key="registro_2")
  
# --------------------------------- Registrar --------------------------------- #

  if registro_2:
    
    marca_2= datetime.now(pytz.timezone('America/Guatemala')).strftime("%Y-%m-%d %H:%M:%S")
    
    moneda_2= pd.read_sql(f"select moneda from cuentas where cuenta ='{cuenta_2}'",con).iloc[0, 0]
    
    con.cursor().execute(f"INSERT INTO registros (marca,nombre,fecha,cuenta,moneda,categoria,sub_categoria,monto,observaciones,tipo)VALUES('{marca_2}','{nombre}','{fecha_2}','{cuenta_2}','{moneda_2}','{categoria_2}','{sub_categoria_2}','{monto_2}','{observaciones_2}','Gastos')")
    con.commit()                                                                                            
    st.success('Registro enviado correctamente')

# --------------------------------- Cambio de Ventana --------------------------------- #
    
  if ingresos_2 or historial_2 or edicion_2 or salir_2 :
    placeholder1_2.empty()
    placeholder2_2.empty()
    placeholder3_2.empty()
    placeholder4_2.empty()
    placeholder5_2.empty()   
    placeholder6_2.empty()
    placeholder7_2.empty()
    placeholder8_2.empty()
    placeholder9_2.empty()
    placeholder10_2.empty()
    placeholder11_2.empty()
    placeholder12_2.empty()
    placeholder13_2.empty()

    if ingresos_2: 
    
        st.session_state.opcion_menu = "Ingresos"
        st.rerun()
     
    elif historial_2: 
    
        st.session_state.opcion_menu = "Historial"
        st.rerun()
    
    elif edicion_2: 
      
        st.session_state.opcion_menu = "Edicion"
        st.rerun()
        
    elif salir_2: 

        st.session_state.opcion_menu = None
        st.rerun()
