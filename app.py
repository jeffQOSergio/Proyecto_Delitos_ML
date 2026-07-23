import streamlit as st
import pandas as pd
import joblib
from supabase import create_client

# ============================
# Cargar modelo y archivos
# ============================

modelo = joblib.load("modelo_knn.pkl")
scaler = joblib.load("scaler.pkl")
columnas = joblib.load("columnas.pkl")

# ============================
# Conexión con Supabase
# ============================

supabase = create_client(
    str(st.secrets["SUPABASE_URL"]),
    str(st.secrets["SUPABASE_KEY"])
)

# ============================
# Interfaz
# ============================

st.title("Predicción de Denuncias por Delitos")
st.write("Aplicación de Machine Learning - KNN")

st.subheader("Ingrese los datos")

anio = st.number_input(
    "Año de denuncia",
    min_value=2019,
    max_value=2023,
    value=2023
)

ubigeo = st.number_input(
    "Ubigeo",
    value=140101
)

distrito = st.selectbox(
    "Distrito Fiscal",
    ["LAMBAYEQUE"]
)

generico = st.selectbox(
    "Tipo de Delito",
    [
        "CONTRA EL PATRIMONIO",
        "CONTRA LA VIDA EL CUERPO Y LA SALUD",
        "CONTRA LA LIBERTAD",
        "CONTRA EL HONOR",
        "CONTRA LA FAMILIA"
    ]
)

departamento = st.selectbox(
    "Departamento",
    ["LAMBAYEQUE"]
)

provincia = st.selectbox(
    "Provincia",
    ["CHICLAYO"]
)

distrito_geo = st.selectbox(
    "Distrito",
    ["CHICLAYO"]
)


# ============================
# Predicción
# ============================

if st.button("Realizar Predicción"):

    datos = {
        "anio_denuncia": anio,
        "ubigeo": ubigeo
    }

    for c in columnas:
        if c not in datos:
            datos[c] = False

    if f"distrito_fiscal_{distrito}" in datos:
        datos[f"distrito_fiscal_{distrito}"] = True

    if f"generico_{generico}" in datos:
        datos[f"generico_{generico}"] = True

    if f"dpto_{departamento}" in datos:
        datos[f"dpto_{departamento}"] = True

    if f"prov_{provincia}" in datos:
        datos[f"prov_{provincia}"] = True

    if f"dist_{distrito_geo}" in datos:
        datos[f"dist_{distrito_geo}"] = True


    X = pd.DataFrame([datos])

    X = X[columnas]

    X = scaler.transform(X)

    resultado = modelo.predict(X)


    if resultado[0] == 1:
        prediccion = "Alta cantidad de denuncias"
    else:
        prediccion = "Baja cantidad de denuncias"


    st.success(f"Predicción: {prediccion}")


        # ============================
    # Guardar en Supabase
    # ============================

    datos_insert = {
        "anio": int(anio),
        "ubigeo": int(ubigeo),
        "delito": str(generico),
        "resultado": str(prediccion)
    }

    try:
        respuesta = supabase.table("predicciones").insert(datos_insert).execute()
        st.success("Predicción guardada correctamente en Supabase")

    except Exception as e:
        st.error(f"Error al guardar: {e}")