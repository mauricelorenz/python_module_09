#!/usr/bin/env python3

from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    try:
        space_station = SpaceStation(station_id="ISS001",
                                     name="International Space Station",
                                     crew_size=6,
                                     power_level=85.5,
                                     oxygen_level=92.3,
                                     last_maintenance="2026-02-26T14:16:00",
                                     is_operational=True)
        print("Valid station created:")
        print(f"ID: {space_station.station_id}")
        print(f"Name: {space_station.name}")
        print(f"Crew: {space_station.crew_size} people")
        print(f"Power: {space_station.power_level}%")
        print(f"Oxygen: {space_station.oxygen_level}%")
        status = ("Operational" if space_station.is_operational
                  else "Non-operational")
        print(f"Status: {status}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])
    print("\n========================================")
    print("Expected validation error:")
    try:
        space_station = SpaceStation(station_id="ISS001",
                                     name="International Space Station",
                                     crew_size=21,
                                     power_level=85.5,
                                     oxygen_level=92.3,
                                     last_maintenance="2026-02-26T14:16:00",
                                     is_operational=True)
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()
