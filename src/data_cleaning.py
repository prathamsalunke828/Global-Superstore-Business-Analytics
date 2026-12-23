"""Load, validate, and clean Global Superstore data."""
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = ["Order ID", "Order Date", "Sales", "Profit", "Discount", "Category", "Sub-Category", "Region", "Segment"]
OPTIONAL_COLUMNS = ["Customer ID", "Product ID", "Product Name", "Market", "Ship Date", "Ship Mode", "Quantity", "Postal Code"]

def locate_input(data_dir: str | Path = "data/raw") -> Path:
    """Find the expected CSV or Excel source without assuming a single extension."""
    directory=Path(data_dir)
    candidates=[directory/"Global_Superstore2.csv", directory/"Global_Superstore2.xlsx", directory/"Global_Superstore2.xls"]
    for path in candidates:
        if path.exists(): return path
    raise FileNotFoundError("Dataset not found. Place Global_Superstore2.csv or Global_Superstore2.xlsx in data/raw/.")

def load_raw(path: str | Path) -> pd.DataFrame:
    path=Path(path)
    if not path.exists(): raise FileNotFoundError(f"Dataset not found: {path}")
    if path.suffix.lower()=='.csv': return pd.read_csv(path)
    if path.suffix.lower() in {'.xlsx','.xls'}: return pd.read_excel(path)
    raise ValueError("Supported inputs are CSV and Excel files.")

def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Return a typed clean frame and an auditable quality summary.

    No rows are removed solely because they are loss-making. Duplicate rows are
    removed only after their count is recorded. Missing Postal Code is reported,
    not imputed, because it is not required for the core business metrics.
    """
    missing=set(REQUIRED_COLUMNS)-set(df.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    out=df.copy()
    raw_rows=len(out)
    duplicate_rows=int(out.duplicated().sum())
    for col in ["Order ID","Customer ID","Product ID","Product Name","Category","Sub-Category","Region","Market","Segment","Ship Mode"]:
        if col in out: out[col]=out[col].astype('string').str.strip()
    for col in ["Order Date","Ship Date"]:
        if col in out: out[col]=pd.to_datetime(out[col], errors='coerce')
    for col in ["Sales","Profit","Discount","Quantity"]:
        if col in out: out[col]=pd.to_numeric(out[col], errors='coerce')
    out=out.dropna(subset=["Order ID","Order Date","Sales","Profit","Discount","Category","Sub-Category","Region","Segment"])
    out=out.drop_duplicates().reset_index(drop=True)
    out["Year"]=out["Order Date"].dt.year.astype('int64')
    out["Month"]=out["Order Date"].dt.to_period('M').astype('string')
    out["Profit Margin"]=out["Profit"].div(out["Sales"].replace(0,pd.NA))*100
    out["Discount Band"]=pd.cut(out["Discount"], bins=[-0.001,0,0.10,0.20,0.30,0.50,float('inf')], labels=["0%","0–10%","10–20%","20–30%","30–50%","50%+"])
    if 'Ship Date' in out: out['Ship Days']=(out['Ship Date']-out['Order Date']).dt.days
    summary={"raw_rows":raw_rows,"clean_rows":len(out),"exact_duplicates":duplicate_rows,"missing_postal_code":int(out['Postal Code'].isna().sum()) if 'Postal Code' in out else None,"invalid_dates_removed":int(df['Order Date'].isna().sum()) if 'Order Date' in df else None}
    return out, summary

def load_and_clean(data_dir: str | Path = "data/raw") -> tuple[pd.DataFrame, dict]:
    return clean_data(load_raw(locate_input(data_dir)))
