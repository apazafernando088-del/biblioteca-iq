import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import requests

st.set_page_config(page_title="Biblioteca IQ", page_icon="🧪")
st.title("🧪 Biblioteca de Ingeniería Química")
st.write("Simulador, calculadora conectada a PubChem y apuntes de estudio")

tab1, tab2, tab3 = st.tabs(["🌡️ Gases Ideales", "⚖️ Estequiometría + API", "📚 Biblioteca Teórica"])

# --- PESTAÑA 1: GASES IDEALES ---
with tab1:
    st.subheader("Ley de los Gases Ideales")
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

# --- PESTAÑA 2: ESTEQUIOMETRÍA CON API REAL (PUBCHEM) ---
with tab2:
    st.subheader("Buscador Químico en Vivo (PubChem)")
    st.caption("Ingresá el nombre en inglés o fórmula (ej: ethanol, glucose, H2SO4, benzene, caffeine)")
    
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
                st.warning("No se encontró ese compuesto en PubChem. Probá escribir su nombre en inglés (ej: sulfuric acid).")
        except Exception:
            st.error("Error de conexión con la base de datos. Intentá de nuevo.")

# --- PESTAÑA 3: BIBLIOTECA DE APUNTES ---
with tab3:
    st.subheader("Enciclopedia Rápida")
    biblioteca = {
        "Ley de los Gases Ideales": {
            "materia": "Química General / Fisicoquímica",
            "explicacion": "Relaciona presión, volumen, temperatura y cantidad de sustancia en gases donde las interacciones moleculares son despreciables.",
            "formula": r"P \cdot V = n \cdot R \cdot T"
        },
        "Molaridad (M)": {
            "materia": "Química General",
            "explicacion": "Indica los moles de soluto disueltos por cada litro de solución total.",
            "formula": r"M = \frac{n_{\text{soluto}}}{V_{\text{solución (L)}}}"
        },
        "Primera Ley de la Termodinámica": {
            "materia": "Termodinámica",
            "explicacion": "La energía no se crea ni se destruye; el cambio en la energía interna de un sistema cerrado equivale al calor recibido menos el trabajo realizado.",
            "formula": r"\Delta U = Q - W"
        }
    }
    
    busqueda = st.text_input("🔍 Buscar concepto o materia:").lower()
    for titulo, info in biblioteca.items():
        if busqueda in titulo.lower() or busqueda in info["materia"].lower():
            with st.expander(f"📖 {titulo} ({info['materia']})"):
                st.write(info["explicacion"])
                st.latex(info["formula"])
