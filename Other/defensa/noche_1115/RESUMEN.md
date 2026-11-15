# Resumen del turno 15→16 nov · presentación

**Lo único que tienes que hacer: pegar `Other/defensa/brief_ronda12.md` en Claude Design y exportar.** No necesita adjuntos. Después, conmigo: correr `insertar_videos.py` sobre el export nuevo y revisar.

## 1. Brief de la ronda 12 (listo para pegar)
- **Diapositiva 4** reagrupada en **cinco etapas**, como pediste:
  1. llegan los sistemas CAD (1967–2012);
  2. la mamografía se vuelve digital (1998–2017);
  3. llega el aprendizaje automático (1998–2012);
  4. llega el aprendizaje profundo (2012–2020);
  5. llega la computación cuántica (2019–2026), con «Este trabajo» resaltado.

  Cada etapa lleva dos hitos como máximo, uno por línea y con su cita corta; los cinco se presentan con un clic por etapa. Todo sale de fichas con su cita literal verificada: Retson 2023, Heath 2001, Lambin 2012, Mashekova 2025, Abdelhafiz 2019, McKinney 2020, Havlíček 2019 y Azevedo 2022. Fenton 2007 y Lehman 2015 quedan en la franja inferior: «el CAD clásico no mejoró la exactitud».
- **Diapositiva 15:** solo cambia el texto alternativo de la imagen, para que el script le superponga la animación `entrelazar`.
- **Anexos 133 y 134:** marcos para las animaciones `lectura_z` (la capa fija y la medición) y `lectura_proyectada` (el kernel proyectado).
- **Anexo 122:** la Tabla 40 pasa a 7 partes, porque creció con D-043 a D-045.

## 2. El export de la ronda 11 está bien
Tiene 187 diapositivas (31 principales, 3 índices y los anexos 1–132). Las cifras de las diapositivas nuevas coinciden con el brief, las 6 imágenes están incrustadas y no queda «Cuadro».

## 3. `insertar_videos.py` (lo que pediste para la ronda de preguntas)
Lo comprobé con capturas de Chrome sobre el deck.
- **La agenda es el índice:** cada uno de sus 6 bloques lleva a la primera diapositiva de su sección.
- **Botón de sección:** cada diapositiva principal lleva arriba a la izquierda un botón discreto («↩ 01 · Contexto») que regresa a la agenda. No se imprime en el PDF.
- **Saltos sin animación:** desde la agenda, un índice, «↩ Índice» o un número de anexo, la diapositiva aparece **ya completa, sin repetir las animaciones**. Técnicamente es un salto `#Nf` añadido al motor del deck, con su verificación.
- **Videos:** mete los tres clips nuevos.
- **Tablas:** acepta «Tabla N». Los recortes se regeneraron desde el PDF corregido, con 40 tablas y la numeración nueva.
- **Prueba:** `noche_1115/prueba_r11.html` es el deck actual con todo esto, para que pruebes la navegación. Pesa 53 MB y no va en commit.

## 4. Animaciones (datos reales, trayectorias físicas compuerta por compuerta)
| Clip | Dónde | Estado |
|---|---|---|
| `entrelazar` | diapositiva 15 | Aprobado. La nube de C4 se colapsa al centro (longitud 1.00 → 0.05) y la de C5 se queda en 0.69. |
| `lectura_z` | Anexo 133 | Aprobado tras dos correcciones. La capa fija mueve la nube, se ve la sombra en z (los 12 números del clasificador) y después los 1,024 disparos, que se apilan en los polos (520/504): ⟨Z₁⟩ ≈ 0.016 contra 0.009 exacto. |
| `lectura_proyectada` | Anexo 134 | Aprobado. Corregí una mezcla de escalas: la nube a escala real aparecía bajo el rótulo «ampliado ×10». |

**Para explicar:** cada punto es el qubit de una lesión. Al entrelazarse con los otros 11, su flecha se encoge, porque el qubit solo deja de tener una dirección definida. Medir en Z es tomar la sombra en el eje vertical, y cada medición real colapsa el qubit a |0⟩ o |1⟩.

## 5. Pendiente
- Pegar el brief 12, exportar y luego correr `insertar_videos.py` y revisarlo juntos.
- El guion (`guion_presentacion.md`) sigue con la numeración de 23 diapositivas; tú dijiste que ajustarías el discurso. Si quieres, lo renumero con los tiempos nuevos.
- Nada está en commit: ni los cambios del reporte (noche del 13) ni estos.
