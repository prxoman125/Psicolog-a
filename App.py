import streamlit as st

st.set_page_config(page_title="Portal de Evaluación Psicológica", page_icon="🧠")

st.title("🧠 Portal de Pruebas Psicométricas")
st.subheader("Escala de Estrés Percibido (PSS-4)")
st.write("Por favor, responda las siguientes preguntas basándose en sus sentimientos del último mes.")

# Crear el formulario para agrupar las respuestas
with st.form("formulario_test"):
    nombre_paciente = st.text_input("Nombre completo del paciente:")
    
    st.write("---")
    
    # Opciones de respuesta para el usuario
    opciones = {
        "Nunca": 0,
        "Casi nunca": 1,
        "A veces": 2,
        "A menudo": 3,
        "Muy a menudo": 4
    }
    
    # Preguntas oficiales del test PSS-4
    p1 = st.radio("1. ¿Con qué frecuencia se ha sentido afectado por algo que ocurrió inesperadamente?", list(opciones.keys()))
    p2 = st.radio("2. ¿Con qué frecuencia ha sentido que no podía controlar las cosas importantes en su vida?", list(opciones.keys()))
    p3 = st.radio("3. ¿Con qué frecuencia se ha sentido nervioso o estresado?", list(opciones.keys()))
    p4 = st.radio("4. ¿Con qué frecuencia ha sentido que las dificultades se acumulaban tanto que no podía superarlas?", list(opciones.keys()))
    
    # Botón para enviar y procesar el test
    boton_calcular = st.form_submit_value("Calcular Resultados e Interpretar")

# Lógica de Python cuando el psicólogo hace clic en el botón
if boton_calcular:
    if not nombre_paciente:
        st.error("⚠️ Por favor, introduce el nombre del paciente primero.")
    else:
        # 1. Sumar los puntos obtenidos mapeando las respuestas con sus valores numéricos
        puntos_totales = opciones[p1] + opciones[p2] + opciones[p3] + opciones[p4]
        
        st.write("---")
        st.success(f"📊 Reporte Generado para: **{nombre_paciente}**")
        
        # 2. Mostrar la métrica visual del resultado
        st.metric(label="Puntuación Total de Estrés", value=f"{puntos_totales} / 16 puntos")
        
        # 3. Lógica de Python para dar el diagnóstico automático
        if puntos_totales <= 5:
            nivel = "Bajo"
            color_caja = "green"
            consejo = "El paciente maneja bien las situaciones de tensión actuales."
        elif puntos_totales <= 10:
            nivel = "Moderado"
            color_caja = "orange"
            consejo = "El paciente muestra síntomas de estrés cotidianos. Se sugiere revisar técnicas de organización."
        else:
            nivel = "Alto"
            color_caja = "red"
            consejo = "🚨 Alerta: El paciente presenta niveles elevados de estrés. Requiere intervención prioritaria."
            
        # 4. Mostrar el diagnóstico con formato visual en Streamlit
        st.markdown(f"### Nivel de Estrés: :{color_caja}[{nivel}]")
        st.info(f"**Recomendación del sistema:** {consejo}")
