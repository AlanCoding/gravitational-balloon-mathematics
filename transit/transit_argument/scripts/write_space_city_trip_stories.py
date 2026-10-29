from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from transit_argument.config import DIAGNOSTIC_DIR, SPACE_CITY_ASSUMPTIONS, TABLE_DIR
from transit_argument.io_utils import write_dataframe
from transit_argument.space_city import (
    build_atmosphere_story_legs,
    build_case,
    central_origin,
    story_legs_to_frame,
    story_legs_to_markdown,
)


def _relative_destination(origin: tuple[int, int, int], delta: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(origin[index] + delta[index] for index in range(3))


def main() -> None:
    raw_case = SPACE_CITY_ASSUMPTIONS["atmosphere"]
    case = build_case("atmosphere", raw_case)
    origin = central_origin(case)

    destination_specs = [
        ("Nearby Neighborhood Tube", (1, 0, 0)),
        ("Regional Axis Tube", (5, 0, 0)),
        ("Mixed Mid-City Tube", (8, 5, 2)),
        ("Trunk-Line Destination Tube", (25, 10, 4)),
        ("Far Corner Tube", (49, 49, 49)),
    ]

    all_segments: list[pd.DataFrame] = []
    summary_rows: list[dict[str, object]] = []
    story_blocks = [
        "# Space-City Trip Stories",
        "",
        (
            "These stories start from the central atmosphere tube and spell out a concrete person-scale trip: "
            "walk to an elevator core, ride inward to zero-g, transfer through the access tunnel, then ride the "
            "tiered atmosphere transit network."
        ),
        "",
    ]

    for destination_name, delta in destination_specs:
        destination = _relative_destination(origin, delta)
        legs, metadata = build_atmosphere_story_legs(case=case, raw_case=raw_case, destination=destination, destination_name=destination_name)
        frame = story_legs_to_frame(case.label, metadata, legs)
        all_segments.append(frame)
        summary_rows.append(
            {
                "case": case.label,
                "destination_name": destination_name,
                "origin_x": metadata["origin_x"],
                "origin_y": metadata["origin_y"],
                "origin_z": metadata["origin_z"],
                "destination_x": metadata["destination_x"],
                "destination_y": metadata["destination_y"],
                "destination_z": metadata["destination_z"],
                "tube_radius_m": metadata["tube_radius_m"],
                "elevator_cores_per_tube": metadata["elevator_cores_per_tube"],
                "average_house_walk_m": metadata["average_house_walk_m"],
                "total_trip_time_min": metadata["total_trip_time_min"],
            }
        )
        story_blocks.append(story_legs_to_markdown(case.label, metadata, legs))

    segment_table = pd.concat(all_segments, ignore_index=True)
    summary_table = pd.DataFrame(summary_rows)
    write_dataframe(TABLE_DIR / "space_city_trip_story_segments_atmosphere.csv", segment_table)
    write_dataframe(TABLE_DIR / "space_city_trip_story_summary_atmosphere.csv", summary_table)

    DIAGNOSTIC_DIR.mkdir(parents=True, exist_ok=True)
    (DIAGNOSTIC_DIR / "space_city_trip_stories_atmosphere.md").write_text(
        "\n".join(story_blocks),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
