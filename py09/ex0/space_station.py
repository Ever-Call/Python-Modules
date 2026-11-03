#!/usr/bin/env python3

from datetime import datetime
from pydantic import BaseModel, Field, ValidationError

class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)


def print_station(cls: SpaceStation):
    print(f"ID: {cls.station_id}")
    print(f"Name: {cls.name}")
    print(f"Crew: {cls.crew_size} people")
    print(f"Power: {cls.power_level}%")
    print(f"Oxygen:{cls.oxygen_level}%")
    # print(f"{cls.last_maintenance}")
    print(f"Status: {'Operational' if cls.is_operational else 'Offline'}")
    # print(f"{cls.notes}")


def main():
    print("Space Station Data Validation")
    try:
        print("========================================")
        print("Valid station created:")
        valid_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance= datetime.now(),
            is_operational=True
            )
        print_station(valid_station)
        print("\n========================================")
        print("Expected validation error:")
        invalid_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance= datetime.now(),
            is_operational=True
            )
        print_station(invalid_station)
    except ValidationError as e:
        print(e.errors()[0]["msg"])

if __name__ == "__main__":
    main()
