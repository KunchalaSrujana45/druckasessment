def estimate_print_time(layer_count, width, depth, print_speed=60):
    """
    Estimate print time based on perimeter printing
    """

    total_distance = 0

    for layer in range(layer_count):
        perimeter = 2 * (width + depth)
        total_distance += perimeter

    time_seconds = total_distance / print_speed

    return time_seconds


def main():

    # Values from Task 2
    layer_count = 294
    width = 260
    depth = 98

    time_seconds = estimate_print_time(layer_count, width, depth)

    time_minutes = time_seconds / 60

    print("Estimated Print Time:")
    print(f"{time_seconds:.2f} seconds")
    print(f"{time_minutes:.2f} minutes")


if __name__ == "__main__":
    main()