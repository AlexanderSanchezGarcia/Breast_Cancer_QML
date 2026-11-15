import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import datos
import estilo

estilo.configurar()

import numpy as np
from scipy.interpolate import PchipInterpolator
from manim import (
    DEGREES,
    TAU,
    Arrow,
    Dot,
    Dot3D,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    ParametricFunction,
    Text,
    ThreeDScene,
    ValueTracker,
    VGroup,
)


def posicion(T, s):
    i = min(int(np.floor(s)), T.shape[1] - 2)
    f = s - i
    return (1.0 - f) * T[:, i] + f * T[:, i + 1]


class Entrelazar(ThreeDScene):
    def construct(self):
        # 1. Datos reales del trabajo
        t4_data = datos.bloch_entrelazar('C4')
        t5_data = datos.bloch_entrelazar('C5')
        lec_data = datos.bloch_lectura()

        T4 = t4_data['continua']  # (200, 111, 3)
        T5 = t5_data['continua']  # (200, 111, 3)
        etiquetas = t4_data['etiquetas']  # (200,)
        longitud_c4 = t4_data['longitud_media']  # 12 valores
        longitud_c5 = t5_data['longitud_media']  # 12 valores
        fracciones = t4_data['fracciones']  # 10
        indice_a = lec_data['indice_a']  # lesión destacada

        # 2. Configuración de cámara fija que deja ver bien el ecuador
        phi_cam = 65 * DEGREES
        theta_cam = -45 * DEGREES
        self.set_camera_orientation(phi=phi_cam, theta=theta_cam)
        self.camera.reset_rotation_matrix()

        # Vectores unitarios del plano de pantalla en coordenadas 3D del mundo
        u_right = np.array([-np.sin(theta_cam), np.cos(theta_cam), 0.0])
        u_up = np.array([
            -np.cos(phi_cam) * np.cos(theta_cam),
            -np.cos(phi_cam) * np.sin(theta_cam),
            np.sin(phi_cam),
        ])

        # Centros 3D de las dos esferas (lado a lado)
        cx_c4 = -3.60
        cx_c5 = 3.60
        cy_esferas = 0.10
        R = 1.95

        c3d_c4 = cx_c4 * u_right + cy_esferas * u_up
        c3d_c5 = cx_c5 * u_right + cy_esferas * u_up

        def proyeccion_2d(punto_3d):
            p = self.camera.project_point(np.array(punto_3d, dtype=float))
            return np.array([float(p[0]), float(p[1]), 0.0])

        p2d_c4_center = proyeccion_2d(c3d_c4)
        p2d_c5_center = proyeccion_2d(c3d_c5)

        # 3. Construcción de cada esfera de Bloch
        def construir_esfera(centro_3d, col_titulo, titulo_str):
            def pt(vx, vy, vz):
                return centro_3d + R * np.array([vx, vy, vz], dtype=float)

            ecuador = ParametricFunction(
                lambda t: pt(np.cos(t), np.sin(t), 0.0),
                t_range=[0, TAU, 0.04],
                color=estilo.TEXTO,
                stroke_width=2.5,
                stroke_opacity=0.68,
            )
            meridiano_xz = ParametricFunction(
                lambda t: pt(np.cos(t), 0.0, np.sin(t)),
                t_range=[0, TAU, 0.04],
                color=estilo.LINEA,
                stroke_width=1.8,
                stroke_opacity=0.88,
            )
            meridiano_yz = ParametricFunction(
                lambda t: pt(0.0, np.cos(t), np.sin(t)),
                t_range=[0, TAU, 0.04],
                color=estilo.LINEA,
                stroke_width=1.8,
                stroke_opacity=0.88,
            )

            eje_z = Line(pt(0, 0, -1.08), pt(0, 0, 1.08), color=estilo.TEXTO, stroke_width=1.8, stroke_opacity=0.55)
            eje_x = Line(pt(-1.08, 0, 0), pt(1.10, 0, 0), color=estilo.TINTA, stroke_width=2.4, stroke_opacity=0.80)
            eje_y = Line(pt(0, -1.06, 0), pt(0, 1.06, 0), color=estilo.TEXTO, stroke_width=1.6, stroke_opacity=0.50)

            punto_centro = Dot3D(point=centro_3d, radius=0.04, color=estilo.TEXTO)
            punto_polo_n = Dot3D(point=pt(0, 0, 1), radius=0.055, color=estilo.TINTA)
            punto_polo_s = Dot3D(point=pt(0, 0, -1), radius=0.055, color=estilo.TEXTO)

            mobs_3d = VGroup(
                meridiano_xz,
                meridiano_yz,
                ecuador,
                eje_z,
                eje_y,
                eje_x,
                punto_centro,
                punto_polo_n,
                punto_polo_s,
            )

            # Rótulos 2D fijos
            c_x = proyeccion_2d(centro_3d)[0]
            lbl_titulo = Text(
                titulo_str,
                font=estilo.FUENTE,
                color=col_titulo,
                font_size=25,
                weight="BOLD",
            ).move_to(np.array([c_x, 2.82, 0.0]))

            lbl_0 = MathTex(r"|0\rangle", color=estilo.TINTA, font_size=32)
            lbl_0.move_to(proyeccion_2d(pt(0, 0, 1.15)) + np.array([0.0, 0.14, 0.0]))

            lbl_1 = MathTex(r"|1\rangle", color=estilo.TINTA, font_size=32)
            lbl_1.move_to(proyeccion_2d(pt(0, 0, -1.15)) + np.array([0.0, -0.14, 0.0]))

            lbl_x = MathTex(r"x", color=estilo.TEXTO, font_size=22)
            lbl_x.move_to(proyeccion_2d(pt(1.16, 0, 0)) + np.array([0.14, -0.06, 0.0]))

            lbl_y = MathTex(r"y", color=estilo.TEXTO, font_size=22)
            lbl_y.move_to(proyeccion_2d(pt(0, 1.16, 0)) + np.array([0.14, 0.06, 0.0]))

            lbl_z = MathTex(r"z", color=estilo.TEXTO, font_size=22)
            lbl_z.move_to(proyeccion_2d(pt(0, 0, 1.15)) + np.array([0.28, 0.04, 0.0]))

            mobs_2d = VGroup(lbl_titulo, lbl_0, lbl_1, lbl_x, lbl_y, lbl_z)
            return mobs_3d, mobs_2d, pt

        esfera_c4_3d, esfera_c4_2d, pt_c4 = construir_esfera(c3d_c4, estilo.C4, "C4 · giro en Z")
        esfera_c5_3d, esfera_c5_2d, pt_c5 = construir_esfera(c3d_c5, estilo.C5, "C5 · giro en Y")

        # 4. Puntos de referencia iniciales (copia tenue opacidad 0.12 que se queda todo el clip)
        colores_puntos = [estilo.BENIGNA if y == 0 else estilo.MALIGNA for y in etiquetas]

        ref_dots_c4 = VGroup()
        for i in range(200):
            p2d = proyeccion_2d(pt_c4(*T4[i, 0]))
            ref_dots_c4.add(Dot(point=p2d, radius=0.045, color=colores_puntos[i], fill_opacity=0.12))

        ref_dots_c5 = VGroup()
        for i in range(200):
            p2d = proyeccion_2d(pt_c5(*T5[i, 0]))
            ref_dots_c5.add(Dot(point=p2d, radius=0.045, color=colores_puntos[i], fill_opacity=0.12))

        # 5. Puntos dinámicos (opacidad 0.85)
        dyn_dots_c4 = VGroup()
        for i in range(200):
            p2d = proyeccion_2d(pt_c4(*T4[i, 0]))
            dyn_dots_c4.add(Dot(point=p2d, radius=0.045, color=colores_puntos[i], fill_opacity=0.85))

        dyn_dots_c5 = VGroup()
        for i in range(200):
            p2d = proyeccion_2d(pt_c5(*T5[i, 0]))
            dyn_dots_c5.add(Dot(point=p2d, radius=0.045, color=colores_puntos[i], fill_opacity=0.85))

        # 6. Flechas para la lesión destacada (indice_a)
        dest_c4_init = proyeccion_2d(pt_c4(*T4[indice_a, 0]))
        flecha_c4 = Arrow(
            p2d_c4_center,
            dest_c4_init,
            buff=0.0,
            stroke_width=4.2,
            tip_length=0.16,
            max_tip_length_to_length_ratio=0.32,
            color=estilo.TINTA,
        )

        dest_c5_init = proyeccion_2d(pt_c5(*T5[indice_a, 0]))
        flecha_c5 = Arrow(
            p2d_c5_center,
            dest_c5_init,
            buff=0.0,
            stroke_width=4.2,
            tip_length=0.16,
            max_tip_length_to_length_ratio=0.32,
            color=estilo.TINTA,
        )

        # 7. Rótulos inferiores de momentos
        txt_momento1 = Text(
            "cada punto: el qubit 1 de una lesión · antes de entrelazar, longitud 1",
            font=estilo.FUENTE,
            font_size=20,
            color=estilo.TEXTO,
        ).move_to(np.array([0.0, -3.55, 0.0]))

        # Textos pregenerados para el contador superior y longitud media (k = 0..11)
        top_y = 3.42
        counter_texts = [
            Text(
                f"acoplamientos ZZ del qubit 1: {k} / 11",
                font=estilo.FUENTE,
                font_size=24,
                color=estilo.TINTA,
            ).move_to(np.array([0.0, top_y, 0.0]))
            for k in range(12)
        ]
        for t in counter_texts:
            t.set_opacity(0.0)

        lm_y = -2.40
        lm_c4_texts = [
            Text(
                f"longitud media: {longitud_c4[k]:.2f}",
                font=estilo.FUENTE,
                font_size=22,
                color=estilo.C4,
            ).move_to(np.array([cx_c4, lm_y, 0.0]))
            for k in range(12)
        ]
        for t in lm_c4_texts:
            t.set_opacity(0.0)

        lm_c5_texts = [
            Text(
                f"longitud media: {longitud_c5[k]:.2f}",
                font=estilo.FUENTE,
                font_size=22,
                color=estilo.C5,
            ).move_to(np.array([cx_c5, lm_y, 0.0]))
            for k in range(12)
        ]
        for t in lm_c5_texts:
            t.set_opacity(0.0)

        # Rótulos finales (Momento 3)
        sub_y = -2.98
        txt_final_c4 = Text(
            "casi en el centro:\nel qubit, solo, ya no tiene dirección",
            font=estilo.FUENTE,
            font_size=19,
            line_spacing=0.85,
            color=estilo.C4,
        ).move_to(np.array([cx_c4, sub_y, 0.0]))

        txt_final_c5 = Text(
            "se queda lejos del centro",
            font=estilo.FUENTE,
            font_size=19,
            color=estilo.C5,
        ).move_to(np.array([cx_c5, sub_y, 0.0]))

        txt_franja_final = Text(
            "Entrelazado con los otros 11 qubits, el estado de un qubit se vuelve casi completamente mezclado",
            font=estilo.FUENTE,
            font_size=19,
            color=estilo.TEXTO,
        ).move_to(np.array([0.0, -3.55, 0.0]))

        # 8. Tracker de s y actualización dinámica
        s_tracker = ValueTracker(0.0)
        state = {"k": 0}

        def actualizar_escena(mob):
            s = s_tracker.get_value()
            k = min(int(s // fracciones), 11)

            # Actualizar textos discretos si k cambió
            if k != state["k"]:
                counter_texts[state["k"]].set_opacity(0.0)
                lm_c4_texts[state["k"]].set_opacity(0.0)
                lm_c5_texts[state["k"]].set_opacity(0.0)

                counter_texts[k].set_opacity(1.0)
                lm_c4_texts[k].set_opacity(1.0)
                lm_c5_texts[k].set_opacity(1.0)
                state["k"] = k

            # Posiciones actuales de los 200 puntos
            pos_c4 = posicion(T4, s)
            pos_c5 = posicion(T5, s)

            # Actualizar puntos 2D proyectados
            for i in range(200):
                p2d_4 = proyeccion_2d(pt_c4(*pos_c4[i]))
                dyn_dots_c4[i].move_to(p2d_4)
                p2d_5 = proyeccion_2d(pt_c5(*pos_c5[i]))
                dyn_dots_c5[i].move_to(p2d_5)

            # Actualizar flechas de la lesión destacada
            dest_4 = proyeccion_2d(pt_c4(*pos_c4[indice_a]))
            flecha_c4.put_start_and_end_on(p2d_c4_center, dest_4)

            dest_5 = proyeccion_2d(pt_c5(*pos_c5[indice_a]))
            flecha_c5.put_start_and_end_on(p2d_c5_center, dest_5)

        dyn_group = VGroup(dyn_dots_c4, dyn_dots_c5, flecha_c4, flecha_c5)
        dyn_group.add_updater(actualizar_escena)

        # 9. Función de velocidad suave (PchipInterpolator)
        # Los 3 primeros acoplamientos a 1.8 s cada uno (5.4 s); los 8 siguientes a 1.1 s cada uno (8.8 s)
        t_total_entrelazar = 14.2
        t_hitos = [0.0, 1.8, 3.6, 5.4, 6.5, 7.6, 8.7, 9.8, 10.9, 12.0, 13.1, 14.2]
        s_hitos = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110]
        interpolador_tiempo = PchipInterpolator(t_hitos, s_hitos)

        def ritmo_suave(alpha):
            t = alpha * t_total_entrelazar
            return float(interpolador_tiempo(t) / 110.0)

        # =========================================================================
        # EJECUCIÓN DE MOMENTOS
        # =========================================================================

        # Momento 1: Antes de entrelazar (~3 s)
        # Aparecen esferas, puntos de referencia, puntos iniciales y flecha
        self.add(esfera_c4_3d, esfera_c5_3d)
        self.add_fixed_in_frame_mobjects(
            esfera_c4_2d,
            esfera_c5_2d,
            ref_dots_c4,
            ref_dots_c5,
            dyn_group,
            txt_momento1,
            *counter_texts,
            *lm_c4_texts,
            *lm_c5_texts,
        )

        self.play(
            FadeIn(esfera_c4_2d),
            FadeIn(esfera_c5_2d),
            FadeIn(ref_dots_c4),
            FadeIn(ref_dots_c5),
            FadeIn(dyn_dots_c4),
            FadeIn(dyn_dots_c5),
            FadeIn(flecha_c4),
            FadeIn(flecha_c5),
            FadeIn(txt_momento1),
            run_time=1.2,
        )
        self.wait(1.8)

        # Momento 2: Entrelazar (~15 s)
        # Se encienden el contador y las longitudes medias en k=0
        counter_texts[0].set_opacity(1.0)
        lm_c4_texts[0].set_opacity(1.0)
        lm_c5_texts[0].set_opacity(1.0)

        self.play(
            FadeOut(txt_momento1),
            FadeIn(counter_texts[0]),
            FadeIn(lm_c4_texts[0]),
            FadeIn(lm_c5_texts[0]),
            run_time=0.5,
        )

        self.play(
            s_tracker.animate.set_value(110.0),
            run_time=t_total_entrelazar,
            rate_func=ritmo_suave,
        )
        self.wait(0.3)

        # Momento 3: Final (~4 s)
        self.add_fixed_in_frame_mobjects(txt_final_c4, txt_final_c5, txt_franja_final)
        self.play(
            FadeIn(txt_final_c4),
            FadeIn(txt_final_c5),
            FadeIn(txt_franja_final),
            run_time=0.8,
        )
        self.wait(2.0)
