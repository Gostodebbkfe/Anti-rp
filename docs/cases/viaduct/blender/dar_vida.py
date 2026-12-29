#!/usr/bin/env python3
"""Dá vida ao cenário: trânsito, construção progressiva, personagem, guindaste e câmeras.

Salva viaduto_anim.blend. Rodar antes de renderizar a animação.
"""
import bpy, math, random, re
from mathutils import Vector

import os
HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else "."
SRC = os.path.join(HERE, "viaduto_remake.blend")
DST = os.path.join(HERE, "viaduto_anim.blend")
FPS = 30
END = 5345

bpy.ops.wm.open_mainfile(filepath=SRC)
scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, END
obs = bpy.data.objects


def const_keys(fc, mode="CONSTANT"):
    for kp in fc.keyframe_points:
        kp.interpolation = mode
    fc.update()


def set_scale_at(ob, frame, s):
    ob.scale = (s, s, s)
    ob.keyframe_insert("scale", frame=frame)


def pop(ob, at_frame):
    """aparece de estalo (some antes)"""
    set_scale_at(ob, max(1, at_frame - 2), 0.001)
    set_scale_at(ob, at_frame, 1.0)
    for fc in ob.animation_data.action.fcurves:
        const_keys(fc)


def rise(ob, f0, f1, base_z, height):
    """sobe do chão: escala em Z + base fixa"""
    s0, s1 = 0.02, 1.0
    ob.scale = (1.0, 1.0, s0)
    ob.location.z = base_z - height * (1 - s0) / 2
    ob.keyframe_insert("scale", frame=f0)
    ob.keyframe_insert("location", frame=f0)
    ob.scale = (1.0, 1.0, s1)
    ob.location.z = base_z
    ob.keyframe_insert("scale", frame=f1)
    ob.keyframe_insert("location", frame=f1)


# ---------------------------------------------------------------- trânsito
roots = []
for ob in obs:
    if ob.parent is None and re.match(r"^(carro|caminhao|onibus)", ob.name):
        roots.append(ob)

random.seed(7)
moving = 0
for ob in roots:
    if ob.name.startswith("carro_arranhado"):
        continue
    on_deck = ob.location.z > 8.0
    if not on_deck:
        continue                        # avenida congestionada: carro parado (é o mote do vídeo)
    direcao = 1.0 if ob.location.x >= 0 else -1.0
    vel = 6.0 if ob.name.startswith("carro") else 4.0    # m/s
    ciclo = random.choice([70, 85, 100]) * FPS            # teleporte fora do corte
    dist = vel * ciclo / FPS
    y0 = ob.location.y
    ob.location.y = y0
    ob.keyframe_insert("location", frame=1)
    ob.location.y = y0 + direcao * dist
    ob.keyframe_insert("location", frame=ciclo)
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == "location" and fc.array_index == 1:
            const_keys(fc, "LINEAR")
            m = fc.modifiers.new("CYCLES")
            m.mode_before = m.mode_after = "REPEAT_OFFSET"
    moving += 1
print("carros animados:", moving, flush=True)

# ---------------------------------------------------------------- personagem
ap = obs.get("apresentador")
if ap:
    y = ap.location.y
    for f in range(1, END + 1, 2):
        pass  # (não: chaves a cada 2 frames em 5345 = pesado; usa senoide por 4 chaves)
    ap.location.z += 0.0
    for i in range(0, 90):
        f = 1 + i * 60
        ap.location.z = ap.location.z if i == 0 else ap.location.z
    # respiração: sobe 3 cm a cada 2 s
    z0 = ap.location.z
    for i in range(0, 90):
        f = 1 + i * 60
        ap.location.z = z0 + (0.035 if i % 2 else 0.0)
        ap.keyframe_insert("location", frame=f)
    for fc in ap.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"

# ---------------------------------------------------------------- guindaste
gin = obs.get("guindaste")
if gin:
    z0 = gin.rotation_euler.z
    for i, f in enumerate((1, 1800, 3600, END)):
        gin.rotation_euler.z = z0 + (0.10 if i % 2 else -0.10)
        gin.keyframe_insert("rotation_euler", frame=f)

# ---------------------------------------------------------------- construção
def group(prefixos):
    return [o for o in obs if any(o.name.startswith(p) for p in prefixos)]

# pilares e travessas sobem entre 0:20 e 0:29
for i, ob in enumerate(sorted(group(["pilar_"]), key=lambda o: o.location.y)):
    f0 = 600 + i * 25
    rise(ob, f0, f0 + 210, ob.location.z, 7.0)
for i, ob in enumerate(sorted(group(["travessa_"]), key=lambda o: o.location.y)):
    f0 = 760 + i * 22
    rise(ob, f0, f0 + 190, ob.location.z, 0.9)

# vigas chegam içadas entre 1:10 e 1:18; laje desce em seguida
for i, ob in enumerate(group(["viga_0", "viga_1", "viga_2"])):
    pop_hidden = 2050
    ob.keyframe_insert("location", frame=pop_hidden)
    z_final = ob.location.z
    y_final = ob.location.y
    ob.location.z = z_final + 16
    ob.location.y = y_final - 26
    ob.keyframe_insert("location", frame=pop_hidden)
    ob.location.z = z_final
    ob.location.y = y_final
    ob.keyframe_insert("location", frame=2340 + i * 30)

laje = obs.get("laje")
if laje:
    z_final = laje.location.z
    laje.location.z = z_final + 24
    laje.keyframe_insert("location", frame=2340)
    laje.location.z = z_final
    laje.keyframe_insert("location", frame=2540)
    # antes disso, a laje ainda não foi concretada
    for fc in laje.animation_data.action.fcurves:
        const_keys(fc, "BEZIER")

# detalhes aparecem depois da laje
for ob in group(["apoio_", "laje_transicao", "sarjeta_", "barreira_", "tubo_", "bueiro", "junta"]):
    pop(ob, 2560 + random.randint(0, 180))

print("animação aplicada", flush=True)

# ---------------------------------------------------------------- câmeras mais vivas
n = 0
for ob in obs:
    if not ob.name.startswith("cam_") or not ob.animation_data:
        continue
    for fc in ob.animation_data.action.fcurves:
        kps = fc.keyframe_points
        if len(kps) < 2:
            continue
        p0, p1 = kps[0].co[1], kps[-1].co[1]
        kps[-1].co[1] = p0 + (p1 - p0) * 3.2
    n += 1
print("câmeras reforçadas:", n, flush=True)

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("salvo", DST, flush=True)
