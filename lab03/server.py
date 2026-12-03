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


def with_status(rows):
    today = date.today()
    for row in rows:
        left = (date.fromisoformat(row["expiry_date"]) - today).days
        row["status"] = "EXPIRED - do not sell" if left < 0 else f"ok, {left} days to expiry"
    return rows


@app.tool()
def check_stock(item: str, strength: str = "") -> list[dict]:
    """Look up a medicine by name. Returns every matching row with strength, form,
    quantity (packs), unit_price_ghs and expiry_date. Add strength, e.g. "250mg", to narrow it."""
    found = [row for row in stock_rows() if item.lower() in row["item"].lower()]
    return with_status([row for row in found if strength.lower() in row["strength"].lower()] if strength else found)


@app.tool()
def search_items(term: str) -> list[dict]:
    """Search item names, strengths and forms for a word. Stock uses generic names only:
    no brand names and no column for what a medicine treats. For a brand (Panadol -> paracetamol)
    or a condition (malaria -> artemether, lumefantrine, artesunate; fever or pain -> paracetamol,
    ibuprofen; diarrhoea -> oral rehydration salts) search each generic name instead."""
    term = term.lower()
    return with_status([row for row in stock_rows()
                        if term in row["item"].lower() or term in row["strength"].lower()
                        or term in row["form"].lower()])


@app.tool()
def list_expiring(days: int) -> list[dict]:
    """Items whose expiry date is within the next `days` days (already expired items included),
    ordered by days_left."""
    today = date.today()
    soon = [{**row, "days_left": (date.fromisoformat(row["expiry_date"]) - today).days} for row in stock_rows()]
    return sorted([row for row in soon if row["days_left"] <= days], key=lambda row: row["days_left"])


@app.tool()
def record_sale(item: str, strength: str, qty: int) -> dict:
    """Record a sale and reduce stock. Needs the item name, its exact strength (e.g. "250mg")
    and the number of packs sold. Refuses expired items and sales larger than the stock."""
    if qty <= 0:
        return {"ok": False, "reason": "Quantity must be at least 1 pack."}
    rows = stock_rows()
    hits = [r for r in rows if item.lower() in r["item"].lower() and strength.lower() == r["strength"].lower()]
    if not hits:
        return {"ok": False, "reason": f"No {item} {strength} in stock records."}
    if len(hits) > 1:
        return {"ok": False, "reason": "More than one product matches; give the full item name."}
    row = hits[0]
    if date.fromisoformat(row["expiry_date"]) < date.today():
        return {"ok": False, "reason": f"{row['item']} {row['strength']} expired on {row['expiry_date']}; do not sell."}
    have = int(row["quantity"])
    if qty > have:
        return {"ok": False, "reason": f"Only {have} packs left; cannot sell {qty}."}
    row["quantity"] = str(have - qty)
    save_rows(rows)
    total = round(qty * float(row["unit_price_ghs"]), 2)
    return {"ok": True, "item": row["item"], "strength": row["strength"], "sold": qty,
            "total_ghs": total, "remaining": have - qty}


if __name__ == "__main__":
    app.run()