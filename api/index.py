from pathlib import Path
import sys

from fastapi import FastAPI, Query
from fastapi.responses import FileResponse

# Ensure project root is importable on Vercel and locally
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from data import load_data
from metrics import (
    calculate_summary,
    filter_data,
    loss_ratio_by_product,
    premium_by_year,
    top_agencies,
)

app = FastAPI(title="Insurance Agency Dashboard API")


@app.get("/")
def serve_home():
    """Serve the frontend for local development."""
    return FileResponse(ROOT_DIR / "public" / "index.html")


@app.get("/api/dashboard")
def get_dashboard(
    years: list[int] | None = Query(default=None),
    states: list[str] | None = Query(default=None),
    product_lines: list[str] | None = Query(default=None),
):
    """Return filter options, summary metrics, charts, and top 10 agencies."""
    df = load_data()

    filters = {
        "years": sorted(df["STAT_PROFILE_DATE_YEAR"].unique().tolist()),
        "states": sorted(df["STATE_ABBR"].unique().tolist()),
        "product_lines": sorted(df["PROD_LINE"].unique().tolist()),
    }

    filtered = filter_data(df, years or [], states or [], product_lines or [])

    if filtered.empty:
        return {
            "filters": filters,
            "summary": {"total_premium": 0.0, "total_losses": 0.0, "loss_ratio": 0.0},
            "premium_by_year": [],
            "loss_ratio_by_product": [],
            "top_agencies": [],
        }

    prem_year_df = premium_by_year(filtered).reset_index()
    loss_prod_df = loss_ratio_by_product(filtered).reset_index()
    agencies_df = top_agencies(filtered, n=10)

    return {
        "filters": filters,
        "summary": calculate_summary(filtered),
        "premium_by_year": prem_year_df.to_dict(orient="records"),
        "loss_ratio_by_product": loss_prod_df.to_dict(orient="records"),
        "top_agencies": agencies_df.to_dict(orient="records"),
    }
