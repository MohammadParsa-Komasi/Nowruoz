import bpy
import math
import os
import random

from mathutils import Vector

random.seed(15)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)


def material(name, color, roughness=0.9):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True

    bsdf = mat.node_tree.nodes.get("Principled BSDF")

    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1)
        bsdf.inputs["Roughness"].default_value = roughness

    return mat


grass_mat = material("Spring Grass", (0.22, 0.48, 0.19))
road_mat = material("Village Road", (0.55, 0.36, 0.20))
water_mat = material("River Water", (0.10, 0.42, 0.65))
wall_mat = material("House Walls", (0.78, 0.62, 0.40))
roof_mat = material("Terracotta Roof", (0.55, 0.19, 0.12))
roof_blue = material("Blue Roof", (0.22, 0.36, 0.52))
wood_mat = material("Wood", (0.34, 0.19, 0.09))
leaf_mat = material("Tree Leaves", (0.12, 0.34, 0.12))
leaf_light = material("Light Leaves", (0.30, 0.52, 0.17))
flower_mat = material("Flowers", (0.95, 0.65, 0.25))
stone_mat = material("Stone", (0.38, 0.39, 0.35))


def cube(name, location, scale, mat, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(
        location=False,
        rotation=False,
        scale=True
    )
    obj.data.materials.append(mat)

    if bevel:
        mod = obj.modifiers.new("Soft Edges", "BEVEL")
        mod.width = bevel
        mod.segments = 2

    return obj


def sphere(name, location, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=10,
        ring_count=6,
        location=location
    )
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    return obj


def cylinder(name, location, radius, depth, mat):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=8,
        radius=radius,
        depth=depth,
        location=location
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    return obj


def path(name, points, bevel, mat):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 16
    curve.bevel_depth = bevel
    curve.bevel_resolution = 3

    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)

    for point, coordinate in zip(spline.bezier_points, points):
        point.co = coordinate
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"

    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def create_tree(x, y, size=1):
    cylinder(
        "Tree Trunk",
        (x, y, 0.65 * size),
        0.18 * size,
        1.3 * size,
        wood_mat
    )

    sphere(
        "Tree Crown",
        (x, y, 1.8 * size),
        (0.85 * size, 0.85 * size, 0.9 * size),
        leaf_mat
    )

    sphere(
        "Tree Crown Light",
        (x + 0.25 * size, y - 0.15 * size, 2.1 * size),
        (0.55 * size, 0.55 * size, 0.55 * size),
        leaf_light
    )


def create_house(x, y, size=1, blue=False):
    wall_height = 1.8 * size

    cube(
        "Traditional House",
        (x, y, wall_height / 2),
        (3.5 * size, 3 * size, wall_height),
        wall_mat,
        0.12
    )

    roof = roof_blue if blue else roof_mat

    cube(
        "House Roof",
        (x, y, wall_height + 0.15 * size),
        (4.0 * size, 3.5 * size, 0.45 * size),
        roof,
        0.12
    )

    cube(
        "House Door",
        (x, y - 1.52 * size, 0.7 * size),
        (0.75 * size, 0.12, 1.4 * size),
        wood_mat,
        0.05
    )

    cube(
        "Window",
        (x + 1.05 * size, y - 1.56 * size, 1.15 * size),
        (0.55 * size, 0.1, 0.55 * size),
        roof_blue,
        0.03
    )


def create_bridge():
    cube(
        "Bridge",
        (0, -5.2, 0.35),
        (4.2, 1.3, 0.25),
        wood_mat,
        0.08
    )

    for x in [-1.7, -1.1, -0.5, 0.1, 0.7, 1.3, 1.7]:
        cube(
            "Bridge Plank",
            (x, -5.2, 0.5),
            (0.12, 1.3, 0.12),
            wall_mat
        )


def create_flower(x, y):
    sphere(
        "Spring Flower",
        (x, y, 0.12),
        (0.12, 0.12, 0.12),
        flower_mat
    )


cube(
    "Main Ground",
    (0, 0, -0.25),
    (40, 24, 0.5),
    grass_mat
)

path(
    "Village Road",
    [
        (-17, 1, 0.05),
        (-9, 0.2, 0.05),
        (-3, 1, 0.05),
        (4, 0.5, 0.05),
        (10, -0.4, 0.05),
        (17, -1, 0.05)
    ],
    1.25,
    road_mat
)

cube(
    "River",
    (0, -5.2, 0.02),
    (40, 1.6, 0.1),
    water_mat
)

create_bridge()

houses = [
    (-13, 6, 1.1, False),
    (-7, 7, 0.9, True),
    (7, 7, 1.0, False),
    (13, 5, 1.1, True),
    (-13, -1, 0.9, True),
    (12, -1, 1.0, False),
    (-8, -9, 0.9, False),
    (8, -9, 1.0, True)
]

for x, y, size, blue in houses:
    create_house(x, y, size, blue)

tree_positions = [
    (-18, 8), (-16, 3), (-18, -3),
    (-15, -8), (-10, 10), (-5, 9),
    (4, 10), (10, 10), (17, 8),
    (18, 2), (17, -5), (14, -9),
    (3, -10), (-3, -10)
]

for x, y in tree_positions:
    create_tree(
        x,
        y,
        random.uniform(0.8, 1.2)
    )

for _ in range(100):
    x = random.uniform(-18, 18)
    y = random.uniform(-10, 10)

    if abs(y + 5.2) < 1.5:
        continue

    if abs(y) < 1.4:
        continue

    create_flower(x, y)

for _ in range(35):
    x = random.uniform(-18, 18)
    y = random.uniform(-10, 10)

    sphere(
        "Village Stone",
        (x, y, 0.12),
        (
            random.uniform(0.12, 0.25),
            random.uniform(0.12, 0.25),
            0.12
        ),
        stone_mat
    )

bpy.ops.object.light_add(
    type="SUN",
    location=(0, 0, 20)
)

sun = bpy.context.object
sun.data.energy = 2
sun.rotation_euler = (
    math.radians(25),
    math.radians(-25),
    math.radians(-30)
)

bpy.ops.object.camera_add(
    location=(0, -3, 32)
)

camera = bpy.context.object
camera.rotation_euler = (
    math.radians(8),
    0,
    0
)

camera.data.type = "ORTHO"
camera.data.ortho_scale = 43

scene = bpy.context.scene
scene.camera = camera

scene.render.engine = "BLENDER_EEVEE"

scene.render.resolution_x = 2560
scene.render.resolution_y = 1440
scene.render.resolution_percentage = 100

scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"

scene.render.film_transparent = False

scene.world.color = (0.45, 0.55, 0.65)

scene.view_settings.view_transform = "Standard"

scene.render.filepath = "//village_background.png"

scene.camera.data.lens = 50

scene.render.image_settings.color_depth = "8"

scene.render.engine = "BLENDER_EEVEE"

scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"

scene.render.film_transparent = False

scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0
scene.view_settings.gamma = 1

scene.world.use_nodes = True

world_bg = scene.world.node_tree.nodes.get("Background")
world_bg.inputs["Color"].default_value = (0.5, 0.6, 0.8, 1)
world_bg.inputs["Strength"].default_value = 0.8

sun.data.energy = 3
sun.data.color = (1.0, 0.9, 0.75)

bpy.ops.render.render(write_still=True)

project_root = os.path.dirname(bpy.data.filepath)

if not project_root:
    project_root = os.getcwd()

output_folder = os.path.join(
    project_root,
    "assets",
    "images",
    "environment"
)

os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(
    output_folder,
    "village_background.png"
)

scene.render.filepath = output_file

bpy.ops.render.render(write_still=True)

print("VILLAGE BACKGROUND CREATED:")
print(output_file)
