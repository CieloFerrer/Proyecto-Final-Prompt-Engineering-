# DesignPrompt Pro 🎨 - Proyecto Final de Prompt Engineering

**Estudiante:** Cielo Ferrer
**Materia:** Inteligencia Artificial: Prompt Engineering para Programadores  
**Institución:** Coderhouse

---

## 1. Introducción y Problemática
En el ecosistema del diseño gráfico actual, las herramientas de IA generativa de imágenes (como Midjourney) se han vuelto indispensables. Sin embargo, existe una brecha técnica: los diseñadores a menudo tienen ideas creativas brillantes pero carecen del conocimiento técnico sobre parámetros de iluminación, tipos de lentes fotográficos o estilos artísticos específicos en inglés para obtener el resultado deseado al primer intento.

Esto genera:
* **Pérdida de tiempo** en iteraciones infinitas.
* **Gasto innecesario de créditos** de GPU en las plataformas de IA.
* **Frustración** al no alcanzar la calidad visual profesional esperada.

## 2. Solución Propuesta
**DesignPrompt Pro** es una aplicación web desarrollada con **Streamlit** que actúa como un puente técnico. La aplicación recibe una descripción simple en lenguaje natural y, mediante un modelo de lenguaje avanzado (Gemini 1.5 Flash), la transforma en un prompt altamente técnico y optimizado para Midjourney.

### Características clave:
* **Interfaz Intuitiva:** Diseñada para que el usuario se enfoque solo en su idea.
* **Salida Dirigida:** El resultado incluye automáticamente parámetros de composición, luz y estilo.
* **Copiado Rápido:** Formato de código que permite copiar el prompt con un solo clic.

---

## 3. Ingeniería de Prompts (Prompt Engineering)
La efectividad de esta herramienta radica en su **Prompt de Sistema**. Se aplicó la técnica de **Role Prompting** para establecer un marco de comportamiento estricto.

**Prompt Inicial:**
> *"Actúa como un experto en Prompt Engineering para Midjourney. Tu objetivo es recibir una idea simple y devolver un prompt técnico en inglés que incluya: composición, iluminación, tipo de lente, estilo artístico y resolución. Responde SOLO con el prompt final."*

**Justificación:**
Al definir el rol de "Experto", obligamos al modelo a buscar en su base de conocimiento términos específicos de fotografía (f-stop, bokeh, rim lighting) y arte digital que un usuario promedio no conocería. La restricción "SOLO con el prompt" asegura que la interfaz de la aplicación se mantenga limpia y funcional.

---

## 4. Tecnologías Utilizadas
* **Python 3.x**: Lenguaje base.
* **Streamlit**: Framework para la interfaz web.
* **Google Generative AI (Gemini 1.5 Flash)**: Motor de inteligencia artificial.
* **GitHub**: Control de versiones.

---

## 5. Instalación y Uso Local

1. Clonar el repositorio.
2. Instalar las dependencias necesarias:
   ```bash
   pip install streamlit google-generativeai