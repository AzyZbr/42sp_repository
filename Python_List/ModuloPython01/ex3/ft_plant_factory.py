class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self, height_increase: float = 1.0, days: int = 1) -> None:
        self.height += height_increase
        self.age += days

    def display(self) -> None:
        print("Created: {}: {}cm, {} days old".format(
            self.name, round(self.height, 1), self.age))


def main() -> None:
    print("=== Plant Factory Output ===")

    plants = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120),
    ]

    for plant in plants:
        plant.display()


if __name__ == "__main__":
    main()
