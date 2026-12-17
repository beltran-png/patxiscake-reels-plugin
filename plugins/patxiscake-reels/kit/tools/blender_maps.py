# Planos de mapa en 3D para los reels (Blender en modo script, reproducible).
#   /Applications/Blender.app/Contents/MacOS/Blender -b -P tools/blender_maps.py -- intro OUT_DIR
#   /Applications/Blender.app/Contents/MacOS/Blender -b -P tools/blender_maps.py -- route OUT_DIR
# intro: vuelo desde toda la península hasta Bilbao, con un pin que cae (assets/maps/iberia-2x.png).
# route: mapa de Eurasia inclinado, arco Bilbao → Seúl que se dibuja con un avión (assets/maps/eurasia-2x.png).
# Salida: OUT_DIR/<shot>_####.png a 1080×1920 y 30 fps. Las coordenadas (u, v) son fracciones de la imagen
# del mapa medidas a ojo sobre una rejilla (v desde arriba).
import bpy, sys, math, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, OUT = argv[0], argv[1]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FPS = 30

MAPS = {
    "intro": dict(img="assets/maps/iberia-fade.png", frames=78, pts={"bilbao": (0.50, 0.262)}),
    "route": dict(img="assets/maps/eurasia-fade.png", frames=96, rot=52, pts={"bilbao": (0.115, 0.465), "seoul": (0.815, 0.53)}),
    # reel 05: zoom a San Sebastián (Donostia) y ruta Donostia → Seúl, más largos para cubrir la escena
    "origin": dict(kind="intro", img="assets/maps/iberia-fade.png", frames=176, pts={"bilbao": (0.541, 0.254)}),
    "route-ss": dict(kind="route", img="assets/maps/eurasia-fade.png", frames=130, rot=52, pts={"bilbao": (0.119, 0.462), "seoul": (0.815, 0.53)}),
}
cfg = MAPS[SHOT]
KIND = cfg.get("kind", SHOT)

# ---------------------------------------------------------------- escena
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, cfg["frames"]
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = os.path.join(OUT, f"{SHOT}_")
sc.view_settings.view_transform = "Standard"
world = bpy.data.worlds.new("w"); sc.world = world
world.use_nodes = True
SEA = (0.485, 0.776, 0.973, 1)  # mar del mapa (185, 228, 252) en lineal
world.node_tree.nodes["Background"].inputs[0].default_value = SEA
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0

def emission_mat(name, color=None, image=None, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[1].default_value = strength
    if image:
        tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(image)
        tex.interpolation = "Cubic"
        nt.links.new(tex.outputs[0], em.inputs[0])
    else:
        em.inputs[0].default_value = color
    nt.links.new(em.outputs[0], out.inputs[0])
    return m

def toon_mat(name, color):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Roughness"].default_value = 0.6
    return m

# mapa: plano con la proporción de la imagen, 20 unidades de ancho
img_path = os.path.join(ROOT, cfg["img"])
img = bpy.data.images.load(img_path)
W = 20.0; H = W * img.size[1] / img.size[0]
bpy.ops.mesh.primitive_plane_add(size=1)
plane = bpy.context.object; plane.scale = (W, H, 1)
ROT = math.radians(cfg.get("rot", 0)); plane.rotation_euler.z = ROT
plane.data.materials.append(emission_mat("map", image=img_path))
# fondo de mar alrededor para que nunca se vea el borde
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, -0.01))
sea = bpy.context.object; sea.scale = (W * 6, H * 6, 1)
sea.data.materials.append(emission_mat("sea", color=SEA))

def uv(u, v):
    x, y = (u - 0.5) * W, (0.5 - v) * H
    return Vector((x * math.cos(ROT) - y * math.sin(ROT), x * math.sin(ROT) + y * math.cos(ROT), 0))

bpy.ops.object.light_add(type="SUN", location=(0, 0, 10))
sun = bpy.context.object; sun.data.energy = 3.0; sun.rotation_euler = (math.radians(35), math.radians(15), 0)

def make_pin(at, name, color=(0.807, 0.056, 0.025, 1)):
    red = emission_mat(name + "-m", color=color)
    dark = emission_mat(name + "-o", color=(0.23, 0.14, 0.09, 1))
    bpy.ops.mesh.primitive_cone_add(radius1=0.22, depth=0.7, location=(0, 0, 0.35), rotation=(math.pi, 0, 0))
    cone = bpy.context.object; cone.data.materials.append(red)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 0.8))
    head = bpy.context.object; head.data.materials.append(red)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(0, 0.0, 0.8))
    dot = bpy.context.object; dot.scale = (1, 1, 1); dot.location = (0, -0.26, 0.82); dot.data.materials.append(emission_mat(name + "-w", color=(1, 1, 1, 1)))
    bpy.ops.mesh.primitive_circle_add(radius=0.28, fill_type="NGON", location=(0, 0, 0.005))
    shadow = bpy.context.object; shadow.data.materials.append(emission_mat(name + "-s", color=(0.45, 0.6, 0.55, 1)))
    bpy.ops.object.empty_add(location=at)
    root = bpy.context.object; root.name = name
    for o in (cone, head, dot): o.parent = root
    shadow.location = at + Vector((0, 0, 0.005)); shadow.scale = (1.4, 1.4, 1)
    return root, shadow, dark

# cámara
bpy.ops.object.camera_add()
cam = bpy.context.object; sc.camera = cam
cam.data.lens = 35
bpy.ops.object.empty_add(location=(0, 0, 0))
target = bpy.context.object
tc = cam.constraints.new("TRACK_TO"); tc.target = target; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"

def ease_all(obj):
    ad = obj.animation_data
    if not ad or not ad.action:
        return
    try:
        curves = ad.action.fcurves
    except AttributeError:  # acciones por capas (Blender 4.4+)
        curves = [fc for layer in ad.action.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves]
    for fc in curves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"; kp.easing = "AUTO"
            kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"

if KIND == "intro":
    b = uv(*cfg["pts"]["bilbao"])
    # 1: toda la península, alto e inclinado → 2: baja rápido hacia Bilbao
    target.location = Vector((0, 0.3, 0)); target.keyframe_insert("location", frame=1)
    cam.location = Vector((0, -4.0, 22)); cam.keyframe_insert("location", frame=1)
    target.location = b + Vector((0, 0.35, 0)); target.keyframe_insert("location", frame=44)
    cam.location = b + Vector((0, -3.6, 6.4)); cam.keyframe_insert("location", frame=44)
    target.location = b + Vector((0, 0.3, 0)); target.keyframe_insert("location", frame=cfg["frames"])
    cam.location = b + Vector((0.3, -3.1, 5.6)); cam.keyframe_insert("location", frame=cfg["frames"])
    ease_all(cam); ease_all(target)
    pin, shadow, _ = make_pin(b, "pin")
    # el pin cae del cielo con rebote (frames 36–52)
    for f, z, s in [(1, 9.0, 0.0), (34, 9.0, 0.0), (35, 6.0, 1.0), (44, 0.0, 1.0), (48, 0.45, 1.0), (52, 0.0, 1.0)]:
        pin.location = b + Vector((0, 0, z)); pin.scale = (s, s, s)
        pin.keyframe_insert("location", frame=f); pin.keyframe_insert("scale", frame=f)
    # aplastamiento al tocar el suelo
    for f, sx, sz in [(44, 1.0, 1.0), (45, 1.3, 0.7), (47, 0.92, 1.12), (50, 1.0, 1.0)]:
        pin.scale = (sx, sx, sz); pin.keyframe_insert("scale", frame=f)
    for f, s in [(1, 0.0), (40, 0.0), (44, 1.0)]:
        shadow.scale = (s * 0.9, s * 0.9, 1); shadow.keyframe_insert("scale", frame=f)

if KIND == "route":
    a = uv(*cfg["pts"]["bilbao"]); z = uv(*cfg["pts"]["seoul"])
    # arco Bilbao → Seúl (curva 3D que sube sobre el mapa)
    cu = bpy.data.curves.new("arc", "CURVE"); cu.dimensions = "3D"
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(2)
    mid = (a + z) / 2 + Vector((-0.9, 0.4, 1.4))
    for p, co in zip(sp.bezier_points, [a + Vector((0, 0, 0.05)), mid, z + Vector((0, 0, 0.05))]):
        p.co = co; p.handle_left_type = p.handle_right_type = "AUTO"
    cu.bevel_depth = 0.07; cu.bevel_resolution = 4
    arc = bpy.data.objects.new("arc", cu); sc.collection.objects.link(arc)
    arc.data.materials.append(emission_mat("arcm", color=(0.807, 0.056, 0.025, 1)))
    cu.bevel_factor_start = 0.0
    cu.bevel_factor_end = 0.0; cu.keyframe_insert("bevel_factor_end", frame=8)
    cu.bevel_factor_end = 1.0; cu.keyframe_insert("bevel_factor_end", frame=70)
    # avión: cuerpo + alas, sigue la curva
    body = toon_mat("plane", (1, 1, 1, 1))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22); fus = bpy.context.object; fus.scale = (2.4, 0.8, 0.8); fus.data.materials.append(body)
    bpy.ops.mesh.primitive_cube_add(size=1); wing = bpy.context.object; wing.scale = (0.35, 1.5, 0.05); wing.data.materials.append(toon_mat("wing", (0.75, 0.88, 0.97, 1)))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.42, 0, 0.18)); tail = bpy.context.object; tail.scale = (0.18, 0.05, 0.35); tail.data.materials.append(toon_mat("tail", (0.91, 0.26, 0.17, 1)))
    bpy.ops.object.empty_add(); pl = bpy.context.object
    for o in (fus, wing, tail): o.parent = pl
    pl.scale = (1.3, 1.3, 1.3)
    fol = pl.constraints.new("FOLLOW_PATH"); fol.target = arc; fol.use_curve_follow = True; fol.forward_axis = "FORWARD_X"
    cu.use_path = True; cu.path_duration = 100
    fol.offset_factor = 0.0; fol.keyframe_insert("offset_factor", frame=8)
    fol.offset_factor = 1.0; fol.keyframe_insert("offset_factor", frame=70)
    pl.scale = (0, 0, 0); pl.keyframe_insert("scale", frame=6)
    pl.scale = (1.3, 1.3, 1.3); pl.keyframe_insert("scale", frame=12)
    pl.keyframe_insert("scale", frame=70)
    pl.scale = (0, 0, 0); pl.keyframe_insert("scale", frame=76)
    p1, s1, _ = make_pin(a, "pinA", (0.07, 0.28, 0.85, 1))
    p2, s2, _ = make_pin(z, "pinB")
    for pin, f0 in ((p1, 1), (p2, 66)):
        pin.scale = (0, 0, 0); pin.keyframe_insert("scale", frame=f0)
        pin.scale = (1.9, 1.9, 1.9); pin.keyframe_insert("scale", frame=f0 + 6)
        pin.scale = (1.5, 1.5, 1.5); pin.keyframe_insert("scale", frame=f0 + 10)
    # cámara: empieza sobre Europa y se abre hasta ver toda la ruta
    target.location = a + Vector((0.6, 0.2, 0)); target.keyframe_insert("location", frame=1)
    cam.location = a + Vector((0.6, -3.5, 7.5)); cam.keyframe_insert("location", frame=1)
    mid2 = (a + z) / 2
    target.location = mid2 + Vector((0, 0.2, 0)); target.keyframe_insert("location", frame=72)
    cam.location = mid2 + Vector((0, -8.0, 24.0)); cam.keyframe_insert("location", frame=72)
    target.location = mid2 + Vector((0, 0.2, 0)); target.keyframe_insert("location", frame=cfg["frames"])
    cam.location = mid2 + Vector((0, -7.8, 23.4)); cam.keyframe_insert("location", frame=cfg["frames"])
    ease_all(cam); ease_all(target); ease_all(pl)

os.makedirs(OUT, exist_ok=True)
bpy.ops.render.render(animation=True)
print("DONE", SHOT, cfg["frames"], "frames")
