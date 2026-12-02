import json
from pathlib import Path

# ============================================================
# TODAY'S PICK STORAGE
# ============================================================

TODAYS_PICK_FILE = Path(__file__).parent / "todays_pick.json"


def load_todays_pick() -> dict | None:
    """Loads the saved daily drink and its date."""

    try:
        if TODAYS_PICK_FILE.exists():

            return json.loads(
                TODAYS_PICK_FILE.read_text(
                    encoding="utf-8"
                )
            )

    except Exception as error:

        print(f"Error loading today's pick: {error}")

    return None


def save_todays_pick(drink: dict, pick_date: str) -> None:
    """Saves the daily drink and its date."""

    data = {
        "date": pick_date,
        "drink": drink,
    }

    try:

        TODAYS_PICK_FILE.write_text(
            json.dumps(
                data,
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    except Exception as error:

        print(f"Error saving today's pick: {error}")
