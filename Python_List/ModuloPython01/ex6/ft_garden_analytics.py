class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, "
                f"{self._show_calls} show"
            )

    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age: int = 0
    ) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self._stats = self._Stats()

        if height < 0:
            print(f"{name}: Error, height can't be negative")
        else:
            self._height = float(height)

        if age < 0:
            print(f"{name}: Error, age can't be negative")
        else:
            self._age = age

    @staticmethod
    def is_older_than_a_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        self._height = float(height)
        return True

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        self._age = age
        return True

    def grow(self, height_increase: float = 1.0) -> None:
        self.set_height(
            self.get_height() + height_increase
        )
        self._stats.record_grow()

    def age_plant(self, days: int = 1) -> None:
        self.set_age(
            self.get_age() + days
        )
        self._stats.record_age()

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{round(self.get_height(), 1)}cm, "
            f"{self.get_age()} days old"
        )
        self._stats.record_show()

    def display_stats(self) -> None:
        self._stats.display()


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age: int = 0,
        color: str = "unknown"
    ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()

        print(f"Color: {self.color}")

        if self._bloomed:
            print(
                f"{self.name} is blooming beautifully!"
            )
        else:
            print(
                f"{self.name} has not bloomed yet"
            )


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade_calls} shade")

    _stats: _TreeStats

    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age: int = 0,
        trunk_diameter: float = 0.0
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = float(trunk_diameter)
        self._stats = self._TreeStats()

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{round(self.get_height(), 1)}cm, "
            f"{self.get_age()} days old"
        )

        print(
            f"Trunk diameter: "
            f"{round(self._trunk_diameter, 1)}cm"
        )

        self._stats.record_show()

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{round(self.get_height(), 1)}cm long and "
            f"{round(self._trunk_diameter, 1)}cm wide."
        )

        self._stats.record_shade()


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age: int = 0,
        color: str = "unknown",
        seeds: int = 0
    ) -> None:
        super().__init__(
            name,
            height,
            age,
            color
        )
        self._seeds = seeds

    def show(self) -> None:
        super().show()

        if self._bloomed:
            print(
                f"Seeds: {self._seeds}"
            )
        else:
            print("Seeds: 0")


def display_plant_stats(plant: Plant) -> None:
    plant.display_stats()


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Check year-old")

    print(
        "Is 30 days more than a year? ->",
        Plant.is_older_than_a_year(30)
    )

    print(
        "Is 400 days more than a year? ->",
        Plant.is_older_than_a_year(400)
    )

    print("=== Flower")

    rose = Flower(
        "Rose",
        15.0,
        10,
        "red"
    )

    rose.show()

    print("[statistics for Rose]")
    display_plant_stats(rose)

    print(
        "[asking the rose to grow and bloom]"
    )

    rose.grow(8.0)
    rose.bloom()

    rose.show()

    print("[statistics for Rose]")
    display_plant_stats(rose)

    print("=== Tree")

    oak = Tree(
        "Oak",
        200.0,
        365,
        5.0
    )

    oak.show()

    print("[statistics for Oak]")
    display_plant_stats(oak)

    print(
        "[asking the oak to produce shade]"
    )

    oak.produce_shade()

    print("[statistics for Oak]")
    display_plant_stats(oak)

    print("=== Seed")

    sunflower = Seed(
        "Sunflower",
        80.0,
        45,
        "yellow",
        42
    )

    sunflower.show()

    print(
        "[make sunflower grow, age and bloom]"
    )

    sunflower.grow(30.0)
    sunflower.age_plant(20)
    sunflower.bloom()

    sunflower.show()

    print("[statistics for Sunflower]")
    display_plant_stats(sunflower)

    print("=== Anonymous")

    anonymous = Plant.create_anonymous()

    anonymous.show()

    print(
        "[statistics for Unknown plant]"
    )

    display_plant_stats(anonymous)


if __name__ == "__main__":
    main()
