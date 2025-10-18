import streamlit as st
from dotenv import load_dotenv
from modules.search import search_web
from modules.diagnosis import diagnose_with_ai

# Cargar variables de entorno desde .env
load_dotenv()

def main():
    st.set_page_config(layout="centered")
    st.title("Asistente de Diagnóstico Médico IA")

    st.markdown("Bienvenido al asistente de diagnóstico. Describe tus síntomas y la IA buscará en la web para ofrecerte un análisis preliminar y recomendaciones.")

    user_input = st.text_area("Describe tus síntomas aquí:", height=150)

    if st.button("Obtener Diagnóstico"):
        if user_input:
            with st.spinner("Buscando información y generando diagnóstico..."):
                # 1. Buscar contenido web relevante
                search_content = search_web(user_input)
                
                if search_content:
                    # 2. Generar diagnóstico y recomendación con IA
                    ai_response = diagnose_with_ai(search_content, user_input)
                    
                    # 3. Mostrar resultados
                    st.subheader("Análisis y Recomendación")
                    if ai_response and "Error" not in ai_response:
                        st.markdown(ai_response)
                    else:
                        st.error("La IA no pudo generar una respuesta. Esto puede deberse a filtros de seguridad o a un problema con la API. Por favor, intenta reformular tu pregunta.")
                        st.info(f"Detalle del error (si está disponible): {ai_response}")
                else:
                    st.error("No se pudo encontrar información relevante para tu consulta.")
        else:
            st.warning("Por favor, introduce una descripción de tus síntomas.")

if __name__ == "__main__":
    main()