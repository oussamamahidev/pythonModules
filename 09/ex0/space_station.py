from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(None, max_length=200)


def output(station: SpaceStation) -> None:
    """Display space station information clearly."""
    print("ID:", station.station_id)
    print("Name:", station.name)
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    if station.is_operational:
        print("Status: Operational")
    else:
        print("Status: Not Operational")


def main() -> None:
    """Demonstrate SpaceStation validation with valid and invalid data."""
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")

    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.now(),
        is_operational=True,
        notes=None,
    )
    output(station)

    print("========================================")

    try:
        invalid_station = SpaceStation(
            station_id="Sas",
            name="flksaj",
            crew_size=30,
            power_level=150.0,
            oxygen_level=10.0,
            last_maintenance=datetime.now(),
            is_operational=True,
            notes=None,
        )
        output(invalid_station)
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()
