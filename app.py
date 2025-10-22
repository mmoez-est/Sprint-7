import pandas as pd
import plotly.graph_objects as go  # Importación de plotly.graph_objects como go
import plotly.express as px
import streamlit as st

### Mostrar el título de la página
st.title("Presentación de datos venta automóbiles")

## Mostrar header y tabla de datos

st.header("Visor de Datos")

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Aislar los manufacturadores desde la variable de modelo

car_data["manufacturer"] = car_data["model"].str.split().str[0]

# Mostrar el DataFrame 'car_data'

st.dataframe(car_data.iloc[:, :-1])

## Mostrar header, botón y gráfico Long Format Data

st.header("Tipos de vehículos por manufacturadores")

test = car_data.groupby(['manufacturer', 'type'], as_index=False)['model'].count()
# Crear un botón en la aplicación Streamlit
hist_button = st.button('Construir gráfico')


# Lógica a ejecutar cuando se hace clic en el botón
if hist_button:
    # Escribir un mensaje en la aplicación
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    # Crear un Gráfico Long Format Data con px
    fig = px.bar(test, x="manufacturer", y="model", color="type", title="Vehicle types by manufacturer")

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)

    #Seaborn / matplotlib