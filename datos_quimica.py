BIBLIOTECA = {
    "Formulación y Nomenclatura (Tema 0)": {
        "unidad": "0. Nomenclatura Inorgánica",
        "teoria": "Los óxidos básicos combinan metal + oxígeno; los anhídridos (óxidos ácidos), no metal + oxígeno. En sales neutras: oso → ito, ico → ato.",
        "formulas": [
            r"\text{Óxido} + \text{H}_2\text{O} \rightarrow \text{Hidróxido u Oxácido}",
            r"\text{Hidróxido} + \text{Ácido} \rightarrow \text{Sal} + \text{H}_2\text{O}"
        ],
        "trampa": "El nombre depende del estado físico: HCl(g) es cloruro de hidrógeno, pero HCl(ac) es ácido clorhídrico. En sales ácidas (ej. NaHCO3), el H va dentro del anión.",
        "ejercicio": "**Formular sulfato férrico:** Fe(+3) y anión sulfato SO4(2-). Cruzando cargas: Fe2(SO4)3. Ecuación: 2 Fe(OH)3 + 3 H2SO4 → Fe2(SO4)3 + 6 H2O."
    },
    "Números Cuánticos y CE (Tema II)": {
        "unidad": "II. Estructura de la Materia",
        "teoria": "Cada electrón se describe con 4 números cuánticos: principal (n), secundario (l = 0..n-1), magnético (m = -l..+l) y espín (s = ±1/2). Pauli: máximo 2 e- por orbital con espines opuestos.",
        "formulas": [
            r"\text{Orbitales por subnivel} = 2\ell + 1 \quad | \quad \text{Electrones por nivel} = 2n^2",
            r"E = h \nu = \frac{h c}{\lambda}"
        ],
        "trampa": "Excepciones del bloque d: Cr (Z=24) es [Ar] 4s1 3d5 y Cu (Z=29) es [Ar] 4s1 3d10. Al formar cationes del bloque d, se pierden primero los electrones ns (ej. 4s antes que 3d).",
        "ejercicio": "**CE del Fe3+ (Z=26):** Fe neutro es [Ar] 4s2 3d6. Pierde primero los dos 4s y luego un 3d → [Ar] 3d5 (5 electrones desapareados)."
    },
    "Gases Reales y Ley de Dalton (Tema III)": {
        "unidad": "III. Estados de la Materia",
        "teoria": "En mezclas de gases ideales que no reaccionan, la presión total es la suma de las presiones parciales (Dalton). Los gases reales se desvían a altas presiones y bajas temperaturas (van der Waals).",
        "formulas": [
            r"P_{\text{tot}} = \sum P_i \quad ; \quad P_i = X_i P_{\text{tot}}",
            r"\left(P + \frac{n^2 a}{V^2}\right)(V - nb) = nRT"
        ],
        "trampa": "Si se recoge un gas sobre agua, siempre restar la presión de vapor del agua a esa temperatura: P_gas = P_atm - P_v(T). Nunca usar 22,4 L/mol fuera de CNPyT (0 °C y 1 atm).",
        "ejercicio": "**Recolección sobre agua:** Se recogen 159 mL de H2 a 24 °C y 738 torr (Pv = 22,4 torr). P(H2) = 738 - 22,4 = 715,6 torr = 0,9416 atm."
    },
    "Propiedades Coligativas y van't Hoff (Tema IV)": {
        "unidad": "IV. Soluciones y Redox",
        "teoria": "Dependen del número de partículas de soluto y no de su naturaleza. Para electrolitos se multiplica por el factor de van't Hoff (i), que relaciona partículas reales con teóricas.",
        "formulas": [
            r"\Delta T_b = i K_b m \quad ; \quad \Delta T_f = i K_f m",
            r"\pi = i M R T \quad ; \quad i = 1 + \alpha(i_0 - 1)"
        ],
        "trampa": "No confundir molaridad (M, por litro de solución) con molalidad (m, por kg de solvente). En presión osmótica se usa M y temperatura en Kelvin.",
        "ejercicio": "**Descenso crioscópico:** NaCl 0,10 m (i0 = 2 ideal) en agua (Kf = 1,86 °C/m). ΔTf = 2 × 1,86 × 0,10 = 0,372 °C → Congela a -0,372 °C."
    },
    "Termoquímica y Calorimetría (Tema V)": {
        "unidad": "V. Termoquímica",
        "teoria": "La entalpía (H) es función de estado y equivale al calor intercambiado a presión constante (ΔH = qp). Ley de Hess: ΔH total es independiente de los pasos intermedios.",
        "formulas": [
            r"\Delta E = q + w \quad ; \quad w = -P\Delta V = -\Delta n R T",
            r"\Delta H = \Delta E + \Delta n R T \quad ; \quad q_{\text{rx}} = -C_{\text{cal}}\Delta T"
        ],
        "trampa": "Un sistema NO 'contiene calor', tiene energía interna. En Δn solo se cuentan los moles de GASES (productos menos reactivos). Usar R = 8,314 J/(mol·K) para energía.",
        "ejercicio": "**Calor sensible:** Calentar 156 g de Si (Ce = 0,702 J/g°C) de 25 °C a 37,5 °C: q = 156 × 0,702 × 12,5 = 1368,9 J."
    },
    "Cinética y Equilibrio Químico (Tema VI)": {
        "unidad": "VI. Cinética y Equilibrio",
        "teoria": "La velocidad de reacción depende de temperatura, concentración, naturaleza, superficie y catalizadores. En el equilibrio químico dinámico, v_directa = v_inversa.",
        "formulas": [
            r"v = k[A]^m[B]^n \quad ; \quad \ln\left(\frac{k_2}{k_1}\right) = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)",
            r"K_p = K_c(RT)^{\Delta n}"
        ],
        "trampa": "Los órdenes de reacción (m, n) se hallan experimentalmente, NO son los coeficientes estequiométricos. Sólidos y líquidos puros no entran en Kc ni Kp.",
        "ejercicio": "**Relación Kp-Kc:** Para N2(g) + 3 H2(g) ⇌ 2 NH3(g), Δn = 2 - 4 = -2. Si Kc = 0,286 a 773 K → Kp = 0,286 × (0,082 × 773)^(-2) = 7,1e-5."
    },
    "Equilibrio Ácido-Base y Buffers (Tema VII)": {
        "unidad": "VII. Equilibrio Iónico",
        "teoria": "Ácidos/bases débiles se ionizan parcialmente (Ka, Kb). Un buffer (ácido débil + su sal, o base débil + su sal) amortigua cambios de pH ante pequeños agregados.",
        "formulas": [
            r"\text{pH} = -\log[\text{H}_3\text{O}^+] \quad ; \quad K_a \cdot K_b = K_w = 1,0 \times 10^{-14}",
            r"\text{pH} = \text{p}K_a + \log\left(\frac{C_s}{C_a}\right)"
        ],
        "trampa": "En ácidos débiles, verificar siempre el criterio de aproximación α = x/Ca < 5%; si es mayor o igual, resolver la ecuación cuadrática. En buffers: sal arriba, ácido abajo.",
        "ejercicio": "**Buffer acético:** 0,100 M CH3COOH (pKa = 4,745) y 0,100 M CH3COONa. pH = 4,745 + log(0,100/0,100) = 4,74."
    },
    "Celdas Galvánicas, Nernst y Faraday (Tema VIII)": {
        "unidad": "VIII. Electroquímica",
        "teoria": "En toda celda: Ánodo = Oxidación, Cátodo = Reducción. En pilas (espontáneas, ΔE > 0) el ánodo es (-); en cubas electrolíticas (forzadas, ΔE < 0) el ánodo es (+).",
        "formulas": [
            r"\Delta E^\circ = E^\circ_{\text{cátodo}} - E^\circ_{\text{ánodo}} \quad ; \quad \Delta E = \Delta E^\circ - \frac{0,059}{n}\log Q",
            r"m = \frac{M \cdot I \cdot t}{n_{e^-} \cdot F} \quad (F = 96500\text{ C/mol})"
        ],
        "trampa": "Al multiplicar una semirreacción para igualar electrones, E° NO se multiplica (es propiedad intensiva). En Faraday, convertir siempre el tiempo a segundos.",
        "ejercicio": "**Pila de Daniell:** Zn|Zn2+(1M)||Cu2+(1M)|Cu. ΔE° = E°(Cu) - E°(Zn) = 0,337 - (-0,763) = 1,100 V (espontánea)."
    }
}
