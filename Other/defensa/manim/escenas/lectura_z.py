import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import datos
import estilo

estilo.configurar()

import numpy as np
from manim import (
    DEGREES,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    TAU,
    UP,
    Create,
    DashedLine,
    Dot,
    Dot3D,
    FadeIn,
    FadeOut,
    Integer,
    Line,
    MathTex,
    ParametricFunction,
    RoundedRectangle,
    Text,
    ThreeDScene,
    UpdateFromAlphaFunc,
    VGroup,
    VMobject,
    ValueTracker,
    linear,
    smooth,
)


def posicion(T, s):
    """Interpolación lineal suave a lo largo de la trayectoria real T."""
    i = min(int(np.floor(s)), T.shape[1] - 2)
    f = s - i
    return (1.0 - f) * T[:, i] + f * T[:, i + 1]


class LecturaZ(ThreeDScene):
    def construct(self):
        # ---------------------------------------------------------
        # 1. Datos reales de la tesis (datos.py)
        # ---------------------------------------------------------
        L = datos.bloch_lectura()
        T = np.asarray(L['capa_continua'], dtype=float)  # (200, 131, 3)
        etiquetas = np.asarray(L['etiquetas'], dtype=int)  # (200,)
        idx_a = int(L['indice_a'])
        z1_a = float(L['z1_a'])
        z1_estimado = float(L['z1_estimado'])
        z1_med_ben = float(L['z1_media_benignas'])
        z1_med_mal = float(L['z1_media_malignas'])
        disparos = np.asarray(L['disparos'], dtype=int)  # (1024,)
        disparos_ceros = int(L['disparos_ceros'])  # 520
        disparos_unos = 1024 - disparos_ceros  # 504

        n_puntos = T.shape[0]  # 200

        # Rango dinámico del eje Z: R = ceil(10 * max|z|) / 10 (mínimo 0.4)
        zf = T[:, -1, 2]
        max_abs_z = float(np.max(np.abs(zf)))
        R_eje = max(0.4, math.ceil(10.0 * max_abs_z) / 10.0)  # 0.7

        # Semilla fija para el desplazamiento visual en el panel (semilla 0 según ESPEC.md)
        rng = np.random.default_rng(0)
        jitter_x = rng.uniform(-0.25, 0.25, size=n_puntos)

        # ---------------------------------------------------------
        # 2. Configuración de cámara y geometría de la esfera (3D)
        # ---------------------------------------------------------
        phi_cam = 65 * DEGREES
        theta_cam = -45 * DEGREES
        self.set_camera_orientation(phi=phi_cam, theta=theta_cam)
        self.camera.reset_rotation_matrix()

        u_right = np.array([-np.sin(theta_cam), np.cos(theta_cam), 0.0])
        u_up = np.array([
            -np.cos(phi_cam) * np.cos(theta_cam),
            -np.cos(phi_cam) * np.sin(theta_cam),
            np.sin(phi_cam),
        ])

        centro_3d = -4.05 * u_right + 0.05 * u_up
        R_esfera = 2.45

        def pt(vx, vy, vz):
            return centro_3d + R_esfera * np.array([vx, vy, vz], dtype=float)

        def proyeccion_2d(p3d):
            p = self.camera.project_point(np.asarray(p3d, dtype=float))
            return np.array([float(p[0]), float(p[1]), 0.0])

        p2d_centro = proyeccion_2d(centro_3d)

        # Elementos de la esfera de Bloch (3D)
        ecuador = ParametricFunction(
            lambda t: pt(np.cos(t), np.sin(t), 0.0),
            t_range=[0, TAU, 0.04],
            color=estilo.TEXTO,
            stroke_width=2.4,
            stroke_opacity=0.68,
        )
        meridiano_xz = ParametricFunction(
            lambda t: pt(np.cos(t), 0.0, np.sin(t)),
            t_range=[0, TAU, 0.04],
            color=estilo.LINEA,
            stroke_width=1.8,
            stroke_opacity=0.85,
        )
        meridiano_yz = ParametricFunction(
            lambda t: pt(0.0, np.cos(t), np.sin(t)),
            t_range=[0, TAU, 0.04],
            color=estilo.LINEA,
            stroke_width=1.8,
            stroke_opacity=0.85,
        )

        eje_z = Line(
            pt(0, 0, -1.14), pt(0, 0, 1.14),
            color=estilo.TEXTO, stroke_width=2.0, stroke_opacity=0.60
        )
        eje_x = Line(
            pt(-1.10, 0, 0), pt(1.14, 0, 0),
            color=estilo.TINTA, stroke_width=2.2, stroke_opacity=0.75
        )
        eje_y = Line(
            pt(0, -1.08, 0), pt(0, 1.08, 0),
            color=estilo.TEXTO, stroke_width=1.6, stroke_opacity=0.50
        )

        polo_n = Dot3D(point=pt(0, 0, 1), radius=0.065, color=estilo.TINTA)
        polo_s = Dot3D(point=pt(0, 0, -1), radius=0.065, color=estilo.TEXTO)
        punto_centro = Dot3D(point=centro_3d, radius=0.045, color=estilo.TEXTO)

        esfera_3d = VGroup(
            meridiano_xz, meridiano_yz, ecuador,
            eje_z, eje_y, eje_x,
            punto_centro, polo_n, polo_s
        )

        # Rótulos 2D fijos de los polos y del qubit
        p_polo_0 = proyeccion_2d(pt(0, 0, 1))
        p_polo_1 = proyeccion_2d(pt(0, 0, -1))

        lbl_0 = MathTex(r"|0\rangle", color=estilo.TINTA, font_size=38)
        lbl_0.move_to(proyeccion_2d(pt(0, 0, 1.25)) + np.array([0.0, 0.12, 0.0]))

        lbl_1 = MathTex(r"|1\rangle", color=estilo.TINTA, font_size=38)
        lbl_1.move_to(proyeccion_2d(pt(0, 0, -1.25)) + np.array([0.0, -0.12, 0.0]))

        lbl_qubit = Text("qubit 1", font=estilo.FUENTE, color=estilo.TEXTO, font_size=23, weight="BOLD")
        lbl_qubit.move_to(np.array([p2d_centro[0], -3.15, 0.0]))

        # Puntos 2D de las 200 lesiones en la esfera
        puntos_esfera = VGroup()
        for idx in range(n_puntos):
            col = estilo.MALIGNA if etiquetas[idx] == 1 else estilo.BENIGNA
            p2d = proyeccion_2d(centro_3d + R_esfera * T[idx, 0])
            puntos_esfera.add(Dot(point=p2d, radius=0.045, color=col, fill_opacity=0.75))

        # Lesión A destacada (punto más grande + rótulo "lesión A")
        p2d_a_ini = proyeccion_2d(centro_3d + R_esfera * T[idx_a, 0])
        dot_a = Dot(point=p2d_a_ini, radius=0.085, color=estilo.TINTA)
        lbl_lesion_a = Text("lesión A", font=estilo.FUENTE, color=estilo.TINTA, font_size=18, weight="BOLD")
        lbl_lesion_a.next_to(dot_a, DOWN, buff=0.12)
        lesion_a_grupo = VGroup(dot_a, lbl_lesion_a)

        # ---------------------------------------------------------
        # 3. Panel central: Eje vertical z ampliado de -R_eje a R_eje
        # ---------------------------------------------------------
        panel_x = 0.95
        panel_y = -0.20
        ancho_panel = 4.20
        alto_panel = 6.20

        caja_panel = RoundedRectangle(
            corner_radius=0.14,
            width=ancho_panel,
            height=alto_panel,
            fill_color=estilo.TARJETA,
            fill_opacity=1.0,
            stroke_color=estilo.LINEA,
            stroke_width=2.0,
        ).move_to(np.array([panel_x, panel_y, 0.0]))

        # Título del panel
        txt_panel_titulo = Text(
            "⟨Z₁⟩ (escala ampliada)",
            font=estilo.FUENTE,
            color=estilo.TINTA,
            font_size=22,
            weight="BOLD",
        ).move_to(np.array([panel_x, panel_y + 2.65, 0.0]))

        # Configuración del eje vertical
        x_eje = panel_x - 1.35  # -0.40
        y_cero = panel_y + 0.05  # -0.15
        escala_z = 2.9  # 2.9 * 0.7 = 2.03 unidades hacia arriba y abajo

        def coord_y_z(z_val):
            return y_cero + escala_z * z_val

        linea_eje = Line(
            np.array([x_eje, coord_y_z(-R_eje - 0.04), 0.0]),
            np.array([x_eje, coord_y_z(R_eje + 0.04), 0.0]),
            color=estilo.TEXTO,
            stroke_width=2.0,
            stroke_opacity=0.75,
        )

        marcas_eje = VGroup()
        rotulos_marcas = VGroup()
        # Marcas centradas en 0 con paso 0.2: [-0.6, -0.4, -0.2, 0.0, 0.2, 0.4, 0.6]
        valores_marcas = np.round(np.arange(-R_eje + 0.1, R_eje, 0.2), 2)
        for val_z in valores_marcas:
            y_m = coord_y_z(val_z)
            marcas_eje.add(
                Line(
                    np.array([x_eje - 0.07, y_m, 0.0]),
                    np.array([x_eje + 0.07, y_m, 0.0]),
                    color=estilo.TEXTO,
                    stroke_width=1.8,
                )
            )
            signo = "+" if val_z > 0 else ("" if val_z < 0 else " ")
            txt_m = Text(
                f"{signo}{val_z:.1f}",
                font=estilo.FUENTE,
                color=estilo.TEXTO,
                font_size=16,
            ).move_to(np.array([x_eje - 0.36, y_m, 0.0]))
            rotulos_marcas.add(txt_m)

        # Columnas claramente separadas para benignas y malignas
        x_ben = panel_x - 0.40  # 0.55
        x_mal = panel_x + 1.10  # 2.05

        hdr_ben = Text("benignas", font=estilo.FUENTE, color=estilo.BENIGNA, font_size=19, weight="BOLD")
        hdr_ben.move_to(np.array([x_ben, panel_y + 2.18, 0.0]))

        hdr_mal = Text("malignas", font=estilo.FUENTE, color=estilo.MALIGNA, font_size=19, weight="BOLD")
        hdr_mal.move_to(np.array([x_mal, panel_y + 2.18, 0.0]))

        # Puntos finales en el panel ampliado
        puntos_panel = VGroup()
        for idx in range(n_puntos):
            z_val = float(T[idx, -1, 2])
            y_pos = coord_y_z(z_val)
            if etiquetas[idx] == 0:
                x_pos = x_ben + jitter_x[idx]
                col = estilo.BENIGNA
            else:
                x_pos = x_mal + jitter_x[idx]
                col = estilo.MALIGNA
            puntos_panel.add(Dot(point=np.array([x_pos, y_pos, 0.0]), radius=0.045, color=col, fill_opacity=0.75))

        # Trazos de medias para cada clase
        y_med_ben = coord_y_z(z1_med_ben)
        trazo_med_ben = Line(
            np.array([x_ben - 0.38, y_med_ben, 0.0]),
            np.array([x_ben + 0.38, y_med_ben, 0.0]),
            color=estilo.BENIGNA,
            stroke_width=3.5,
        )
        y_med_mal = coord_y_z(z1_med_mal)
        trazo_med_mal = Line(
            np.array([x_mal - 0.38, y_med_mal, 0.0]),
            np.array([x_mal + 0.38, y_med_mal, 0.0]),
            color=estilo.MALIGNA,
            stroke_width=3.5,
        )

        txt_enciman = Text(
            "las dos clases se enciman",
            font=estilo.FUENTE,
            color=estilo.TEXTO,
            font_size=18,
            slant="ITALIC",
        ).move_to(np.array([panel_x, panel_y - 2.75, 0.0]))

        panel_completo_base = VGroup(
            caja_panel, txt_panel_titulo,
            linea_eje, marcas_eje, rotulos_marcas,
            hdr_ben, hdr_mal
        )

        # ---------------------------------------------------------
        # 4. Tarjeta superior derecha: Explicación dinámica de compuertas
        # ---------------------------------------------------------
        cx_top = 5.05
        cy_top = 2.05
        ancho_top = 3.40
        alto_top = 1.70

        caja_top = RoundedRectangle(
            corner_radius=0.14,
            width=ancho_top,
            height=alto_top,
            fill_color=estilo.TARJETA,
            fill_opacity=1.0,
            stroke_color=estilo.LINEA,
            stroke_width=2.0,
        ).move_to(np.array([cx_top, cy_top, 0.0]))

        def crear_tarjeta_top(linea1_mobj, linea2_mobj=None):
            grp = VGroup(caja_top.copy())
            for m in (linea1_mobj, linea2_mobj):          # ningún renglón toca el borde de la tarjeta
                if m is not None and m.width > 0.88 * caja_top.width:
                    m.scale_to_fit_width(0.88 * caja_top.width)
            if linea2_mobj is None:
                linea1_mobj.move_to(caja_top.get_center())
                grp.add(linea1_mobj)
            else:
                linea1_mobj.move_to(caja_top.get_center() + np.array([0.0, 0.28, 0.0]))
                linea2_mobj.move_to(caja_top.get_center() + np.array([0.0, -0.28, 0.0]))
                grp.add(linea1_mobj, linea2_mobj)
            return grp

        # Estados de la tarjeta superior
        t1_l1 = Text("tras el mapa de C4:", font=estilo.FUENTE, color=estilo.TEXTO, font_size=21)
        t1_l2 = Text("casi en el centro", font=estilo.FUENTE, color=estilo.C4, font_size=23, weight="BOLD")
        card_paso1 = crear_tarjeta_top(t1_l1, t1_l2)

        t2_g0_l1 = MathTex(r"\text{giro } R_Y(\theta_1)", color=estilo.C4, font_size=30)
        t2_g0_l2 = Text("la nube gira sin cambiar tamaño", font=estilo.FUENTE, color=estilo.TEXTO, font_size=18)
        card_t0 = crear_tarjeta_top(t2_g0_l1, t2_g0_l2)

        t2_cx_l1 = Text("CNOT entre los otros qubits:", font=estilo.FUENTE, color=estilo.TEXTO, font_size=19)
        t2_cx_l2 = Text("el qubit 1 no se mueve", font=estilo.FUENTE, color=estilo.TINTA, font_size=22, weight="BOLD")
        card_t1_10 = crear_tarjeta_top(t2_cx_l1, t2_cx_l2)

        t2_v_l1 = Text("CNOT con su vecino", font=estilo.FUENTE, color=estilo.TINTA, font_size=22, weight="BOLD")
        t2_v_l2 = Text("la nube cambia de forma", font=estilo.FUENTE, color=estilo.TEXTO, font_size=19)
        card_t11 = crear_tarjeta_top(t2_v_l1, t2_v_l2)

        t2_g12_l1 = MathTex(r"\text{giro } R_Y(\theta_{13})", color=estilo.C4, font_size=30)
        t2_g12_l2 = Text("segunda rotación en Y", font=estilo.FUENTE, color=estilo.TEXTO, font_size=19)
        card_t12 = crear_tarjeta_top(t2_g12_l1, t2_g12_l2)

        t3_l1 = Text("los 12 números del clasificador", font=estilo.FUENTE, color=estilo.TEXTO, font_size=19)
        t3_l2 = Text("salen así: uno por qubit", font=estilo.FUENTE, color=estilo.TINTA, font_size=22, weight="BOLD")
        card_paso3 = crear_tarjeta_top(t3_l1, t3_l2)

        # ---------------------------------------------------------
        # 5. Tarjeta inferior derecha: Disparos (Paso 4 y 5)
        # ---------------------------------------------------------
        cy_bot = -1.05
        alto_bot = 4.10

        caja_bot = RoundedRectangle(
            corner_radius=0.14,
            width=ancho_top,
            height=alto_bot,
            fill_color=estilo.TARJETA,
            fill_opacity=1.0,
            stroke_color=estilo.LINEA,
            stroke_width=2.0,
        ).move_to(np.array([cx_top, cy_bot, 0.0]))

        txt_disp_titulo = Text(
            "1,024 disparos (lesión A)",
            font=estilo.FUENTE,
            color=estilo.TINTA,
            font_size=21,
            weight="BOLD",
        ).move_to(np.array([cx_top, cy_bot + 1.62, 0.0]))

        # Cajas de conteo para |0> y |1>
        box_n0 = RoundedRectangle(
            corner_radius=0.10, width=1.55, height=0.75,
            fill_color=estilo.FONDO, fill_opacity=1.0,
            stroke_color=estilo.LINEA, stroke_width=1.6
        ).move_to(np.array([cx_top - 0.80, cy_bot + 0.95, 0.0]))

        box_n1 = RoundedRectangle(
            corner_radius=0.10, width=1.55, height=0.75,
            fill_color=estilo.FONDO, fill_opacity=1.0,
            stroke_color=estilo.LINEA, stroke_width=1.6
        ).move_to(np.array([cx_top + 0.80, cy_bot + 0.95, 0.0]))

        # Contadores numéricos robustos con MathTex fijo + Integer
        lbl_k0 = MathTex(r"|0\rangle:", color=estilo.TINTA, font_size=28)
        num_disp_0 = Integer(0, color=estilo.TINTA, font_size=28)
        # Referencia fija centrada en box_n0
        grp0_ref = VGroup(lbl_k0.copy(), Integer(520, font_size=28)).arrange(RIGHT, buff=0.10).move_to(box_n0.get_center())
        lbl_k0.move_to(grp0_ref[0].get_center())
        num_disp_0.next_to(lbl_k0, RIGHT, buff=0.10)

        lbl_k1 = MathTex(r"|1\rangle:", color=estilo.TINTA, font_size=28)
        num_disp_1 = Integer(0, color=estilo.TINTA, font_size=28)
        grp1_ref = VGroup(lbl_k1.copy(), Integer(504, font_size=28)).arrange(RIGHT, buff=0.10).move_to(box_n1.get_center())
        lbl_k1.move_to(grp1_ref[0].get_center())
        num_disp_1.next_to(lbl_k1, RIGHT, buff=0.10)

        conteos_grupo = VGroup(box_n0, box_n1, lbl_k0, num_disp_0, lbl_k1, num_disp_1)

        # Cifras de estimación final (SOLO aparecen tras terminar los 1,024 disparos)
        txt_z_est = Text(
            f"⟨Z₁⟩ ≈ {z1_estimado:.3f}",
            font=estilo.FUENTE,
            color=estilo.DESTACADO,
            font_size=24,
            weight="BOLD",
        ).move_to(np.array([cx_top, cy_bot + 0.22, 0.0]))

        txt_z_exacto = Text(
            f"exacto: {z1_a:.3f}",
            font=estilo.FUENTE,
            color=estilo.TEXTO,
            font_size=21,
        ).move_to(np.array([cx_top, cy_bot - 0.32, 0.0]))

        txt_colapso = Text(
            "cada medición colapsa\nel qubit a |0⟩ o |1⟩",
            font=estilo.FUENTE,
            color=estilo.TEXTO,
            font_size=19,
        ).move_to(np.array([cx_top, cy_bot - 1.20, 0.0]))

        tarjeta_bot_base = VGroup(caja_bot, txt_disp_titulo, box_n0, box_n1, lbl_k0, num_disp_0, lbl_k1, num_disp_1)

        # REGISTRO OBLIGATORIO DE TODOS LOS OBJETOS 2D FIJOS EN CÁMARA
        self.add_fixed_in_frame_mobjects(
            lbl_0, lbl_1, lbl_qubit,
            puntos_esfera, lesion_a_grupo,
            panel_completo_base,
            card_paso1
        )

        # =========================================================
        # EJECUCIÓN DE LA ANIMACIÓN (MOMENTOS)
        # =========================================================

        # ---------------------------------------------------------
        # MOMENTO 1: Punto de partida (~2 s)
        # ---------------------------------------------------------
        self.add(esfera_3d)
        self.play(
            FadeIn(lbl_0), FadeIn(lbl_1), FadeIn(lbl_qubit),
            FadeIn(puntos_esfera), FadeIn(lesion_a_grupo),
            FadeIn(panel_completo_base),
            FadeIn(card_paso1),
            run_time=1.0,
        )
        self.wait(1.0)

        # ---------------------------------------------------------
        # MOMENTO 2: La capa de parámetros fijos (~6 s)
        # ---------------------------------------------------------
        s_val = ValueTracker(0.0)

        def actualizar_nube(m):
            s = s_val.get_value()
            pts_3d = centro_3d + R_esfera * posicion(T, s)
            for i in range(n_puntos):
                m[i].move_to(proyeccion_2d(pts_3d[i]))

        puntos_esfera.add_updater(actualizar_nube)

        def actualizar_lesion_a(m):
            s = s_val.get_value()
            v_a = posicion(T, s)[idx_a]
            p_a = proyeccion_2d(centro_3d + R_esfera * v_a)
            m[0].move_to(p_a)
            m[1].next_to(m[0], DOWN, buff=0.12)

        lesion_a_grupo.add_updater(actualizar_lesion_a)

        # Tramo 0 (s: 0 -> 10): giro RY(theta_1)
        self.add_fixed_in_frame_mobjects(card_t0)
        self.play(
            FadeOut(card_paso1), FadeIn(card_t0),
            s_val.animate.set_value(10.0),
            run_time=1.4,
            rate_func=linear,
        )

        # Tramos 1..10 (s: 10 -> 110): CNOT entre otros qubits
        self.add_fixed_in_frame_mobjects(card_t1_10)
        self.play(
            FadeOut(card_t0), FadeIn(card_t1_10),
            s_val.animate.set_value(110.0),
            run_time=1.0,
            rate_func=linear,
        )

        # Tramo 11 (s: 110 -> 120): CNOT con su vecino
        self.add_fixed_in_frame_mobjects(card_t11)
        self.play(
            FadeOut(card_t1_10), FadeIn(card_t11),
            s_val.animate.set_value(120.0),
            run_time=1.4,
            rate_func=linear,
        )

        # Tramo 12 (s: 120 -> 130): giro RY(theta_13)
        self.add_fixed_in_frame_mobjects(card_t12)
        self.play(
            FadeOut(card_t11), FadeIn(card_t12),
            s_val.animate.set_value(130.0),
            run_time=1.4,
            rate_func=linear,
        )

        puntos_esfera.clear_updaters()
        lesion_a_grupo.clear_updaters()
        self.wait(0.5)

        # ---------------------------------------------------------
        # MOMENTO 3: Medir en Z = la sombra en el eje vertical (~5 s)
        # ---------------------------------------------------------
        self.add_fixed_in_frame_mobjects(card_paso3)
        self.play(FadeOut(card_t12), FadeIn(card_paso3), run_time=0.6)

        # Construir líneas punteadas horizontales hasta el eje Z en la esfera
        lineas_z = VGroup()
        pts_final_3d = centro_3d + R_esfera * T[:, -1]
        pts_eje_z_2d = []
        for i in range(n_puntos):
            p_ini_2d = proyeccion_2d(pts_final_3d[i])
            p_z_3d = centro_3d + R_esfera * np.array([0.0, 0.0, T[i, -1, 2]])
            p_fin_2d = proyeccion_2d(p_z_3d)
            pts_eje_z_2d.append(p_fin_2d)
            lineas_z.add(
                DashedLine(
                    p_ini_2d, p_fin_2d,
                    color=estilo.LINEA,
                    stroke_width=1.2,
                    dash_length=0.06,
                )
            )

        self.add_fixed_in_frame_mobjects(lineas_z)
        self.play(Create(lineas_z), run_time=0.8)

        # Deslizar los puntos de la esfera sobre el eje z
        def animar_deslizamiento(mob, alpha):
            for i in range(n_puntos):
                p_start = proyeccion_2d(pts_final_3d[i])
                p_end = pts_eje_z_2d[i]
                mob[i].move_to((1.0 - alpha) * p_start + alpha * p_end)

        self.add_fixed_in_frame_mobjects(puntos_panel, trazo_med_ben, trazo_med_mal, txt_enciman)
        self.play(
            UpdateFromAlphaFunc(puntos_esfera, animar_deslizamiento),
            FadeIn(puntos_panel),
            run_time=1.6,
            rate_func=smooth,
        )

        # Aparecen las marcas de media y el rótulo "las dos clases se enciman"
        self.play(
            Create(trazo_med_ben), Create(trazo_med_mal),
            FadeIn(txt_enciman),
            run_time=0.8,
        )
        self.wait(1.0)

        # ---------------------------------------------------------
        # MOMENTO 4: En un procesador real: disparos (~6 s)
        # ---------------------------------------------------------
        # Al empezar el paso 4:
        # Los puntos en el eje Z se quedan tenues (opacidad 0.22) en lugar de esfera vacía.
        # Las líneas punteadas se desvanecen.
        # Aparece la tarjeta de disparos con los contadores en 0.
        # Ni ⟨Z₁⟩ ≈ … ni exacto aparecen todavía.
        self.add_fixed_in_frame_mobjects(
            caja_bot, txt_disp_titulo,
            box_n0, box_n1,
            lbl_k0, num_disp_0,
            lbl_k1, num_disp_1
        )
        self.play(
            puntos_esfera.animate.set_opacity(0.22),
            FadeOut(lineas_z),
            FadeIn(caja_bot),
            FadeIn(txt_disp_titulo),
            FadeIn(box_n0),
            FadeIn(box_n1),
            FadeIn(lbl_k0),
            FadeIn(num_disp_0),
            FadeIn(lbl_k1),
            FadeIn(num_disp_1),
            run_time=0.8,
        )

        # Posición de la lesión A para el origen de cada disparo
        p_a_fin = proyeccion_2d(centro_3d + R_esfera * T[idx_a, -1])

        # Precalcular 60 offsets fijos formando un arco/monto junto a cada polo
        rng_piles = np.random.default_rng(42)
        offsets_pile_0 = []
        offsets_pile_1 = []
        for _ in range(60):
            ang0 = rng_piles.uniform(-0.4 * np.pi, 0.4 * np.pi)
            dist0 = rng_piles.uniform(0.12, 0.32)
            offsets_pile_0.append(np.array([dist0 * np.cos(ang0), dist0 * np.sin(ang0), 0.0]))

            ang1 = rng_piles.uniform(-0.4 * np.pi, 0.4 * np.pi)
            dist1 = rng_piles.uniform(0.12, 0.32)
            offsets_pile_1.append(np.array([dist1 * np.cos(ang1), dist1 * np.sin(ang1), 0.0]))

        montoncito_0 = VGroup()
        montoncito_1 = VGroup()
        dot_vuelo = Dot(point=p_a_fin, radius=0.060, color=estilo.C4, fill_opacity=0.0)
        self.add_fixed_in_frame_mobjects(montoncito_0, montoncito_1, dot_vuelo)

        cum0 = np.cumsum(disparos == 1)

        def actualizar_disparos(mob, alpha):
            # Curva de disparo: primeros 40 lentos (40 % del tiempo), resto acelerando
            if alpha < 0.40:
                frac = alpha / 0.40
                k = int(frac * 40)
            else:
                frac = (alpha - 0.40) / 0.60
                k = int(40 + (1024 - 40) * (frac ** 2.2))
            k = max(0, min(1024, k))

            n0 = int(cum0[k - 1]) if k > 0 else 0
            n1 = k - n0

            # Actualizar números con Integer + posición fija next_to
            num_disp_0.set_value(n0)
            num_disp_0.next_to(lbl_k0, RIGHT, buff=0.10)
            num_disp_1.set_value(n1)
            num_disp_1.next_to(lbl_k1, RIGHT, buff=0.10)
            self.add_fixed_in_frame_mobjects(num_disp_0, num_disp_1)

            # Actualizar partícula en vuelo
            if 0 < k < 1024:
                d_val = disparos[k - 1]
                p_dest = p_polo_0 if d_val == 1 else p_polo_1
                if k < 40:
                    sub_p = 0.40 / 40.0
                    prog = (alpha % sub_p) / sub_p
                else:
                    prog = (alpha * 25.0) % 1.0
                p_pos = (1.0 - prog) * p_a_fin + prog * p_dest
                dot_vuelo.move_to(p_pos)
                dot_vuelo.set_opacity(0.90)
            else:
                dot_vuelo.set_opacity(0.0)

            # Actualizar montoncitos acumulados en los polos
            # Mostrar hasta 50 puntos acumulados en proporción a n0 y n1
            target_dots_0 = min(50, int(50.0 * (n0 / 520.0))) if n0 > 0 else 0
            target_dots_1 = min(50, int(50.0 * (n1 / 504.0))) if n1 > 0 else 0

            while len(montoncito_0) < target_dots_0:
                idx_dot = len(montoncito_0)
                p_pos_m = p_polo_0 + offsets_pile_0[idx_dot]
                d = Dot(point=p_pos_m, radius=0.045, color=estilo.C4, fill_opacity=0.85)
                montoncito_0.add(d)
                self.add_fixed_in_frame_mobjects(d)

            while len(montoncito_1) < target_dots_1:
                idx_dot = len(montoncito_1)
                p_pos_m = p_polo_1 + offsets_pile_1[idx_dot]
                d = Dot(point=p_pos_m, radius=0.045, color=estilo.C4, fill_opacity=0.85)
                montoncito_1.add(d)
                self.add_fixed_in_frame_mobjects(d)

        self.play(
            UpdateFromAlphaFunc(dot_vuelo, actualizar_disparos),
            run_time=3.8,
            rate_func=linear,
        )

        # Ocultar partícula en vuelo y asentar contadores y montones finales
        dot_vuelo.set_opacity(0.0)
        self.remove(dot_vuelo)
        self.camera.remove_fixed_in_frame_mobjects(dot_vuelo)

        num_disp_0.set_value(disparos_ceros)
        num_disp_0.next_to(lbl_k0, RIGHT, buff=0.10)
        num_disp_1.set_value(disparos_unos)
        num_disp_1.next_to(lbl_k1, RIGHT, buff=0.10)
        self.add_fixed_in_frame_mobjects(num_disp_0, num_disp_1)

        # AHORA SÍ: aparecen las cifras de estimación y el texto de colapso
        self.add_fixed_in_frame_mobjects(txt_z_est, txt_z_exacto, txt_colapso)
        self.play(
            FadeIn(txt_z_est),
            FadeIn(txt_z_exacto),
            FadeIn(txt_colapso),
            run_time=1.0,
        )

        # ---------------------------------------------------------
        # MOMENTO 5: Final (panel de la tira, montones y contadores visibles)
        # ---------------------------------------------------------
        self.wait(2.0)
