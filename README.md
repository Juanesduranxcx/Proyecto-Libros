# Análisis Exploratorio: Amazon Top 50 Bestsellers (2009 - 2019)

Análisis estadístico y visual sobre los **550 registros** (**351 libros únicos**) más vendidos en Amazon durante una década (2009–2019), desarrollado en Python utilizando `pandas`, `matplotlib` y `seaborn`.

## Objetivo del Proyecto
Explorar el comportamiento de los libros más exitosos de Amazon para identificar patrones de precios, consistencia de autores, estándares de calificación y participación de los lectores según el género literario (**Ficción** vs. **No Ficción**).

## 📊 Hallazgos Principales
* **Precios por género:** Los libros de **No Ficción** son consistentemente más caros que los de **Ficción** y concentran los precios atípicos más altos (llegando hasta los $105 USD).
* **Precio dominante:** La mitad de los títulos únicos cuesta $12 USD o menos, siendo **$8 USD** el precio más frecuente en todo el ranking.
* **Autores más constantes:** **Jeff Kinney** lidera el ranking con **12 apariciones** totales entre 2009 y 2019, seguido por Suzanne Collins, Rick Riordan y Gary Chapman (11 apariciones cada uno).
* **Exigencia de calidad:** Entrar al Top 50 exige una satisfacción casi perfecta, con una calificación promedio de **4.61 / 5.0** en los libros únicos.
* **Participación de los lectores:** Aunque No Ficción tiene más títulos en la lista general, los libros de **Ficción** generan un promedio de reseñas mucho mayor durante casi toda la década (con pico máximo en 2015), siendo **2018** el único año en que No Ficción logró superarlos.

## Herramientas Utilizadas
* **Python 3**
* **Pandas:** Limpieza de datos, eliminación de duplicados y análisis estadístico.
* **Matplotlib & Seaborn:** Visualización de datos (gráficos de barras, diagramas de caja y series de tiempo).
* **VS Code / Jupyter Notebook:** Entorno de desarrollo interactivo.

## Estructura del Repositorio
* `analisis_bestsellers.ipynb`: Cuaderno interactivo con todo el código, tablas y gráficos renderizados.
* `main.py`: Script original estructurado por celdas (`# %%`).
* `bestsellers with categories.csv`: Dataset utilizado para el análisis.
