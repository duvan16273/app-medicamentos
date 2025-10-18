import os
import google.generativeai as genai

def diagnose_with_ai(content, user_query):
    """
    Utiliza un modelo de lenguaje generativo para diagnosticar basándose en el contenido web y la consulta del usuario.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("No se encontró la GOOGLE_API_KEY en las variables de entorno.")
    
    genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    **Instrucción:** Actúa como un asistente médico experto. A partir de la siguiente información extraída de fuentes médicas y la consulta del usuario, genera un diagnóstico preliminar y una recomendación de medicamentos.

    **Consulta del Usuario:**
    "{user_query}"

    **Información Recopilada de la Web:**
    "{content}"

    **Formato de Respuesta Esperado:**
    1.  **Diagnóstico Preliminar:** Describe la posible condición o enfermedad de manera clara y concisa.
    2.  **Recomendación de Medicamentos:** Lista los posibles medicamentos farmacéuticos que podrían ser apropiados, mencionando su propósito (ej. "Ibuprofeno para aliviar el dolor y la fiebre").
    3.  **Advertencia:** Incluye una advertencia clara de que esto no reemplaza una consulta médica profesional y que el usuario debe consultar a un doctor antes de tomar cualquier medicamento.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error al generar el diagnóstico con IA: {e}"
