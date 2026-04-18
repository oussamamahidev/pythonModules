from pydantic import BaseModel, Field, model_validator, ValidationError
from typing import Optional
from datetime import datetime
from enum import Enum


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validate_attributes(self) -> "AlienContact":
        """Custom validation rules for alien contact reports."""
        if not self.contact_id.startswith("AC"):
            raise ValueError("contact_id must start with 'AC'")

        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError(
                "message_received must be provided if signal_strength"
                " is greater than 7.0"
            )

        if (
            self.contact_type == ContactType.telepathic
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )

        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("physical contacts must be verified")

        return self


def output(contact: AlienContact) -> None:
    """Display alien contact report information clearly."""
    print("ID:", contact.contact_id)
    print("Type:", contact.contact_type.value)
    print("Location:", contact.location)
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print("Witnesses:", contact.witness_count)
    if contact.message_received:
        print(f"Message: '{contact.message_received}'")


def main() -> None:
    """Demonstrate AlienContact validation with valid and invalid data."""
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")

    try:
        contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime.now(),
            location="Area 51, Nevada",
            contact_type=ContactType.radio,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli",
            is_verified=True
        )
        output(contact)

        print("======================================")

        invalid_contact = AlienContact(
            contact_id="AC_2024_002",
            timestamp=datetime.now(),
            location="Area 51, Nevada",
            contact_type=ContactType.telepathic,
            signal_strength=4.5,
            duration_minutes=45,
            witness_count=1,
            message_received=None,
            is_verified=True
        )
        output(invalid_contact)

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
