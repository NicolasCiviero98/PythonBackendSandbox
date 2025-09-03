from pathlib import Path

# Repository settings
DATA_DIR = Path(__file__).resolve().parent.parent.parent / "data"
JSON_RECIPE_FILE = DATA_DIR / "recipes.json"

# API settings
API_HOST = "127.0.0.1"
API_PORT = 8000