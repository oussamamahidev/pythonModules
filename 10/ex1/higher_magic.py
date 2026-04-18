from typing import Callable


def spell_combiner(spell: str, target: str) -> Callable[[str], str]:
    """Return a lambda that formats '<spell> [action] <target>'.

    Extra whitespace is collapsed via split/join so that calling with
    an empty action still produces a clean string — no imports needed.
    """
    return lambda action: ' '.join(f"{spell} {action} {target}".split())


def power_amplifier(base_power: int, multiplier: int) -> Callable[[], int]:
    """Return a lambda that multiplies base_power by multiplier when called."""
    return lambda: base_power * multiplier


def main() -> None:
    print("Testing spell combiner...")
    fireball_on_dragon = spell_combiner("Fireball", "Dragon")
    heal_on_dragon = spell_combiner("Heals", "Dragon")
    combined = f"{fireball_on_dragon('hits')}, {heal_on_dragon('')}"
    print(f"Combined spell result: {combined}")

    print("Testing power amplifier...")
    amplify = power_amplifier(10, 3)
    print(f"Original: 10, Amplified: {amplify()}")


if __name__ == "__main__":
    main()
