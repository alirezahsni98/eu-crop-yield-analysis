"""Paths, analytical scope and plot colours."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_FILE = ROOT / "data" / "raw" / "FAOSTAT_data_en_1-8-2026.csv"
CLEANED_FILE = ROOT / "data" / "processed" / "eu_stat_cleaned.csv"
JOINED_FILE = ROOT / "data" / "processed" / "eu_stat_joined.csv"
FIGURES_DIR = ROOT / "figures"

NORTH = ["Germany", "France", "Netherlands"]
SOUTH = ["Italy", "Spain", "Portugal"]
CROPS = ["Wheat", "Maize (corn)", "Grapes", "Sugar beet"]

COUNTRY_COLORS = {
    "France": "#D62828",
    "Germany": "#1D3557",
    "Italy": "#1F7A6F",
    "Netherlands": "#BC4B24",
    "Portugal": "#6A0572",
    "Spain": "#B8860B",
}
