# Especificación de las escenas de Manim · Defensa TT 2026-B039

Clips cortos que se insertan en las diapositivas de la presentación de una tesis sobre codificación cuántica de características de mamografías. El jurado no es especialista en computación cuántica: cada clip debe entenderse sin leer mucho texto.

## Reglas comunes (obligatorias)

1. **Manim Community Edition**, entorno ya instalado: `/opt/anaconda3/envs/manim/bin/manim` y `/opt/anaconda3/envs/manim/bin/python`. No instales nada ni crees otros entornos.
2. **Trabaja solo dentro de `Other/defensa/manim/`.** Escribe tus escenas en `escenas/<nombre>.py`. **No modifiques** `datos.py`, `estilo.py`, `preparar_datos.py`, `datos/` ni ningún archivo fuera de esta carpeta. No hagas `git add`, `git commit` ni ninguna otra operación de git.
3. **Ninguna cifra del trabajo se escribe a mano.** Toda cifra (conteos, AUC, medianas, umbrales, fracciones) sale de las funciones de `datos.py`. Importa con `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))` y luego `import datos, estilo`. Si necesitas una cifra que `datos.py` no da, **no la inventes**: déjala fuera y dilo en tu reporte final.
4. **Estilo:** llama a `estilo.configurar()` al inicio del archivo y usa solo los colores y fuentes de `estilo.py` (fondo crema, tinta azul marino, azul = clásico, naranja = C4, verde = C5, magenta solo para una cifra destacada). Texto con `Text(..., font=estilo.FUENTE)`; fórmulas con `MathTex` (LaTeX está instalado). Trazos finos y limpios, estilo plano, sin sombras ni degradados decorativos.
5. **Todo el texto visible en español**, poco y grande: etiquetas cortas, nunca párrafos. Tamaño mínimo legible en un proyector (no menos de unos 28 px de alto a 1080p).
6. **Ritmo:** el clip se reproduce de principio a fin con un clic mientras el expositor habla. Cada «momento» dura 2 a 4 s, con pausas (`self.wait`) entre momentos. Duración total entre 10 y 22 s.
7. **El último fotograma debe resumir el clip por sí solo** (se usa como imagen fija en el PDF): termina con todo lo importante visible y un `self.wait(2)`.
8. **Render:** desde `Other/defensa/manim/`:
   `/opt/anaconda3/envs/manim/bin/manim render --resolution 1920,1080 --frame_rate 30 --format mp4 --media_dir media escenas/<nombre>.py <Clase>`
   El MP4 debe ser H.264 y pesar menos de 20 MB.
9. **Evidencia para revisión**, en `revision/`:
   - `<nombre>_final.png`: el último fotograma (`ffmpeg -sseof -0.1 -i <mp4> -frames:v 1 revision/<nombre>_final.png -y`).
   - `<nombre>_t1.png` … `<nombre>_t4.png`: fotogramas al 20, 45, 70 y 90 % de la duración.
   - Copia el MP4 final a `clips/<nombre>.mp4`.
   - En tu reporte: duración (`ffprobe`), códec, tamaño en MB y la lista de funciones de `datos.py` que usaste para cada cifra visible.
10. **Sin título en el clip.** La diapositiva ya tiene su título; el clip solo lleva etiquetas.
11. **Nada se encima ni se sale de su caja.** Revisa cada fotograma de revision/ al 100 % de tamaño: si dos textos se tocan o un texto toca el borde de su recuadro, sepáralos, abrevia o reduce un poco la fuente (sin bajar de unos 26 px).
12. Si algo no se puede hacer como se pide, haz la versión más cercana y explícalo en el reporte. No te detengas a preguntar por detalles de diseño menores.

## Clips

### 1 · `mapa_trabajo` · El proceso general del trabajo
Un camino de izquierda a derecha con 7 estaciones. Un punto (una «lesión») recorre el camino y cada estación aparece cuando el punto llega:
1. **CBIS-DDSM:** `pipeline()['lesiones']` lesiones · `pipeline()['pacientes']` pacientes. Ícono: un rectángulo tipo mamografía.
2. **Recorte:** «región de interés a resolución original». Ícono: un rectángulo con un recuadro dentro.
3. **Características:** `pipeline()['caracteristicas']` «radiómicas» (forma, intensidad, textura). Ícono: tres barras pequeñas.
4. **Ángulos:** `pipeline()['seleccionadas']` «ángulos en [0, π]». Ícono: un arco con un ángulo marcado.
5. **5 representaciones:** cinco puntos etiquetados C1, C2, C3 (azules: `CLASICO`, `CLASICO_2`, `CLASICO_3`) y C4, C5 (`C4` naranja, `C5` verde).
6. Aquí el camino **se bifurca** en dos estaciones paralelas: **Separabilidad** (arriba) y **Clasificación** (abajo).
7. Los dos caminos se reúnen en **Comparación**.

Al final, una franja discreta bajo el camino: «masas y calcificaciones, por separado». Duración de unos 18 a 22 s.

**Además**, renderiza **7 imágenes fijas** del mismo camino en versión miniatura (recortadas al camino: el PNG final debe medir 1600×220 px, sin márgenes vacíos), para usarlas como «usted está aquí» al inicio de cada sección: `revision/mapa_mini_1.png` … `mapa_mini_7.png`, de 1600×220 px, **con fondo transparente** (`-t` y `--format png` con `-s`, o un `config.transparent = True`). En la imagen k, la estación k va resaltada en `TINTA` y las demás atenuadas en `LINEA`. Solo los nombres de las estaciones, sin cifras.

### 2 · `dos_lecturas` · Las dos formas de leer el estado (REVISADO)
Dato clave verificado: tras Hadamard y las fases ZZ, **las 4,096 probabilidades valen exactamente 1/4096**. Una tira de probabilidades sale plana y no enseña nada. **La información de la lesión está en las fases.** Usa `estado_lesion()['fase_a']` y `['fase_b']`, en (−π, π].
1. Una tira horizontal de 4,096 barras finas cuyo alto es la fase (eje de −π a π, con 0 al centro), con el rótulo «el estado de una lesión: 4,096 fases» y, debajo y pequeño, «todas con la misma probabilidad: la información está en las fases».
2. **Rama (a), «comparar los estados completos → kernel»:**
   - aparece una segunda tira (`fase_b`, «otra lesión»);
   - luego se convierten en **flechas**: cada componente es una flecha unitaria con ángulo `fase_a − fase_b`, y las 4,096 flechas se ponen una tras otra (punta con cola), como una caminata;
   - la caminata da vueltas y termina cerca de donde empezó;
   - se dibuja la flecha resultante, de la salida a la llegada, y aparece «parecido = |resultante|² / 4,096² = » con `lesion()['kernel_c4_con_otra']` redondeado a 4 decimales;
   - rótulo pequeño: «las fases apuntan a todos lados y se cancelan».
   Escala la caminata para que quepa en su recuadro; si 4,096 flechas son pesadas, dibuja la caminata como una sola polilínea de 4,097 vértices.
3. **Rama (b), «resumir en 12 números ⟨Zᵢ⟩ → MLP»:** la tira pasa por una caja «ansatz (θ fijo)» y se convierte en 12 barras verticales con `lesion()['z_c4']`. Usa una escala de −0.25 a 0.25, con esas marcas en el eje, para que las barras se vean.
4. Final: las dos ramas visibles a la vez, la (a) con su rótulo en `CLASICO` y la (b) en `C4`.

Duración de unos 18 a 22 s.

### 3 · `qubit_bloch` · El qubit como flecha en una esfera, y C4 frente a C5
Escena 3D (`ThreeDScene`) con la esfera de Bloch en trazo fino (ecuador y meridiano principales), los polos rotulados `|0⟩` arriba y `|1⟩` abajo, y el eje X.
1. La flecha apunta a `|0⟩`.
2. **Hadamard:** la flecha gira de forma **continua** con la rotación verdadera de H, un giro de π alrededor del eje (X+Z)/√2, hasta `|+⟩` en el ecuador. Rótulo: «Hadamard».
3. **C4, giro en Z:** la flecha gira alrededor de Z un ángulo 2·x, con x = `lesion()['x'][0]`, dejando una estela naranja (`C4`) sobre el ecuador. Rótulo: «C4: giro 2xᵢ en Z, se queda en el ecuador».
4. Vuelve a `|+⟩`.
5. **C5, giro en Y:** desde `|+⟩` la flecha gira alrededor de Y el mismo ángulo 2·x, dejando una estela verde (`C5`) que sale del ecuador. Rótulo: «C5: giro 2xᵢ en Y, sale del ecuador».
6. Final: las dos estelas visibles a la vez.

Cámara fija en un ángulo que deje ver bien el ecuador (por ejemplo `phi=65°`, `theta=-45°`). Los rótulos en 2D (`add_fixed_in_frame_mobjects`). Duración de unos 16 a 20 s.

### 4 · `concentracion` · La concentración del kernel, con datos reales
Dos mapas de calor de 40×40 lado a lado, con escala de color **lineal** de 0 (`FONDO`) a 1 (`TINTA`), la misma para los dos, y una barra de color pequeña.
- Izquierda, fijo: `kernel('RBF')`, rótulo «RBF clásico», mediana `mediana_kernel('RBF')` con 2 decimales.
- Derecha: el kernel C4, que **cambia** recorriendo `c_valores()` **en orden inverso**, de c = 0.02 a c = 1 (`kernel(f'C4_c{c}')`), con transiciones suaves entre matrices de unos 1.5 s cada una. Rótulos que se actualizan: «c = …» y «mediana = …» con `mediana_kernel(f'C4_c{c}')`, con 2 cifras significativas.
- Las filas y columnas 0–19 son benignas y 20–39 malignas: una línea fina divide los bloques y los ejes llevan «benignas» y «malignas».
- Final con c = 1: solo queda la diagonal. Texto: «c = 1: casi todos los pares se ven ortogonales».

Duración de unos 14 a 18 s.

### 5 · `x11_curva` · ¿Cuándo aparece la ventaja?
Ejes: X «α: fracción de etiquetas que siguen la geometría cuántica», de 0 a 1; Y «AUC-ROC», de 0.5 a 1.0. Datos: `x11()`.
1. Ejes y los dos puntos de α = 0, con el rótulo «diagnóstico real».
2. Las dos curvas se **trazan de izquierda a derecha a la vez** (`Create`): naranja (`C4`) «kernel cuántico proyectado», azul (`CLASICO`) «mejor clásico».
3. Al llegar al primer α con `quantum_wins == True`, aparece una línea vertical punteada «α* = …» (ese valor de la tabla) y se sombrea suavemente la zona a su derecha, con el rótulo «ventaja cuántica».
4. Rótulo «tarea diseñada» en α = 1.
5. Final: las curvas completas, la zona sombreada y una llave entre α = 0 y α*: «distancia del diagnóstico a la ventaja».

Duración de unos 14 a 18 s.

### 6 · `disparos` · Medir el kernel con 1,024 disparos
1. Una cuadrícula de 32×32 = 1,024 puntos grises (`LINEA`), rótulo «1,024 disparos».
2. Usa p = `disparos()['mass_C4']['mediana']`. Simula **10 rondas** de 1,024 disparos con `numpy.random.default_rng(seed)` para seed = 0…9 (Bernoulli con probabilidad p). En cada ronda se encienden en naranja los puntos que salieron «sí» (posiciones aleatorias con la misma semilla) y un contador muestra «sí: n de 1,024». Las primeras 3 rondas a ritmo lento (unos 2 s) y las demás rápido (unos 0.5 s).
3. A la derecha se va armando una fila con el conteo de cada ronda; las rondas con 0 se marcan «se lee 0».
4. Final: «valor real ≈ » p con 4 decimales y, debajo, «se leen exactamente 0: C4 » `disparos()['mass_C4']['lee_cero_1024']` en % sin decimales « · C5 » `disparos()['mass_C5']['lee_cero_1024']` en %, con el rótulo «de los pares, masas».

No elijas semillas para que salga un 0: usa exactamente 0…9 y muestra lo que salga. Duración de unos 14 a 18 s.

### 7 · `roc_umbral` · Cómo se lee una curva ROC (ronda 7)
Objetivo: que un jurado que no es del área entienda qué es una curva ROC y su área (AUC) antes de ver la diapositiva con las cinco curvas. Datos: `datos.roc_prueba('C1')` y `datos.roc_prueba('C4')`, las predicciones reales del MLP en las lesiones de prueba de masas. Las dos condiciones tienen las mismas lesiones en el mismo orden (el índice i es la misma lesión en las dos), así que se puede transformar punto a punto. Colores de clase: `estilo.BENIGNA` (triángulos) y `estilo.MALIGNA` (círculos); C1 en `estilo.CLASICO` y C4 en `estilo.C4`.

**Composición (1920×1080):**
- **Izquierda, unos 55 % del ancho: dos franjas horizontales**, «benignas · n» arriba y «malignas · n» abajo, con n = `n_benignas` y `n_malignas`. Cada lesión es un punto pequeño (triángulo o círculo, radio ~5–6 px) en x = su `prob`, sobre un eje común de 0 a 1 con el rótulo «probabilidad de maligno que da el MLP». Para que los puntos no se encimen, reparte cada uno verticalmente dentro de su franja con `numpy.random.default_rng(0)` (solo es acomodo visual; no cambia x).
- **Derecha, unos 40 % del ancho: ejes cuadrados de la curva ROC**, X «1 − especificidad» y Y «sensibilidad», ambos de 0 a 1 con marcas 0, 0.5 y 1, y la diagonal punteada en `TEXTO` con el rótulo «azar».

**Momentos:**
1. Aparecen las dos franjas con las puntuaciones de C1 y un rótulo «C1» en `CLASICO`. Aparecen los ejes ROC vacíos con la diagonal.
2. Aparece una **línea vertical «umbral»** en el extremo derecho de las franjas, con un rótulo corto: «a la derecha: se predice maligno».
3. **El umbral barre de derecha a izquierda** (de 1 a 0) en unos 5 s. Los puntos a la derecha del umbral se ven llenos y los de la izquierda atenuados (opacidad baja). En los ejes ROC un punto se mueve a (fpr, tpr) del umbral actual y deja un trazo en `CLASICO`. Calcula fpr y tpr **de los datos** en cada fotograma: con t el umbral, tpr = fracción de malignas con prob ≥ t y fpr = fracción de benignas con prob ≥ t. Dos contadores junto a los ejes se actualizan: «sensibilidad = …» y «1 − especificidad = …», con 2 decimales.
4. Al terminar el barrido, se sombrea suavemente (opacidad ~0.15, `CLASICO`) el área bajo la curva de C1 y aparece «AUC = » `roc_prueba('C1')['auc']` con 3 decimales, en `CLASICO`.
5. **Cambio a C4:** los puntos se desplazan a sus puntuaciones de C4 (transformación punto a punto, ~1.5 s) y el rótulo pasa a «C4» en `C4`. El umbral vuelve a la derecha y barre otra vez, más rápido (~3 s), trazando la curva de C4 en `C4`. Al terminar, «AUC = » `roc_prueba('C4')['auc']` con 3 decimales, en `C4`. La curva y el sombreado de C1 se quedan visibles.
6. **Final:** las dos curvas, la diagonal «azar», los dos AUC uno bajo el otro y, junto a la curva de C4, «más cerca del azar» en `C4`. Los contadores del paso 3 se ocultan. `self.wait(2)`.

**Verificación obligatoria** (incluye la salida en tu reporte): el punto final del trazo de cada curva debe ser (1, 1) y la curva trazada debe coincidir con `fpr`/`tpr` de `roc_prueba(...)`. Calcula en Python el área bajo tu curva trazada (`numpy.trapz` sobre los vértices que dibujaste) y compárala con `auc`: la diferencia debe ser menor que 0.005. Duración total de unos 18 a 22 s.

---

## Ronda 11 · Tres clips sobre la esfera de Bloch (datos reales del estado)

Objetivo: que el jurado, y el propio autor, **entiendan qué hacen el mapa de características, el entrelazamiento y las lecturas**. La calidad de la animación importa: movimientos suaves y continuos, pocos textos y grandes, colores consistentes. **Cada punto que se mueve sigue su trayectoria física real** de `datos.py`: no inventes caminos, giros "bonitos" ni posiciones intermedias.

**Reglas adicionales a las comunes:**
- **Duración.** Estos tres clips pueden durar de 20 a 30 s (excepción a la regla 6).
- **Datos.** Usa solo `datos.bloch_entrelazar(...)` y `datos.bloch_lectura()`. Lee primero sus *docstrings* completos en `datos.py`. Colores: `estilo.BENIGNA` y `estilo.MALIGNA` para las lesiones; `estilo.C4` y `estilo.C5` para los mapas; `estilo.TINTA` para la flecha destacada.
- **Esfera.** Reutiliza (copiando y adaptando) el dibujo de la esfera de `escenas/qubit_bloch.py`: ecuador en trazo medio, meridianos tenues, polos «|0⟩» arriba y «|1⟩» abajo. Ejes x, y, z finos con su rótulo. Escala: el vector de Bloch (vx, vy, vz) de longitud 1 cae sobre la superficie; las coordenadas del punto son `centro + R·(vx, vy, vz)`.
- **Movimiento a lo largo de una trayectoria real.** Para una trayectoria `T` de forma (n_lesiones, n_puntos, 3) y un parámetro continuo `s ∈ [0, n_puntos − 1]`:
  ```python
  def posicion(T, s):
      i = min(int(np.floor(s)), T.shape[1] - 2); f = s - i
      return (1 - f) * T[:, i] + f * T[:, i + 1]
  ```
  Anima `s` con `ValueTracker` y `always_redraw` o `add_updater`. Los puntos de 200 lesiones son `Dot` pequeños (radio ~0.04–0.05) proyectados con `self.camera.project_point`, o `Dot3D` si el rendimiento lo permite. Prefiere proyectar y dibujar en 2D (`add_fixed_in_frame_mobjects`) si el render 3D es lento.
- **Lupa.** Si amplías algo, el factor va visible en un rótulo («ampliado ×10») y el factor es el mismo para todo lo que se ve ampliado.
- **Evidencia.** Además de lo de la regla 9, el reporte debe incluir: (a) la lista de las funciones de `datos.py` que usaste para cada cifra y cada posición; (b) los fotogramas `revision/<nombre>_t1..t4.png` y `_final.png`.
- **Reporte final** en `revision/<nombre>_reporte.md`.

### 8 · `entrelazar` · El entrelazamiento lleva cada qubit al centro de la esfera (diapositiva 15)
Dos esferas de Bloch lado a lado, del mismo tamaño: izquierda **«C4 · giro en Z»** (rótulo en `C4`), derecha **«C5 · giro en Y»** (rótulo en `C5`). Datos: `T4 = datos.bloch_entrelazar('C4')`, `T5 = datos.bloch_entrelazar('C5')` (trayectorias `'continua'`, 111 puntos; el punto 0 es antes de entrelazar y cada acoplamiento ocupa 10 puntos).
1. **Antes de entrelazar** (~3 s). Aparecen las esferas y los 200 puntos en `continua[:, 0]` (todos sobre la superficie: en C4 sobre el ecuador, en C5 repartidos), coloreados por `etiquetas`. Una lesión destacada (`datos.bloch_lectura()['indice_a']`) lleva además una **flecha** en `TINTA` del centro a su punto, en las dos esferas. Rótulo inferior: «cada punto: el qubit 1 de una lesión · antes de entrelazar, longitud 1». Deja una copia muy tenue (opacidad ~0.12) de las posiciones iniciales como referencia, que se queda todo el clip.
2. **Entrelazar** (~15 s). `s` va de 0 a 110: los puntos y la flecha siguen sus trayectorias reales. Los tres primeros acoplamientos van lentos (~1.8 s cada uno) y los otros ocho más rápidos (~1.1 s cada uno), con aceleración suave. Arriba, al centro, un contador «acoplamientos ZZ del qubit 1: k / 11», con k = número de acoplamientos completos (`int(s // fracciones)`). Debajo de cada esfera, «longitud media: L», con L = `longitud_media[k]` a 2 decimales, actualizado en cada acoplamiento completo.
3. **Final** (~4 s). Bajo C4: «casi en el centro: el qubit, solo, ya no tiene dirección» (en `C4`). Bajo C5: «se queda lejos del centro» (en `C5`). Franja inferior: «Entrelazado con los otros 11 qubits, el estado de un qubit se vuelve casi completamente mezclado». `self.wait(2)`.

Cifras visibles: solo `longitud_media` (inicial 1.00 y las de cada paso) y el contador k. Cámara fija para las dos esferas, que deje ver bien el ecuador (como en `qubit_bloch`).

### 9 · `lectura_z` · La capa fija y la medición en Z (diapositiva 12)
Datos: `L = datos.bloch_lectura()`: `capa_continua` (200, 131, 3), `capa_compuertas`, `etiquetas`, `indice_a`, `z1_a`, `disparos`, `disparos_ceros`, `z1_estimado`, `z1_media_*`. Izquierda, una esfera grande (qubit 1); derecha, un panel con un **eje vertical z ampliado** de −0.4 a 0.4, con marcas en −0.4, −0.2, 0, 0.2 y 0.4 y el rótulo «⟨Z₁⟩ (escala ampliada)».
1. **Punto de partida** (~2 s). Los 200 puntos en `capa_continua[:, 0]`: forman una nube pequeña cerca del centro, porque es donde terminó el clip `entrelazar`. Rótulo: «tras el mapa de C4: casi en el centro».
2. **La capa de parámetros fijos** (~6 s). `s` de 0 a 130, siguiendo las trayectorias reales, con un rótulo que dice qué compuerta actúa sobre el qubit 1 según el tramo (tramo m = puntos 1 + 10·m … 10·(m + 1); `capa_compuertas[m]`, donde 'r' es un giro R_Y y 'cx' una CNOT):
   - tramo 0 (~1.5 s): «giro R_Y(θ₁)»; la nube gira sin cambiar de tamaño;
   - tramos 1–10, todos juntos (~1 s): «CNOT entre los otros qubits: el qubit 1 no se mueve». Comprueba que en estos tramos el movimiento es cero;
   - tramo 11 (~1.5 s): «CNOT con su vecino»; la nube cambia de forma;
   - tramo 12 (~1.5 s): «giro R_Y(θ₁₃)».
3. **Medir en Z = la sombra en el eje vertical** (~5 s). Desde cada punto, una línea punteada horizontal hasta el eje z de la esfera; los puntos se deslizan sobre ese eje y a la vez aparecen en el panel derecho como una tira de puntos sobre el eje ampliado, en z = coordenada z final (`capa_continua[:, -1, 2]`), con un pequeño desplazamiento horizontal aleatorio fijo (semilla 0) para que no se encimen. Separa benignas y malignas en dos columnas, una al lado de la otra. Marca la media de cada clase con un trazo corto (`z1_media_benignas`, `z1_media_malignas`). Rótulo: «los 12 números que recibe el clasificador salen así: uno por qubit». Rótulo pequeño: «las dos clases se enciman».
4. **En un procesador real: disparos** (~6 s). La esfera vuelve a mostrar solo la lesión destacada (`indice_a`) con su flecha. Uno tras otro, puntos pequeños salen del centro hacia el polo «|0⟩» o «|1⟩» según `disparos` (1 = |0⟩, 0 = |1⟩): los primeros ~40 uno por uno y el resto acelerando hasta los 1,024. Contadores «|0⟩: n₀» y «|1⟩: n₁» que terminan en `disparos_ceros` y `1024 − disparos_ceros`. Al final: «⟨Z₁⟩ ≈ » `z1_estimado` (3 decimales) y, debajo, «exacto: » `z1_a` (3 decimales). Rótulo: «cada medición colapsa el qubit a |0⟩ o |1⟩».
5. **Final.** El panel de la tira (paso 3) y los contadores (paso 4) visibles a la vez. `self.wait(2)`.

### 10 · `lectura_proyectada` · Qué compara el kernel proyectado (anexo)
Datos: `L = datos.bloch_lectura()`: `nube12` (200, 12, 3), `indice_a`, `indice_b`, `ra`, `rb`, `d2_qubit`, `d2_total`, `etiquetas`. Escena **2D**: doce esferas pequeñas dibujadas como círculos con su ecuador en elipse, en una cuadrícula de 2 × 6, rotuladas «q1» … «q12». Proyección ortográfica fija para todas: (vx, vy, vz) → (vy·0.9 − vx·0.45, vz·0.95 − vx·0.25) multiplicado por el radio del círculo.
1. **Los 12 qubits de las 200 lesiones** (~3 s). En cada esfera, los 200 puntos de `nube12[:, k]`, pequeños y semitransparentes. Casi todos quedan en un manchón en el centro. Rótulo: «mapa de C4: los 12 qubits de las 200 lesiones · casi todo en el centro».
2. **Dos lesiones, con lupa** (~4 s). La nube se atenúa (opacidad ~0.1). Se destacan la lesión A (benigna, `ra`) y la B (maligna, `rb`) en las 12 esferas, ampliadas **×10** (rótulo visible «ampliado ×10»), con un segmento entre A y B en cada esfera. Leyenda: «A · benigna» y «B · maligna».
3. **La distancia que usa el kernel proyectado** (~5 s). Los segmentos se convierten en 12 barritas cuyo alto es `d2_qubit[k]` (con su propia escala), que se apilan en una sola barra con la etiqueta «d² = Σ distancias² = » `d2_total` (3 decimales). Rótulo: «kernel proyectado: el parecido entre A y B depende de esta distancia».
4. **Contraste** (~3 s). Una tarjeta, en `CLASICO`: «el kernel de fidelidad compara los estados completos (4,096 fases), no estas flechas».
5. **Final:** las 12 esferas con A y B, la barra apilada y la tarjeta. `self.wait(2)`.

## Ronda 17 · `mapa_trabajo` con las fases de CRISP-DM (diapositiva 8)

El trabajo siguió la metodología **CRISP-DM**, y el clip del proceso no lo dice. Se añade al final de `MapaTrabajo` (en `escenas/mapa_trabajo.py`) un último momento que marca a qué fase de CRISP-DM pertenece cada estación. La correspondencia es **exactamente** la de la Tabla 8 del reporte (`Docs/capitulos/5_Metodologia/5.2_requerimientos.tex`, `tab:crisp_modulos`); no la cambies:

| Estación del clip | Fase CRISP-DM | Módulos |
|---|---|---|
| CBIS-DDSM | 2 · Comprensión de los datos | M1 |
| Recorte, Características, Ángulos | 3 · Preparación de los datos | M2, M3, M4 |
| 5 representaciones | 4 · Modelado | M5 |
| Clasificación | 4 · Modelado | M7 |
| Separabilidad | 5 · Evaluación | M6 |
| Comparación | 5 · Evaluación | M8 |
| (sin estación) | 1 · Comprensión del negocio: la pregunta de investigación | — |
| (sin estación) | 6 · Despliegue: reporte técnico e INDAUTOR | — |

Requisitos:
1. **Todo lo que ya hace el clip se queda igual** (camino, estaciones, íconos, cifras de `datos.pipeline()`, punto viajero, franja «masas y calcificaciones, por separado»). Solo se añade el momento CRISP-DM después de «Comparación», y se puede reacomodar un poco la franja o el camino si hace falta espacio.
2. **Marca de fase por estación.** Junto a cada estación (o grupo de estaciones), una etiqueta pequeña con el número y el nombre corto de la fase: «2 · Datos», «3 · Preparación», «4 · Modelado», «5 · Evaluación». Para Recorte, Características y Ángulos usa **una sola** llave o banda que abarque las tres, con «3 · Preparación de los datos». Las de la bifurcación van pegadas a su estación: «5 · Evaluación» junto a Separabilidad (arriba) y junto a Comparación; «4 · Modelado» junto a Clasificación (abajo) y junto a 5 representaciones.
3. **Leyenda arriba**, en una línea: «Metodología CRISP-DM» seguida de las seis fases numeradas: «1 Comprensión del negocio · 2 Comprensión de los datos · 3 Preparación de los datos · 4 Modelado · 5 Evaluación · 6 Despliegue». Las fases 1 y 6 no tienen estación: márcalas en `TEXTO` (gris) con una aclaración corta, «1 … (la pregunta)» y «6 … (reporte)», o un renglón aparte debajo de la leyenda: «1 y 6 quedan fuera del camino: la pregunta antes, el reporte después».
4. **Colores.** No uses azul, naranja ni verde para las fases: ya significan clásico, C4 y C5. Etiquetas en `TINTA` con fondo `TARJETA` y borde `LINEA`, número en un círculo `TINTA` con texto blanco. Nada de colores nuevos.
5. **Ritmo.** El momento CRISP-DM dura unos 3 a 4 s: primero la leyenda y después las marcas, de izquierda a derecha. Termina con `self.wait(2)`. Duración total del clip: 22 a 26 s.
6. **Último fotograma:** todo visible a la vez (camino, estaciones, detalles, marcas de fase, leyenda y franja), sin nada encimado ni tocando bordes; texto de al menos 26 px de alto a 1080p.
7. **No cambies** el nombre de la clase (`MapaTrabajo`) ni las escenas `MapaMini*`. Antes de sobrescribir, copia el clip actual a `revision/mapa_trabajo_v1.mp4`. El nuevo va a `clips/mapa_trabajo.mp4`, con evidencia en `revision/mapa_trabajo_final.png` y `revision/mapa_trabajo_t1.png` … `_t4.png` (regla 9).
