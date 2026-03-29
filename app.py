import os
import pandas as pd
import streamlit as st
import plotly.express as px
from model import treinar_modelo

BASE_DIR = os.path.dirname(__file__)
df = pd.read_csv(os.path.join(BASE_DIR, 'dataset.csv'))

from model import treinar_modelo

st.set_page_config(page_title="Preços", layout="wide")

st.title("Previsão de Imóveis")

df = pd.read_csv('dataset.csv')
modelo = treinar_modelo(df)

#Gráfico
st.subheader("Visualização dos Dados")
fig = px.scatter(df, x='tamanho', y='preco', size='quartos', color='banheiros')
st.plotly_chart(fig)

#Previsão
st.subheader("Faça uma previsão")

tamanho = st.slider("Tamanho (m²)", 30, 300)
quartos = st.slider("Quartos", 1, 5)
banheiros = st.slider("Banheiros", 1, 4)

if st.button("Prever preço"):
    preco = modelo.predict([[tamanho, quartos, banheiros]])
    st.success(f"Preço estimado: R$ {preco[0]:,.2f}")