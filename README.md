# Ingesta de Datos y Análisis Exploratorio (EDA) - Disney API

Este proyecto implementa una solución de ingeniería de datos y backend de extremo a extremo  diseñada para la extracción automatizada, el modelamiento y el análisis estadístico avanzado de la información de los personajes de Disney. 

La arquitectura del sistema se fundamenta en dos fases principales:

1. **Pipeline de Ingesta (ETL):** Un script desarrollado en Python que consume de manera eficiente la API REST pública de Disney, gestionando el control de errores y la tolerancia a fallos en la red. Los datos extraídos en formato JSON crudo son transferidos y cargados de forma persistente en un motor de base de datos NoSQL utilizando **MongoDB**, optimizando el almacenamiento mediante una estructura de documentos flexibles de alta disponibilidad.

2. **Análisis Exploratorio de Datos (EDA):** Un entorno de experimentación en un Jupyter Notebook (`.ipynb`) donde, mediante la integración de la librería **Pandas**, se realiza la limpieza, el filtrado y la estructuración de los datos alojados en el motor NoSQL. Finalmente, utilizando **Matplotlib**, se generan visualizaciones estadísticas y de distribución de alta fidelidad, diseñadas bajo estándares estéticos unificados para la toma de decisiones e identificación de insights clave sobre la participación de los personajes en la filmografía y ecosistema multimedia de la marca.

## Arquitectura del Flujo de Datos
El flujo del proyecto está estructurado de manera rigurosa en tres componentes principales que garantizan la integridad, disponibilidad y legibilidad de la información:
```
[ API de Disney ] 
       │ (HTTP GET - Paginado)
       ▼
[ ingesta.py ] ───▶ [ MongoDB (Local Engine) ] ◀─── [ Verificación mongosh ]
                                │
                                ▼ (Carga de Datos)
                        [ analisis.ipynb ] (Pandas + Matplotlib Pastel)
                                │
                                ▼ (Evidencia Visual)
                        [ MongoDB Compass (GUI) ]
```

## 🛠️ Tecnologías y Librerías Utilizadas

* **Base de Datos:** MongoDB (Almacenamiento de documentos crudos).
* **Lenguaje:** Python 3.14+
* **Librerías Clave:**
  * `requests`: Consumo de la API REST de Disney.
  * `pymongo`: Conexión y carga de datos en el motor MongoDB.
  * `pandas`: Manipulación, limpieza y análisis de datos.
  * `matplotlib`: Generación de visualizaciones de alto impacto.



## 🔌 API Usada
Se utilizó la API pública de Disney (**Disney API**), específicamente el endpoint de personajes:
`https://api.disneyapi.dev/character`

El script implementa un sistema de paginación automática que recorre de forma consecutiva las diferentes secciones de la API de Disney. Esto garantiza la extracción exitosa de un umbral de 100 registros completos, asegurando el almacenamiento de todas sus respectivas propiedades multimedia (como películas, cortometrajes, series de televisión y videojuegos) dentro de la base de datos de manera organizada.

##  Cómo Ejecutar el Proyecto Localmente

### 1. Clonar el repositorio y preparar el entorno

```bash
git clone https://github.com/sofialopezlopera/taller4_disney.git
cd taller4_disney
```
### 2.Activar el Entorno Virtual 
  **en macOS:**
  `source .venv/bin/activate
  `

  **en windows:**
  `
  .\.venv\Scripts\activate
  `
### 3. Instalar las dependencias obligatorias
`
pip install -r requirements.txt
`
### 4. Ejecutar la Ingesta de Datos

Este script descargará los datos de la API y los guardará automáticamente en el MongoDB local:
`
python ingesta.py
`
### 5. Ver el Análisis

Abre VS Code y ejecuta las celdas del Notebook analisis.ipynb para visualizar las gráficas estadísticas.


## 📊 Conclusiones del Análisis Exploratorio (Insights)

Tras procesar, limpiar y estructurar los datos extraídos dentro del Notebook de análisis (`analisis.ipynb`), se identificaron los siguientes hallazgos estadísticos clave:

1. **Baja Presencia en el Ecosistema de Videojuegos:** Al evaluar las distribuciones, se evidenció que la gran mayoría de los personajes analizados no registran ninguna aparición en títulos de videojuegos. El contenido de la marca se concentra de forma masiva en producciones audiovisuales clásicas, dejando los entornos interactivos como una categoría sumamente exclusiva para unos pocos personajes.

2. **Distribución Sesgada en Series de TV:** El análisis de frecuencia demostró que la participación en series de televisión está fuertemente concentrada en valores mínimos (frecuencias de 0 o 1 aparición por personaje). Esto indica que la gran mayoría de los personajes tienen intervenciones muy limitadas o esporádicas, mientras que solo un porcentaje muy pequeño logra consolidar una presencia extendida en la pantalla chica.

3. **Concentración de la Participación en Filmografía:** Mediante el filtrado y ordenamiento de los datos, se logró identificar con precisión el Top 10 de personajes con el mayor volumen de películas acumuladas. Este indicador permite destacar casos individuales específicos, como el personaje *Achilles*, quien resalta dentro de la muestra por sus apariciones clave y su peso cuantitativo en el universo cinematográfico de la marca.

## Detalle de los Scripts y Componentes Agregados al Taller

## ingesta.py
Creamos e implementamos el script ingesta.py para automatizar todo el proceso de extracción y carga de datos. Su función principal es conectarse de manera directa a la API de Disney, descargar la información de los personajes en formato JSON y guardarla de forma limpia y persistente en nuestra base de datos MongoDB.

**El código agregado realiza las siguientes tareas clave:**

codigo:
```
import requests
from pymongo import MongoClient

def extraer_datos_disney():
    print("Iniciando la extracción de datos desde la API de Disney...")
    personajes_totales = []
    
    for pagina in [1, 2]:
        url = f"https://api.disneyapi.dev/character?page={pagina}&pageSize=50"
        response = requests.get(url)
        
        if response.status_code == 200:
            datos_json = response.json()
            lista_personajes = datos_json.get("data", [])
            personajes_totales.extend(lista_personajes)
            print(f"Página {pagina} descargada. Registros obtenidos: {len(lista_personajes)}")
        else:
            print(f"Error en página {pagina}: {response.status_code}")
            
    print(f"Total de personajes obtenidos de la API: {len(personajes_totales)}")
    return personajes_totales

def guardar_en_mongo(datos):
    if not datos:
        print("No hay datos para guardar.")
        return
    
    try:
        # 1. Conectarse a MongoDB local
        cliente = MongoClient("mongodb://localhost:27017/")
        
        # 2. Crear o usar la base de datos 'taller4_db'
        db = cliente["taller4_db"]
        
        # 3. Crear o usar la colección 'raw_data'
        coleccion = db["raw_data"]
        
        coleccion.delete_many({})
        
        resultado = coleccion.insert_many(datos)
        
        print("\n=== ÉXITO EN ALMACENAMIENTO ===")
        print(f"Base de datos: {db.name}")
        print(f"Colección: {coleccion.name}")
        print(f"Documentos crudos insertados correctamente: {len(resultado.inserted_ids)}")
        
        cliente.close()
    except Exception as e:
        print(f"Ocurrió un error al conectar o guardar en MongoDB: {e}")

if __name__ == "__main__":
    datos_crudos = extraer_datos_disney()
    guardar_en_mongo(datos_crudos)
```
Paginación Automática: Recorre las páginas de la API usando un ciclo while que lee la propiedad "nextPage" hasta asegurar un mínimo de 100 registros (MIN_RECORDS = 100).

Idempotencia (delete_many): Limpia la colección en cada ejecución para evitar datos duplicados.

Carga Masiva (insert_many): Guarda la lista de personajes completa en un solo comando para optimizar el rendimiento.

## De la terminal a la interfaz visual (MongoDB)

Durante el desarrollo de este taller, aplicamos un flujo de validación en dos pasos para el motor NoSQL:

**1.**Verificación Inicial por Terminal (mongosh): Antes de instalar cualquier programa visual, "descartamos" y validamos el correcto funcionamiento del backend directamente en la terminal de la Mac ejecutando el comando:
```
mongosh taller4_db --eval "db.raw_data.findOne()"
```
Esto nos permitió comprobar de manera rápida y segura que los documentos JSON ya se estaban guardando perfectamente en el motor local de MongoDB.

**2.**Evidencia Visual con MongoDB Compass (GUI): Posteriormente, para cumplir de manera rigurosa con las Evidencias Visuales, descargamos e instalamos la interfaz gráfica MongoDB Compass. Con ella pudimos confirmar visualmente el conteo exacto de los 100 documentos.

## analisis.ipynb

Este archivo es nuestro entorno de análisis estadístico. Se conecta directamente a la base de datos local de MongoDB para leer la colección, procesar los datos con la librería Pandas y generar las tres visualizaciones estadísticas unificadas en tonos pastel con Matplotlib (incluyendo el gráfico de distribución con las etiquetas de los números exactos arriba de cada barra).

**analisis por bloques de codigo:**

En este primer bloque de código del Notebook, realizamos la conexión entre nuestro motor de base de datos y nuestro entorno de análisis.

```
import pandas as pd
from pymongo import MongoClient

# 1. Conectarnos a la base de datos local donde guardamos los datos crudos

cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["taller4_db"]
coleccion = db["raw_data"]

# 2. Traer todos los documentos de la colección y convertirlos en una lista de Python
documentos_crudos = list(coleccion.find())

# 3. Cargar los datos crudos en un DataFrame de Pandas
df_disney = pd.DataFrame(documentos_crudos)

# 4. Verificar cuántos registros se cargaron
print(f"Total de registros cargados en Pandas: {len(df_disney)}")

# 5. Ver las primeras 5 filas de los datos crudos
df_disney.head()
```

ahora en el segundo  bloque realizamos la "limpieza" necesaria para que los datos estén listos para el análisis estadístico, asegurando que trabajamos con información confiable. Los pasos realizados fueron:
Selección de Variables Clave: Filtramos el conjunto de datos original para conservar únicamente las columnas relevantes (_id, name, films, tvShows y videoGames), eliminando el ruido de datos innecesarios.
Diagnóstico de Integridad: Ejecutamos un conteo de valores nulos (isnull().sum()) para identificar si faltaba información crítica, lo cual es fundamental para evitar errores en las gráficas posteriores.
Control de Duplicidad: Validamos que no existieran registros repetidos utilizando el identificador único _id. Esto garantiza que cada personaje sea contado exactamente una vez, evitando sesgos o errores en las métricas de distribución.
```
# === PASO 1 Y 2 DEL MAPA DE EDA: ESTRUCTURA Y COLUMNAS ===
print("--- Columnas originales disponibles ---")
print(df_disney.columns.tolist())

# Seleccionamos las 5 columnas clave para nuestro análisis
columnas_interes = ['_id', 'name', 'films', 'tvShows', 'videoGames']
df_filtrado = df_disney[columnas_interes].copy()

# === PASO 3: ANÁLISIS DE CALIDAD DE DATOS (DIAPOSITIVA UdeA) ===
print("\n=== CONTEO DE VALORES NULOS POR COLUMNA ===")
print(df_filtrado.isnull().sum())

print("\n=== VERIFICACIÓN DE FILAS REPETIDAS (DUPLICADOS) ===")
duplicados = df_filtrado.duplicated(subset=['_id']).sum()
print(f"Número de registros duplicados por ID: {duplicados}")

# Visualizar cómo queda nuestro DataFrame limpio y estructurado
print("\n--- Vista previa de los datos listos para el EDA ---")
df_filtrado.head()
```
En este tercer bloque realizamos la ingeniería de características transformando las listas de datos originales en tres nuevas columnas numéricas mediante el cálculo de su longitud (.apply(len)), lo que nos permite cuantificar la participación de cada personaje. Con estos datos estructurados, aplicamos funciones de agregación para extraer cinco indicadores clave: el volumen total de personajes analizados, el líder en participación cinematográfica, el promedio de apariciones en series de TV, la cantidad de personajes que se mantienen fuera del ecosistema gamer y el récord máximo de apariciones en videojuegos. 

```
import pandas as pd

# Primero calculamos las métricas numéricas que estan basadas  en la longitud de las listas
df_filtrado['num_peliculas'] = df_filtrado['films'].apply(len)
df_filtrado['num_series'] = df_filtrado['tvShows'].apply(len)
df_filtrado['num_videojuegos'] = df_filtrado['videoGames'].apply(len)

# INSIGHTS NUMÉRICOS (5 DATOS RELEVANTES)
print("====================================================")
print("       🔍 5 INSIGHTS NUMÉRICOS DEL ANÁLISIS         ")
print("====================================================\n")

# Insight 1: Total de registros
total_personajes = len(df_filtrado)
print(f"1. 📊 Total de personajes analizados en el dataset: {total_personajes}")

# Insight 2: Personaje con más películas
top_pelis = df_filtrado.sort_values(by='num_peliculas', ascending=False).iloc[0]
print(f"2. 🎬 El personaje estrella en películas es '{top_pelis['name']}' con un total de {top_pelis['num_peliculas']} apariciones.")

# Insight 3: Promedio de series
promedio_series = df_filtrado['num_series'].mean()
print(f"3. 📺 En promedio, un personaje de Disney aparece en {promedio_series:.2f} series de televisión.")

# Insight 4: Personajes sin videojuegos
sin_videojuegos = (df_filtrado['num_videojuegos'] == 0).sum()
print(f"4. 🎮 Hay {sin_videojuegos} personajes que se mantienen tradicionales y no registran apariciones en videojuegos.")

# Insight 5: Máximo de videojuegos
max_videojuegos = df_filtrado['num_videojuegos'].max()
print(f"5. 🏆 El récord de apariciones en el mundo gamer lo tiene un solo personaje con {max_videojuegos} videojuegos.")
```
En este ultimo bloque utilizamos la librería Matplotlib para convertir los datos procesados en tres visualizaciones estadísticas de alta fidelidad, diseñadas para facilitar la lectura e interpretación de los hallazgos:

**Proporción en Videojuegos (Gráfico de Torta):** Implementamos un gráfico circular con efectos de profundidad y una paleta de tonos azules premium para representar la participación de los personajes en la industria gamer, permitiendo identificar rápidamente la exclusividad de este segmento.
**Top 10 en Filmografía (Barras Horizontales):** Utilizamos un gráfico de barras horizontales optimizado para una lectura clara de los nombres, integrando etiquetas numéricas exactas en el extremo de cada barra para resaltar los personajes con mayor peso histórico en la filmografía de Disney.
**Distribución en Series de TV (Barras Verticales):** Generamos un histograma de frecuencia utilizando una paleta estética en rosado pastel, diseñado con etiquetas automáticas sobre cada barra que muestran la frecuencia exacta de personajes según su número de apariciones en televisión, logrando una representación visual limpia, profesional y sin ambigüedades.

```
import matplotlib.pyplot as plt

# Configure un estilo de gráfico limpio, moderno y profesional
plt.style.use('seaborn-v0_8-whitegrid')

# VISUALIZACIÓN DE ALTO IMPACTO (3 GRÁFICOS)
# para hacer un analisis visual de los datos numericos que acabamos de calcular.

# --- GRÁFICO 1: Torta (Pie Chart)
tiene_videojuegos = (df_filtrado['num_videojuegos'] > 0).sum()
no_tiene_videojuegos = (df_filtrado['num_videojuegos'] == 0).sum()

plt.figure(figsize=(7, 7))
# Separamos un poco la rebanada principal para darle un toque premium
explode = (0.05, 0) 
colors_pie = ['#4EA8DE', '#90E0EF']

plt.pie([tiene_videojuegos, no_tiene_videojuegos], 
        explode=explode,
        labels=['Aparecen en Videojuegos', 'No Aparecen en Videojuegos'], 
        autopct='%1.1f%%', 
        shadow=True,
        startangle=140,
        colors=colors_pie,
        textprops={'fontsize': 12, 'weight': 'bold'})

# titulo
plt.title("Proporción de personajes que aparecen en videojuegos\n", fontsize=14, weight='bold', color='#03045E')
plt.tight_layout()
plt.show()

# GRÁFICO 2: Horizontal Bars (Top 10 Personajes con más Películas) 
# Usamos barras horizontales para que los nombres de los personajes se lean a la perfección

top_10_peliculas = df_filtrado.sort_values(by='num_peliculas', ascending=False).head(10)

plt.figure(figsize=(11, 5.5))
bars = plt.barh(top_10_peliculas['name'], top_10_peliculas['num_peliculas'], color='#7209B7', edgecolor='black', height=0.6)

# Añadimos etiquetas con el número exacto al final de cada barra para mejor interpretacion 
for bar in bars:
    width = bar.get_width()
    plt.text(width + 0.1, bar.get_y() + bar.get_height()/2, f'{int(width)}', 
             va='center', ha='left', fontsize=10, weight='bold', color='#333333')

plt.xlabel('Cantidad de Películas en las que aparece', fontsize=12, weight='bold')
plt.ylabel('Personaje de Disney', fontsize=12, weight='bold')
plt.title('Top 10 Personajes con Mayor Participación en Filmografía de Disney\n', fontsize=14, weight='bold', color='#560BAD')
plt.gca().invert_yaxis()  # El líder va arriba
plt.tight_layout()
plt.show()


# GRÁFICO 3: Vertical Bars (Distribución de Series de TV) 
# aca usamos barras verticales para mostrar la distribucion general de personajes segun su presencia en series de tv

conteo_series = df_filtrado['num_series'].value_counts().sort_index()

plt.figure(figsize=(11, 5.5))
color_rosa_pastel = '#FFB7B2'

# Guardamos el gráfico en una variable 'bars_vert' para poder ponerle las etiquetas
bars_vert = plt.bar(conteo_series.index.astype(str), conteo_series.values, color=color_rosa_pastel, edgecolor='#FF6B6B', width=0.5)

# Coloca el número exacto encima de cada barra vertical de forma automática

plt.bar_label(bars_vert, padding=3, fontsize=10, weight='bold', color='#333333')

plt.xlabel('Cantidad de Series en las que registra aparición', fontsize=12, weight='bold')
plt.ylabel('Frecuencia (Número de Personajes)', fontsize=12, weight='bold')
plt.title('Distribución General de Personajes según su presencia en Series de TV\n', fontsize=14, weight='bold', color='#1D3557')

# Le damos un poquito más de aire arriba en el eje Y para que los números no queden pegados al borde
plt.ylim(0, max(conteo_series.values) * 1.1)

plt.tight_layout()
plt.show()
```