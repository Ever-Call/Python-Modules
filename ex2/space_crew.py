#!/usr/bin/env python3

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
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
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def check_rules(self) -> 'SpaceMission':
        if self.mission_id[:1] != "M":
            raise ValueError('Mission ID must start with "M"')
        if not any([
            crw_mbr.rank == Rank.COMMANDER
            or crw_mbr.rank == Rank.CAPTAIN
            for crw_mbr in self.crew
        ]):
            raise ValueError(
                'Mission must have at least one Commander or Captain')
        if self.duration_days > 365 and sum(
         1 for crw_mbr in self.crew
         if crw_mbr.years_experience >= 5)/len(self.crew) < 0.5:
            raise ValueError(
                "Long missions (> 365 days) need 50% "
                "experienced crew (5+ years)")
        if not all([crw_mbr.is_active for crw_mbr in self.crew]):
            raise ValueError("All crew members must be active")
        return self


def print_mission(mission: SpaceMission) -> None:
    print(
        f"Mission: {mission.mission_name}\n"
        f"ID: {mission.mission_id}\n"
        f"Destination: {mission.destination}\n"
        f"Duration: {mission.duration_days} days\n"
        f"Budget: ${mission.budget_millions}M\n"
        f"Crew size: {len(mission.crew)}\n"
        "Crew members:"
    )
    for member in mission.crew:
        print(
            f"- {member.name} ({member.rank.value}) - {member.specialization}"
        )


def main() -> None:
    print("Space Mission Crew Validation")
    try:
        print("=========================================")
        print("Valid mission created:")
        sarah = CrewMember(
            member_id="CM000", name="Sarah Connor", rank=Rank.COMMANDER,
            age=35, specialization="Mission Command", years_experience=19)
        jhon = CrewMember(
            member_id="CM001", name="John Smith", rank=Rank.LIEUTENANT,
            age=30, specialization="Navigation", years_experience=11)
        alice = CrewMember(
            member_id="CM002", name="Alice Johnson", rank=Rank.OFFICER,
            age=28, specialization="Engineering", years_experience=7)
        alan = CrewMember(
            member_id="CM004", name="Alan Smith", rank=Rank.OFFICER,
            age=27, specialization="Engineering", years_experience=7)
        mission = SpaceMission(
            mission_id="M2024_MARS", mission_name="Mars Colony Establishment",
            destination="Mars", launch_date=datetime(2027, 1, 1),
            duration_days=900, crew=[sarah, jhon, alice], budget_millions=2500)
        print_mission(mission)
        print("\n=========================================")
        print("Expected validation error:")
        mission_error = SpaceMission(
            mission_id="M2024_MARS", mission_name="Mars Colony Establishment",
            destination="Mars", launch_date=datetime(2027, 1, 1),
            duration_days=900, crew=[alan, jhon, alice], budget_millions=2500)
        print_mission(mission_error)
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
