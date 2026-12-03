import os
import csv
from datetime import date
from mcp.server.fastmcp import FastMCP

app = FastMCP("kumasi-pharmacy")
CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "pharmacy_stock.csv")


def stock_rows():
    with open(CSV_PATH, newline="") as handle:
        return list(csv.DictReader(handle))


def save_rows(rows):
    with open(CSV_PATH, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


@app.tool()
def check_stock(item: str, strength: str = "") -> list[dict]:
    """Look up a medicine by name. Returns every matching row with strength, form,
    quantity (packs), unit_price_ghs and expiry_date. Add strength, e.g. "250mg", to narrow it."""
    found = [row for row in stock_rows() if item.lower() in row["item"].lower()]
    return [row for row in found if strength.lower() in row["strength"].lower()] if strength else found


@app.tool()
def search_items(term: str) -> list[dict]:
    """Search item names, strengths and forms for a word such as "cream" or "capsules"."""
    term = term.lower()
    return [row for row in stock_rows()
            if term in row["item"].lower() or term in row["strength"].lower() or term in row["form"].lower()]


@app.tool()
def list_expiring(days: int) -> list[dict]:
    """Items whose expiry date is within the next `days` days (already expired items included),
    ordered by days_left."""
    today = date.today()
    soon = [{**row, "days_left": (date.fromisoformat(row["expiry_date"]) - today).days} for row in stock_rows()]
    return sorted([row for row in soon if row["days_left"] <= days], key=lambda row: row["days_left"])


if __name__ == "__main__":
    app.run()