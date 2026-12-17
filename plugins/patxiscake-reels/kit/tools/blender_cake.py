# Tarta de queso vasca en 3D para los reels (Blender en modo script, reproducible, sin assets externos).
#   /Applications/Blender.app/Contents/MacOS/Blender -b -P tools/blender_cake.py -- bake OUT_DIR [FRAMES]
#   /Applications/Blender.app/Contents/MacOS/Blender -b -P tools/blender_cake.py -- hero OUT_DIR [FRAMES]
# bake: la tarta dentro de un horno muy caliente; las resistencias se encienden y la superficie pasa de
#       crema pálida a tostada casi negra.
# hero: la tarta sobre una tabla con su papel de horno arrugado y una porción cortada; gira hasta enseñar
#       el interior cremoso.
# Estilo: colores planos y contorno marrón (Freestyle) para que case con los dibujos a rotulador.
# Salida: OUT_DIR/<shot>_####.png a 1080×1920 y 30 fps.
import bpy, bmesh, sys, math, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, OUT = argv[0], argv[1]
FRAMES = int(argv[2]) if len(argv) > 2 else {"bake": 206, "hero": 140}[SHOT]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = 30
sc.frame_start, sc.frame_end = 1, FRAMES
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = os.path.join(OUT, f"{SHOT}_")
sc.view_settings.view_transform = "Standard"
try:
    sc.eevee.use_shadows = True
except AttributeError:
    pass

# contorno a rotulador
sc.render.use_freestyle = True
sc.render.line_thickness_mode = "ABSOLUTE"
sc.render.line_thickness = 3.2
ls = sc.view_layers[0].freestyle_settings.linesets.new("ink")
ls.select_by_visibility = True
ls.select_silhouette = True
ls.select_border = True
ls.select_crease = False
ls.linestyle.color = (0.16, 0.09, 0.05)
ls.linestyle.thickness = 3.2

world = bpy.data.worlds.new("w"); sc.world = world
world.use_nodes = True
bgnode = world.node_tree.nodes["Background"]

def srgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1,)

def principled(name, color, rough=0.6, emit=None, emit_strength=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = emit
        b.inputs["Emission Strength"].default_value = emit_strength
    return m

def emission(name, color, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = color; em.inputs[1].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    return m, em

H = 0.9  # alto de la tarta

def crust_material():
    """Superficie: crema pálida (burn=0) → caramelizada de abajo dorada a arriba casi negra (burn=1)."""
    m = bpy.data.materials.new("crust"); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.55
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    noise = N.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 3.2
    noise.inputs["Detail"].default_value = 8.0
    L.new(tc.outputs["Object"], noise.inputs["Vector"])
    zh = N.new("ShaderNodeMath"); zh.operation = "MULTIPLY"; zh.inputs[1].default_value = 1 / H
    L.new(sep.outputs["Z"], zh.inputs[0])
    nz = N.new("ShaderNodeMath"); nz.operation = "SUBTRACT"; nz.inputs[1].default_value = 0.5
    L.new(noise.outputs["Fac"], nz.inputs[0])
    nz2 = N.new("ShaderNodeMath"); nz2.operation = "MULTIPLY"; nz2.inputs[1].default_value = 0.55
    L.new(nz.outputs[0], nz2.inputs[0])
    add = N.new("ShaderNodeMath"); add.operation = "ADD"
    L.new(zh.outputs[0], add.inputs[0]); L.new(nz2.outputs[0], add.inputs[1])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = srgb("#e3a453")
    # tostada marrón (no negra): el equipo la quiere «marroncita»
    cr.elements[1].position = 1.0; cr.elements[1].color = srgb("#5a2d12")
    for pos, hx in [(0.45, "#c98236"), (0.72, "#995222"), (0.88, "#7a3f18")]:
        e = cr.elements.new(pos); e.color = srgb(hx)
    L.new(add.outputs[0], ramp.inputs[0])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    mix.inputs["A"].default_value = srgb("#f6e2a8")
    L.new(ramp.outputs[0], mix.inputs["B"])
    L.new(mix.outputs["Result"], b.inputs["Base Color"])
    mix.inputs["Factor"].default_value = 1.0
    return m, mix

def interior_material():
    m = bpy.data.materials.new("inside"); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.35
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    # radio: más cremoso (claro y brillante) en el centro, algo más cuajado cerca de la corteza
    vl = N.new("ShaderNodeVectorMath"); vl.operation = "LENGTH"
    cx = N.new("ShaderNodeCombineXYZ")
    L.new(sep.outputs["X"], cx.inputs["X"]); L.new(sep.outputs["Y"], cx.inputs["Y"])
    L.new(cx.outputs[0], vl.inputs[0])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = srgb("#fff0b8")
    cr.elements[1].position = 1.0; cr.elements[1].color = srgb("#f2c46c")
    L.new(vl.outputs["Value"], ramp.inputs[0])
    L.new(ramp.outputs[0], b.inputs["Base Color"])
    return m

def lathe(name, profile, seg=144, wobble=None):
    """Malla de revolución a partir de un perfil [(r, z), ...] (de abajo/centro hacia arriba/centro)."""
    bm = bmesh.new()
    rings = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        ring = []
        for j, (r, z) in enumerate(profile):
            rr, zz = r, z
            if wobble:
                rr, zz = wobble(a, j, r, z)
            ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), zz)))
        rings.append(ring)
    for i in range(seg):
        A, B = rings[i], rings[(i + 1) % seg]
        for j in range(len(profile) - 1):
            bm.faces.new((A[j], B[j], B[j + 1], A[j + 1]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    return ob

def make_cake(with_paper=True, cut=False):
    root = bpy.data.objects.new("cake-root", None); sc.collection.objects.link(root)
    crust, burn = crust_material()
    # perfil: base plana, pared casi recta, borde superior hinchado y centro algo hundido (típico de la vasca)
    prof = [(0.0, 0.0), (0.96, 0.0), (1.0, 0.04), (1.0, 0.70), (0.99, 0.80), (0.95, 0.88), (0.86, 0.91),
            (0.7, 0.88), (0.45, 0.85), (0.2, 0.84), (0.0, 0.84)]
    def wob(a, j, r, z):
        k = 0.018 * math.sin(7 * a + 0.6) + 0.012 * math.sin(13 * a + 2.1) + 0.008 * math.sin(23 * a)
        if 3 <= j <= 7:
            return r + k * (1 if j < 7 else 0.5), z + (0.025 * math.sin(5 * a + 1.3) if j >= 4 else 0)
        return r, z
    cake = lathe("cake", prof, wobble=wob)
    cake.data.materials.append(crust)
    cake.parent = root
    paper = None
    if with_paper:
        # papel de horno: tubo que se abre hacia arriba, con pliegues y el borde de arriba irregular
        pprof = [(1.025, -0.01), (1.03, 0.2), (1.04, 0.42), (1.06, 0.62), (1.12, 0.78), (1.2, 0.9)]
        def pw(a, j, r, z):
            amp = 0.004 + 0.03 * (j / (len(pprof) - 1)) ** 1.4
            folds = math.sin(19 * a) * 0.6 + math.sin(31 * a + 1.7) * 0.3 + math.sin(7 * a + 0.4) * 0.5
            rr = r + amp * folds
            zz = z
            if j == len(pprof) - 1:
                zz = z + 0.05 * math.sin(4 * a + 0.8) + 0.04 * math.sin(9 * a + 2.0) + 0.025 * math.sin(17 * a)
            return rr, zz
        paper = lathe("paper", pprof, seg=220, wobble=pw)
        sol = paper.modifiers.new("thick", "SOLIDIFY"); sol.thickness = 0.012
        paper.data.materials.append(principled("paper", srgb("#ecdcbc"), 0.85))
        paper.parent = root
    if cut:
        inside = interior_material()
        # cuña de 55° que quita una porción mirando a −Y
        bm = bmesh.new()
        half = math.radians(55) / 2
        R = 1.7
        c0 = bm.verts.new((0, 0, -0.2)); c1 = bm.verts.new((0, 0, 1.5))
        n = 8
        bot, top = [], []
        for i in range(n + 1):
            a = -math.pi / 2 - half + 2 * half * i / n
            bot.append(bm.verts.new((R * math.cos(a), R * math.sin(a), -0.2)))
            top.append(bm.verts.new((R * math.cos(a), R * math.sin(a), 1.5)))
        for i in range(n):
            bm.faces.new((bot[i], bot[i + 1], top[i + 1], top[i]))
            bm.faces.new((c0, bot[i + 1], bot[i]))
            bm.faces.new((c1, top[i], top[i + 1]))
        bm.faces.new((c0, bot[0], top[0], c1))
        bm.faces.new((c0, c1, top[n], bot[n]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new("wedge"); bm.to_mesh(me); bm.free()
        wedge = bpy.data.objects.new("wedge", me); sc.collection.objects.link(wedge)
        wedge.data.materials.append(inside)
        wedge.parent = root
        wedge.hide_render = True; wedge.display_type = "WIRE"
        for ob in [cake] + ([paper] if paper else []):
            bo = ob.modifiers.new("cut", "BOOLEAN")
            bo.operation = "DIFFERENCE"; bo.object = wedge; bo.solver = "EXACT"
            bo.material_mode = "TRANSFER"
    return root, cake, burn

def ease_all(obj):
    ad = obj.animation_data
    if not ad or not ad.action:
        return
    try:
        curves = ad.action.fcurves
    except AttributeError:
        curves = [fc for layer in ad.action.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves]
    for fc in curves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"; kp.easing = "AUTO"
            kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"

def camera(lens):
    bpy.ops.object.camera_add()
    cam = bpy.context.object; sc.camera = cam; cam.data.lens = lens
    tgt = bpy.data.objects.new("target", None); sc.collection.objects.link(tgt)
    tc = cam.constraints.new("TRACK_TO"); tc.target = tgt
    tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
    return cam, tgt

def key(ob, path, frames_vals):
    for f, v in frames_vals:
        setattr(ob, path, v); ob.keyframe_insert(path, frame=f)

if SHOT == "hero":
    CREAM = srgb("#fff3dc")
    bgnode.inputs[0].default_value = CREAM; bgnode.inputs[1].default_value = 1.0
    sc.render.film_transparent = True
    sc.render.image_settings.color_mode = "RGBA"
    # tabla de madera
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1.5, depth=0.09, location=(0, 0, -0.045))
    board = bpy.context.object; board.data.materials.append(principled("board", srgb("#c99561"), 0.7))
    root, cake, burn = make_cake(with_paper=True, cut=True)
    bpy.ops.object.light_add(type="SUN"); sun = bpy.context.object
    sun.data.energy = 2.4; sun.rotation_euler = (math.radians(40), math.radians(-25), math.radians(20))
    sun.data.angle = math.radians(12)
    bpy.ops.object.light_add(type="AREA", location=(-3, -4, 4)); fill = bpy.context.object
    fill.data.energy = 220; fill.data.size = 6
    fill.rotation_euler = (math.radians(55), 0, math.radians(-35))
    cam, tgt = camera(32)
    tgt.location = (0, 0, 0.42)
    key(cam, "location", [(1, Vector((0, -5.2, 3.6))), (FRAMES, Vector((0, -4.8, 3.0)))])
    # entra con rebote y gira hasta enseñar el corte
    key(root, "scale", [(1, (0.0, 0.0, 0.0)), (9, (1.08, 1.08, 0.9)), (13, (0.97, 0.97, 1.05)), (17, (1, 1, 1))])
    key(root, "rotation_euler", [(1, (0, 0, math.radians(-150))), (int(FRAMES * 0.72), (0, 0, math.radians(8))),
                                 (FRAMES, (0, 0, math.radians(14)))])
    ease_all(cam); ease_all(root)

if SHOT == "bake":
    bgnode.inputs[0].default_value = srgb("#1b0f09"); bgnode.inputs[1].default_value = 1.0
    wall = principled("wall", srgb("#3b2a20"), 0.5)
    # interior del horno: fondo, laterales, techo y suelo
    for loc, rot, sx, sy in [((0, 2.6, 0.9), (math.pi / 2, 0, 0), 6, 5), ((-2.6, 0, 0.9), (0, math.pi / 2, 0), 5, 6),
                             ((2.6, 0, 0.9), (0, math.pi / 2, 0), 5, 6), ((0, 0, 3.0), (0, 0, 0), 6, 6),
                             ((0, 0, -1.0), (0, 0, 0), 6, 6)]:
        bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
        p = bpy.context.object; p.scale = (sx, sy, 1); p.data.materials.append(wall)
    # rejilla
    rack = principled("rack", srgb("#9a9086"), 0.3)
    for i in range(9):
        x = -2.0 + i * 0.5
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.025, depth=3.0, location=(x, 0.3, -0.05), rotation=(math.pi / 2, 0, 0))
        bpy.context.object.data.materials.append(rack)
    # resistencias en zigzag, arriba y abajo, que se ponen al rojo
    coil_mat, coil_em = emission("coil", srgb("#ff5a1f"), 0.2)
    def coil(z):
        cu = bpy.data.curves.new("coil", "CURVE"); cu.dimensions = "3D"
        sp = cu.splines.new("POLY")
        pts = []
        for i in range(9):
            x = -2.0 + i * 0.5
            pts += [(x, -0.9 if i % 2 == 0 else 1.6, z)]
        sp.points.add(len(pts) - 1)
        for p, co in zip(sp.points, pts):
            p.co = (*co, 1)
        cu.bevel_depth = 0.05; cu.bevel_resolution = 3
        ob = bpy.data.objects.new("coil", cu); sc.collection.objects.link(ob)
        ob.data.materials.append(coil_mat)
    coil(2.75)
    root, cake, burn = make_cake(with_paper=True, cut=False)
    root.location = (0, 0.1, 0.0)
    lights = []
    for loc in [(0, 0, 2.5), (0, 0, -0.6), (-1.6, -1.0, 1.4), (1.6, -1.0, 1.4)]:
        bpy.ops.object.light_add(type="POINT", location=loc)
        L = bpy.context.object; L.data.color = (1.0, 0.55, 0.25); L.data.shadow_soft_size = 0.6
        lights.append(L)
    bpy.ops.object.light_add(type="AREA", location=(0, -4.5, 2.2)); front = bpy.context.object
    front.data.energy = 220; front.data.size = 4; front.data.color = (1.0, 0.85, 0.7)
    front.rotation_euler = (math.radians(70), 0, 0)
    cam, tgt = camera(28)
    key(tgt, "location", [(1, Vector((0, 0.1, 0.45))), (FRAMES, Vector((0, 0.1, 0.45)))])
    key(cam, "location", [(1, Vector((0, -5.2, 3.0))), (FRAMES, Vector((0.2, -4.3, 2.8)))])
    # se enciende el horno (0–1 s), la tarta sube un poco y se tuesta (1–3,7 s)
    for f, e, w in [(1, 0.3, 30), (30, 3.2, 220), (FRAMES, 3.6, 250)]:
        coil_em.inputs[1].default_value = e; coil_em.inputs[1].keyframe_insert("default_value", frame=f)
        for L in lights[:2]:
            L.data.energy = w; L.data.keyframe_insert("energy", frame=f)
        for L in lights[2:]:
            L.data.energy = w * 0.5; L.data.keyframe_insert("energy", frame=f)
    for f, v in [(1, 0.0), (24, 0.0), (112, 1.0)]:
        burn.inputs["Factor"].default_value = v; burn.inputs["Factor"].keyframe_insert("default_value", frame=f)
    key(cake, "scale", [(1, (1, 1, 0.9)), (100, (1, 1, 1.04)), (FRAMES, (1, 1, 1.02))])
    ease_all(cam); ease_all(tgt); ease_all(cake)

os.makedirs(OUT, exist_ok=True)
if len(argv) > 3:  # prueba: un solo fotograma → OUT/<shot>_still_<f>.png
    for f in argv[3].split(","):
        sc.frame_set(int(f)); sc.render.filepath = os.path.join(OUT, f"{SHOT}_still_{f}.png")
        bpy.ops.render.render(write_still=True)
    sys.exit(0)
bpy.ops.render.render(animation=True)
print("DONE", SHOT, FRAMES, "frames")
