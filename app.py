import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import requests
from datos_quimica import BIBLIOTECA

st.set_page_config(page_title="Biblioteca IQ - UNSa", page_icon="🧪")
st.title("🧪 Biblioteca de Química General")
st.caption("Ingeniería Química — Teoría, Tramparios de Examen y Simuladores")

tab1, tab2, tab3 = st.tabs(["📚 Apuntes UNSa", "⚖️ Estequiometría + API", "🌡️ Gases Ideales"])

# --- PESTAÑA 1: BIBLIOTECA COMPLETA ---
with tab1:
    st.subheader("Guía de Estudio por Unidad")
    
    # Filtro por unidad temática
    unidades = ["Todas las unidades"] + sorted(list(set(info["unidad"] for info in BIBLIOTECA.values())))
    unidad_sel = st.selectbox("Filtrar por tema:", unidades)
    
    # Buscador por palabra clave
    busqueda = st.text_input("🔍 Buscar concepto, fórmula o trampa (ej: Hess, buffer, Nernst):").lower()
    
    encontrados = 0
    for titulo, info in BIBLIOTECA.items():
        coincide_unidad = (unidad_sel == "Todas las unidades") or (info["unidad"] == unidad_sel)
        texto_completo = (titulo + info["teoria"] + info["trampa"] + info["ejercicio"]).lower()
        coincide_texto = busqueda in texto_completo
        
        if coincide_unidad and coincide_texto:
            encontrados += 1
            with st.expander(f"📖 {titulo}"):
                st.caption(f"**Unidad:** {info['unidad']}")
                st.write(info["teoria"])
                
                st.markdown("**Fórmulas clave:**")
                for f in info["formulas"]:
                    st.latex(f)
                
                st.error(f"⚠️ **Trampa de examen:** {info['trampa']}")
                st.info(f"✏️ **Ejemplo resuelto:** {info['ejercicio']}")
                
    if encontrados == 0:
        st.warning("No se encontraron temas con ese filtro. Probá con otra palabra.")

# --- PESTAÑA 2: ESTEQUIOMETRÍA CON PUBCHEM ---
with tab2:
    st.subheader("Buscador Químico en Vivo (PubChem)")
    st.caption("Ingresá nombre en inglés o fórmula (ej: ethanol, glucose, H2SO4, benzene, NaOH)")
    
    consulta = st.text_input("Nombre o fórmula del compuesto:", value="ethanol").strip()
    gramos = st.number_input("Masa en gramos (g):", min_value=0.0, value=100.0)
    
    if consulta:
        url = f"https://nih.gov{consulta}/property/MolecularFormula,MolecularWeight,IUPACName/JSON"
        try:
            respuesta = requests.get(url, timeout=5)
            if respuesta.status_code == 200:
                datos = respuesta.json()["PropertyTable"]["Properties"][0]
                formula = datos["MolecularFormula"]
                pm = float(datos["MolecularWeight"])
                iupac = datos.get("IUPACName", "No disponible")
                
                moles = gramos / pm
                st.success(f"**{formula}** — Peso Molecular: **{pm} g/mol**")
                st.write(f"**Nombre IUPAC:** {iupac}")
                st.metric(label=f"Moles en {gramos} g", value=f"{round(moles, 4)} mol")
            else:
                st.warning("Compuesto no encontrado. Probá su nombre en inglés (ej: sulfuric acid).")
        except Exception:
            st.error("Error de conexión con PubChem. Intentá nuevamente.")

# --- PESTAÑA 3: GASES IDEALES ---
with tab3:
    st.subheader("Simulador de Gases Ideales")
    n = st.slider("Moles de gas (n)", 0.5, 10.0, 1.0, 0.5)
    T_celsius = st.slider("Temperatura (°C)", -50, 500, 25)
    V_actual = st.number_input("Volumen puntual (Litros)", min_value=0.1, value=10.0)
    
    T_kelvin = T_celsius + 273.15
    P_actual = (n * 0.082 * T_kelvin) / V_actual
    st.metric(label="Presión Calculada", value=f"{round(P_actual, 3)} atm")
    
    V_rango = np.linspace(1, 25, 100)
    P_rango = (n * 0.082 * T_kelvin) / V_rango
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(V_rango, P_rango, color="#0066cc", linewidth=2)
    ax.scatter([V_actual], [P_actual], color="red", zorder=5, label="Tu punto actual")
    ax.set_title(f"Isoterma a {T_celsius} °C ({round(T_kelvin, 1)} K)")
    ax.set_xlabel("Volumen (L)")
    ax.set_ylabel("Presión (atm)")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()
    st.pyplot(fig)

