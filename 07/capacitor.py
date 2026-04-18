from ex1 import HealCapability, TransformCapability
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0.factory import CreatureFactory


def test_healing(factory: CreatureFactory) -> None:
    for label in ("base", "evolved"):
        creature = factory.create_base() if label == "base" \
            else factory.create_evolved()
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())


def test_transform(factory: CreatureFactory) -> None:
    for label in ("base", "evolved"):
        creature = factory.create_base() if label == "base" \
            else factory.create_evolved()
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


if __name__ == "__main__":
    print("Testing Creature with healing capability")
    test_healing(HealingCreatureFactory())

    print()
    print("Testing Creature with transform capability")
    test_transform(TransformCreatureFactory())
