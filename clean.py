"""Clean expense data and create a category-wise expense chart."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path("expenses.csv")
CLEAN_FILE = Path("clean.csv")
CHART_FILE = Path("expense_analysis.png")

def clean_expenses(data: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy: remove duplicate rows and fill missing amounts."""
    required = {"Date", "Category", "Amount"}
    missing_columns = required - set(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    cleaned = data.copy()
    cleaned = cleaned.drop_duplicates()

    cleaned["Amount"] = pd.to_numeric(cleaned["Amount"], errors="coerce")
    cleaned["Amount"] = cleaned.groupby("Category")["Amount"].transform(
        lambda values: values.fillna(values.mean())
    )

    # Boundary fallback: if a whole category has no known amount, use overall median.
    overall_median = cleaned["Amount"].median()
    if pd.isna(overall_median):
        overall_median = 0.0
    cleaned["Amount"] = cleaned["Amount"].fillna(overall_median)

    cleaned = cleaned.dropna(subset=["Date", "Category"])
    cleaned["Amount"] = cleaned["Amount"].round(2)
    return cleaned.reset_index(drop=True)

def category_totals(data: pd.DataFrame) -> pd.Series:
    """Calculate total spending for each category."""
    if data.empty:
        return pd.Series(dtype="float64")
    return data.groupby("Category")["Amount"].sum().sort_values(ascending=False)

def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "expenses.csv was not found. Keep clean.py and expenses.csv in the same folder."
        )

    original = pd.read_csv(DATA_FILE)
    cleaned = clean_expenses(original)
    cleaned.to_csv(CLEAN_FILE, index=False)

    totals = category_totals(cleaned)
    print("Category-wise expense totals:")
    print(totals)

    if not totals.empty:
        ax = totals.plot(kind="bar", figsize=(8, 5), title="Category-wise Expense Analysis")
        ax.set_xlabel("Expense Category")
        ax.set_ylabel("Total Expense")
        ax.tick_params(axis="x", rotation=0)
        ax.figure.tight_layout()
        ax.figure.savefig(CHART_FILE)
        plt.show()
        print(f"Chart saved as {CHART_FILE}")
    print(f"Cleaned data saved as {CLEAN_FILE}")
    print(f"Original rows: {len(original)} | Cleaned rows: {len(cleaned)}")

if __name__ == "__main__":
    main()
