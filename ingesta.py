import requests
from pymongo import MongoClient

def extraer_datos_disney():
    print("Iniciando la extracción de datos desde la API de Disney...")
    personajes_totales = []
    
    # Consultamos las páginas 1 y 2 para completar mínimo 100 registros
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
        
        # Limpiamos la colección antes de guardar por si corres el script varias veces
        coleccion.delete_many({})
        
        # 4. Insertar el JSON completo (raw) sin modificarlo
        resultado = coleccion.insert_many(datos)
        
        print("\n=== ÉXITO EN ALMACENAMIENTO ===")
        print(f"Base de datos: {db.name}")
        print(f"Colección: {coleccion.name}")
        print(f"Documentos crudos insertados correctamente: {len(resultado.inserted_ids)}")
        
        cliente.close()
    except Exception as e:
        print(f"Ocurrió un error al conectar o guardar en MongoDB: {e}")

if __name__ == "__main__":
    # Ejecutamos el flujo completo paso a paso
    datos_crudos = extraer_datos_disney()
    guardar_en_mongo(datos_crudos)