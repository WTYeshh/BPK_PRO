import pandas as pd


def load_data() -> pd.DataFrame:
    """Return dummy insurance agency data.

    Replace this function body with pd.read_csv("your_file.csv") or a database
    query when connecting your real data.
    """
    rows = [
        # AGENCY_ID, PROD_ABBR, PROD_LINE, STATE_ABBR, STAT_PROFILE_DATE_YEAR, WRTN_PREM_AMT, PRD_ERND_PREM_AMT, PRD_INCRD_LOSSES_AMT
        ("AG001", "AUTO-P", "Personal", "CA", 2022, 120000, 115000, 68000),
        ("AG001", "AUTO-P", "Personal", "CA", 2023, 135000, 130000, 79000),
        ("AG001", "AUTO-P", "Personal", "CA", 2024, 150000, 145000, 82000),
        ("AG002", "HOME", "Personal", "TX", 2022, 95000, 92000, 54000),
        ("AG002", "HOME", "Personal", "TX", 2023, 108000, 104000, 71000),
        ("AG002", "HOME", "Personal", "TX", 2024, 118000, 112000, 63000),
        ("AG003", "BOP", "Commercial", "NY", 2022, 210000, 200000, 110000),
        ("AG003", "BOP", "Commercial", "NY", 2023, 225000, 218000, 128000),
        ("AG003", "BOP", "Commercial", "NY", 2024, 240000, 232000, 135000),
        ("AG004", "WC", "Commercial", "FL", 2022, 180000, 175000, 102000),
        ("AG004", "WC", "Commercial", "FL", 2023, 190000, 185000, 120000),
        ("AG004", "WC", "Commercial", "FL", 2024, 205000, 198000, 115000),
        ("AG005", "AUTO-C", "Commercial", "CA", 2023, 142000, 138000, 88000),
        ("AG005", "AUTO-C", "Commercial", "CA", 2024, 160000, 152000, 94000),
        ("AG006", "HOME", "Personal", "FL", 2023, 88000, 85000, 62000),
        ("AG006", "HOME", "Personal", "FL", 2024, 96000, 91000, 58000),
        ("AG007", "GL", "Commercial", "TX", 2022, 130000, 125000, 64000),
        ("AG007", "GL", "Commercial", "TX", 2024, 155000, 148000, 76000),
        ("AG008", "AUTO-P", "Personal", "NY", 2023, 76000, 73000, 49000),
        ("AG008", "AUTO-P", "Personal", "NY", 2024, 84000, 80000, 51000),
        ("AG009", "BOP", "Commercial", "CA", 2022, 112000, 108000, 59000),
        ("AG010", "WC", "Commercial", "NY", 2024, 172000, 165000, 98000),
        ("AG011", "GL", "Commercial", "FL", 2023, 64000, 61000, 35000),
        ("AG012", "HOME", "Personal", "CA", 2024, 71000, 69000, 41000),
    ]

    columns = [
        "AGENCY_ID",
        "PROD_ABBR",
        "PROD_LINE",
        "STATE_ABBR",
        "STAT_PROFILE_DATE_YEAR",
        "WRTN_PREM_AMT",
        "PRD_ERND_PREM_AMT",
        "PRD_INCRD_LOSSES_AMT",
    ]

    return pd.DataFrame(rows, columns=columns)
