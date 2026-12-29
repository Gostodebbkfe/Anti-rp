# -*- coding: utf-8 -*-
"""
build_viaduto.py — monta em Blender o cenário de "Como é construído um VIADUTO?"
(Desmontando o Mundo), a partir da decomposição em 68 planos.

Uso (Blender 4.2+):
    blender -P build_viaduto.py                # gera viaduto_remake.blend ao lado do script
    # ou: abra o Blender, vá em Scripting > Open > este arquivo > Run Script

O que ele cria:
  · CENA      — avenida, quarteirões, viaduto completo (pilar, viga, laje, aparelho de
                apoio, junta, laje de transição, sarjeta/tubulação, barreira New Jersey),
                canteiro com guindaste, caminhão, carros e postes
  · PERSONAGEM— o apresentador low-poly (camisa e boné amarelos) + variante de olhos em X
  · CAMERAS   — 68 câmeras, uma por plano, com marcadores amarrados na linha do tempo
                (30 fps, 178,2 s), cada uma com um leve push/pan animado
  · CARTELAS  — as 9 cartelas de conceito e os rótulos de componente do vídeo
  · TEXTOS    — bloco SHOTLIST com a tabela dos 68 planos e bloco LEIA-ME

Estilo: 3D low-poly, materiais foscam sem textura, sol único com sombra curta —
exatamente o que o relatório identificou no original.
"""
import bpy
import bmesh
import math
import os
import random
from mathutils import Vector, Euler

random.seed(7)

HERE = os.path.dirname(os.path.abspath(__file__))
BLEND_PATH = os.path.join(HERE, "viaduto_remake.blend")

FPS = 30
DURATION = 178.17

# (índice, início, fim) em segundos — medidos pelo detector de cortes do rea-video
SHOTS = [
    (1, 0.0, 0.7), (2, 0.7, 4.733), (3, 4.733, 6.0), (4, 6.0, 7.367), (5, 7.367, 11.667),
    (6, 11.667, 15.267), (7, 15.267, 18.967), (8, 18.967, 19.5), (9, 19.5, 19.667),
    (10, 19.667, 20.2), (11, 20.2, 25.1), (12, 25.1, 26.2), (13, 26.2, 30.5),
    (14, 30.5, 35.133), (15, 35.133, 35.533), (16, 35.533, 39.033), (17, 39.033, 46.367),
    (18, 46.367, 47.833), (19, 47.833, 49.333), (20, 49.333, 51.333), (21, 51.333, 53.267),
    (22, 53.267, 61.6), (23, 61.6, 64.1), (24, 64.1, 65.8), (25, 65.8, 67.033),
    (26, 67.033, 69.367), (27, 69.367, 70.633), (28, 70.633, 72.1), (29, 72.1, 73.6),
    (30, 73.6, 75.733), (31, 75.733, 78.4), (32, 78.4, 86.4), (33, 86.4, 86.967),
    (34, 86.967, 88.033), (35, 88.033, 88.867), (36, 88.867, 92.567), (37, 92.567, 93.133),
    (38, 93.133, 98.0), (39, 98.0, 104.3), (40, 104.3, 104.767), (41, 104.767, 105.1),
    (42, 105.1, 106.967), (43, 106.967, 108.6), (44, 108.6, 116.233), (45, 116.233, 116.333),
    (46, 116.333, 117.033), (47, 117.033, 120.133), (48, 120.133, 126.467),
    (49, 126.467, 130.533), (50, 130.533, 132.9), (51, 132.9, 133.133), (52, 133.133, 139.867),
    (53, 139.867, 146.633), (54, 146.633, 146.933), (55, 146.933, 148.733),
    (56, 148.733, 150.0), (57, 150.0, 153.033), (58, 153.033, 153.9), (59, 153.9, 156.167),
    (60, 156.167, 158.667), (61, 158.667, 161.567), (62, 161.567, 164.6), (63, 164.6, 166.4),
    (64, 166.4, 167.7), (65, 167.7, 169.133), (66, 169.133, 170.867), (67, 170.867, 171.6),
    (68, 171.6, 178.1),
]

# enquadramento de cada plano, tirado da tabela do relatório
PLAN = {
    1: "char", 2: "aerial", 3: "shop_in", 4: "shop_out", 5: "aerial", 6: "aerial_low",
    7: "street", 8: "char", 9: "street", 10: "street", 11: "aerial", 12: "detail",
    13: "aerial_low", 14: "aerial", 15: "street", 16: "street", 17: "detail", 18: "detail",
    19: "detail", 20: "detail", 21: "detail", 22: "detail", 23: "aerial_low", 24: "street",
    25: "street", 26: "char", 27: "aerial_low", 28: "detail", 29: "detail", 30: "street",
    31: "street", 32: "aerial", 33: "detail", 34: "street", 35: "street", 36: "detail",
    37: "detail", 38: "detail", 39: "detail", 40: "detail", 41: "detail", 42: "detail",
    43: "detail", 44: "aerial_low", 45: "street", 46: "street", 47: "detail", 48: "detail",
    49: "street", 50: "street", 51: "detail", 52: "aerial_low", 53: "detail", 54: "detail",
    55: "detail", 56: "street", 57: "aerial_low", 58: "aerial_low", 59: "detail",
    60: "aerial_low", 61: "detail", 62: "street", 63: "street", 64: "detail", 65: "aerial_low",
    66: "aerial_low", 67: "aerial", 68: "char",
}

# assunto de cada plano: onde a câmera mira (x, y, z) sobre o viaduto
FOCUS = {
    12: (0.0, -34.0, 0.5), 20: (0.0, -24.0, 8.6), 21: (0.0, -24.0, 9.6), 22: (0.0, -24.0, 9.6),
    36: (4.0, -30.0, 7.7), 37: (4.0, -30.0, 7.7), 38: (4.0, -30.0, 7.7),
    39: (0.0, -60.0, 9.4), 40: (0.0, -60.0, 9.4), 41: (0.0, -60.0, 9.4), 42: (0.0, -60.0, 9.4),
    43: (0.0, -60.0, 9.4), 47: (0.0, -60.0, 8.2), 48: (0.0, -60.0, 8.2),
    52: (5.6, -20.0, 9.6), 53: (5.6, -20.0, 6.0), 54: (5.6, -20.0, 3.0), 55: (5.6, -20.0, 3.0),
    59: (0.0, 10.0, 9.5), 61: (5.6, 10.0, 9.6), 64: (5.6, 10.0, 9.6),
}

# ---------------------------------------------------------------- utilidades


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def coll(name, parent=None):
    c = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    return c


def mat(name, color, rough=0.92, metal=0.0, emit=0.0):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    if emit:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emit
    m.diffuse_color = (*color, 1.0)
    return m


def obj_from_bm(name, bm, material, collection, loc=(0, 0, 0), rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = rot
    if material:
        me.materials.append(material)
    collection.objects.link(ob)
    return ob


def box(name, size, loc, material, collection, rot=(0, 0, 0)):
    sx, sy, sz = (s / 2.0 for s in size)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector((sx * 2, sy * 2, sz * 2)), verts=bm.verts)
    ob = obj_from_bm(name, bm, material, collection, loc, rot)
    return ob


def cylinder(name, radius, depth, loc, material, collection, rot=(0, 0, 0), verts=16):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts,
                          radius1=radius, radius2=radius, depth=depth)
    return obj_from_bm(name, bm, material, collection, loc, rot)


def cone(name, r1, r2, depth, loc, material, collection, rot=(0, 0, 0), verts=16):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts,
                          radius1=r1, radius2=r2, depth=depth)
    return obj_from_bm(name, bm, material, collection, loc, rot)


def sphere(name, radius, loc, material, collection, subdiv=2):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=radius)
    return obj_from_bm(name, bm, material, collection, loc)


def profile_extrude(name, profile, length, loc, material, collection, axis="Y"):
    """Extrude um perfil 2D (lista de (x, z)) ao longo de `axis` por `length`."""
    bm = bmesh.new()
    half = length / 2.0
    front = []
    for (x, z) in profile:
        if axis == "Y":
            front.append(bm.verts.new((x, -half, z)))
        else:
            front.append(bm.verts.new((-half, x, z)))
    face = bm.faces.new(front)
    bmesh.ops.recalc_face_normals(bm, faces=[face])
    r = bmesh.ops.extrude_face_region(bm, geom=[face])
    verts = [v for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=verts, vec=(0 if axis == "Y" else length, length if axis == "Y" else 0, 0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return obj_from_bm(name, bm, material, collection, loc)


def text(name, body, loc, collection, size=1.2, material=None, rot=(math.pi / 2, 0, 0), align="CENTER"):
    cu = bpy.data.curves.new(name, type="FONT")
    cu.body = body
    cu.size = size
    cu.align_x = align
    cu.align_y = "CENTER"
    cu.extrude = 0.02
    ob = bpy.data.objects.new(name, cu)
    ob.location = loc
    ob.rotation_euler = rot
    if material:
        cu.materials.append(material)
    collection.objects.link(ob)
    return ob


def parent_to(children, parent):
    for c in children:
        c.parent = parent
        c.matrix_parent_inverse = parent.matrix_world.inverted()


# ---------------------------------------------------------------- paleta

def palette():
    return {
        "asfalto": mat("asfalto", (0.16, 0.17, 0.19)),
        "calçada": mat("calcada", (0.62, 0.61, 0.58)),
        "meiofio": mat("meiofio", (0.75, 0.75, 0.72)),
        "faixa": mat("faixa_branca", (0.92, 0.92, 0.88)),
        "faixa_amarela": mat("faixa_amarela", (0.93, 0.75, 0.16)),
        "concreto": mat("concreto", (0.78, 0.76, 0.71)),
        "concreto_escuro": mat("concreto_escuro", (0.60, 0.59, 0.56)),
        "terra": mat("terra", (0.44, 0.31, 0.20)),
        "grama": mat("grama", (0.36, 0.52, 0.28)),
        "predio1": mat("predio_creme", (0.85, 0.80, 0.68)),
        "predio2": mat("predio_areia", (0.78, 0.70, 0.55)),
        "predio3": mat("predio_terra", (0.68, 0.53, 0.42)),
        "predio4": mat("predio_branco", (0.90, 0.89, 0.85)),
        "janela": mat("janela", (0.18, 0.25, 0.33), rough=0.35),
        "borracha": mat("borracha", (0.10, 0.10, 0.11)),
        "aço": mat("aco", (0.55, 0.57, 0.60), rough=0.45, metal=0.85),
        "viga": mat("viga_concreto", (0.82, 0.80, 0.74)),
        "madeira": mat("madeira", (0.68, 0.48, 0.28)),
        "laranja": mat("laranja", (0.87, 0.42, 0.15)),
        "amarelo": mat("amarelo", (0.95, 0.78, 0.16)),
        "azul_viga": mat("azul_viga", (0.25, 0.45, 0.72)),
        "carro_verde": mat("carro_verde", (0.16, 0.52, 0.32)),
        "carro_azul": mat("carro_azul", (0.22, 0.38, 0.65)),
        "carro_branco": mat("carro_branco", (0.88, 0.88, 0.86)),
        "carro_vermelho": mat("carro_vermelho", (0.68, 0.20, 0.20)),
        "carro_amarelo": mat("carro_amarelo", (0.90, 0.72, 0.12)),
        "vidro": mat("vidro", (0.22, 0.28, 0.30), rough=0.2),
        "pele": mat("pele", (0.78, 0.60, 0.46)),
        "camisa": mat("camisa_amarela", (0.95, 0.76, 0.12)),
        "calca": mat("calca_azul", (0.18, 0.26, 0.45)),
        "cabelo": mat("cabelo", (0.28, 0.18, 0.12)),
        "branco": mat("branco", (0.95, 0.95, 0.93)),
        "vermelho": mat("vermelho", (0.80, 0.12, 0.10)),
        "texto": mat("texto_branco", (0.98, 0.98, 0.96), rough=1.0, emit=0.6),
        "texto_cartela": mat("texto_cartela", (0.98, 0.80, 0.18), rough=1.0, emit=0.8),
    }


# ---------------------------------------------------------------- cidade

def build_city(C, M):
    g = bpy.data.collections.new("cidade")
    C.children.link(g)

    # chão
    box("chão", (400, 400, 0.4), (0, 0, -0.2), M["grama"], g)

    # avenida (eixo Y) + cruzamento
    box("avenida", (14, 300, 0.3), (0, 0, 0.15), M["asfalto"], g)
    box("cruzamento", (160, 14, 0.32), (0, 20, 0.16), M["asfalto"], g)

    # calçadas
    for sx in (-1, 1):
        box(f"calcada_{sx}", (2.6, 300, 0.34), (sx * 8.3, 0, 0.17), M["calçada"], g)
        box(f"meiofio_{sx}", (0.22, 300, 0.42), (sx * 7.0, 0, 0.21), M["meiofio"], g)

    # faixas centrais e de borda
    box("faixa_central", (0.24, 260, 0.02), (0, -20, 0.31), M["faixa_amarela"], g)
    for sx in (-1, 1):
        box(f"faixa_borda_{sx}", (0.16, 260, 0.02), (sx * 6.2, -20, 0.31), M["faixa"], g)
    # travessia de pedestres
    for i in range(7):
        box(f"zebra_{i}", (0.55, 8.0, 0.02), (-3.0 + i, 6.0, 0.32), M["faixa"], g)

    # quarteirões
    cores = [M["predio1"], M["predio2"], M["predio3"], M["predio4"]]
    n = 0
    for coluna, cx in enumerate((-27, -52, -77, 27, 52, 77)):
        for linha, cy in enumerate(range(-96, 120, 26)):
            if abs(cy - 20) < 20 and abs(cx) < 55:
                continue
            n += 1
            w = random.uniform(11, 16)
            d = random.uniform(11, 16)
            h = random.uniform(12, 46) if abs(cx) > 40 else random.uniform(8, 20)
            cor = cores[(coluna + linha) % len(cores)]
            box(f"predio_{n}", (w, d, h), (cx, cy, h / 2), cor, g)
            # faixas de janela no lado voltado para a avenida
            face = -1 if cx > 0 else 1
            for k in range(3):
                zz = h * (0.25 + 0.25 * k)
                box(f"janela_{n}_{k}", (0.12, d * 0.8, h * 0.13),
                    (cx + face * (w / 2 + 0.05), cy, zz), M["janela"], g)
            box(f"cobertura_{n}", (w * 0.9, d * 0.9, 0.5), (cx, cy, h + 0.25),
                M["concreto_escuro"], g)

    # postes de iluminação da avenida
    for i, y in enumerate(range(-100, 110, 20)):
        for sx in (-1, 1):
            cylinder(f"poste_{i}_{sx}", 0.14, 7.0, (sx * 7.8, y, 3.5), M["concreto_escuro"], g, verts=8)
            box(f"lampada_{i}_{sx}", (1.1, 0.3, 0.16), (sx * 7.3, y, 7.0), M["branco"], g)

    return g


# ---------------------------------------------------------------- viaduto

DECK_TOP = 9.45
DECK_BOTTOM = 8.75
BEAM_TOP = DECK_BOTTOM
BEAM_BOTTOM = 7.85
PAD_TOP = BEAM_BOTTOM
PILLAR_TOP = 7.2
CAP_TOP = 7.6


def build_viaduct(C, M):
    g = bpy.data.collections.new("viaduto")
    C.children.link(g)

    CAUSEWAY = (-62.0, 62.0)
    half_len = (CAUSEWAY[1] - CAUSEWAY[0]) / 2.0
    yc = (CAUSEWAY[1] + CAUSEWAY[0]) / 2.0

    # laje + asfalto + faixas
    box("laje", (11.0, 124.0, DECK_TOP - DECK_BOTTOM), (0, yc, (DECK_TOP + DECK_BOTTOM) / 2), M["concreto"], g)
    box("asfalto_pista", (10.2, 124.0, 0.12), (0, yc, DECK_TOP + 0.06), M["asfalto"], g)
    box("faixa_amarela_pista", (0.22, 124.0, 0.02), (0, yc, DECK_TOP + 0.13), M["faixa_amarela"], g)
    for sx in (-1, 1):
        box(f"faixa_borda_pista_{sx}", (0.14, 124.0, 0.02), (sx * 4.6, yc, DECK_TOP + 0.13), M["faixa"], g)

    # vigas longitudinais
    for i, x in enumerate((-3.6, 0.0, 3.6)):
        box(f"viga_{i}", (1.15, 124.0, BEAM_TOP - BEAM_BOTTOM), (x, yc, (BEAM_TOP + BEAM_BOTTOM) / 2), M["viga"], g)

    # pilares + travessa + aparelhos de apoio
    pilares_y = [-50, -30, -10, 10, 30, 50]
    for j, y in enumerate(pilares_y):
        for sx in (-1, 1):
            x = sx * 4.0
            box(f"pilar_{j}_{sx}", (1.7, 1.7, PILLAR_TOP), (x, y, PILLAR_TOP / 2), M["concreto"], g)
            box(f"travessa_{j}_{sx}", (2.3, 2.3, CAP_TOP - PILLAR_TOP), (x, y, (CAP_TOP + PILLAR_TOP) / 2),
                M["concreto_escuro"], g)
            # aparelho de apoio: borracha + chapas de aço
            cylinder(f"apoio_borracha_{j}_{sx}", 0.42, 0.16, (x, y, CAP_TOP + 0.08), M["borracha"], g, verts=12)
            cylinder(f"apoio_aco_{j}_{sx}", 0.5, 0.05, (x, y, CAP_TOP + 0.185), M["aço"], g, verts=12)

    # diafragmas transversais (transversinas) nos apoios
    for j, y in enumerate(pilares_y):
        box(f"transversina_{j}", (8.6, 0.7, 0.55), (0, y, (BEAM_TOP + BEAM_BOTTOM) / 2), M["concreto_escuro"], g)

    # barreira New Jersey nas duas bordas
    perf = [(-0.28, 0.0), (0.28, 0.0), (0.19, 0.28), (0.12, 0.62), (0.10, 0.82), (-0.10, 0.82), (-0.12, 0.62), (-0.19, 0.28)]
    for sx in (-1, 1):
        profile_extrude(f"barreira_new_jersey_{sx}", perf, 124.0,
                        (sx * 5.25, yc, DECK_TOP), M["concreto"], g, axis="Y")

    # juntas de dilatação (nas duas pontas da laje)
    for yy in (CAUSEWAY[0] + 0.6, CAUSEWAY[1] - 0.6):
        box(f"junta_{yy}", (10.4, 0.35, 0.1), (0, yy, DECK_TOP + 0.05), M["borracha"], g)
        box(f"junta_aco_{yy}", (10.4, 0.12, 0.12), (0, yy, DECK_TOP + 0.08), M["aço"], g)

    # aterro de acesso + laje de transição (corte-away à mostra)
    for s in (-1, 1):
        y0 = CAUSEWAY[0] if s < 0 else CAUSEWAY[1]
        # cunha de terra: do chão até a cota da pista
        bm = bmesh.new()
        v = [bm.verts.new(p) for p in [
            (-6.0, y0, 0.0), (6.0, y0, 0.0), (6.0, y0, DECK_TOP), (-6.0, y0, DECK_TOP),
            (-6.0, y0 + s * 20.0, 0.0), (6.0, y0 + s * 20.0, 0.0)]]
        bm.faces.new([v[0], v[1], v[2], v[3]])
        bm.faces.new([v[3], v[2], v[5], v[4]])
        bm.faces.new([v[0], v[1], v[5], v[4]])
        bm.faces.new([v[0], v[3], v[4]])
        bm.faces.new([v[1], v[5], v[2]])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        obj_from_bm(f"aterro_{s}", bm, M["terra"], g, (0, 0, 0))
        # laje de transição sob o asfalto
        box(f"laje_transicao_{s}", (11.0, 8.0, 0.5), (0, y0 + s * 4.0, DECK_TOP - 0.25), M["concreto_escuro"], g)
        # asfalto na rampa (continua a pista até o chão)
        ang = math.atan2(DECK_TOP, 20.0)
        comp = math.hypot(DECK_TOP, 20.0)
        box(f"rampa_asfalto_{s}", (10.2, comp, 0.3), (0, y0 + s * 10.0, DECK_TOP / 2),
            M["asfalto"], g, rot=(-s * ang, 0, 0))
        # sarjeta + tubulação descendo
        cylinder(f"tubo_{s}", 0.28, 8.0, (5.4, y0 + s * 3.0, DECK_TOP / 2), M["concreto_escuro"], g, verts=10)
        box(f"boca_de_lobo_{s}", (0.9, 0.9, 0.12), (5.4, y0 + s * 3.0, 0.12), M["aço"], g)

    # sarjetas e bocais na pista (pista mais alta no meio: calha nas bordas)
    for i, y in enumerate(range(-56, 60, 14)):
        for sx in (-1, 1):
            box(f"sarjeta_{i}_{sx}", (0.55, 0.55, 0.06), (sx * 4.9, y, DECK_TOP + 0.1), M["concreto_escuro"], g)

    # escoras (cena de obra) — escondidas por padrão, ligadas nos planos 23-25
    esc = bpy.data.collections.new("escoras")
    g.children.link(esc)
    for i, y in enumerate(range(-40, 20, 8)):
        for sx in (-1, 1):
            box(f"escoras_{i}_{sx}", (0.35, 0.35, 9.0), (sx * 2.2, y, 4.5), M["madeira"], esc)
            box(f"escoras_travessa_{i}_{sx}", (5.0, 0.3, 0.3), (0, y, 8.2), M["madeira"], esc)
    esc.hide_render = True
    esc.hide_viewport = True

    return g


# ---------------------------------------------------------------- objetos móveis

def make_car(C, M, name, loc, rot_z=0.0, body=None):
    body = body or M["carro_azul"]
    e = bpy.data.objects.new(name, None)
    C.objects.link(e)
    e.location = loc
    e.rotation_euler = (0, 0, rot_z)
    parts = [
        box(f"{name}_carroceria", (1.9, 4.1, 0.7), (0, 0, 0.72), body, C),
        box(f"{name}_cabine", (1.7, 2.1, 0.62), (0, -0.15, 1.36), M["vidro"], C),
        box(f"{name}_capo", (1.8, 1.0, 0.24), (0, 1.55, 0.95), body, C),
    ]
    for i, (dx, dy) in enumerate(((-0.85, 1.3), (0.85, 1.3), (-0.85, -1.3), (0.85, -1.3))):
        parts.append(cylinder(f"{name}_roda_{i}", 0.36, 0.28, (dx, dy, 0.36), M["borracha"], C,
                              rot=(0, math.pi / 2, 0), verts=10))
    parent_to(parts, e)
    return e


def make_truck(C, M, name, loc, rot_z=0.0):
    e = bpy.data.objects.new(name, None)
    C.objects.link(e)
    e.location = loc
    e.rotation_euler = (0, 0, rot_z)
    parts = [
        box(f"{name}_cavalo", (2.2, 2.4, 1.5), (0, 2.6, 1.1), M["carro_verde"], C),
        box(f"{name}_cabine", (2.0, 1.4, 0.9), (0, 3.2, 2.1), M["vidro"], C),
        box(f"{name}_carroceria", (2.4, 8.0, 1.9), (0, -2.6, 1.3), M["branco"], C),
    ]
    for i, (dx, dy) in enumerate(((-1.0, 3.0), (1.0, 3.0), (-1.0, -4.6), (1.0, -4.6), (-1.0, -2.0), (1.0, -2.0))):
        parts.append(cylinder(f"{name}_roda_{i}", 0.5, 0.34, (dx, dy, 0.5), M["borracha"], C,
                              rot=(0, math.pi / 2, 0), verts=10))
    parent_to(parts, e)
    return e


def make_crane(C, M, name, loc, altura=16.0, lança=14.0):
    e = bpy.data.objects.new(name, None)
    C.objects.link(e)
    e.location = loc
    parts = [
        box(f"{name}_torre", (1.4, 1.4, altura), (0, 0, altura / 2), M["amarelo"], C),
        box(f"{name}_lança", (lança, 0.9, 0.9), (lança / 2 - 1.0, 0, altura + 0.4), M["amarelo"], C),
        box(f"{name}_contra", (4.0, 0.8, 0.8), (-3.0, 0, altura + 0.4), M["amarelo"], C),
        box(f"{name}_contrapeso", (1.6, 1.4, 0.9), (-4.6, 0, altura), M["concreto_escuro"], C),
        cylinder(f"{name}_cabo", 0.03, 6.0, (lança - 5.0, 0, altura - 3.0), M["aço"], C, verts=6),
        box(f"{name}_gancho", (0.5, 0.5, 0.4), (lança - 5.0, 0, altura - 6.2), M["laranja"], C),
    ]
    parent_to(parts, e)
    return e


def build_props(C, M):
    g = bpy.data.collections.new("objetos")
    C.children.link(g)

    # fila de carros no cruzamento (o engarrafamento do gancho)
    cores = [M["carro_azul"], M["carro_branco"], M["carro_vermelho"], M["carro_azul"], M["carro_amarelo"]]
    for i, y in enumerate(range(-6, 26, 5)):
        make_car(g, M, f"carro_fila_a_{i}", (-4.6, float(y), 0.0), 0.0, cores[i % len(cores)])
        make_car(g, M, f"carro_fila_b_{i}", (2.2, float(y + 2), 0.0), math.pi, cores[(i + 2) % len(cores)])
    # carros na pista de cima
    for i, y in enumerate(range(-52, 56, 16)):
        make_car(g, M, f"carro_pista_{i}", (-2.4, float(y), DECK_TOP + 0.12), 0.0, cores[i % len(cores)])
        make_car(g, M, f"carro_pista_b_{i}", (2.4, float(y + 8), DECK_TOP + 0.12), math.pi, cores[(i + 1) % len(cores)])

    # caminhão verde e carro "arranhado"
    make_truck(g, M, "caminhao", (-3.0, -18.0, 0.0), 0.0)
    make_car(g, M, "carro_arranhado", (2.8, -30.0, 0.0), math.pi, M["carro_verde"])
    make_car(g, M, "carro_baixo_viaduto", (-3.2, 40.0, 0.0), 0.0, M["carro_verde"])

    # canteiro: guindaste + vigas no chão
    make_crane(g, M, "guindaste", (12.0, -30.0, 0.0))
    for i in range(3):
        box(f"viga_estoque_{i}", (1.2, 10.0, 0.9), (10.0 + i * 1.6, -44.0, 0.9 + i * 1.0), M["laranja"], g)

    # depósito de materiais (a cena da demissão)
    box("deposito", (14.0, 10.0, 4.6), (19.0, 8.0, 2.3), M["predio4"], g)
    box("deposito_toldo", (14.6, 2.0, 0.3), (19.0, 3.4, 4.3), M["azul_viga"], g)
    box("deposito_balcao", (4.0, 1.0, 1.1), (19.0, 6.0, 0.55), M["madeira"], g)

    return g


# ---------------------------------------------------------------- personagem

def make_character(C, M, name, loc, rot_z=0.0, x_eyes=False):
    e = bpy.data.objects.new(name, None)
    C.objects.link(e)
    e.location = loc
    e.rotation_euler = (0, 0, rot_z)
    parts = [
        box(f"{name}_pernas", (0.62, 0.36, 1.0), (0, 0, 0.5), M["calca"], C),
        box(f"{name}_sapato_e", (0.26, 0.46, 0.14), (-0.17, 0.05, 0.07), M["borracha"], C),
        box(f"{name}_sapato_d", (0.26, 0.46, 0.14), (0.17, 0.05, 0.07), M["borracha"], C),
        box(f"{name}_tronco", (0.74, 0.4, 0.86), (0, 0, 1.43), M["camisa"], C),
        box(f"{name}_braco_e", (0.2, 0.22, 0.78), (-0.47, 0, 1.42), M["camisa"], C),
        box(f"{name}_braco_d", (0.2, 0.22, 0.78), (0.47, 0, 1.42), M["camisa"], C),
        box(f"{name}_mao_e", (0.19, 0.2, 0.2), (-0.47, 0.02, 1.0), M["pele"], C),
        box(f"{name}_mao_d", (0.19, 0.2, 0.2), (0.47, 0.02, 1.0), M["pele"], C),
        box(f"{name}_pescoco", (0.2, 0.2, 0.12), (0, 0, 1.92), M["pele"], C),
        box(f"{name}_cabeca", (0.6, 0.56, 0.62), (0, 0, 2.2), M["pele"], C),
        box(f"{name}_cabelo", (0.64, 0.6, 0.16), (0, 0.02, 2.5), M["cabelo"], C),
        box(f"{name}_nariz", (0.12, 0.1, 0.14), (0, -0.33, 2.18), M["pele"], C),
        cylinder(f"{name}_bone", 0.33, 0.18, (0, 0, 2.52), M["camisa"], C, verts=14),
        box(f"{name}_aba_bone", (0.46, 0.32, 0.05), (0, -0.36, 2.46), M["camisa"], C),
    ]
    if x_eyes:
        for sx in (-1, 1):
            for ang in (0.7, -0.7):
                parts.append(box(f"{name}_olho_x_{sx}_{ang}", (0.03, 0.2, 0.05), (sx * 0.13, -0.33, 2.22),
                                 M["vermelho"], C, rot=(0, ang, 0)))
    else:
        for sx in (-1, 1):
            parts.append(sphere(f"{name}_olho_{sx}", 0.06, (sx * 0.13, -0.3, 2.22), M["branco"], C, subdiv=1))
            parts.append(sphere(f"{name}_pupila_{sx}", 0.03, (sx * 0.13, -0.35, 2.22), M["borracha"], C, subdiv=1))
        parts.append(box(f"{name}_boca", (0.16, 0.04, 0.05), (0, -0.33, 2.06), M["borracha"], C))
    parent_to(parts, e)
    return e


def build_characters(C, M):
    g = bpy.data.collections.new("personagem")
    C.children.link(g)
    make_character(g, M, "apresentador", (8.3, 12.0, 0.0), rot_z=math.radians(-25))
    # variante de olhos em X, escondida: ligue em Viewport/Render quando precisar
    x = make_character(g, M, "apresentador_olhos_x", (8.3, 16.0, 0.0), rot_z=math.radians(-25), x_eyes=True)
    for ob in [x] + list(x.children_recursive):
        ob.hide_set(True)
        ob.hide_render = True
    return g


# ---------------------------------------------------------------- câmeras + linha do tempo

def shot_focus(idx, start, end):
    if idx in FOCUS:
        return Vector(FOCUS[idx])
    t = (start + end) / 2.0
    # o assunto caminha ao longo do viaduto conforme o vídeo avança
    y = -58.0 + (t / DURATION) * 116.0
    if idx in (1, 3, 4, 8, 9, 10, 15, 26, 42, 45, 46, 62, 63, 68):
        return Vector((8.3, 12.0, 1.35))
    return Vector((0.0, y, DECK_TOP))


def make_camera(name, coll_, target, kind, seed=0, focal=None):
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = focal or {
        "aerial": 35.0, "aerial_low": 32.0, "street": 26.0, "detail": 60.0,
        "char": 42.0, "shop_in": 30.0, "shop_out": 28.0,
    }[kind]
    cam_data.sensor_fit = "VERTICAL"
    cam_data.sensor_height = 24.0
    ob = bpy.data.objects.new(name, cam_data)
    coll_.objects.link(ob)

    rnd = random.Random(seed)
    if kind == "aerial":
        pos = target + Vector((28 + rnd.uniform(-6, 6), -46, 56))
    elif kind == "aerial_low":
        pos = target + Vector((20, -34, 20))
    elif kind == "street":
        pos = target + Vector((7.5, -13, -target.z + 1.7))
    elif kind == "detail":
        if target.z >= 9.0:                      # objetos no topo do tabuleiro (junta, laje)
            pos = target + Vector((7.0, -9.0, 7.0))
        elif target.z > 6.0:                     # embaixo do tabuleiro (viga, aparelho de apoio)
            pos = target + Vector((7.5, -8.0, -2.2))
        else:                                    # detalhe no chão (coluna, tubo, solo)
            pos = target + Vector((4.5, -5.2, 1.6))
    elif kind == "char":
        pos = target + Vector((2.6, -6.8, 1.6))
    elif kind == "shop_in":
        pos = target + Vector((1.8, -5.0, 0.9))
    else:  # shop_out
        pos = target + Vector((7.0, -12.0, 2.4))

    ob.location = pos
    direction = (target - pos).normalized()
    ob.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return ob


def build_cameras(C):
    cam_coll = bpy.data.collections.new("cameras")
    C.children.link(cam_coll)
    scene = bpy.context.scene
    cams = []
    markers = []
    for idx, start, end in SHOTS:
        target = shot_focus(idx, start, end)
        kind = PLAN[idx]
        cam = make_camera(f"cam_{idx:02d}", cam_coll, target, kind, seed=idx)
        cams.append((idx, start, end, cam))

        # movimento leve dentro do plano: push-in de 4% ou pan lateral de 1 m
        f0 = int(start * FPS) + 1
        f1 = max(f0 + 1, int(end * FPS))
        p0, p1 = cam.location.copy(), cam.location.copy()
        if kind in ("aerial", "aerial_low"):
            p1.x += 2.5
            p1.y -= 1.5
        elif kind == "detail":
            p1 = p0 + (target - p0) * 0.05
        elif kind == "street":
            p1.x -= 1.2
        else:
            p1.y -= 0.5
        cam.location = p0
        cam.keyframe_insert("location", frame=f0)
        cam.location = p1
        cam.keyframe_insert("location", frame=f1)
        for fc in cam.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
        cam.location = p0

        mm, ss = divmod(int(start), 60)
        m = scene.timeline_markers.new(f"#{idx:02d} {mm}:{ss:02d} ({kind})", frame=f0)
        m.camera = cam
        markers.append(m)

    scene.camera = cams[0][3]
    return cam_coll, cams


# ---------------------------------------------------------------- cartelas e rótulos

CARDS = [
    ("01 0:25  CHAO FIRME", (-34.0, -40.0, 9.0)),
    ("02 0:59  CONCRETO PROTENDIDO", (-34.0, -30.0, 9.0)),
    ("03 1:17  VIGAS PRE-MOLDADAS", (-34.0, -20.0, 9.0)),
    ("04 1:35  APARELHO DE APOIO", (-34.0, -10.0, 9.0)),
    ("05 1:44  JUNTA DE DILATACAO", (-34.0, 0.0, 9.0)),
    ("06 2:04  LAJE DE TRANSICAO", (-34.0, 10.0, 9.0)),
    ("07 2:10  RAMPA SUAVE", (-34.0, 20.0, 9.0)),
    ("08 2:26  REDE DE DRENAGEM", (-34.0, 30.0, 9.0)),
    ("09 2:46  BARREIRA NEW JERSEY", (-34.0, 40.0, 9.0)),
]

LABELS = [
    ("VIGA", (0.0, -24.0, 9.6), (math.pi / 2, 0, 0)),
    ("PILAR", (4.0, -30.0, 4.0), (math.pi / 2, 0, 0)),
    ("APARELHO DE APOIO", (4.0, -10.0, 8.4), (math.pi / 2, 0, 0)),
    ("JUNTA", (0.0, -61.0, 10.2), (math.pi / 2, 0, 0)),
    ("LAJE DE TRANSIÇÃO", (0.0, -57.0, 8.0), (math.pi / 2, 0, 0)),
    ("SARJETA", (4.9, -42.0, 9.9), (math.pi / 2, 0, 0)),
    ("BARREIRA NEW JERSEY", (5.3, 10.0, 10.9), (math.pi / 2, 0, 0)),
    ("MACACO", (2.0, -24.0, 11.0), (math.pi / 2, 0, 0)),
    ("CABOS DE AÇO", (-2.0, -20.0, 11.0), (math.pi / 2, 0, 0)),
    ("ES CORAS", (0.0, -8.0, 8.0), (math.pi / 2, 0, 0)),
    ("TERRA", (0.0, -64.0, 3.0), (math.pi / 2, 0, 0)),
    ("CONCRETO", (0.0, 26.0, 11.0), (math.pi / 2, 0, 0)),
]


def build_texts(C, M):
    g = bpy.data.collections.new("cartelas_e_rotulos")
    C.children.link(g)
    for body, loc in CARDS:
        text(f"cartela_{body[:2]}", body, loc, g, size=1.0, material=M["texto_cartela"],
             rot=(math.pi / 2, 0, -math.pi / 2))
    for body, loc, rot in LABELS:
        text(f"rotulo_{body.split()[0].lower()}", body, loc, g, size=0.55, material=M["texto"], rot=rot)
    # a embalagem (cartelas + rótulos) é overlay: fica no viewport como guia,
    # fora do render — igual ao original, onde o texto é composto depois
    g.hide_render = True
    return g


# ---------------------------------------------------------------- cenário de fundo / luz

def build_light_and_world(M):
    world = bpy.data.worlds.new("mundo")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.62, 0.73, 0.88, 1.0)
    bg.inputs["Strength"].default_value = 1.15
    bpy.context.scene.world = world

    sun_data = bpy.data.lights.new("sol", type="SUN")
    sun_data.energy = 4.6
    sun_data.angle = 0.10
    sun_data.color = (1.0, 0.96, 0.90)
    sun = bpy.data.objects.new("sol", sun_data)
    sun.rotation_euler = (math.radians(52), 0, math.radians(38))
    bpy.context.scene.collection.objects.link(sun)
    return sun


# ---------------------------------------------------------------- linha do tempo / render

def setup_scene():
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.render.fps_base = 1.0
    sc.frame_start = 1
    sc.frame_end = int(round(DURATION * FPS))
    sc.render.resolution_x = 1080
    sc.render.resolution_y = 1920
    sc.render.resolution_percentage = 100
    sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = "//renders/viaduto_"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = 0.15
    try:
        sc.eevee.taa_render_samples = 32
        sc.eevee.use_shadows = True
    except AttributeError:
        pass
    return sc


def write_text_blocks(cams):
    rows = ["shot,inicio_s,fim_s,duracao_s,frames,enquadramento,camera"]
    for idx, start, end, cam in cams:
        f0 = int(start * FPS) + 1
        f1 = int(end * FPS)
        rows.append(f"{idx:02d},{start:.3f},{end:.3f},{end - start:.3f},{f0}-{f1},{PLAN[idx]},{cam.name}")
    bpy.data.texts.new("SHOTLIST.csv").write("\n".join(rows))

    guia = bpy.data.texts.new("LEIA-ME.txt")
    guia.write(
        "VIADUTO — cenário para refazer 'Como é construído um VIADUTO?'\n"
        "===========================================================\n\n"
        "Origem da estrutura: decomposição do vídeo do canal Desmontando o Mundo\n"
        "(2:58, 68 planos, média de 2,6 s por plano).\n\n"
        "LINHA DO TEMPO\n"
        "  * 30 fps, frames 1 a %d (178,2 s).\n"
        "  * Cada plano tem um marcador na timeline (M no cabeçalho da timeline)\n"
        "    com o nome '#NN inicio (enquadramento)' e a câmera já amarrada:\n"
        "    ao dar play ou renderizar, o corte acontece sozinho.\n"
        "  * Todas as câmeras estão na coleção 'cameras'. Cada uma tem um leve\n"
        "    push-in ou pan animado dentro do plano.\n\n"
        "COLEÇÕES\n"
        "  cidade / viaduto / objetos / personagem / cartelas_e_rotulos.\n"
        "  'escoras' vem escondida: ligue-a nos planos 23-25 (a obra que fecha a avenida).\n"
        "  'apresentador_olhos_x' vem escondido: é o personagem do 'deu errado'.\n\n"
        "COMO USAR\n"
        "  1. Escolha o plano pelo marcador e ajuste a câmera como quiser.\n"
        "  2. Para o visual do original: materiais foscam, sol de 52 graus, sem\n"
        "     textura em nada. A cor entra pela embalagem (legendas e cartelas).\n"
        "  3. A narração é palavra a palavra: corte o vídeo pela voz, não o contrário.\n"
        "  4. Render: EEVEE Next, 1080x1920, 30 fps, saida em //renders/.\n\n"
        "ARQUIVOS IRMÃOS\n"
        "  ../report.md ............ relatório em português (68 planos, tempos medidos)\n"
        "  ../packaging/subtitles.srt .. timing das legendas do original\n"
        "  ../packaging/overlays.ass .... todas as camadas de texto com estilo\n"
        "  ../shots/ ................ frames de cada plano, para comparar\n"
        % bpy.context.scene.frame_end
    )


# ---------------------------------------------------------------- main

def main():
    clear_scene()
    scene = setup_scene()
    M = palette()
    C = scene.collection

    build_light_and_world(M)
    build_city(C, M)
    build_viaduct(C, M)
    build_props(C, M)
    build_characters(C, M)
    build_texts(C, M)
    _, cams = build_cameras(C)
    write_text_blocks(cams)

    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    print(f"OK -> {BLEND_PATH}")
    print(f"   objetos: {len(bpy.data.objects)} | câmeras: {len(bpy.data.cameras)} | "
          f"marcadores: {len(scene.timeline_markers)} | frames: {scene.frame_end}")


if __name__ == "__main__":
    main()
