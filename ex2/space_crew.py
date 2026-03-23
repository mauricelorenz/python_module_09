#!/usr/bin/env python3

from enum import Enum, auto
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from typing_extensions import Self


class Rank(Enum):
    cadet = auto()
    officer = auto()
    lieutenant = auto()
    captain = auto()
    commander = auto()


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: Rank
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(..., ge=1, le=3650)
    crew: list[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_space_mission(self) -> Self:
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        if not any(member.rank == Rank.commander or
                   member.rank == Rank.captain for member in self.crew):
            raise ValueError("Must have at least one Commander or Captain")
        if (self.duration_days > 365 and
                sum(1 for member in self.crew
                    if member.years_experience >= 5) < 0.5 * len(self.crew)):
            raise ValueError("Long missions (> 365 days) "
                             "need 50% experienced crew (5+ years)")
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    try:
        sarah_connor = CrewMember(member_id="001",
                                  name="Sarah Connor",
                                  rank=Rank.commander,
                                  age=61,
                                  specialization="Mission Command",
                                  years_experience=42,
                                  is_active=True)
        john_smith = CrewMember(member_id="002",
                                name="John Smith",
                                rank=Rank.lieutenant,
                                age=42,
                                specialization="Navigation",
                                years_experience=21,
                                is_active=True)
        alice_johnson = CrewMember(member_id="003",
                                   name="Alice Johnson",
                                   rank=Rank.officer,
                                   age=37,
                                   specialization="Engineering",
                                   years_experience=12,
                                   is_active=True)
        space_mission = SpaceMission(mission_id="M2024_MARS",
                                     mission_name="Mars Colony Establishment",
                                     destination="Mars",
                                     launch_date="2026-02-27T19:36:00",
                                     duration_days=900,
                                     crew=[sarah_connor,
                                           john_smith,
                                           alice_johnson],
                                     budget_millions=2500)
        print("Valid mission created:")
        print(f"Mission: {space_mission.mission_name}")
        print(f"ID: {space_mission.mission_id}")
        print(f"Destination: {space_mission.destination}")
        print(f"Duration: {space_mission.duration_days} days")
        print(f"Budget: ${space_mission.budget_millions}M")
        print(f"Crew size: {len(space_mission.crew)}")
        print("Crew members:")
        for member in space_mission.crew:
            print(f"- {member.name} ({member.rank.name}) - "
                  f"{member.specialization}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])
    print("\n=========================================")
    print("Expected validation error:")
    try:
        space_mission = SpaceMission(mission_id="M2024_MARS",
                                     mission_name="Mars Colony Establishment",
                                     destination="Mars",
                                     launch_date="2026-02-27T19:36:00",
                                     duration_days=900,
                                     crew=[john_smith, alice_johnson],
                                     budget_millions=2500)
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()
