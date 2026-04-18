class Plant:
    """Create an class Plant"""
    def __init__(self, n: str, h: float, a: int) -> None:
        """initilalise the attribut of the class"""
        self.name = n
        self.height = h
        self.age = a

    def show(self) -> None:
        """Display the plant information."""
        print(f"{self.name}: {self.height} cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    p1 = Plant("Rose", 25, 30)
    p1.show()
    p2 = Plant("Sunflower", 80, 45)
    p2.show()
    p3 = Plant("Cactus", 15, 120)
    p3.show()
