import os
from tavily import TavilyClient

def search_web(query):
    """
    Realiza una búsqueda web utilizando la API de Tavily y devuelve el contenido de los resultados.
    """
    try:
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            raise ValueError("No se encontró la TAVILY_API_KEY en las variables de entorno.")
        
        client = TavilyClient(api_key=api_key)
        # Usamos include_raw_content para obtener el contenido de las páginas
        response = client.search(
            query=query,
            search_depth="advanced",
            include_raw_content=True,
            max_results=5
        )
        
        # Devolvemos el contenido de los resultados para su posterior análisis
        content = [result['raw_content'] for result in response['results'] if result['raw_content']]
        return "\n".join(content)

    except Exception as e:
        print(f"Error durante la búsqueda web con Tavily: {e}")
        return ""