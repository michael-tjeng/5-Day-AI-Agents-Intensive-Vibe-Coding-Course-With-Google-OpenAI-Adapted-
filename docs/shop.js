const unitPriceCents = 200n;

export function calculateSubtotal(rawQuantity) {
    const quantity = rawQuantity.trim();
    if (!/^[0-9]+$/.test(quantity)) {
        return null;
    }

    const cents = BigInt(quantity) * unitPriceCents;
    const dollars = (cents / 100n).toLocaleString("en-US");
    const remainder = String(cents % 100n).padStart(2, "0");
    return `$${dollars}.${remainder}`;
}

if (typeof document !== "undefined") {
    const form = document.querySelector("#calculator");
    const quantity = document.querySelector("#quantity");
    const error = document.querySelector("#quantity-error");
    const subtotal = document.querySelector("#subtotal");

    form.addEventListener("submit", (event) => {
        event.preventDefault();
        const amount = calculateSubtotal(quantity.value);
        const invalid = amount === null;
        quantity.setAttribute("aria-invalid", String(invalid));
        error.hidden = !invalid;
        error.textContent = invalid ? "Enter a whole number of 0 or more." : "";
        subtotal.textContent = invalid ? "" : `Subtotal: ${amount}`;
    });
}
