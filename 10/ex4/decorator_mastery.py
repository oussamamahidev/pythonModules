import time
import random
from functools import wraps
from typing import Callable


def spell_timer(func: Callable[..., str]) -> Callable[..., str]:
    """Measure and print the execution time of the wrapped function."""
    @wraps(func)
    def wrapper(*args: object, **kwargs: object) -> str:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result
    return wrapper


def power_validator(
    min_power: int,
) -> Callable[[Callable[..., str]], Callable[..., str]]:
    """Decorator factory — reject calls whose 'power' kwarg is too low."""
    def decorator(func: Callable[..., str]) -> Callable[..., str]:
        @wraps(func)
        def wrapper(*args: object, power: int, **kwargs: object) -> str:
            if power > min_power:
                return func(*args, power=power, **kwargs)
            return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(
    max_attempts: int,
) -> Callable[[Callable[..., str]], Callable[..., str]]:
    """Retry a spell up to max_attempts times before giving up."""
    def decorator(func: Callable[..., str]) -> Callable[..., str]:
        @wraps(func)
        def wrapper(*args: object, **kwargs: object) -> str:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(
                        f"Spell failed, retrying..."
                        f" (attempt {attempt}/{max_attempts})"
                    )
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    """Guild that validates mage names and casts spells with power checks."""

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Name must be >= 3 chars and contain only letters and spaces."""
        if len(name) < 3:
            return False
        if any(not (ch.isalpha() or ch.isspace()) for ch in name):
            return False
        return True

    def cast_spell(self, spell_name: str, power: int) -> str:
        """Cast a spell if power > 10 and name is valid."""
        @power_validator(min_power=10)
        def _cast(spell_name: str, power: int) -> str:
            if self.validate_mage_name(spell_name):
                return (
                    f"Successfully cast {spell_name} with {power} power"
                )
            return "Invalid spell name"

        return _cast(spell_name, power=power)


@spell_timer
def fireball() -> str:
    """Simulate a time-consuming spell."""
    total = 0
    for i in range(900_000):
        total += i
    return "Fireball cast!"


@retry_spell(max_attempts=3)
def unstable_spell() -> str:
    """Randomly fails — demonstrates retry behaviour."""
    if random.random() < 0.7:
        raise RuntimeError("Fizzled!")
    return "Waaaaaaagh spelled !"


def main() -> None:
    print("Testing spell timer...")
    print("Result:", fireball())

    print("Testing retrying spell...")
    result = unstable_spell()
    print(result)

    print("Testing MageGuild...")
    guild = MageGuild()
    print(guild.validate_mage_name("hello world"))
    print(guild.validate_mage_name("412jfdkafj"))
    print(guild.cast_spell("Lightning", power=15))
    print(guild.cast_spell("Lightning", power=5))


if __name__ == "__main__":
    main()
