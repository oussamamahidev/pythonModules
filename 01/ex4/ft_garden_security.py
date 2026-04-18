class Plant:
    """A plant with protected attributes and validated setters."""
    def __init__(self, name: str, height: float, age_days: int) -> None:
        """Initialise the plant; use default values if inputs are invalid."""
        self._name: str = name
        self._height: float = height if height >= 0 else 0.0
        self._age_days: int = age_days if age_days >= 0 else 0
        print(f"Plant created: {self._name}: "
              f"{self._height}cm, {self._age_days} days old")

    def set_height(self, height: float) -> None:
        """Set the plant height after validation."""
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def set_age(self, age_days: int) -> None:
        """Set the plant age after validation."""
        if age_days < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rej ected")
        else:
            self._age_days = age_days
            print(f"Age updated: {age_days} days")

    def get_height(self) -> float:
        """Return the plant height."""
        return self._height

    def get_age(self) -> int:
        """Return the plant age in days."""
        return self._age_days

    def show(self) -> None:
        """Display the plant information."""
        print(f"{self._name}: {self._height}cm, {self._age_days} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    p = Plant("Rose", 15.0, 10)
    print("")
    p.set_height(25.0)
    p.set_age(30)
    print("")
    p.set_height(-5.0)
    p.set_age(-3)
    print("")
    print("Current state: ", end="")
    p.show()
