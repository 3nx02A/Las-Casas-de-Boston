## ¿Cómo ejecutar la aplicación de Streamlit?

1. Activa el entorno virtual:
	```bash
	source venv/bin/activate
	```

2. Instala las dependencias (si no lo has hecho):
	```bash
	pip install -r requeriments.txt
	```

3. Ejecuta la aplicación:
	```bash
	streamlit run app_streamlit.py
	```

Esto abrirá una interfaz web interactiva donde podrás visualizar y explorar los datos de las casas de Boston.

# Las Casas de Boston

Este proyecto utiliza el famoso dataset de las casas de Boston, un conjunto de datos clásico en el ámbito de la ciencia de datos y el aprendizaje automático. El dataset contiene información sobre diferentes características de viviendas en Boston y su precio medio, lo que permite realizar diversos análisis estadísticos y de predicción.

## Introducción

El análisis del dataset de las casas de Boston permite explorar la relación entre variables como el número de habitaciones, la edad de las viviendas, la proximidad a servicios, la calidad del entorno y el valor medio de las propiedades. Este tipo de análisis es fundamental para comprender los factores que influyen en el precio de la vivienda y para desarrollar modelos predictivos.

## ¿Qué análisis se pueden realizar?

- **Análisis exploratorio de datos (EDA):** Visualización y descripción de las variables principales, identificación de correlaciones y patrones.
- **Modelos de regresión:** Predicción del precio de las casas utilizando técnicas como regresión lineal, regresión polinómica y otros algoritmos de machine learning.
- **Análisis de importancia de variables:** Determinar qué características tienen mayor impacto en el precio de las viviendas.
- **Detección de valores atípicos:** Identificar casas con precios o características fuera de lo común.
- **Visualización geoespacial:** Analizar la distribución de precios y características en diferentes zonas de Boston.

Este repositorio está orientado a mostrar los primeros pasos en el análisis de este dataset, incluyendo la preparación de los datos, visualizaciones y modelos básicos de predicción.

## Ejemplo de visualización con Streamlit

El archivo `app_streamlit.py` es una aplicación interactiva creada con Streamlit para visualizar datos de las casas de Boston. A continuación se explica cada parte del código:

1. **Importación de librerías:**
	- `streamlit`, `pandas`, `numpy` y `matplotlib` se utilizan para crear la interfaz, manipular datos y generar gráficos.

2. **Creación de datos simulados:**
	- Se genera un DataFrame con variables similares a las del dataset de Boston (`CRIM`, `RM`, `AGE`, `MEDV`). Puedes reemplazar estos datos por el dataset real.

3. **Título y descripción:**
	- Se muestra el título de la app y una breve descripción usando `st.title` y `st.write`.

4. **Vista previa de los datos:**
	- Se muestra una tabla con las primeras filas del DataFrame usando `st.dataframe`.

5. **Histograma de precios:**
	- Se grafica un histograma de la variable `MEDV` (precio medio de las casas) usando matplotlib y se visualiza en Streamlit con `st.pyplot`.

6. **Gráfico de dispersión:**
	- Se muestra la relación entre el número de habitaciones (`RM`) y el precio (`MEDV`) con `st.scatter_chart`.

Este ejemplo sirve como punto de partida para crear visualizaciones interactivas y explorar el dataset de las casas de Boston de manera sencilla.
