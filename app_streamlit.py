import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Ejemplo de datos simulados (puedes reemplazar por el dataset de Boston)
data = {
    'CRIM': np.random.rand(100),
    'RM': np.random.normal(6, 0.5, 100),
    'AGE': np.random.randint(20, 100, 100),
    'MEDV': np.random.normal(22, 5, 100)
}
df = pd.DataFrame(data)

st.title('Visualización de Datos de las Casas de Boston')
st.write('Este es un ejemplo básico usando Streamlit para visualizar datos.')

st.subheader('Vista previa de los datos')
st.dataframe(df.head())

st.subheader('Histograma de precios (MEDV)')
fig, ax = plt.subplots()
ax.hist(df['MEDV'], bins=20, color='skyblue', edgecolor='black')
ax.set_xlabel('Precio medio (MEDV)')
ax.set_ylabel('Frecuencia')
st.pyplot(fig)

st.subheader('Relación entre número de habitaciones (RM) y precio (MEDV)')
st.scatter_chart(df[['RM', 'MEDV']])
