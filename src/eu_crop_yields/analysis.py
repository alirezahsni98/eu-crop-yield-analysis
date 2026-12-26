"""Regional yields, changes between two periods and trends."""

import pandas as pd
import statsmodels.api as sm

STABLE_PRODUCTION = -5  # a loss of up to 5 % still counts as stable


def regional_yield(yields: pd.DataFrame, countries: list[str]) -> pd.Series:
    """Return the yield of a region per crop and year in t/ha.

    Total production is divided by total area, so that large producers count
    more than small ones.
    """
    totals = (
        yields[yields["Area"].isin(countries)]
        .groupby(["Item", "Year"])[["production_t", "area_ha"]]
        .sum()
    )
    return totals["production_t"] / totals["area_ha"]


def change_between(yields: pd.DataFrame, start: range, end: range) -> pd.DataFrame:
    """Return the change in area, yield and production per case in percent.

    A case is one crop in one country. Each period is represented by the mean
    of its years. Cases without harvested area in one of the periods are left
    out.
    """
    columns = {
        "area_ha": "area_change",
        "Annual Yield (t/ha)": "yield_change",
        "production_t": "production_change",
    }
    start_mean, end_mean = (
        yields[yields["Year"].isin(period)]
        .groupby(["Item", "Area"])[list(columns)]
        .mean()
        for period in (start, end)
    )
    change = ((end_mean / start_mean - 1) * 100).rename(columns=columns).dropna()
    change["group"] = [describe_change(*case) for case in change.to_numpy()]
    return change


def describe_change(
    area_change: float, yield_change: float, production_change: float
) -> str:
    """Return the group of a case. All changes are in percent."""
    if yield_change > 0 and area_change < 0:
        if production_change >= STABLE_PRODUCTION:
            return "More from less land"
        return "Higher yield, less production"
    if yield_change > 0:
        return "Growth through expansion"
    if area_change < 0:
        return "Decline"
    return "Lower yield on more land"


def trend_per_decade(series: pd.Series, lags: int = 3) -> pd.Series:
    """Return the linear trend per decade with its 95 % interval.

    The series is indexed by year. Neighbouring years are not independent, so
    the interval uses Newey-West standard errors.
    """
    years = series.index.to_numpy(dtype=float)
    model = sm.OLS(series.to_numpy(), sm.add_constant(years - years.mean()))
    fit = model.fit(
        cov_type="HAC", cov_kwds={"maxlags": lags, "use_correction": True}, use_t=True
    )
    low, high = fit.conf_int()[1]
    return pd.Series({"trend": fit.params[1], "low": low, "high": high}) * 10
