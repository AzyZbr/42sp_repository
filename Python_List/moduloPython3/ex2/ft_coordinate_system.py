import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )

        first_comma = -1
        second_comma = -1
        comma_count = 0
        index = 0

        while index < len(coordinates):
            if coordinates[index] == ",":
                comma_count += 1

                if comma_count == 1:
                    first_comma = index
                elif comma_count == 2:
                    second_comma = index

            index += 1

        if comma_count != 2:
            print("Invalid syntax")
            continue

        x_text = coordinates[:first_comma]
        y_text = coordinates[first_comma + 1:second_comma]
        z_text = coordinates[second_comma + 1:]

        try:
            x = float(x_text)
        except ValueError as error:
            print(f"Error on parameter '{x_text}': {error}")
            continue

        try:
            y = float(y_text)
        except ValueError as error:
            print(f"Error on parameter '{y_text}': {error}")
            continue

        try:
            z = float(z_text)
        except ValueError as error:
            print(f"Error on parameter '{z_text}': {error}")
            continue

        return (x, y, z)


def distance_to_center(
    position: tuple[float, float, float]
) -> float:
    x, y, z = position

    return math.sqrt(
        x ** 2
        + y ** 2
        + z ** 2
    )


def distance_between(
    first: tuple[float, float, float],
    second: tuple[float, float, float]
) -> float:
    x1, y1, z1 = first
    x2, y2, z2 = second

    return math.sqrt(
        (x2 - x1) ** 2
        + (y2 - y1) ** 2
        + (z2 - z1) ** 2
    )


def main() -> None:
    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    first = get_player_pos()

    print(f"Got a first tuple: {first}")
    print(
        f"It includes: X={first[0]}, "
        f"Y={first[1]}, "
        f"Z={first[2]}"
    )

    center_distance = distance_to_center(first)

    print(
        f"Distance to center: "
        f"{round(center_distance, 4)}"
    )

    print("Get a second set of coordinates")
    second = get_player_pos()

    distance = distance_between(first, second)

    print(
        "Distance between the 2 sets of coordinates: "
        f"{round(distance, 4)}"
    )


if __name__ == "__main__":
    main()
