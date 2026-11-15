# Ronda 12 · «Defensa TT 2026-B039»: línea del tiempo por etapas y dos animaciones nuevas en anexos

Cuatro cambios sobre el export de la ronda 11. Todo lo demás se queda igual.
1. **Diapositiva 4.** La línea del tiempo se sintetiza y se agrupa en **cinco etapas**.
2. **Diapositiva 15.** Solo cambia el texto alternativo de la imagen de las esferas, para que un script le superponga una animación.
3. **Dos anexos nuevos (133 y 134)**, con marcos vacíos para dos animaciones.
4. **Anexo 122 (Tabla 40)**: una parte más.

Las reglas de las rondas anteriores siguen vigentes. **No inventes ni redondees cifras:** todas salen de este documento. No cambies el texto alternativo de las imágenes de los videos existentes. Ninguna imagen nueva puede empezar con «Video», salvo la indicada en la diapositiva 15.

---

## 1 · Diapositiva 4 · De dónde viene el problema (rediseño)

- **Título:** «De dónde viene el problema: del CAD a la computación cuántica».
- **Etiqueta:** «01 · Contexto».
- **Composición.** Cinco columnas o bandas de izquierda a derecha, unidas por una flecha de tiempo. Cada etapa lleva:
  - un número grande (1–5) y su **nombre** en negritas;
  - su rango de años en gris;
  - **dos hitos como máximo**, de una línea cada uno, con la cita corta entre paréntesis.
- **Color.** De más tenue (etapa 1) a acento (etapa 5). La etapa 5 termina en un recuadro resaltado, «Este trabajo».

| Etapa | Nombre | Años | Hitos (texto exacto) |
|---|---|---|---|
| 1 | **Llegan los sistemas CAD** | 1967–2012 | «1967: primer análisis de mamografías por computadora (Winsberg et al.)» · «1998: la FDA aprueba el primer CAD comercial; en 2012, el 83% de los centros lo usa (Retson et al.)» |
| 2 | **La mamografía se vuelve digital** | 1998–2017 | «1998: el CAD digitaliza las placas con láser a 6k × 6k píxeles (Retson et al.)» · «2001: DDSM, 2,620 estudios públicos; 2017: su versión curada, CBIS-DDSM (Heath et al.; Lee et al.)» |
| 3 | **Llega el aprendizaje automático** | 1998–2012 | «1998: el primer CAD comercial ya usa un algoritmo de aprendizaje automático (Retson et al.)» · «2012: radiómica, más de 200 características cuantitativas por imagen para modelos como SVM (Lambin et al.; Mashekova et al.)» |
| 4 | **Llega el aprendizaje profundo** | 2012–2020 | «Desde 2012, las redes convolucionales ganan terreno en el análisis de mamografías (Abdelhafiz et al.)» · «2020: un sistema de IA reduce falsos positivos y negativos en el tamizaje (McKinney et al.)» |
| 5 | **Llega la computación cuántica** | 2019–2026 | «2019: kernels cuánticos (Havlíček et al.)» · «2022: primer modelo híbrido cuántico en mamografía, con el conjunto BCDR (Azevedo et al.)» |

- **Recuadro final** de la etapa 5, en el color de acento: **«Este trabajo (2026):** codificación cuántica de características radiómicas del CBIS-DDSM, con masas y calcificaciones por separado.»
- **Franja inferior**, en gris y en una línea: «El CAD clásico no mejoró la exactitud en la práctica clínica (Fenton et al., 2007; Lehman et al., 2015): de ahí la radiómica y el aprendizaje profundo.»
- **Pasos:** una etapa por clic (cinco pasos); la franja inferior aparece con la etapa 3.
- **Notas:** *Tiempo objetivo: 0:45.* «El problema tiene casi sesenta años y lo cuento en cinco etapas. Primero llegan los sistemas CAD: el primer análisis por computadora es de 1967, el primer sistema comercial se aprueba en 1998 y en 2012 ya lo usaba el 83% de los centros. Segundo, la mamografía se vuelve digital: aparecen bases públicas como el DDSM y, en 2017, su versión curada, el CBIS-DDSM, que es la que uso. Tercero, el aprendizaje automático: el sistema de 1998 ya usaba un algoritmo que aprende de ejemplos, y en 2012 la radiómica propuso medir cientos de características por imagen, que es lo que hago con PyRadiomics. Cuarto, el aprendizaje profundo, que gana terreno desde 2012. Y quinto, la computación cuántica, la más reciente. El antecedente directo en mamografía es Azevedo et al., y este trabajo retoma dos de sus propuestas de trabajo futuro. [Si preguntan por qué no bastó el CAD clásico: estudios de 2007 y 2015 mostraron que no mejoraba la exactitud.]»

## 2 · Diapositiva 15 · solo el texto alternativo

- La imagen de las dos esferas de Bloch se queda igual. **Cambia solo su texto alternativo**, que debe ser exactamente:
  «Video: el entrelazamiento lleva el qubit de cada lesión al centro de la esfera en C4 y lo deja lejos del centro en C5»
- El texto no debe contener las palabras «esfera de Bloch», «proceso», «disparos» ni «curva ROC».
- **Notas:** antes del corchete final, añade: «[Primer clic: la animación muestra cómo cada acoplamiento ZZ encoge la flecha. Si preguntan qué hace la capa fija sobre la esfera: Anexo 133. Si preguntan por el kernel proyectado: Anexo 134.]»

## 3 · Anexos nuevos

| N | Título | Contenido |
|---|---|---|
| **133** | La capa fija y la medición, sobre la esfera de Bloch | Un marco vacío a todo lo disponible: `<div data-img-path="lectura_z.png"></div>`. Debajo, una línea: «La capa de parámetros fijos mueve el estado del qubit; medir en Z toma su sombra en el eje vertical, y cada medición real lo colapsa a \|0⟩ o \|1⟩.» Notas: «[Animación con datos reales: 200 lesiones de masas y 1,024 disparos de una lesión. Primer clic: reproducir.]» |
| **134** | Qué compara el kernel proyectado | Un marco vacío a todo lo disponible: `<div data-img-path="lectura_proyectada.png"></div>`. Debajo, una línea: «El kernel proyectado compara, qubit por qubit, las flechas de dos lesiones; el kernel de fidelidad compara los estados completos.» Notas: «[Animación con datos reales. Primer clic: reproducir.]» |

- **Formato.** El de los anexos de figura: etiqueta «Anexo N», título y pie «Anexo N / 134».
- **Rótulos.** Todos los anexos pasan a «Anexo N / 134»; los números N no cambian.
- **Índice de anexos.** En «Fundamentos», añade «133 · La capa fija sobre la esfera de Bloch» y «134 · Qué compara el kernel proyectado».
- **Diapositiva 12, notas.** Al final del corchete, añade: «Si preguntan qué hace la capa sobre la esfera: Anexo 133.»

## 4 · Anexo 122 · Tabla 40 en siete partes

La tabla de decisiones del reporte creció con D-043 a D-045 y ahora necesita siete diapositivas.
- Las seis diapositivas actuales del Anexo 122, «Tabla 40 · Índice de decisiones de la bitácora (parte k de 6)», pasan a «(parte k de **7**)».
- Añade, inmediatamente después de la parte 6, una diapositiva igual a las demás: «Tabla 40 · Índice de decisiones de la bitácora (parte 7 de 7)», con su marco vacío y el mismo pie, «Anexo 122 / 134».
- El script llena las imágenes después de exportar. No cambies las demás tablas.

## 5 · Comprobación final

- [ ] La diapositiva 4 tiene cinco etapas, con los hitos exactos de la tabla, el recuadro «Este trabajo» y la franja inferior; cinco pasos.
- [ ] La imagen de la diapositiva 15 tiene exactamente el texto alternativo indicado, que empieza con «Video:».
- [ ] Anexos 133 y 134 con sus marcos vacíos (`data-img-path` = `lectura_z.png` y `lectura_proyectada.png`); todos los anexos dicen «/ 134»; el índice de anexos tiene las dos entradas nuevas.
- [ ] El Anexo 122 tiene siete partes, «(parte k de 7)».
- [ ] Nada más cambió: 31 diapositivas principales y los mismos textos y cifras de la ronda 11.
