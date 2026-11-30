from typing import Protocol
from ex3 import TransformCreatureFactory


class TransformableCreature(Protocol):
    def attack(self) -> str:
        ...

    def transform(self) -> str:
        ...

    def revert(self) -> str:
        ...

    def describe(self) -> str:
        ...


def test_transformation(creature: TransformableCreature) -> None:
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


if __name__ == "__main__":
    factory = TransformCreatureFactory()

    base = factory.create_base()
    evolved = factory.create_evolved()

    print("Testing Creature with transform capability")

    print("base:")
    print(base.describe())
    test_transformation(base)

    print("evolved:")
    print(evolved.describe())
    test_transformation(evolved)
