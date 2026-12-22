import bpy
import math
import os
from mathutils import Vector

project_dir = bpy.path.abspath("//")

output_dir = os.path.join(
    project_dir,
    "assets",
    "images",
    "player"
)

os.makedirs(output_dir, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)


def create_material(name, color, metallic=0):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1)
    material.use_nodes = True

    principled = material.node_tree.nodes.get(
        "Principled BSDF"
    )

    principled.inputs["Base Color"].default_value = (
        *color,
        1
    )

    principled.inputs["Metallic"].default_value = metallic
    principled.inputs["Roughness"].default_value = 0.65

    return material


skin = create_material(
    "Skin",
    (0.82, 0.56, 0.38)
)

hair = create_material(
    "Black Hair",
    (0.025, 0.018, 0.025)
)

red = create_material(
    "Red Jacket",
    (0.75, 0.035, 0.045)
)

white = create_material(
    "White Shirt",
    (0.92, 0.92, 0.85)
)

blue = create_material(
    "Blue Pants",
    (0.035, 0.12, 0.42)
)

shoe = create_material(
    "Shoes",
    (0.045, 0.035, 0.025)
)

brown = create_material(
    "Backpack",
    (0.28, 0.11, 0.035)
)

eye = create_material(
    "Eyes",
    (0.015, 0.01, 0.008)
)


def add_cube(name, location, scale, material, bevel=0.08):
    bpy.ops.mesh.primitive_cube_add(
        size=1,
        location=location
    )

    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale

    bpy.ops.object.transform_apply(
        location=False,
        rotation=False,
        scale=True
    )

    if bevel > 0:
        modifier = obj.modifiers.new(
            "Rounded Edges",
            "BEVEL"
        )

        modifier.width = bevel
        modifier.segments = 4

    obj.data.materials.append(material)

    return obj


def add_sphere(name, location, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32,
        ring_count=24,
        location=location
    )

    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(material)

    bpy.ops.object.shade_smooth()

    return obj


# Shoes

add_cube(
    "Left Shoe",
    (-0.22, -0.08, 0.16),
    (0.34, 0.48, 0.25),
    shoe
)

add_cube(
    "Right Shoe",
    (0.22, -0.08, 0.16),
    (0.34, 0.48, 0.25),
    shoe
)


# Legs

add_cube(
    "Left Leg",
    (-0.22, 0, 0.58),
    (0.28, 0.35, 0.65),
    blue
)

add_cube(
    "Right Leg",
    (0.22, 0, 0.58),
    (0.28, 0.35, 0.65),
    blue
)


# Backpack

add_cube(
    "Backpack",
    (0, 0.28, 1.48),
    (0.75, 0.35, 0.85),
    brown
)


# Body

add_cube(
    "White Shirt",
    (0, 0, 1.35),
    (0.72, 0.42, 0.85),
    white
)

add_cube(
    "Red Jacket",
    (0, -0.04, 1.42),
    (0.82, 0.43, 0.75),
    red
)


# Arms

add_sphere(
    "Left Arm",
    (-0.52, 0, 1.35),
    (0.19, 0.22, 0.48),
    red
)

add_sphere(
    "Right Arm",
    (0.52, 0, 1.35),
    (0.19, 0.22, 0.48),
    red
)


# Hands

add_sphere(
    "Left Hand",
    (-0.54, -0.02, 0.91),
    (0.15, 0.15, 0.16),
    skin
)

add_sphere(
    "Right Hand",
    (0.54, -0.02, 0.91),
    (0.15, 0.15, 0.16),
    skin
)


# Neck

add_cube(
    "Neck",
    (0, 0, 1.89),
    (0.27, 0.25, 0.25),
    skin
)


# Head

add_sphere(
    "Head",
    (0, 0, 2.25),
    (0.48, 0.42, 0.52),
    skin
)


# Hair

add_sphere(
    "Hair",
    (0, 0.04, 2.55),
    (0.49, 0.43, 0.29),
    hair
)

add_sphere(
    "Front Hair",
    (0, -0.32, 2.48),
    (0.43, 0.16, 0.19),
    hair
)


# Eyes

add_sphere(
    "Left Eye",
    (-0.17, -0.405, 2.28),
    (0.055, 0.035, 0.075),
    eye
)

add_sphere(
    "Right Eye",
    (0.17, -0.405, 2.28),
    (0.055, 0.035, 0.075),
    eye
)


# Camera

bpy.ops.object.camera_add(
    location=(0, -8, 2.1)
)

camera = bpy.context.object

target = Vector((0, 0, 1.35))

direction = target - camera.location

camera.rotation_euler = direction.to_track_quat(
    "-Z",
    "Y"
).to_euler()

camera.data.type = "ORTHO"
camera.data.ortho_scale = 3.8

bpy.context.scene.camera = camera


# Lighting

bpy.ops.object.light_add(
    type="AREA",
    location=(-4, -5, 6)
)

light = bpy.context.object
light.data.energy = 500
light.data.shape = "DISK"
light.data.size = 5

light.rotation_euler = (
    math.radians(25),
    0,
    math.radians(-25)
)


# Render settings

scene = bpy.context.scene

scene.render.engine = "BLENDER_EEVEE"

scene.render.resolution_x = 512
scene.render.resolution_y = 512
scene.render.resolution_percentage = 100

scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"

scene.render.film_transparent = True

scene.camera.data.lens = 50

scene.render.filepath = os.path.join(
    output_dir,
    "idle.png"
)

scene.world.color = (0.08, 0.08, 0.08)

# Render

bpy.ops.render.render(write_still=True)

print("ARASH CHARACTER CREATED!")
print("Saved to:", scene.render.filepath)
