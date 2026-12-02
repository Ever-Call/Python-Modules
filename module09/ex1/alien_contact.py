#!/usr/bin/env python3

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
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
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def check_business_rules(self) -> 'AlienContact':
        if self.contact_id[:2] != "AC":
            raise ValueError(
                'Error: Contact ID must start with "AC" (Alien Contact)')
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError(
                "Error: Physical contact reports must be verified")
        if (self.contact_type == ContactType.telepathic
                and self.witness_count < 3):
            raise ValueError(
                "Error: Telepathic contact requires at least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Error: Strong signals (> 7.0) should"
                " include received messages")
        return self


def print_alien_contact(cls: AlienContact) -> None:
    print(f"ID: {cls.contact_id}")
    print(f"Type: {cls.contact_type.value}")
    print(f"Location: {cls.location}")
    print(f"Signal: {cls.signal_strength}/10")
    print(f"Duration: {cls.duration_minutes} minutes")
    print(f"Witnesses: {cls.witness_count}")
    print(f"Message: '{cls.message_received}'")


def main() -> None:
    print("Alien Contact Log Validation")
    try:
        print("======================================")
        print("Valid contact report:")
        ac = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.radio,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received='Greetings from Zeta Reticuli',
            timestamp=datetime.now())
        print_alien_contact(ac)
        print("\n======================================")
        print("Expected validation error:")
        ac_error = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.telepathic,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received='Greetings from Zeta Reticuli',
            timestamp=datetime.now())
        print(ac_error)
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, Error: "))


if __name__ == "__main__":
    main()
