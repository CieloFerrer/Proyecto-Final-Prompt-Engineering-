import streamlit as st
import google.generativeai as genai

# 1. Configuración de la página (La parte visual de arriba)
st.set_page_config(page_title="DesignPrompt Pro", page_icon="🎨")

# 2. Estilo personalizado (Para que se vea lindo, como sos diseñadora)
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    h1 { color: #2e4a7d; }
    </style>
    """, unsafe_allow_html=True)

# 3. Título y Descripción (Requisito de la consigna)
st.title("DesignPrompt Pro 🎨")
st.write("¡Bienvenido/a! Esta herramienta traduce tus ideas creativas a prompts técnicos de Midjourney.")

# 4. Barra lateral para la API KEY (Seguridad)
with st.sidebar:
    st.header("Configuración")
    api_key = st.text_input("Ingresá tu Google API Key", type="password")
    st.info("Obtenela en Google AI Studio")

# 5. El "Cerebro": El Prompt Inicial (Engineering Prompt)
# Aquí aplicamos lo que aprendimos: Role Prompting
PROMPT_SISTEMA = (
    "Actúa como un experto en Prompt Engineering para Midjourney. "
    "Tu objetivo es recibir una idea simple y devolver un prompt técnico en inglés "
    "que incluya: composición, iluminación, tipo de lente, estilo artístico y resolución. "
    "Responde SOLO con el prompt final."
)

# 6. Interfaz de usuario
user_input = st.text_area("Describí tu idea (ej: Un astronauta tomando mate en la luna):")
boton_generar = st.button("Generar Prompt Profesional")

# 7. Lógica de la IA
if boton_generar:
    if not api_key:
        st.error("Por favor, ingresá tu API Key en la barra lateral.")
    elif not user_input:
        st.warning("Escribí una idea primero.")
    else:
        try:
            # Configuramos la IA
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            # Unimos el sistema con lo que puso el usuario
            response = model.generate_content(f"{PROMPT_SISTEMA}\n\nIdea del usuario: {user_input}")
            
            # Mostramos el resultado
            st.subheader("Tu Prompt para Midjourney:")
            st.code(response.text, language="text") # st.code permite copiar con un click
            st.success("¡Listo! Copiá el código y pegalo en Midjourney.")
            
        except Exception as e:
            st.error(f"Hubo un error: {e}")

# 8. Pie de página (Requisito de estructura visual)
st.markdown("---")
st.caption("Desarrollado por Cielo Ferrer - Proyecto Final IA Coderhouse")

# Nueva sección obligatoria por consigna
with st.expander("ℹ️ Cómo funciona DesignPrompt Pro"):
    st.markdown("""
    1. **Ingresá tu API Key**: Necesitás una clave de Google AI Studio para activar la IA.
    2. **Escribí tu idea**: Puede ser algo simple en español.
    3. **Generá el prompt**: La IA traducirá tu idea a un comando técnico en inglés.
    4. **Resultado**: Obtenés un prompt optimizado con parámetros de iluminación, estilo y lente listo para usar en Midjourney.
    """)