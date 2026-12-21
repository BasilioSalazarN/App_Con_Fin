# --------------------------------- Librerías --------------------------------- # 

import streamlit as st
import pandas as pd
import psycopg2
from datetime import datetime
from urllib.parse import urlparse
import pytz

def Ingresos(nombre):
  
# --------------------------------- Conexión, Botones y Memoria --------------------------------- #

  uri=st.secrets.db_credentials.URI
  result = urlparse(uri)
  hostname = result.hostname
  database = result.path[1:]
  username = result.username
  pwd = result.password
  port_id = result.port
  con = psycopg2.connect(host=hostname,dbname= database,user= username,password=pwd,port= port_id)

  placeholder1_6= st.sidebar.empty()
  titulo= placeholder1_6.title("Menú")

  placeholder2_6 = st.sidebar.empty()
  gastos_6 = placeholder2_6.button("Gastos",key="gastos_6", use_container_width=True)

  placeholder3_6 = st.sidebar.empty()
  historial_6 = placeholder3_6.button("Historial",key="historial_6", use_container_width=True)

  placeholder4_6 = st.sidebar.empty()
  edicion_6 = placeholder4_6.button("Edición",key="edicion_6",use_container_width=True)

  placeholder5_6 = st.sidebar.empty()
  salir_6 = placeholder5_6.button("Salir",key="salir_6",use_container_width=True)
  
  placeholder6_6 = st.empty()
  ingresos_6 = placeholder6_6.title("Ingresos")

  default_date_6=datetime.now(pytz.timezone('America/Guatemala'))
    
  placeholder7_6= st.empty()
  fecha_6= placeholder7_6.date_input("Fecha",value=default_date_6,key="fecha_6")
  
  cuentas_6 = pd.read_sql(f"select cuenta from cuentas where estado='Activo'", con)
  placeholder8_6 = st.empty()
  cuenta_6= placeholder8_6.selectbox("Cuenta",cuentas_6,key="cuenta_6")
  
  categorias_6 = pd.read_sql("SELECT DISTINCT categoria FROM categorias WHERE estado='Activo' AND tipo='Ingresos'", con)
  placeholder9_6 = st.empty()
  categoria_6= placeholder9_6.selectbox("Categoría",categorias_6,key="categoria_6")
  
  sub_categorias_6 = pd.read_sql(f"SELECT sub_categoria FROM categorias WHERE estado='Activo' AND categoria='{categoria_6}'", con)
  placeholder10_6 = st.empty()
  sub_categoria_6= placeholder10_6.selectbox("Subcategoría",sub_categorias_6,key="sub_categoria_6")
  
  placeholder11_6= st.empty()
  monto_6= placeholder11_6.number_input("Monto",min_value=0.0,key="monto_6")

  placeholder12_6 = st.empty()
  observaciones_6 = placeholder12_6.text_input("Observaciones",max_chars=60,key="observaciones_6")

  placeholder13_6 = st.empty()
  registro_6 = placeholder13_6.button("Generar Registro",key="registro_6")
  
# --------------------------------- Registrar --------------------------------- #

  if registro_6:
    
    marca_6= datetime.now(pytz.timezone('America/Guatemala')).strftime("%Y-%m-%d %H:%M:%S")
    
    moneda_6= pd.read_sql(f"select moneda from cuentas where cuenta ='{cuenta_6}'",con).iloc[0, 0]
    
    con.cursor().execute(f"INSERT INTO registros (marca,nombre,fecha,cuenta,moneda,categoria,sub_categoria,monto,observaciones,tipo)VALUES('{marca_6}','{nombre}','{fecha_6}','{cuenta_6}','{moneda_6}','{categoria_6}','{sub_categoria_6}','{monto_6}','{observaciones_6}','Ingresos')")
    con.commit()                                                                                            
    st.success('Registro enviado correctamente')

# --------------------------------- Cambio de Ventana --------------------------------- #
    
  if gastos_6 or historial_6 or edicion_6 or salir_6 :
    placeholder1_6.empty()
    placeholder2_6.empty()
    placeholder3_6.empty()
    placeholder4_6.empty()
    placeholder5_6.empty()   
    placeholder6_6.empty()
    placeholder7_6.empty()
    placeholder8_6.empty()
    placeholder9_6.empty()
    placeholder10_6.empty()
    placeholder11_6.empty()
    placeholder12_6.empty()
    placeholder13_6.empty()

    if gastos_6: 
    
        st.session_state.opcion_menu = "Gastos"
        st.rerun()
     
    elif historial_6: 
    
        st.session_state.opcion_menu = "Historial"
        st.rerun()
    
    elif edicion_6: 
      
        st.session_state.opcion_menu = "Edicion"
        st.rerun()
        
    elif salir_6: 

        st.session_state.opcion_menu = None
        st.rerun()
