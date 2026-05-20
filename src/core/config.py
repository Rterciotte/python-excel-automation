import json

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

CONFIG_FILE = BASE_DIR / "config" / "config.json"

with open(CONFIG_FILE, "r") as file:
    config = json.load(file)

INPUT_FOLDER = BASE_DIR / config["input_folder"]

OUTPUT_FILE = BASE_DIR / config["output_file"]

SHEET_NAME = config["sheet_name"]

DASHBOARD_SHEET = config["dashboard_sheet"]

TOP_PRODUCTS_LIMIT = config["top_products_limit"]

THEME = config["theme"]

LOG_FOLDER = BASE_DIR / "logs"

SCREENSHOT_FOLDER = BASE_DIR / "screenshots"