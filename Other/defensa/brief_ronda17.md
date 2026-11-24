# Ronda 17 · «Defensa TT 2026-B039»: objetivo general sintetizado, CRISP-DM en el proceso y el OE de cada hallazgo

Tres cambios sobre el export de la ronda 16. Todo lo demás se queda igual: misma numeración (30 diapositivas principales y anexos «/ 136»), mismas cifras, imágenes y videos.

Las reglas de las rondas anteriores siguen vigentes:
- **No cambies el texto alternativo de ninguna imagen de video.** El de la diapositiva 8 debe seguir empezando con «Video del proceso: CBIS-DDSM, recorte, 67 características, 12 ángulos, cinco rep…». El clip se sustituye después del export.
- **No pongas nada en la franja superior derecha** (x de 1040 a 1800, y de 0 a 105) de las diapositivas 9 a 29 ni del Anexo 24: ahí va el mapa del proceso.

---

## 1 · Diapositiva 7 · Objetivos: objetivo general sintetizado

- **Recuadro «Objetivo general».** El texto pasa a ser, literal:
  «Analizar el efecto de transformaciones cuánticas con capa de parámetros fijos, sobre la separabilidad benigno/maligno de características radiómicas de mamografías del CBIS-DDSM, en comparación con representaciones clásicas construidas a partir del mismo vector de características, para determinar si las diferencias de separabilidad se reflejan en la clasificación de un mismo clasificador neuronal.»
- Ya no lleva *ZZFeatureMap* ni *PauliFeatureMap* en cursiva. Tamaño de letra, recuadro y los seis objetivos específicos, igual.
- **Notas.** Cambia solo la primera frase después del tiempo:
  - antes: «El objetivo general es analizar si estas dos transformaciones cambian la separabilidad y si ese cambio llega a la clasificación.»
  - ahora: «El objetivo general es analizar si las transformaciones cuánticas cambian la separabilidad y si ese cambio llega a la clasificación.»
  - Al final, dentro del corchete, añade: «En el reporte, el objetivo general nombra los dos mapas, ZZFeatureMap y PauliFeatureMap; aquí está sintetizado.»

## 2 · Diapositiva 8 · El proceso: CRISP-DM

- **Debajo del título**, una línea en 22 px, color `#505468`:
  «Metodología CRISP-DM: cada estación del proceso pertenece a una de sus fases»
- El video baja lo necesario para que no se encime; si hace falta, que mida un poco menos de alto, pero sigue centrado y en 16:9. Texto alternativo intacto.
- **Notas.** Después de «Este es el camino completo del trabajo.», añade:
  «Lo organicé con la metodología CRISP-DM. La base de datos es la comprensión de los datos; el recorte, las características y los ángulos son la preparación; las representaciones y el clasificador son el modelado; y la separabilidad y la comparación, la evaluación. La comprensión del negocio es la pregunta, y el despliegue, el reporte.»
  Al final, antes del corchete del video, añade: «[La tabla de fases y módulos está en el Anexo 120.]»

## 3 · Diapositiva 27 · Hallazgos: el objetivo que cubre cada uno

- En cada tarjeta, **a la derecha y centrada en vertical**, una etiqueta tipo píldora en 18 px seminegrita (fondo `#F3F4FB`, borde de 1 px `#DCDFEE`, texto `#00002E`):
  - tarjeta 1, «Con las etiquetas reales, codificar en un circuito no separó mejor las lesiones.»: **«OE-3»**;
  - tarjeta 2, «La información no se pierde al codificar, sino al leer 12 números.»: **«OE-4 · OE-5»**;
  - tarjeta 3, «La ventaja cuántica aparece cuando las etiquetas siguen la geometría del circuito.»: **«No aplica»**, con el texto en `#505468`.
- Que el texto de las tarjetas no choque con la etiqueta: si hace falta, estrecha un poco la columna de texto.
- **Notas.** Al final, añade: «[Objetivos: el hallazgo 1 responde al OE-3; el 2, al OE-4 y al OE-5; el 3 es un análisis exploratorio, fuera de los objetivos específicos.]»

## 4 · Comprobación final

- [ ] La diapositiva 7 tiene el objetivo general nuevo, literal, y la nota empieza «El objetivo general es analizar si las transformaciones cuánticas…».
- [ ] La diapositiva 8 tiene la línea de CRISP-DM bajo el título y el texto alternativo del video intacto.
- [ ] La diapositiva 27 tiene las etiquetas «OE-3», «OE-4 · OE-5» y «No aplica».
- [ ] Nada más cambió: 30 diapositivas principales y anexos «/ 136».
