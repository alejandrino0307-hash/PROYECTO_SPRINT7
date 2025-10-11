import streamlit as st
import pandas as pd
import plotly.express as px


car_data = pd.read_csv('vehicles_us.csv')

"""ELIJA UNA OPCION"""

#Aqui voy a construir un boton de revision para eu el usuario elija si quiere ver un histograma o diagram de dispersio

histogram_button = st.checkbox('Construir un histograma')

if histogram_button: # si la casilla de verificación está seleccionada
    st.write('Construir un histograma para la columna odómetro')
    fig = px.histogram(car_data, x="odometer", opacity = 0.6,
                       color_discrete_sequence= ['red'])
    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.checkbox('Construir scatter')

if scatter_button:
    st.write('construir un grafico de dispersion,' \
    ' para los datos de anuncios de venta de coches')
    fig = px.scatter(car_data, x="odometer", y="price",
                     color_discrete_sequence= ["green"],opacity = 0.7)
    st.plotly_chart(fig, use_container_width=True)
    
