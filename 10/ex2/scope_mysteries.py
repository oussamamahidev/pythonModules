from typing import Callable


def mage_counter() -> Callable[[], int]:
    """Return an independent closure that counts from 1 each time."""
    count: int = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    """Return a closure that accumulates power on top of initial_power."""
    total: int = initial_power

    def add_power(amount: int) -> int:
        nonlocal total
        total += amount
        return total

    return add_power


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    """Return a function that prepends enchantment_type to any item name."""
    def apply(item: str) -> str:
        return f"{enchantment_type} {item}"
    return apply


def memory_vault() -> dict[str, Callable[..., object]]:
    """Encapsulate a private dict and expose store / recall callables.

    Bug fix: use a local variable 'storage' — never shadow the builtin 'dict'.
    """
    storage: dict = {}

    def store(key: str, value: object) -> None:
        storage[key] = value

    def recall(key: str) -> object:
        try:
            return storage[key]
        except KeyError:
            return "Memory not found"

    return {'store': store, 'recall': recall}


def main() -> None:
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("Testing spell accumulator...")
    acc = spell_accumulator(100)
    print(f"Base 100, add 20: {acc(20)}")
    print(f"Base 100, add 30: {acc(30)}")

    print("Testing enchantment factory...")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Shield"))

    print("Testing memory vault...")
    vault = memory_vault()
    print("Store 'secret' = 42")
    vault['store']('secret', 42)
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
