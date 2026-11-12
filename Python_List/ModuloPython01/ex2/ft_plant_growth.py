class Plant:
    name: str
    height: float
    age: int
    growth_rate: float

    def show(self) -> None:
        print(f"{self.name}: "
              f"{round(self.height, 1)}cm, "
              f"{self.age} days old")

    def grow(self) -> None:
        self.height += self.growth_rate

    def age_up(self) -> None:
        self.age += 1


def simulate_day(plant: Plant, day: int, total_days: int) -> None:
    if day > total_days:
        return

    print(f"=== Day {day} ===")
    plant.grow()
    plant.age_up()
    plant.show()

    simulate_day(plant, day + 1, total_days)


def ft_plant_growth() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.age = 30
    rose.growth_rate = 0.8

    print("=== Garden Plant Growth) ===")
    initial_height = rose.height
    rose.show()

    simulate_day(rose, 1, 7)

    total_growth = round(rose.height - initial_height, 2)

    print(f"Growth this week: {total_growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
