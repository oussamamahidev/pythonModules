class Plant:
    """Create an class Plant"""
    def __init__(self, name: str, height: float, age_days: int) -> None:
        """initilalise the attribut of the class"""
        self.name = name
        self.Height = height
        self.Age = age_days

    def get_info(self) -> None:
        """print the info of the class"""
        print(f"Created: {self.name} {self.Height}cm, {self.Age} days old")


p1 = Plant("Rose", 25.0, 30)
p2 = Plant("Oak", 200.0, 365)
p3 = Plant("Cactus", 5.0, 90)
p4 = Plant("Sunflower", 80.0, 45)
p5 = Plant("Fern", 15.0, 120)
print("=== Plant Factory Output ===")
p1.get_info()
p2.get_info()
p3.get_info()
p4.get_info()
p5.get_info()
