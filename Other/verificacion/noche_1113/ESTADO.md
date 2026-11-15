# Turno nocturno 13→14 nov 2026 · estado

ESTADO: COMPLETO

Última actividad: 14 nov, madrugada — TURNO COMPLETO. Ver RESUMEN_MANANA.md. Automatización desactivada.

## Qué pidió el autor (13 nov, noche)

- Aprobó los objetivos de `Other/verificacion/propuesta_objetivos.md`, sin cambios.
- **Adelantar todo durante la noche** para revisarlo el 14 nov. **Lo único que queda para el final es el brief de Claude Design** (`Other/defensa/brief_ronda11.md`): **no lo toques esta noche.**
- Fuente de las observaciones: `Other/verificacion/observaciones_yalja.md` (secciones A, B y C).
- Tabla y Figura: el autor eligió «Tabla» y «Figura», con mayúscula siempre que lleven número.

## Reglas del turno

- **Sin commits ni push.** El autor revisa mañana el diff completo.
- Lee primero `CLAUDE.md`. En los textos visibles del reporte se usan las comillas ``…'' y comas o paréntesis, no rayas (memoria `feedback_comillas_latex`).
- El autor pidió estos cambios, así que esta noche **sí se edita** `Docs/capitulos/` y `Docs/Technical_Report.tex`.
- Verifica cada cifra contra los CSV o la bitácora antes de escribirla. Las salidas de los workers Gemini son pistas: revísalas siempre (memoria `feedback_delegar_agentes`).
- Marca cada casilla en cuanto termines el paso y actualiza «Última actividad». También toca `heartbeat` (`touch Other/verificacion/noche_1113/heartbeat`): el precheck lo usa para saber si el coordinador sigue vivo.

## Workers Gemini (Orca, agente antigravity)

Instrucciones en `specs/` (las reglas comunes están en `specs/common.txt`). Cada worker, al terminar, escribe `salidas/REPORTE_<W>.md` y crea `salidas/DONE_<W>`. **Se detecta que terminó por ese archivo, no por el buzón**, así un coordinador nuevo puede retomarlo.

| W | Tarea | Dispatch | DONE | Revisado e integrado |
|---|---|---|---|---|
| W1 | X14: Cuadro 11 estandarizado y bootstrap de diferencias (B6, B8) | ctx_71971f4361a8 | [x] (coordinador) | [x] |
| W2 | X15: c calibrada (B5) | ctx_cc9c5a70a56e (W2b: ctx_9820229a08b3) | [x] | [x] |
| W3 | X13: métricas de circuitos y esfera de Bloch | ctx_8ab2cc0351a5 | [x] | [x] |
| W4 | Inventario del test y Holm (B7) | ctx_8e550bd2882b | [x] (coordinador) | [x] |
| W5 | Fuentes de la línea del tiempo CAD y de las métricas de circuitos | ctx_c4f9e07d850b | [x] | [x] |

Run de orquestación: run_2f49506f986a (lanzados el 13 nov, noche; modelo gemini-4-argon-high)

## Pasos del coordinador

### 1. Reporte: cambios que no dependen de los workers
- [x] 1a. Objetivos aprobados en `1_Panorama_General/1.4_objetivos.tex` y comentario de cabecera. Pregunta de investigación en `1.2_planteamiento.tex` con «con capa de parámetros fijos» (B1). Revisar «transformaciones cuánticas variacionales» en el resto del reporte. Actualizar D-041 en la bitácora.
- [x] 1b. Revisar los 14 archivos que citan los objetivos (lista en `propuesta_objetivos.md`) para que el texto siga cuadrando, sobre todo `7.2_objetivos.tex` y la columna OE de `5.2_requerimientos.tex`.
- [x] 1c. Formato global A1–A7: miles con coma; `\%` sin espacio; `es-nodecimaldot` en babel (en `Technical_Report.tex` y en `capitulos/comun/preambulo.tex`); referencias en orden de aparición (reordenar los `\bibitem` según el orden de `\citation` del `.aux`); Tabla y Figura; «máquina(s) de soporte vectorial». Recompilar.
- [x] 1d. Redacción puntual C1–C17.
- [x] 1e. Fondo sin cálculos: B2 (justificación del ansatz fijo en §3.2.5 y §3.3.3, citando el X8), B4 (la transformación no usa etiquetas, pero la selección F sí, en §3.3.3 y §5.6), y en §1.2 o §3.2.5 por qué el modelo se llama variacional aunque θ quede fijo.

### 2. Integrar a los workers (cuando exista su DONE)
Para cada uno: leer el REPORTE, comprobar que `*_verificaciones.csv` pasa entera, ver que `git status` no muestre nada fuera de sus salidas, y recalcular a mano una o dos cifras.
- [x] 2a. W1 → §5.8 (estandarización), §6.2 (Cuadro 11 en las dos variantes, IC de las diferencias en los Cuadros 10 y 11, y corregir «superaron… en todas las métricas»: la Fisher de C5 en masas ≈ C1). Hallazgo nuevo en la bitácora.
- [x] 2b. W2 → §5.8 (regla de c), §6.2 y las conclusiones (§7: se usó c = 1, y qué pasa con c*). Hallazgo nuevo.
- [x] 2c. W4 → §6.0: tabla de usos del test y decisión sobre la sensibilidad. Propuesta: mostrar el resultado de Holm y que el autor decida. Hallazgo nuevo.
- [x] 2d. W3 → §5.11 (experimentos complementarios) y §6.x: métricas de circuitos y figura de Bloch. Hallazgo nuevo. Bibitems de Sim et al. y Meyer-Wallach generados desde Crossref o arXiv (no los escribe el worker).
- [x] 2e. W5 → dejar `Other/defensa/fuentes_cad/linea_tiempo.md` verificado para el brief. Solo entra al reporte si el autor lo pide.

### 3. Artículo (`Docs/articulo/articulo.tex`)
- [x] Orden de autores/directores (Winfield antes que Yaljá), pregunta y «variacional», formato de números, cifras del cuadro de separabilidad si cambiaron, y una línea sobre c y la estandarización. Compilar.

### 4. Cierre
- [x] Compilar el reporte y el artículo sin errores; anotar los avisos nuevos.
- [x] `CLAUDE.md` (estado actual) y la memoria `project_revision_yalja.md` actualizados.
- [x] `RESUMEN_MANANA.md` en esta carpeta, para el autor: qué cambió, archivo por archivo; qué hay que decidir (lista corta); cifras nuevas y de dónde salen; qué falló.
- [x] Desactivar la automatización (`orca automations edit <id> --disabled --json`, id en `AUTOMATION`) y poner «ESTADO: COMPLETO».

## Cómo retomar (si eres una sesión nueva, despertada por la automatización)

1. `touch Other/verificacion/noche_1113/heartbeat`. Lee `CLAUDE.md`, este archivo y `Other/verificacion/observaciones_yalja.md`.
2. Mira qué workers terminaron: `ls Other/verificacion/noche_1113/salidas/`. Para los que siguen activos: `orca orchestration worker-list --json`. Si alguno se detuvo sin DONE, léelo con `orca orchestration worker-read --dispatch <id> --source auto`; si no puede seguir, reintenta su tarea con la misma instrucción (`orca orchestration worker-start --spec-file Other/verificacion/noche_1113/specs/W<n>.txt --worktree current --agent antigravity --model gemini-4-argon-high --task-title W<n>-retry --json`) y anota el nuevo dispatch.
3. Sigue con la primera casilla sin marcar. `git diff --stat` te dice qué partes del reporte ya se editaron; no repitas ediciones (busca el texto nuevo antes de aplicar un cambio).
4. Toca `heartbeat` después de cada paso. Si se acaba tu cuota, la siguiente ejecución de la automatización retoma desde aquí.
