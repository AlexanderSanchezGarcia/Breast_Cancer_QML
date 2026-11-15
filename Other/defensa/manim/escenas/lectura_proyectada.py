import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import datos
import estilo

estilo.configurar()

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    TAU,
    Brace,
    Circle,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    ParametricFunction,
    Rectangle,
    ReplacementTransform,
    RoundedRectangle,
    Scene,
    Text,
    Transform,
    VGroup,
)


class LecturaProyectada(Scene):
    def construct(self):
        # 1. Cargar datos reales de datos.py (ninguna cifra escrita a mano)
        L = datos.bloch_lectura()
        nube12 = L['nube12']            # (200, 12, 3)
        ra = L['ra']                    # (12, 3)
        rb = L['rb']                    # (12, 3)
        d2_qubit = L['d2_qubit']        # (12,)
        d2_total = float(L['d2_total']) # flotante: 0.010157987863355752
        etiquetas = L['etiquetas']      # (200,)

        # 2. Proyección ortográfica fija para todas las esferas (según ESPEC.md):
        # (vx, vy, vz) -> (vy * 0.9 - vx * 0.45, vz * 0.95 - vx * 0.25) * R
        def proj(v):
            vx, vy, vz = v
            px = vy * 0.9 - vx * 0.45
            py = vz * 0.95 - vx * 0.25
            return np.array([px, py, 0.0])

        # 3. Geometría de la cuadrícula de 2 x 6 esferas
        R = 0.58
        cols_x = np.linspace(-5.0, 5.0, 6)
        rows_y = [2.15, 0.50]

        centros = []
        for k in range(12):
            r = 0 if k < 6 else 1
            c = k % 6
            centros.append(np.array([cols_x[c], rows_y[r], 0.0]))

        # --- Construcción de las 12 esferas de Bloch 2D ---
        esferas_grupo = VGroup()
        for k in range(12):
            c_k = centros[k]
            circulo = Circle(
                radius=R,
                color=estilo.LINEA,
                stroke_width=2.0,
                stroke_opacity=0.9,
            ).move_to(c_k)

            ecuador = ParametricFunction(
                lambda t, ck=c_k: ck + R * proj([np.cos(t), np.sin(t), 0.0]),
                t_range=[0, TAU, 0.05],
                color=estilo.LINEA,
                stroke_width=1.6,
                stroke_opacity=0.85,
            )

            punto_origen = Dot(
                point=c_k,
                radius=0.025,
                color=estilo.TEXTO,
                fill_opacity=0.45,
            )

            lbl_qk = Text(
                f"q{k+1}",
                font=estilo.FUENTE,
                font_size=20,
                color=estilo.TINTA,
                weight="BOLD",
            ).move_to(c_k + np.array([0.0, R + 0.17, 0.0]))

            esferas_grupo.add(VGroup(circulo, ecuador, punto_origen, lbl_qk))

        # --- Nube de las 200 lesiones en cada esfera (200 puntos x 12 esferas) ---
        nubes_por_esfera = []
        for k in range(12):
            c_k = centros[k]
            pts_k = []
            for i in range(200):
                p_3d = nube12[i, k]
                pos_2d = c_k + R * proj(p_3d)
                col = estilo.BENIGNA if etiquetas[i] == 0 else estilo.MALIGNA
                dot = Dot(
                    point=pos_2d,
                    radius=0.03,
                    color=col,
                    fill_opacity=0.35,
                    stroke_width=0,
                )
                pts_k.append(dot)
            nubes_por_esfera.append(VGroup(*pts_k))
        nube_total = VGroup(*nubes_por_esfera)

        # --- Rótulo superior en banner para cada momento ---
        caja_banner = RoundedRectangle(
            corner_radius=0.10,
            width=11.6,
            height=0.60,
            fill_color=estilo.TARJETA,
            fill_opacity=1.0,
            stroke_color=estilo.LINEA,
            stroke_width=1.6,
        ).move_to(np.array([0.0, 3.45, 0.0]))

        txt_banner_m1 = Text(
            "mapa de C4: los 12 qubits de las 200 lesiones · casi todo en el centro",
            font=estilo.FUENTE,
            font_size=22,
            color=estilo.TINTA,
            weight="BOLD",
        ).move_to(caja_banner.get_center())

        banner = VGroup(caja_banner, txt_banner_m1)

        # =====================================================================
        # MOMENTO 1: Los 12 qubits de las 200 lesiones (~3.5 s)
        # =====================================================================
        self.play(
            FadeIn(banner),
            FadeIn(esferas_grupo),
            FadeIn(nube_total),
            run_time=1.0,
        )
        self.wait(2.5)

        # =====================================================================
        # MOMENTO 2: Dos lesiones, con lupa (~4.0 s)
        # =====================================================================
        # Leyenda inferior centrada bajo las esferas
        dot_leg_a = Dot(radius=0.065, color=estilo.BENIGNA)
        txt_leg_a = Text("A · benigna", font=estilo.FUENTE, font_size=20, color=estilo.BENIGNA, weight="BOLD")
        item_leg_a = VGroup(dot_leg_a, txt_leg_a).arrange(RIGHT, buff=0.12)

        dot_leg_b = Dot(radius=0.065, color=estilo.MALIGNA)
        txt_leg_b = Text("B · maligna", font=estilo.FUENTE, font_size=20, color=estilo.MALIGNA, weight="BOLD")
        item_leg_b = VGroup(dot_leg_b, txt_leg_b).arrange(RIGHT, buff=0.12)

        caja_lupa = RoundedRectangle(
            corner_radius=0.08,
            width=1.9,
            height=0.45,
            fill_color=estilo.TARJETA,
            fill_opacity=1.0,
            stroke_color=estilo.LINEA,
            stroke_width=1.5,
        )
        txt_lupa = Text("ampliado ×10", font=estilo.FUENTE, font_size=19, color=estilo.TINTA, weight="BOLD").move_to(caja_lupa.get_center())
        badge_lupa = VGroup(caja_lupa, txt_lupa)

        leyenda = VGroup(item_leg_a, item_leg_b, badge_lupa).arrange(RIGHT, buff=0.55).move_to(np.array([0.0, -0.48, 0.0]))

        # Puntos destacados de las lesiones A y B ampliados x10, y segmentos
        dots_a_grupo = VGroup()
        dots_b_grupo = VGroup()
        segmentos_grupo = VGroup()

        for k in range(12):
            c_k = centros[k]
            pos_a = c_k + R * 10.0 * proj(ra[k])
            pos_b = c_k + R * 10.0 * proj(rb[k])

            dot_a = Dot(point=pos_a, radius=0.06, color=estilo.BENIGNA)
            dot_b = Dot(point=pos_b, radius=0.06, color=estilo.MALIGNA)
            seg = Line(pos_a, pos_b, color=estilo.C4, stroke_width=3.5)

            dots_a_grupo.add(dot_a)
            dots_b_grupo.add(dot_b)
            segmentos_grupo.add(seg)

        parejas_ab = VGroup(segmentos_grupo, dots_a_grupo, dots_b_grupo)

        self.play(
            nube_total.animate.set_opacity(0.0),   # la nube está a escala real: se quita al ampliar A y B ×10 (no mezclar escalas)
            FadeIn(leyenda),
            FadeIn(parejas_ab),
            run_time=1.2,
        )
        self.wait(2.8)

        # =====================================================================
        # MOMENTO 3: La distancia que usa el kernel proyectado (~6.0 s)
        # =====================================================================
        # Actualizar rótulo en el banner superior
        txt_banner_m3 = Text(
            "kernel proyectado: el parecido entre A y B depende de esta distancia",
            font=estilo.FUENTE,
            font_size=21,
            color=estilo.C4,
            weight="BOLD",
        ).move_to(caja_banner.get_center())

        # 3a. Los segmentos se convierten en 12 barritas en una fila inferior
        y_fila = -2.15
        x_fila = np.linspace(-5.2, 5.2, 12)
        ancho_b = 0.32
        escala_fila = 190.0

        barritas_fila = VGroup()
        etiquetas_fila = VGroup()

        for k in range(12):
            h_k = max(0.035, float(d2_qubit[k]) * escala_fila)
            rect = Rectangle(
                width=ancho_b,
                height=h_k,
                fill_color=estilo.C4,
                fill_opacity=0.92,
                stroke_color=estilo.TINTA,
                stroke_width=1.0,
            )
            rect.move_to(np.array([x_fila[k], y_fila + h_k / 2.0, 0.0]))
            barritas_fila.add(rect)

            lbl_qk_fila = Text(
                f"q{k+1}",
                font=estilo.FUENTE,
                font_size=16,
                color=estilo.TEXTO,
            ).move_to(np.array([x_fila[k], y_fila - 0.22, 0.0]))
            etiquetas_fila.add(lbl_qk_fila)

        linea_base_fila = Line(
            np.array([-5.6, y_fila, 0.0]),
            np.array([5.6, y_fila, 0.0]),
            color=estilo.LINEA,
            stroke_width=1.6,
        )

        fila_grupo = VGroup(linea_base_fila, etiquetas_fila)

        # Animación 3a: transición del rótulo y aparición de las 12 barritas
        self.play(
            Transform(txt_banner_m1, txt_banner_m3),
            FadeIn(fila_grupo),
            FadeIn(barritas_fila),
            run_time=1.2,
        )
        self.wait(1.5)

        # 3b. Se apilan en una sola barra vertical en el lado izquierdo
        x_stack = -5.05
        y_stack_base = -3.35
        w_stack = 0.72
        H_total = 2.40
        escala_stack = H_total / d2_total

        slices_stack = VGroup()
        current_y = y_stack_base

        for k in range(12):
            h_slice = float(d2_qubit[k]) * escala_stack
            slice_rect = Rectangle(
                width=w_stack,
                height=max(0.008, h_slice),
                fill_color=estilo.C4,
                fill_opacity=0.82 if k % 2 == 1 else 1.0,
                stroke_color=estilo.FONDO,
                stroke_width=1.0,
            )
            slice_rect.move_to(np.array([x_stack, current_y + h_slice / 2.0, 0.0]))
            current_y += h_slice
            slices_stack.add(slice_rect)

        # Rótulos interiores para los dos qubits dominantes
        # Qubit 8 (k=7) y Qubit 4 (k=3)
        k1, k2 = [int(k) for k in np.argsort(-np.asarray(d2_qubit))[:2]]   # los dos qubits que más aportan (datos.py)
        lbl_in_q8 = Text(f"q{k1 + 1}", font=estilo.FUENTE, font_size=17, color=estilo.FONDO, weight="BOLD").move_to(slices_stack[k1].get_center())
        lbl_in_q4 = Text(f"q{k2 + 1}", font=estilo.FUENTE, font_size=17, color=estilo.FONDO, weight="BOLD").move_to(slices_stack[k2].get_center())
        labels_stack_in = VGroup(lbl_in_q8, lbl_in_q4)

        # Llave y fórmula de la suma de distancias cuadradas
        llave_stack = Brace(slices_stack, direction=RIGHT, color=estilo.TINTA, buff=0.15)

        # Fórmula obligatoria: «d² = Σ distancias² = » d2_total (3 decimales)
        txt_formula = MathTex(
            r"d^2 = \sum \text{distancias}^2 = " + f"{d2_total:.3f}",
            color=estilo.TINTA,
            font_size=28,
        ).next_to(llave_stack, RIGHT, buff=0.22)

        # Indicadores de los qubits que más contribuyen (calculados de datos.py)
        pct_q8 = int(round(100.0 * float(d2_qubit[k1]) / d2_total))
        pct_q4 = int(round(100.0 * float(d2_qubit[k2]) / d2_total))
        txt_sub_formula = Text(
            f"dominan q{k1 + 1} ({pct_q8}%) y q{k2 + 1} ({pct_q4}%)",
            font=estilo.FUENTE,
            font_size=18,
            color=estilo.TEXTO,
        ).next_to(txt_formula, DOWN, buff=0.18, aligned_edge=LEFT)

        info_stack = VGroup(llave_stack, txt_formula, txt_sub_formula, labels_stack_in)

        # Animación 3b: las 12 barritas se apilan en la columna y aparece la etiqueta
        self.play(
            FadeOut(fila_grupo),
            ReplacementTransform(barritas_fila, slices_stack),
            run_time=1.4,
        )
        self.play(
            FadeIn(info_stack),
            run_time=0.8,
        )
        self.wait(1.5)

        # =====================================================================
        # MOMENTO 4: Contraste (~3.5 s)
        # =====================================================================
        # Tarjeta en CLASICO en el lado derecho
        caja_contraste = RoundedRectangle(
            corner_radius=0.14,
            width=5.8,
            height=2.30,
            fill_color=estilo.TARJETA,
            fill_opacity=1.0,
            stroke_color=estilo.CLASICO,
            stroke_width=2.4,
        ).move_to(np.array([3.30, -2.15, 0.0]))

        txt_contraste_tit = Text(
            "Contraste",
            font=estilo.FUENTE,
            font_size=22,
            color=estilo.CLASICO,
            weight="BOLD",
        ).move_to(caja_contraste.get_top() + np.array([0.0, -0.36, 0.0]))

        txt_contraste_cuerpo = Text(
            "el kernel de fidelidad compara los\nestados completos (4,096 fases),\nno estas flechas",
            font=estilo.FUENTE,
            font_size=21,
            color=estilo.CLASICO,
            line_spacing=0.88,
        ).move_to(caja_contraste.get_center() + np.array([0.0, -0.18, 0.0]))

        tarjeta_contraste = VGroup(caja_contraste, txt_contraste_tit, txt_contraste_cuerpo)

        self.play(
            FadeIn(tarjeta_contraste),
            run_time=1.0,
        )
        self.wait(2.5)

        # =====================================================================
        # MOMENTO 5: Final (~2.5 s)
        # =====================================================================
        # Todo visible: 12 esferas con A y B, leyenda, barra apilada y tarjeta
        self.wait(2.5)
