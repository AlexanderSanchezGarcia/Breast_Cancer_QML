# Resumen del turno nocturno 13→14 nov · para revisar

**Nada está en commit.** Todo queda en el árbol de trabajo para que lo revises con `git diff`: 88 archivos modificados, más los nuevos. El reporte compila sin errores ni referencias indefinidas, y ya no tiene texto fuera del margen (220 páginas). El artículo compila en 5 páginas. **El brief de Claude Design no se tocó**: queda como último paso, como pediste.

**Aviso importante: se agotó la cuota de Gemini 4 Argon** y Antigravity dice que se restablece en unos 7 días. W1, W2b y W4 se detuvieron a medio trabajo; los terminé y verifiqué yo. Hasta el ~20 nov no hay workers Gemini para la presentación, incluidas las animaciones Manim.

---

## 1. Observaciones del Dr. Yaljá: todas atendidas

Las 33 observaciones están listadas en `Other/verificacion/observaciones_yalja.md`.

### Formato global (A1–A8)
| | Qué se hizo | Cómo |
|---|---|---|
| A1 Miles con coma | 103 en el texto y todas las tablas generadas | `Code/tools/formato_numeros.py`. Los dos generadores de tablas ya lo aplican solos |
| A2 % sin espacio | 86 en el texto y en las tablas | mismo script |
| A3 Punto decimal | La causa era que babel convertía «.» en «,» en modo matemático | opción `es-nodecimaldot` (en el reporte y en `capitulos/comun/preambulo.tex`) |
| A4 Referencias en orden de aparición | La primera cita es [1] y las 67 van en orden; las 13 sin citar quedan al final, comentadas | `Code/tools/ordenar_bibliografia.py` (también sirve para el artículo) |
| A5/A6 Tabla y Figura | «Tabla» en los títulos (`es-tabla`) y «Tabla~\ref» y «Figura~\ref» con mayúscula en el texto | script |
| A7 Máquina de soporte vectorial | 11 cambios | script |
| A8 Directores | Winfield primero (portada, hoja de resumen, disco y artículo) | a mano |
| C4 Margen | había 28 líneas fuera del margen; ahora 0 | `\_` permite cortar, `emergencystretch` y glosario con `enumitem` (preámbulo) |

### Redacción puntual (C1–C17)
Las 17 aplicadas tal como las escribió el director.

### Fondo (B1–B8)
| | Qué se hizo | Dónde |
|---|---|---|
| B1 «capa de parámetros fijos» | En la pregunta, el objetivo general, el resumen, el abstract, §1.1, §1.5, §6.8 y §7.1. Párrafo nuevo en §1.2 que explica por qué el título conserva «variacional» | §1.2 |
| B2 Justificación del ansatz fijo | Con θ fijo, medir Zᵢ tras W equivale a medir el observable W†ZᵢW: la capa elige una base de medición y no aprende. Se apoya en las razones de D-014 y en las cifras de X7 y X8 | §3.2.1, §3.2.5 (ecuación nueva) |
| B3 Objetivos | Los que aprobaste; tabla de síntesis de §6.8 alineada; D-041 pasa a Firme | §1.4, §6.8, bitácora |
| B4 Las etiquetas | La transformación no usa etiquetas, pero la selección F sí; como la entrada es común a las cinco condiciones, lo no supervisado es la transformación, no la cadena completa | §3.3.3, §5.6 |
| B5 c = 1 contra el RBF calibrado | Experimento **X15**, hallazgo **H-059** | §5.8, §7.3 |
| B6 Tabla 11 estandarizada | Experimento **X14**, hallazgo **H-061**, tabla nueva | §6.2 |
| B7 Usos del conjunto de prueba | Inventario y Holm, hallazgo **H-062**, tabla nueva | §6.0, §6.3 |
| B8 Intervalos de las diferencias | X14, **H-061**, dos tablas nuevas; frase de «todas las métricas» corregida | §5.8, §6.2 |

## 2. Resultados nuevos, verificados

Cada worker pasó sus verificaciones automáticas. Además, recalculé por mi cuenta al menos dos cifras de cada uno, con código independiente, y coincidieron.

- **X15 · escala c calibrada (H-059).**
  - La c* que iguala la mediana del kernel cuántico a la del RBF vale ≈ 0.018. La concentración desaparece, pero el kernel coincide con el de un mapa **sin el término xᵢxⱼ** (correlación de 0.99998).
  - El exceso de KTA cuántico queda cerca del RBF sin superarlo (0.044 contra 0.049 en masas y 0.145 contra 0.151 en calcificaciones). La g está en 2.2–2.3, lejos de √N ≈ 14.
  - En validación cruzada, los ⟨Zᵢ⟩ alcanzan a C1 sin superarlo: diferencias de −0.020 a +0.005, y ninguna ventaja aparente es significativa.
  - **La conclusión no depende de c = 1.**
- **X14 · intervalos y vectores estandarizados (H-061).**
  - **Calcificaciones:** C4 y C5 quedan significativamente por debajo de C1 en Davies-Bouldin y en KTA lineal.
  - **Masas:** solo el Davies-Bouldin de C5 es significativo; la Fisher de C5 (0.668) es igual a la de C1 (0.669), como señaló el director.
  - **Estandarizar** no cambia la conclusión.
  - **Error detectado y corregido:** el bootstrap con reemplazo que implementó el worker sesga las métricas de kernels concentrados, porque cada duplicado crea un par con similitud 1 (el IC no contenía la estimación puntual). Para los kernels lo reemplacé por diferencias pareadas en las 20 submuestras de X9: el exceso de KTA cuántico queda por debajo del RBF en 20 de 20. **La figura `Docs/Figures/X14_bootstrap_diferencias.png` tiene paneles de kernels con el método sesgado: no la uses.** El reporte no la incluye.
- **Uso del conjunto de prueba (H-062).**
  - Seis análisis del reporte lo usan, más X12, que está fuera del reporte.
  - **Holm:** con la familia del reporte (4 diferencias cuánticas frente a C1), las cuatro se mantienen. Si se suman las 8 de sensibilidad, **C5 − C1 en masas deja de ser significativa** (p = 0.092).
  - Con todas las comparaciones (222), Holm no se puede interpretar: con B = 2,000 el menor p ajustado posible es 0.11.
  - Ninguna diferencia a favor de lo cuántico es significativa.
  - Detalle en `salidas/REPORTE_W4.md`.
- **X13 · métricas de los circuitos (H-060).**
  - El mapa de C4 entrelaza casi al máximo: Meyer-Wallach de 0.965 y 0.976, de un máximo de 1.
  - Por eso cada qubit queda casi en el centro de la esfera de Bloch (|r| ≈ 0.05), lo que explica a la vez la concentración y la poca dispersión de los ⟨Zᵢ⟩ de C4.
  - En un chip heavy-hex, el circuito pasa de 143 a 294 CX.
  - La KL de Sim et al. no discrimina con 4,096 dimensiones; se dice y no se usa.
  - Figura de Bloch en §6.6. Referencias nuevas: Sim et al. (2019) y Meyer y Wallach (2002), con metadatos de Crossref comprobados.
- **Fuentes de la línea del tiempo CAD (W5).**
  - Hay 8 fichas nuevas y `Other/defensa/fuentes_cad/linea_tiempo.md`; todas sus citas pasan el verificador.
  - **Corregí un error que el verificador no detecta:** la fila de Azevedo decía CBIS-DDSM, y es BCDR.
  - Winsberg (1967) y Freer (2001) quedan solo con metadatos, porque son de acceso cerrado.

## 3. Lo que tienes que decidir o revisar

1. **Revisar los párrafos nuevos del reporte:**
   - §1.2: por qué «capa de parámetros fijos»;
   - §3.2.5: qué hace la capa con θ fijo;
   - §3.3.3 y §5.6: etiquetas;
   - §5.8: c* e inferencia;
   - §6.0: tabla de usos de la prueba (Tabla 11);
   - §6.2: inferencia, Tablas 15–17 y frase corregida;
   - §6.3: Holm con sensibilidad;
   - §6.6: X13 y figura de Bloch;
   - §7.3: c*.
2. **Sensibilidad del M7 (B7).** El texto actual la declara exploratoria y mantiene el M7 principal como confirmatorio. La otra opción del director es pasarla solo a validación cruzada. Tú decides.
3. **Validar en la bitácora** H-059 a H-062, todos marcados «pendiente de revisión».
4. **Nota de la p. 97.** La frase del medio es en parte ilegible («En la sección 6.1 se reconoce que [?] el diseño no resuelve el problema»). Conviene preguntarle a Yaljá.
5. **X12** sigue pendiente (no se tocó).
6. **Commit.** Cuando lo revises, dime si hago el commit. Sería sin coautoría, como pide tu regla.

## 4. Siguiente paso: el brief de Claude Design (ronda 11)

Material ya listo:
- **Agenda y orden de los directores:** ya están en `brief_ronda11.md`.
- **Objetivos aprobados:** para la diapositiva nueva de objetivos.
- **Línea del tiempo:** `Other/defensa/fuentes_cad/linea_tiempo.md`, con las fuentes verificadas.
- **Esfera de Bloch:** los datos están en `Code/results/X13_bloch_puntos.csv`. Conviene una versión simplificada para el deck: dos esferas, C4 y C5, de un qubit.
- **Mamografías de ejemplo:** `Docs/Figures/D4_sample_gallery.png`, `D5_roi_overlays.png` y `M2_preprocessing_examples.png`.
- **Ansatz:** `real_amplitudes(12, reps=1)`, con 12 RY, 11 CX en cadena (10→11 … 0→1) y 12 RY; 24 θ ~ U[0, 2π) con semilla 42; 143 CX en el circuito completo.
- **X8 y la tarjeta de preguntas:** por qué ZZ y Pauli-Y, por qué 12 qubits, métricas de circuitos, c*.
- **Navegación:** el botón de la agenda va en `insertar_videos.py`, después de exportar.
- **Anexos de tablas (87–122):** dicen «Cuadro». Hay que regenerarlos con `extraer_tablas.py` desde el PDF nuevo, que ya dice «Tabla», y ajustar las etiquetas «Cuadro C ·» de `insertar_videos.py`.

## 5. Archivos nuevos

- **Herramientas:** `Code/tools/formato_numeros.py`, `ordenar_bibliografia.py` e `inventario_test.py`.
- **Notebooks:** `Code/experiments/X13_Circuit_Metrics.ipynb`, `X14_Separability_Inference.ipynb` y `X15_Calibrated_Scale.ipynb`.
- **Resultados:** `Code/results/X13_*`, `X14_*`, `X15_*` y `uso_test_holm.csv`.
- **Figuras:** `Docs/Figures/X13_*`, `X14_*` (no usar) y `X15_*`.
- **Tablas:** `Docs/tablas/x14_*.tex`.
- **Fuentes:** fichas en `Docs/insumos/fichas/`, con sus PDF, textos y metadatos en `Docs/fuentes/`.
- **Datos:** `Data/processed/x15/`.
- **Turno:** los reportes de cada worker están en `Other/verificacion/noche_1113/salidas/`.
