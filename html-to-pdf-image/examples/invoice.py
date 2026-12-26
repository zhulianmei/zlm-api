"""Python 3.9+ | python3 invoice.py [order.json] [--render]"""
import argparse
from decimal import Decimal, ROUND_HALF_UP
from html import escape
from http.client import HTTPSConnection
import json
import os
from pathlib import Path

sample = {
    "customer": "David Wilson",
    "items": [["Website design", 2, "120.00"], ["Cloud hosting", 1, "59.00"]],
    "tax_rate": "0.10"
}

def invoice(order):
    rows = []
    subtotal = Decimal("0")
    for name, qty, price in order["items"]:
        unit = Decimal(price)
        if type(qty) is not int or qty < 1 or not unit.is_finite() or unit < 0 or unit.as_tuple().exponent < -2:
            raise ValueError("Expected a positive integer quantity and a USD price with up to two decimals")
        amount = unit * qty
        subtotal += amount
        rows.append(f"<tr><td>{escape(name)}</td><td>{qty}</td><td>{unit:.2f}</td><td>{amount:.2f}</td></tr>")
    rate = Decimal(order["tax_rate"])
    if not rows or not rate.is_finite() or not 0 <= rate <= 1:
        raise ValueError("Include items and a tax rate between 0 and 1")
    tax = (subtotal * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"""<!doctype html><meta charset="utf-8"><title>Invoice</title>
<style>
body{{font:16px Arial;color:#152e52;margin:0 auto;max-width:720px}}
header{{border-top:7px solid #008377;padding:32px 0 44px}}
h1{{font-size:44px;margin:0 0 26px}}table{{width:100%;border-collapse:collapse}}
th,td{{padding:16px 8px;text-align:right;border-bottom:1px solid #d5dfec}}
td:first-child,th:first-child{{text-align:left;overflow-wrap:anywhere}}
th{{background:#193557;color:white}}p{{text-align:right}}
h2{{background:#dcf6ee;padding:20px;text-align:right;color:#006858}}
</style><header><h1>Invoice</h1>Bill to &nbsp; <b>{escape(order['customer'])}</b></header>
<table><thead><tr><th>Description</th><th>Qty</th><th>Unit price</th><th>Amount</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<p>Subtotal &nbsp; {subtotal:.2f}</p><p>Tax &nbsp; {tax:.2f}</p>
<h2>Total due &nbsp; USD {subtotal + tax:.2f}</h2>"""

def render(html):
    host = "html-to-pdf-and-image.p.rapidapi.com"
    body = {"html": html, "paper_format": "A4", "margin": 18, "resource_mode": "inline"}
    headers = {"X-RapidAPI-Key": os.environ["RAPIDAPI_KEY"],
               "X-RapidAPI-Host": host, "Content-Type": "application/json"}
    conn = HTTPSConnection(host, timeout=35)
    try:
        conn.request("POST", "/v1/html-to-pdf", json.dumps(body).encode(), headers)
        response = conn.getresponse()
        data = response.read()
        if (response.status != 200 or response.headers.get_content_type() != "application/pdf"
                or not data.startswith(b"%PDF-")):
            raise SystemExit(f"Unexpected response (HTTP {response.status}). No PDF written.")
        Path("invoice.pdf").write_bytes(data)
    finally:
        conn.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="?", type=Path)
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()
    order = json.loads(args.order.read_text(encoding="utf-8")) if args.order else sample
    html = invoice(order)
    Path("invoice.html").write_text(html, encoding="utf-8")
    if args.render:
        render(html)
