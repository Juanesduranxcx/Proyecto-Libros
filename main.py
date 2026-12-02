# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('bestsellers with categories.csv')
# %%
df.head()
df.info()
# %% este punto me dira el promedio de los libros en total 
df.describe()

# %% 4 Saco los duplicados de la columna 'Name' y los guardo en un nuevo dataframe
df_unique = df.drop_duplicates(subset = ['Name']).copy()
df_unique.describe().round(2)
# %% 5 AHORA SACARE LA LISTA DE LOS MEJORES BESTSELLERS
best_sellers = df_unique[ (df_unique['User Rating'] >= 4.5) & (df_unique['Reviews'] >= 20000)] 

best_sellers[['Author', 'Name', 'User Rating', 'Reviews']].sort_values(by = ['Reviews'], ascending = False)

# %% 6 grafico de los mejores autores bestsellers
top_authors = df['Author'].value_counts().head(5)
plt.figure(figsize= (12,6))
sns.barplot(x=top_authors.index, y= top_authors.values, palette = 'magma' )
plt.title("Top 5 authors between 2009 and 2019")
plt.xlabel("Authors")
plt.ylabel("Number of appearances in the list")
plt.tight_layout()
plt.show()
# %% 7 grafico plot.boxplot para ver los libros de ficcion y de no ficcion 

plt.figure(figsize = (12,8))
sns.boxplot(x = 'Genre', y = 'Price', data = df_unique, palette = 'magma')
plt.title("Boxplot of Fiction and Non-Fiction Books")
plt.xlabel("Genre")
plt.ylabel("Price $ USD")
plt.tight_layout()
plt.show()

# %% 8 aqui hago un grafico para ver el promedio de crecimiento de ficcion y no-ficcion between 2009 and 2019
plt.figure(figsize = (12,8))
sns.lineplot(x = "Year", y = "Reviews", data = df, hue = "Genre", marker = "o", palette = "magma")
plt.title("Evolution of Average Reviews by Year (2009 - 2019)")
plt.xlabel('Year')
plt.ylabel('Average number of reviews')
plt.xticks(range(2009, 2020))
plt.grid(True , linestyle = '--', alpha = 0.5)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Conclusiones de los bestsellers (2009-2019) ## 
# 
# * **Precios por genero**: Los libros de ficcion mostraron ser mas economicos que los libros de no ficcion.
# * **Precio comun** : Los libros en su totalidad presentan una similitud en precios donde 12 dolares o menos es el comun denominador.
# * **Autores mas constantes** : **Jeff Kinney** lidera con **12 apariciones** totales, seguido por Suzanne Collins, Rick Riordan, Gary Chapman.
# * **Exigencia de calificacion**: Para entrar en el top 50 se exige una calificacion muy alta, con un **4.61 sobre 5** 
# * **Genero que lidera**: El genero de ficcion lidera en la lista de bestsellers.

# %%
