"""Select, clean and reshape the FAOSTAT export."""

import pandas as pd

from eu_crop_yields.config import CROPS, NORTH, SOUTH

COLUMNS = ["Area", "Element", "Item", "Year", "Value"]
SERIES = ["Area", "Item", "Element"]


def select_scope(faostat: pd.DataFrame) -> pd.DataFrame:
    """Return the six countries and four crops with the columns needed."""
    selected = faostat.replace(
        {"Area": {"Netherlands (Kingdom of the)": "Netherlands"}}
    )
    in_scope = selected["Area"].isin(NORTH + SOUTH) & selected["Item"].isin(CROPS)
    selected = selected.loc[in_scope, COLUMNS].drop_duplicates()
    selected["Value"] = pd.to_numeric(selected["Value"], errors="coerce")
    return selected


def fill_gaps(selected: pd.DataFrame) -> pd.DataFrame:
    """Fill missing values from neighbouring years of the same series.

    A series is one country, crop and element. Values from other countries
    or crops are never used.
    """
    filled = selected.sort_values([*SERIES, "Year"])
    filled["Value"] = filled.groupby(SERIES)["Value"].transform(
        lambda series: series.interpolate().ffill().bfill()
    )
    return filled


def add_yield(filled: pd.DataFrame) -> pd.DataFrame:
    """Return one row per country, crop and year with the annual yield.

    A year without harvested area gets no yield. Duplicate entries raise a
    ValueError, because they would indicate an error in the data.
    """
    wide = (
        filled.pivot(index=["Area", "Item", "Year"], columns="Element", values="Value")
        .rename(columns={"Production": "production_t", "Area harvested": "area_ha"})
        .rename_axis(columns=None)
        .reset_index()
    )
    wide["area_ha"] = wide["area_ha"].where(wide["area_ha"] > 0)
    wide["Annual Yield (t/ha)"] = wide["production_t"] / wide["area_ha"]
    return wide[
        ["Area", "Item", "Year", "production_t", "area_ha", "Annual Yield (t/ha)"]
    ]
