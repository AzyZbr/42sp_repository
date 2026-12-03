class Plant:
    def __init__(self, name: str, height: float = 0.0, age: int = 0) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0

        if height < 0:
            print(f"{name}: Error, height can't be negative")
            print("Using default height instead")
        else:
            self._height = height

        if age < 0:
            print(f"{name}: Error, age can't be negative")
            print("Using default age instead")
        else:
            self._age = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        self._height = float(height)
        print(f"height updated: {height}cm")
        return True

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        self._age = age
        print(f"Age updated: {age} days")
        return True

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")


def main() -> None:
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)
    print(f"Plant created: {rose.name}: {round(rose.get_height(), 1)}cm, "
          f"{rose.get_age()} days old")

    rose.set_height(25)
    rose.set_age(30)

    if not rose.set_height(-5):
        print("Height update rejected")

    if not rose.set_age(-3):
        print("Age update rejected")

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
