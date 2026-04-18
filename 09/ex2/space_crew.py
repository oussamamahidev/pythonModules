from pydantic import BaseModel, Field, model_validator, ValidationError
from enum import Enum
from datetime import datetime


data = {
    "mission_id": "M2024_MARS",
    "mission_name": "Mars Colony Establishment",
    "destination": "Mars",
    "launch_date": "2024-06-13T00:00:00",
    "duration_days": 900,
    "crew": [
        {
            "member_id": "CM001",
            "name": "Sarah Connor",
            "rank": "commander",
            "age": 38,
            "specialization": "Mission Command",
            "years_experience": 15,
            "is_active": True
        },
        {
            "member_id": "CM002",
            "name": "John Smith",
            "rank": "lieutenant",
            "age": 34,
            "specialization": "Navigation",
            "years_experience": 10,
            "is_active": True
        },
        {
            "member_id": "CM003",
            "name": "Alice Johnson",
            "rank": "officer",
            "age": 30,
            "specialization": "Engineering",
            "years_experience": 7,
            "is_active": True
        }
    ],
    "mission_status": "planned",
    "budget_millions": 2500.0
}


invalid_data = {
    "mission_id": "M2024_MARS",
    "mission_name": "Mars Colony Establishment",
    "destination": "Mars",
    "launch_date": "2024-06-13T00:00:00",
    "duration_days": 900,
    "crew": [
        {
            "member_id": "CM002",
            "name": "John Smith",
            "rank": "lieutenant",
            "age": 34,
            "specialization": "Navigation",
            "years_experience": 10,
            "is_active": True
        },
        {
            "member_id": "CM003",
            "name": "Alice Johnson",
            "rank": "officer",
            "age": 30,
            "specialization": "Engineering",
            "years_experience": 7,
            "is_active": True
        }
    ],
    "mission_status": "planned",
    "budget_millions": 2500.0
}


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_attributes(self) -> "SpaceMission":
        """Validate mission safety and operational requirements."""
        if not self.mission_id.startswith("M"):
            raise ValueError("mission_id must start with 'M'")

        senior_officers = [
            m for m in self.crew
            if m.rank in (Rank.COMMANDER, Rank.CAPTAIN)
        ]
        if not senior_officers:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        experienced = [
            m for m in self.crew if m.years_experience >= 5
        ]
        if self.duration_days > 365 and (
            len(self.crew) // 2 > len(experienced)
        ):
            raise ValueError("needs 50% experienced crew (+5 years)")

        if not all(m.is_active for m in self.crew):
            raise ValueError("all crew must be active")

        return self


def output(mission: SpaceMission) -> None:
    """Display mission and crew information clearly."""
    print("Mission:", mission.mission_name)
    print("ID:", mission.mission_id)
    print("Destination:", mission.destination)
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print("Crew size:", len(mission.crew))
    print("Crew members:")
    for member in mission.crew:
        print(
            f"  - {member.name} ({member.rank.value})"
            f" - {member.specialization}"
        )


def main() -> None:
    """Demonstrate SpaceMission validation with valid and invalid data."""
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")

    try:
        mission = SpaceMission.model_validate(data)
        output(mission)

        print("\n=========================================")

        invalid_mission = SpaceMission.model_validate(invalid_data)
        output(invalid_mission)

    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            msg = error['msg']
            if ',' in msg:
                print(msg.split(',')[1].strip())
            else:
                print(msg)


if __name__ == "__main__":
    main()
