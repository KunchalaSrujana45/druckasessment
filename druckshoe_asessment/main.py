from stl_parser import read_stl_vertices
from geometry import (
    compute_mesh_volume,
    compute_bounding_box,
    compute_layer_count,
    estimate_print_time
)


def main():

    file_path = "DrucksShoe.stl"

    print("Reading STL file...")
    triangles = read_stl_vertices(file_path)

    print("Computing volume...")
    volume = compute_mesh_volume(triangles)

    print("Computing bounding box...")
    min_vals, max_vals = compute_bounding_box(triangles)

    print("Computing layer count...")
    height, layers = compute_layer_count(min_vals[2], max_vals[2])

    print("Estimating print time...")
    time_seconds = estimate_print_time(min_vals, max_vals, layers)

    print("\n----- RESULTS -----")

    print(f"Volume: {volume:.2f} mm³")

    print(f"Bounding Box Min: {min_vals}")
    print(f"Bounding Box Max: {max_vals}")

    print(f"Model Height: {height:.2f} mm")
    print(f"Layer Count (0.2mm): {layers}")

    print(f"Estimated Print Time: {time_seconds/60:.2f} minutes")


if __name__ == "__main__":
    main()