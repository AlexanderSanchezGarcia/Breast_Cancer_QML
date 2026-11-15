# Observaciones del Dr. Yaljá sobre el reporte técnico

- **Fuente:** `~/Downloads/Technical_Report_correciones.pdf`, anotado a mano en el iPad (10 nov 2026).
- **Versión anotada:** es una compilación **anterior** del reporte, de 201 páginas; el 12 nov el PDF vigente tiene 215. Las páginas que se citan abajo son las del PDF anotado, y la columna «Archivo actual» ubica cada nota en `Docs/capitulos/` por el texto que tiene debajo.
- **Método:** se detectaron los trazos por color (morado: redacción y formato; rojo: fondo). Solo hay tinta en 34 páginas. Cada nota se leyó sobre la imagen de la página; las que van escritas en vertical se leyeron además con un recorte ampliado. Lo dudoso va marcado con [?].
- **Estado:** «vigente» quiere decir que el texto anotado sigue igual en el `.tex` actual (comprobado el 12 nov).

---

## A. Formato global (el director pide aplicarlo «en todo el documento»)

| # | Pág. | Nota (transcripción) | Situación actual | Propuesta |
|---|---|---|---|---|
| A1 | 18 | «En todo el documento usar separador de miles con coma» (señala «3,568») | Mezclado: el Abstract dice 3,568, pero el resto usa espacio fino (`670\,000`, `8\,451`, `3\,103`); la p. 93 tiene «1,566» y «3 103» en el mismo párrafo | Coma en todos los miles (`3{,}568`). Se puede hacer con un script y revisar a mano tablas y ecuaciones |
| A2 | 18 | «Unificar porcentaje 74% sin espacio para todo el documento» | Todo el reporte usa `74\,\%` | `74\%` en todo el reporte. ¿También en el deck, que usa «33 %»? |
| A3 | 42, 110, 117, 129 | «Unificar formato de números con punto decimal. No usar coma para números con fracciones. Revisar todo el documento.» En la p. 42: «¿Son 3 números enteros o [0.8, 1]?»; en la 129: «¿0.29?», «¿0.37?»; en la 110: «Unificar representación fraccionaria en todo el documento» | **Causa única:** `babel` en español convierte el punto en coma **dentro de modo matemático**. Por eso «0.669» sale con punto en el texto y «$|d| = 0.50$» sale «0,50». En la p. 129, «p > 0,29: 0.09 y −0,02» mezcla los dos formatos | Una línea en el preámbulo: `\usepackage[spanish,es-nodecimaldot]{babel}` (en `Technical_Report.tex` y en `capitulos/comun/preambulo.tex`). Después, revisar que no quede ninguna coma decimal escrita a mano |
| A4 | 19 | «Las referencias se enumeran consecutivamente y en orden de aparición en el texto. La primera referencia es [1]. Revisar todo el documento.» | La bibliografía es un `thebibliography` manual de 80 `\bibitem` y la primera cita del texto es [36] | Reordenar los `\bibitem` según la primera aparición, leyendo el orden de `\citation` del `.aux`, con un script. La numeración de las citas se recalcula sola |
| A5 | 46, 47, 89 | «¿Cuadro o tabla? Unificar para todo el documento» | `babel` pone «Cuadro N» en los títulos, pero el texto dice «la tabla 1» y la tabla larga «Tabla 4 – continuación» | Decidir una palabra. Si es «Tabla», con `\renewcommand\spanishtablename{Tabla}` (o la opción `es-tabla` de babel) se cambian todos los títulos. Revisar también «Cuadro» en el deck (anexos 87–122) |
| A6 | 49 | «¿Figura o figura? Unificar en todo el documento» | El título dice «Figura 3.1.1», el texto «(figura 3.1.1)» | Decidir el criterio (lo normal en español es minúscula en el texto y mayúscula en el título; el director parece pedir una sola forma). Confirmar con él |
| A7 | 74 | «Unificar para todo el documento: máquinas de soporte vectorial» | Hoy dice «máquina de vectores de soporte» en 2.1.1, 2.1.6, 3.5.4, 3.5.5, 5.1 y el glosario | Reemplazar en todo el documento, incluida la QSVM («máquina de soporte vectorial cuántica») |
| A8 | 1 | Flechas que intercambian a los directores en la portada | **Hecho el 12 nov** (portada, hoja de resumen y disco) | — |

## B. Observaciones de fondo (tinta roja)

| # | Pág. | Nota (transcripción) | Dónde está hoy | Qué implica |
|---|---|---|---|---|
| B1 | 24 | En el margen: «La parte variacional no se usa como transformación y lo que se mide es una capa de parámetros fijos». En la pregunta de investigación tacha «variacionales» y escribe «con capa de parámetros fijos» | `1_Panorama_General/1.2_planteamiento.tex` (pregunta); «transformaciones cuánticas variacionales» aparece también en 1.1 y 1.4 | Reformular la pregunta: «…las transformaciones cuánticas con capa de parámetros fijos implementadas mediante…». Revisar en todo el reporte el uso de «variacional» para C4/C5. El título del TT está registrado y no se toca; conviene explicar en 1.2 o en 3.2.5 por qué el modelo se llama variacional aunque θ quede fijo |
| B2 | 154 | «Falta una justificación del circuito variacional. En 3.2.1 se define el VQC, pero en la arquitectura B no se entrena y solo afecta a los embeddings.» | `8_Trabajo_Futuro/8.5` (la nota está al final); se refiere a 3.2.1 y 3.2.5 | Añadir en 3.2.5 o 3.3.3 un párrafo que justifique el *ansatz* fijo: su papel es rotar la base de medición para que las fases del ZZ se vuelvan visibles en ⟨Zᵢ⟩ (H-013); no se entrena para no meter supervisión (D-014). Citar el X8 como la versión entrenada. Mismo tema que B1 y que la pregunta de la presentación sobre el *ansatz* |
| B3 | 27 | «Revisar "cómo se redactan objetivos" y reescribirlos» | `1_Panorama_General/1.4_objetivos.tex` | En la presentación dijo que el último y el penúltimo siguen siendo válidos y que el general es demasiado largo. Reescribir el general y los OE-1 a OE-4; cambiar también donde se citan (5.2, 7.2, la tabla de requerimientos y el deck) |
| B4 | 97 | En el margen, junto a la justificación de k = 12: «El acoplamiento ZZ es la justificación de usar mapas entrelazados (5.7). En la sección 6.1 se reconoce que [?] el diseño no resuelve el problema. Se podría precisar que la transformación no usa etiquetas, pero las entradas sí (sec. 2.1.3).» | `5_Metodologia/5.6_M4_seleccion.tex` | La última frase es la importante: la transformación cuántica no ve las etiquetas, pero la selección con la F de ANOVA sí las usa. Hay que matizar en 3.3.3 y 5.6 que lo no supervisado es la transformación, no la cadena completa. La frase del medio está parcialmente ilegible; conviene preguntarle |
| B5 | 101 | Señala «el RBF»: «[El RBF] recibe un ancho de banda ajustado a los datos. Los kernels cuánticos se evalúan con c = 1, y esta condición implica menor separabilidad. Se puede incluir que c es calibrado con una regla equivalente y no supervisada, y en la conclusión mencionar que se usó c = 1.» | `5_Metodologia/5.8_M6_separabilidad.tex` | Señala una asimetría real: el RBF tiene γ por la heurística de la mediana y el cuántico tiene c = 1 fijo. Opciones: (a) añadir una c calibrada con una regla no supervisada equivalente, por ejemplo la c que iguala la mediana del kernel cuántico a la del RBF (el barrido D-029 ya da casi todo: con c = 0.02 la mediana es ~0.55); (b) como mínimo, declararlo en 5.8 y en las conclusiones. **Ojo:** con c pequeña el kernel pierde el término xᵢxⱼ (H-031), y eso también hay que decirlo |
| B6 | 102 | «El MLP recibe vectores estandarizados por coordenada. C4 tiene una desviación de 0.058 contra 0.90 en C1. DB y KTA lineal no son invariantes a ese reescalado por coordenada; solo Fisher lo es. Recalcular el cuadro 11 con vectores estandarizados.» | `5_Metodologia/5.8_M6_separabilidad.tex`; cuadro 11 en `6_Resultados/6.2_separabilidad.tex` | Es correcto: Davies-Bouldin y la KTA lineal no cambian con un reescalado **uniforme**, pero sí con uno **por coordenada**, y eso es lo que hace la estandarización del M7. Recalcular el cuadro 11 con los embeddings estandarizados con la media y la desviación del train (barato) y reportar las dos versiones o justificar la elegida |
| B7 | 109 | «Listar las evaluaciones sobre la prueba. Reportar los análisis de sensibilidad solo en validación cruzada, o incluirlos en la corrección por comparaciones múltiples.» | `6_Resultados/6.0_introduccion.tex` | Hacer una tabla con todas las veces que se usó el test (M7; reps = 2 y k = 8 de D-037; X4, X8, X10, X12…). Después, o se quitan del test las variantes de sensibilidad, o se incluyen en la corrección de Holm/Bonferroni. Lo decide el autor |
| B8 | 119 | Margen izquierdo: «Falta inferencia sobre las diferencias de separabilidad entre condiciones. Añadir intervalos bootstrap de las diferencias por métrica a los cuadros 10 y 11, o eliminar [?]…» (el final se corta). Margen derecho, subrayando «0.669 en C1 y C2» y «0.668 en C5»: «Son casi iguales. La separabilidad no aumentó; la redujo.» | `6_Resultados/6.2_separabilidad.tex` | (a) Calcular intervalos bootstrap, remuestreando las 200 lesiones, de las diferencias Cq − C1 en cada métrica de los cuadros 10 y 11. (b) Corregir la frase «las tres clásicas superaron a las cuánticas en todas las métricas»: en masas la Fisher de C5 (0.668) es prácticamente la de C1 (0.669). Decir que la separabilidad no aumentó en ninguna métrica |

## C. Redacción puntual (tinta morada)

Todas vigentes salvo donde se indica.

| # | Pág. | Corrección | Archivo actual |
|---|---|---|---|
| C1 | 38 | «por más que un margen» → «por más **de** un margen» | `2_Antecedentes/2.1.6_limites_ventaja.tex` |
| C2 | 54 | «dada su capacidad para enriquecer la expresividad» → «dado que enriquece la expresividad» | `3_Marco_Teorico/3.2.3_zzfeaturemap.tex` |
| C3 | 55 | Tacha «inalterada» en «preservando inalterada la estructura» | `3_Marco_Teorico/3.2.4_paulifeaturemap.tex:34` |
| C4 | 55 | Encierra `paulis=['Y',` al final del renglón: el código se sale del margen | `3_Marco_Teorico/3.2.4_paulifeaturemap.tex` (revisar *overfull hbox* en todo el documento) |
| C5 | 56 | Tacha «inalteradas» en «preservan inalteradas las magnitudes» | `3_Marco_Teorico/3.2.5_ansatz.tex` |
| C6 | 59 | «se calculan inversamente proporcionales» → «se calculan **de forma** inversamente proporcional» | `3_Marco_Teorico/3.3.2_ponderacion.tex` |
| C7 | 64 | «escalar de clasificadores» → «escalar **los** clasificadores» | `3_Marco_Teorico/3.4.2_geometric_difference.tex` |
| C8 | 68 | «Componentes Principales» → «componentes principales» (minúsculas) | `3_Marco_Teorico/3.4.5_fisher.tex` |
| C9 | 68 | Tacha «t-SNE» en «si la proyección t-SNE muestra» (redundante) | `3_Marco_Teorico/3.4.6_tsne.tex` |
| C10 | 69 | «El Área bajo la curva» → «El área…» (minúscula a media frase) | `3_Marco_Teorico/3.4.7_clasificacion.tex:57` |
| C11 | 70 | Tacha «predictivo» en «el desempeño predictivo alcanzado» | `3_Marco_Teorico/3.4.8_spearman.tex` |
| C12 | 76 | «Todos los procedimientos y figuras analíticas descritos en este capítulo fueron ejecutados en el cuaderno…» → «Los procedimientos se ejecutaron y las figuras se generaron en el cuaderno 1_EDA…» | `4_EDA/4.0_introduccion.tex` |
| C13 | 80 | «compartido entre ambas clases» → «aparece en ambas clases» | `4_EDA/4.3_variables_clinicas.tex` |
| C14 | 89 | RF-03: «Tratar de forma independiente masas y calcificaciones como subproblemas de clasificación independientes» → «Tratar masas y calcificaciones como subproblemas de clasificación independientes» | `5_Metodologia/5.2_requerimientos.tex` |
| C15 | 93 | «confirmó que la totalidad de las imágenes» → «confirmó que **todas** las imágenes» | `5_Metodologia/5.3_M1_lectura.tex` |
| C16 | 110 | «8 pares por encima de \|r\| > 0.95» → «8 pares **con** \|r\| > 0.95» | `6_Resultados/6.1_datos_caracteristicas.tex` |
| C17 | 113 | «alcanzable mediante» → «alcanzable**s** mediante» (concuerda con «98.0 % y 97.8 %») | `6_Resultados/6.1_datos_caracteristicas.tex` |

Marcas sin contenido: un punto suelto en la p. 60 («en cada época») y un trazo en la p. 47 que une «Cuadro 1» con la nota A5.

## Orden sugerido

1. **Formato global (A1–A7):** casi todo es mecánico. A3 se resuelve con una línea y A4 con un script; hay que recompilar y revisar.
2. **Redacción puntual (C1–C17):** media hora.
3. **Fondo sin cálculos nuevos (B1–B4):** son redacción, pero tocan la pregunta, los objetivos y el marco; las decide el autor.
4. **Fondo con cálculos nuevos (B5–B8):** cada uno es un experimento pequeño, con su entrada en la bitácora: c calibrada, cuadro 11 estandarizado, inventario del uso del test e intervalos bootstrap.
