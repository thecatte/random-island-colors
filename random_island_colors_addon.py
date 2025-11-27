bl_info = {
    "name": "Random Island Colors",
    "author": "thecatte",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "View3D > Sidebar > Random Colors",
    "description": "Assigns random colors to mesh islands via color attributes.",
    "category": "Object",
}

import bpy
import random
import colorsys
from collections import defaultdict

def random_hue_color():
    h = random.random()
    s = random.uniform(0.5, 1.0)
    v = random.uniform(0.7, 1.0)
    
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return (r, g, b, 1.0)


def build_face_adjacency(mesh):
    edge_to_faces = defaultdict(list)

    for poly_idx, poly in enumerate(mesh.polygons):
        verts = poly.vertices
        for i in range(len(verts)):
            e = tuple(sorted((verts[i], verts[(i + 1) % len(verts)])))
            edge_to_faces[e].append(poly_idx)

    adjacency = {i: [] for i in range(len(mesh.polygons))}

    for faces in edge_to_faces.values():
        if len(faces) > 1:
            for i in range(len(faces)):
                for j in range(i + 1, len(faces)):
                    a, b = faces[i], faces[j]
                    adjacency[a].append(b)
                    adjacency[b].append(a)

    return adjacency


def flood_island(start_face, adjacency, visited):
    stack = [start_face]
    visited.add(start_face)
    island = {start_face}

    while stack:
        f = stack.pop()
        for n in adjacency[f]:
            if n not in visited:
                visited.add(n)
                island.add(n)
                stack.append(n)

    return island

def color_mesh_islands(obj, color_attr):
    mesh = obj.data
    adjacency = build_face_adjacency(mesh)
    visited = set()

    for face_idx in range(len(mesh.polygons)):
        if face_idx not in visited:
            island = flood_island(face_idx, adjacency, visited)
            color = random_hue_color()

            for f in island:
                poly = mesh.polygons[f]
                for loop_idx in poly.loop_indices:
                    color_attr.data[loop_idx].color_srgb = color


class OBJECT_OT_random_island_colors(bpy.types.Operator):
    bl_idname = "object.random_island_colors"
    bl_label = "Random Island Colors"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):

        for obj in bpy.context.selected_objects:

            if not obj or obj.type != "MESH":
                self.report({"ERROR"}, "Select a mesh object.")
                return {"CANCELLED"}

            mesh = obj.data

            if "IslandColors" not in mesh.color_attributes:
                mesh.color_attributes.new(
                    name="IslandColors",
                    type='BYTE_COLOR',
                    domain='CORNER'
                )

            color_attr = mesh.color_attributes["IslandColors"]

            color_mesh_islands(obj, color_attr)
            mesh.update()

        return {"FINISHED"}


class VIEW3D_PT_random_island_colors(bpy.types.Panel):
    bl_label = "Random Island Colors"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Random Colors"

    def draw(self, context):
        layout = self.layout
        layout.operator("object.random_island_colors", icon="COLOR")


classes = (
    OBJECT_OT_random_island_colors,
    VIEW3D_PT_random_island_colors,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
