import math


def compute_triangle_volume(v1, v2, v3):
    """
    Computes signed volume of tetrahedron
    formed by triangle and origin
    """

    x1, y1, z1 = v1
    x2, y2, z2 = v2
    x3, y3, z3 = v3

    volume = (
        x1 * (y2 * z3 - z2 * y3)
        - y1 * (x2 * z3 - z2 * x3)
        + z1 * (x2 * y3 - y2 * x3)
    ) / 6.0

    return volume


def compute_mesh_volume(triangles):
    total_volume = 0

    for triangle in triangles:
        v1, v2, v3 = triangle
        total_volume += compute_triangle_volume(v1, v2, v3)

    return abs(total_volume)


def compute_bounding_box(triangles):

    min_x = min_y = min_z = float("inf")
    max_x = max_y = max_z = float("-inf")

    for triangle in triangles:
        for vertex in triangle:

            x, y, z = vertex

            min_x = min(min_x, x)
            min_y = min(min_y, y)
            min_z = min(min_z, z)

            max_x = max(max_x, x)
            max_y = max(max_y, y)
            max_z = max(max_z, z)

    return (min_x, min_y, min_z), (max_x, max_y, max_z)


def compute_layer_count(min_z, max_z, layer_height=0.2):

    height = max_z - min_z
    layers = int(height / layer_height)

    return height, layers


def estimate_print_time(min_vals, max_vals, layers):

    print_speed = 60  # mm per second

    width = max_vals[0] - min_vals[0]
    depth = max_vals[1] - min_vals[1]

    perimeter = 2 * (width + depth)

    total_distance = perimeter * layers

    time_seconds = total_distance / print_speed

    return time_seconds