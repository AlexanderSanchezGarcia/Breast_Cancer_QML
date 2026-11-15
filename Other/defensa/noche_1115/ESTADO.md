# Turno nocturno 15→16 nov 2026 · presentación (ronda 12) · estado

ESTADO: COMPLETO

Última actividad: 15 nov — TURNO COMPLETO. Ver RESUMEN.md. Automatización desactivada.

## Qué pidió el autor
- Exportó la ronda 11: `~/Downloads/Defensa TT 2026-B039.html` (15 nov, 00:50).
- **Diapositiva 4 (línea del tiempo): sintetizarla y agruparla por etapas**: (1) cuándo entraron los sistemas CAD; (2) cómo entraron las mamografías digitales y las bases de datos; (3) cuándo llegó el aprendizaje automático (ML); (4) cuándo el aprendizaje profundo (DL); (5) cuándo la computación cuántica (QC). Solo con fuentes verificadas (`Other/defensa/fuentes_cad/linea_tiempo.md` y la bibliografía del reporte).
- **Dejar todo listo para que el autor solo pegue el brief de la ronda 12 en Claude Design** por la mañana.
- Sin commits ni push.

## Pasos
- [x] 1. Revisar el export de la ronda 11 contra `brief_ronda11.md`: estructura (31 + 3 + anexos), cifras de las diapositivas nuevas, «Cuadro» → «Tabla», agenda y enlaces, esquina libre, directores. Anotar lo que falle.
- [x] 2. Escribir `Other/defensa/brief_ronda12.md`: diapositiva 4 agrupada en 5 etapas y las correcciones del paso 1.
- [x] 3. Revisar los 3 clips de Manim (`entrelazar`, `lectura_z`, `lectura_proyectada`; workers Gemini 3.8 Flash, run run_2f49506f986a, dispatches ctx_d72df8d9b197, ctx_87fd2426ae50, ctx_c2b2d2edcf7a): fotogramas, ninguna cifra a mano (AST), posiciones desde `datos.py`. Corregir o pedir correcciones.
- [x] 4. `insertar_videos.py`: (a) llenar los marcos de las imágenes de la parte principal desde `figuras_principales/`; (b) meter los clips nuevos (`lectura_z` en la 12, `entrelazar` en la 15, `lectura_proyectada` en un anexo); (c) botón «sección ↩ agenda» arriba a la izquierda; (d) al saltar a una diapositiva por enlace o índice, mostrarla completa sin repetir la animación; (e) aceptar «Tabla N ·» además de «Cuadro N ·».
- [x] 5. Regenerar los recortes de las tablas (`extraer_tablas.py`, `partir_cuadros.py`) desde el PDF nuevo, que ya dice «Tabla» y tiene la numeración nueva.
- [x] 6. Probar `insertar_videos.py` sobre el export de la ronda 11 y dejar un HTML de prueba en `noche_1115/`.
- [x] 7. `RESUMEN.md` para el autor; desactivar la automatización; «ESTADO: COMPLETO».

## Cómo retomar (si eres una sesión nueva, despertada por la automatización)
1. `touch Other/defensa/noche_1115/heartbeat`. Lee `CLAUDE.md`, la memoria del proyecto (`project_defensa_deck`, `project_manim_animaciones`), este archivo y `Other/defensa/brief_ronda11.md`.
2. Sigue con la primera casilla sin marcar. Workers de Manim: `orca orchestration worker-list --run run_2f49506f986a --json`; sus salidas están en `Other/defensa/manim/clips/` y `revision/`.
3. Toca `heartbeat` y actualiza este archivo después de cada paso. **No pegues nada en Claude Design ni hagas commits.**
