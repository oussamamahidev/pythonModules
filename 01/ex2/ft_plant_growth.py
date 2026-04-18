class Plant:
    """A model for a garden plant."""
    def __init__(self, name: str, height: float, age_days: int) -> None:
        """Initialise plant attributes with default values."""
        self.name: str = name
        self.height: float = height
        self.age_days: int = age_days

    def grow(self) -> None:
        """Increase the plant height by its daily growth rate."""
        self.height = round(self.height + 0.8, 1)

    def age(self) -> None:
        """Increase the plant age by one day."""
        self.age_days += 1

    def show(self) -> None:
        """Display the plant information."""
        print(f"{self.name}: {self.height}cm, {self.age_days} days old")


if __name__ == "__main__":
    p = Plant("Rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    p.show()
    initial_height: float = p.height
    for day in range(1, 8):
        p.grow()
        p.age()
        print(f"=== Day {day} ===")
        p.show()
    growth: float = round(p.height - initial_height, 1)
    print(f"Growth this week: {growth}cm")
