"""Tests for regional yields, changes and trends."""

import pandas as pd
import pytest

from eu_crop_yields.analysis import (
    change_between,
    describe_change,
    regional_yield,
    trend_per_decade,
)


def wheat(area: str, year: int, production_t: float, area_ha: float) -> dict:
    """Return one row of the yield table."""
    return {
        "Area": area,
        "Item": "Wheat",
        "Year": year,
        "production_t": production_t,
        "area_ha": area_ha,
        "Annual Yield (t/ha)": production_t / area_ha,
    }


def test_regional_yield_is_weighted_by_area():
    yields = pd.DataFrame(
        [wheat("Spain", 2000, 300, 100), wheat("Italy", 2000, 500, 300)]
    )
    # 800 t on 400 ha, not the simple mean of 3.0 and 1.7 t/ha
    assert regional_yield(yields, ["Spain", "Italy"])["Wheat", 2000] == 2


def test_change_between_two_periods_in_percent():
    yields = pd.DataFrame(
        [wheat("Spain", 2000, 200, 100), wheat("Spain", 2020, 240, 80)]
    )
    change = change_between(yields, range(2000, 2001), range(2020, 2021))
    case = change.loc[("Wheat", "Spain")]
    assert case["area_change"] == pytest.approx(-20)
    assert case["yield_change"] == pytest.approx(50)
    assert case["production_change"] == pytest.approx(20)
    assert case["group"] == "More from less land"


@pytest.mark.parametrize(
    ("changes", "group"),
    [
        ((-20, 50, 20), "More from less land"),
        ((-90, 60, -84), "Higher yield, less production"),
        ((30, 10, 43), "Growth through expansion"),
        ((-10, -5, -15), "Decline"),
        ((10, -5, 5), "Lower yield on more land"),
    ],
)
def test_group_of_a_case(changes, group):
    assert describe_change(*changes) == group


def test_trend_recovers_a_known_slope():
    gap = pd.Series([5 - 0.2 * step for step in range(30)], index=range(1995, 2025))
    assert trend_per_decade(gap)["trend"] == pytest.approx(-2)
