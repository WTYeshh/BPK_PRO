import pandas as pd


def filter_data(
    df: pd.DataFrame,
    years: list[int],
    states: list[str],
    product_lines: list[str],
) -> pd.DataFrame:
    """Filter dataset by selected years, states, and product lines."""
    filtered = df.copy()
    if years:
        filtered = filtered[filtered["STAT_PROFILE_DATE_YEAR"].isin(years)]
    if states:
        filtered = filtered[filtered["STATE_ABBR"].isin(states)]
    if product_lines:
        filtered = filtered[filtered["PROD_LINE"].isin(product_lines)]
    return filtered


def calculate_summary(df: pd.DataFrame) -> dict[str, float]:
    """Calculate total written premium, total incurred losses, and loss ratio."""
    total_premium = float(df["WRTN_PREM_AMT"].sum())
    total_earned = float(df["PRD_ERND_PREM_AMT"].sum())
    total_losses = float(df["PRD_INCRD_LOSSES_AMT"].sum())
    loss_ratio = total_losses / total_earned if total_earned > 0 else 0.0

    return {
        "total_premium": total_premium,
        "total_losses": total_losses,
        "loss_ratio": loss_ratio,
    }


def premium_by_year(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate written premium by year for the line chart."""
    grouped = (
        df.groupby("STAT_PROFILE_DATE_YEAR", as_index=False)["WRTN_PREM_AMT"]
        .sum()
        .sort_values("STAT_PROFILE_DATE_YEAR")
    )
    return grouped.set_index("STAT_PROFILE_DATE_YEAR")


def loss_ratio_by_product(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate loss ratio (incurred losses / earned premium) by product."""
    grouped = df.groupby("PROD_ABBR", as_index=False)[
        ["PRD_INCRD_LOSSES_AMT", "PRD_ERND_PREM_AMT"]
    ].sum()
    grouped["LOSS_RATIO"] = grouped.apply(
        lambda row: (
            row["PRD_INCRD_LOSSES_AMT"] / row["PRD_ERND_PREM_AMT"]
            if row["PRD_ERND_PREM_AMT"] > 0
            else 0.0
        ),
        axis=1,
    )
    return grouped[["PROD_ABBR", "LOSS_RATIO"]].set_index("PROD_ABBR")


def top_agencies(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Return top N agencies ranked by written premium."""
    grouped = (
        df.groupby("AGENCY_ID", as_index=False)[
            ["WRTN_PREM_AMT", "PRD_ERND_PREM_AMT", "PRD_INCRD_LOSSES_AMT"]
        ]
        .sum()
        .sort_values("WRTN_PREM_AMT", ascending=False)
        .head(n)
    )
    return grouped.reset_index(drop=True)
