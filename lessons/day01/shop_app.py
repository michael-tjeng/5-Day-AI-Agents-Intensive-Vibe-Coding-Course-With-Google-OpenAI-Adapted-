"""Single-item subtotal calculator for the Day 1 web lab."""

from flask import Flask, render_template, request

app = Flask(__name__)
UNIT_PRICE_CENTS = 200


def format_price(cents: int) -> str:
    dollars, remainder = divmod(cents, 100)
    return f"${dollars:,}.{remainder:02d}"


@app.route("/", methods=["GET", "POST"])
def shop():
    unit_price = format_price(UNIT_PRICE_CENTS)
    if request.method == "GET":
        return render_template("shop.html", unit_price=unit_price)

    quantity = request.form.get("quantity", "").strip()
    try:
        if not quantity.isascii() or not quantity.isdecimal():
            raise ValueError
        subtotal = format_price(int(quantity) * UNIT_PRICE_CENTS)
    except ValueError:
        return render_template(
            "shop.html",
            unit_price=unit_price,
            quantity=quantity,
            error="Enter a whole number of 0 or more.",
        ), 400

    return render_template(
        "shop.html", unit_price=unit_price, quantity=quantity, subtotal=subtotal
    )
