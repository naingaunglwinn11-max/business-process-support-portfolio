"""Generate fictional sales records for the public notebook."""
import csv
from datetime import date, timedelta
from pathlib import Path
from random import Random

rng = Random(42)
output = Path(__file__).resolve().parent / "data" / "sales.csv"
output.parent.mkdir(exist_ok=True)
with output.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["date", "brench", "payment_type", "product_id", "net_sales"])
    for index in range(240):
        branch = rng.choices(("Central", "East", "West"), weights=(5, 3, 2))[0]
        product = rng.randrange(1, 9)
        payment = rng.choice(("Card", "Cash", "Wallet"))
        sales = (12 + 4 * product) * rng.randrange(1, 4)
        writer.writerow([date(2024, 1, 1) + timedelta(days=index),
                         branch, payment, f"DEMO-{product:02d}", sales])
