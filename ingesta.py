import requests

def extraer_datos_disney():
    print("Iniciando la extracción de datos desde la API de Disney...")
    personajes_totales = []
    
    # La API nos da 50 personajes por página. 
    # Consultamos las páginas 1 y 2 para completar mínimo 100 registros.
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

if __name__ == "__main__":
    datos = extraer_datos_disney()