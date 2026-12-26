"""Tests for the data preparation."""

import numpy as np
import pandas as pd
import pytest

from eu_crop_yields.data import add_yield, fill_gaps


def series(area: str, values: list[float], element: str = "Production") -> pd.DataFrame:
    """Return a small wheat series that starts in 2000."""
    return pd.DataFrame(
        {
            "Area": area,
            "Element": element,
            "Item": "Wheat",
            "Year": range(2000, 2000 + len(values)),
            "Value": values,
        }
    )


def test_gap_is_filled_from_the_same_series_only():
    table = pd.concat(
        [series("Spain", [10, np.nan, 30]), series("Italy", [900, 900, 900])]
    )
    filled = fill_gaps(table).set_index(["Area", "Year"])["Value"]
    assert filled["Spain", 2001] == 20


def test_year_without_harvested_area_has_no_yield():
    table = pd.concat(
        [series("Portugal", [50, 0]), series("Portugal", [10, 0], "Area harvested")]
    )
    yields = add_yield(table)["Annual Yield (t/ha)"]
    assert yields[0] == 5
    assert np.isnan(yields[1])


def test_duplicate_entries_raise_an_error():
    table = pd.concat([series("Spain", [10]), series("Spain", [11])])
    with pytest.raises(ValueError):
        add_yield(table)
