import pandas as pd
from sklearn.linear_model import LinearRegression
import os

def treinar_modelo(df):

    X = df[['tamanho', 'quartos', 'banheiros']]
    y = df['preco']

    modelo = LinearRegression()
    modelo.fit(X, y)

    return modelo