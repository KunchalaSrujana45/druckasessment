def read_stl_vertices(file_path):
    """
    Reads ASCII STL file and returns list of triangles.
    Each triangle contains 3 vertices.
    """

    triangles = []
    current_triangle = []

    with open(file_path, "r") as file:

        for line in file:
            line = line.strip()

            # Check for vertex line
            if line.startswith("vertex"):
                parts = line.split()

                x = float(parts[1])
                y = float(parts[2])
                z = float(parts[3])

                current_triangle.append([x, y, z])

            # Once we collect 3 vertices → triangle complete
            if len(current_triangle) == 3:
                triangles.append(current_triangle)
                current_triangle = []

    return triangles