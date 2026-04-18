class Plant:
    """A plant with protected attributes and validated setters."""
    def __init__(self, name: str, height: float, age_days: int) -> None:
        """Initialise the plant; use default values if inputs are invalid."""
        self._name: str = name
        self._height: float = height if height >= 0 else 0.0
        self._age_days: int = age_days if age_days >= 0 else 0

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
            print("Age update rejected")
        else:
            self._age_days = age_days
            print(f"Age updated: {age_days} days")

    def get_height(self) -> float:
        """Return the plant height."""
        return self._height

    def get_age(self) -> int:
        """Return the plant age in days."""
        return self._age_days

    def grow(self) -> None:
        """Increase the plant height by its daily growth rate."""
        self._height = round(self._height + 0.8, 1)

    def age(self) -> None:
        """Increase the plant age by one day."""
        self._age_days += 1

    def show(self) -> None:
        """Display the plant information."""
        print(f"{self._name}: {self._height}cm, {self._age_days} days old")


class Flower(Plant):
    """A flowering plant with a color and bloom state."""
    def __init__(self, name: str, height: float,
                 age_days: int, color: str) -> None:
        """Initialise the flower with its color; bloom state starts False."""
        super().__init__(name, height, age_days)
        self._color: str = color
        self._blooming: bool = False

    def bloom(self) -> None:
        """Set the flower to blooming state."""
        self._blooming = True

    def show(self) -> None:
        """Display flower info including color and bloom status."""
        super().show()
        print(f" Color: {self._color}")
        if self._blooming:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    """A tree with a trunk diameter that can produce shade."""
    def __init__(self, name: str, height: float,
                 age_days: int, trunk_diameter: float) -> None:
        """Initialise the tree with its trunk diameter."""
        super().__init__(name, height, age_days)
        self._trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        """Print the shade produced by this tree."""
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        """Display tree info including trunk diameter."""
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    """A vegetable with a harvest season and nutritional value."""
    def __init__(self, name: str, height: float, age_days: int,
                 harvest_season: str) -> None:
        """Initialise the vegetable; nutritional value starts at 0."""
        super().__init__(name, height, age_days)
        self._harvest_season: str = harvest_season
        self._nutritional_value: int = 0

    def grow(self) -> None:
        """Grow the vegetable and increase nutritional value."""
        self._height = round(self._height + 2.1, 1)
        self._nutritional_value += 1

    def age(self) -> None:
        """Age the vegetable and increase nutritional value."""
        super().age()
        self._nutritional_value += 1

    def show(self) -> None:
        """Display vegetable info including harvest season and nutrition."""
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print("")
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("")
    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
