import json
from pathlib import Path

# ============================================================
# FAVORITES STORAGE
# ============================================================

FAVORITES_FILE = Path(__file__).parent / "favorites.json"

def load_favorites() -> dict:
    """Loads favorite drinks from a local JSON file."""
    try:
        if FAVORITES_FILE.exists():
            return json.loads(FAVORITES_FILE.read_text(encoding="utf-8"))
    except Exception as error:
        print(f"Error loading favorites: {error}")
    return {}

def save_favorites(favorites: dict) -> None:
    """Saves favorite drinks to a local JSON file."""
    try:
        FAVORITES_FILE.write_text(
            json.dumps(favorites, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    except Exception as error:
        print(f"Error saving favorites: {error}")