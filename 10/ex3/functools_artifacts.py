from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from typing import Callable


spell_powers = [10, 20, 40, 30]


def spell_reducer(spells: list[int], operation: str) -> int:
    """Reduce spell powers with the chosen binary operation."""
    ops = {
        "add": lambda x, y: add(x, y),
        "multiply": lambda x, y: mul(x, y),
        "max": lambda x, y: max(x, y),
        "min": lambda x, y: min(x, y),
    }
    if operation not in ops:
        print("Error: operation must be one of add / multiply / max / min")
        return 0
    return reduce(ops[operation], spells)


def partial_enchanter(
    base_enchantment: Callable[..., str]
) -> dict[str, Callable[..., str]]:
    """Pre-fill power=50 and element for fire, ice, and lightning."""
    return {
        "fire_enchant": partial(base_enchantment, power=50, element="fire"),
        "ice_enchant": partial(base_enchantment, power=50, element="ice"),
        "lightning_enchant": partial(
            base_enchantment, power=50, element="lightning"
        ),
    }


@lru_cache
def memoized_fibonacci(n: int) -> int:
    """Memoised Fibonacci — each sub-problem computed only once."""
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[..., str]:
    """Return a singledispatch function that classifies values by type.

    Bug fix: must return 'fun' so the caller receives the dispatcher.
    """
    @singledispatch
    def fun(value: object) -> str:
        return "Unknown spell type"

    @fun.register(int)
    def _(value: int) -> str:
        return f"Damage spell: {value} damage"

    @fun.register(str)
    def _(value: str) -> str:
        return f"Enchantment: {value}"

    @fun.register(list)
    def _(value: list) -> str:
        return f"Multi-cast: {len(value)} spells"

    return fun


def main() -> None:
    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer(spell_powers, 'add')}")
    print(f"Product: {spell_reducer(spell_powers, 'multiply')}")
    print(f"Max: {spell_reducer(spell_powers, 'max')}")

    print("Testing memoized fibonacci...")
    for n in (0, 1, 10, 15):
        print(f"Fib({n}): {memoized_fibonacci(n)}")

    print("Testing spell dispatcher...")
    dispatch = spell_dispatcher()
    print(dispatch(42))
    print(dispatch("fireball"))
    print(dispatch(["heal", "freeze", "shield"]))
    print(dispatch(3.14))


if __name__ == "__main__":
    main()
