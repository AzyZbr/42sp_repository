class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        GardenError.__init__(self, message)


def test_plant_error() -> None:
    raise PlantError("The tomato plant is wilting!")


def test_water_error() -> None:
    raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")

    print("Testing PlantError...")
    try:
        test_plant_error()
    except PlantError as error:
        print(f"Caught PlantError: {error}")

    print("Testing WaterError...")
    try:
        test_water_error()
    except WaterError as error:
        print(f"Caught WaterError: {error}")

    print("Testing catching all garden errors...")

    try:
        test_plant_error()
    except GardenError as error:
        print(f"Caught GardenError: {error}")

    try:
        test_water_error()
    except GardenError as error:
        print(f"Caught GardenError: {error}")

    print("All custom error types work correctly!")

    try:
        raise PlantError()
    except PlantError as error:
        print(f"Mensagem padrão: {error}")

if __name__ == "__main__":
    test_custom_errors()
