import csv
from collections import defaultdict
from pathlib import Path


def load_sales_data(filepath: Path) -> list[dict]:
    with open(filepath, mode="r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def summarize_sales(rows: list[dict]) -> None:
    total_revenue = sum(float(r["Revenue"]) for r in rows)
    total_profit = sum(float(r["Profit"]) for r in rows)
    total_orders = len(rows)
    margin = (total_profit / total_revenue * 100) if total_revenue else 0.0

    by_region = defaultdict(float)
    by_category = defaultdict(float)
    for r in rows:
        by_region[r["Region"]] += float(r["Revenue"])
        by_category[r["Category"]] += float(r["Revenue"])

    print("=== Sales Summary ===")
    print(f"Total Orders : {total_orders}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Profit : ${total_profit:,.2f}")
    print(f"Profit Margin: {margin:.1f}%\n")

    print("--- Revenue by Region ---")
    for region, rev in sorted(by_region.items(), key=lambda x: x[1], reverse=True):
        print(f"{region:<12} ${rev:,.2f}")

    print("\n--- Revenue by Category ---")
    for cat, rev in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:<16} ${rev:,.2f}")


if __name__ == "__main__":
    data_file = Path(__file__).parent / "sales_data.csv"
    sales_rows = load_sales_data(data_file)
    summarize_sales(sales_rows)
