import assert from "node:assert/strict";
import test from "node:test";

import { calculateSubtotal } from "../docs/shop.js";

test("ten units cost $20.00", () => {
    assert.equal(calculateSubtotal("10"), "$20.00");
});

test("zero units cost $0.00", () => {
    assert.equal(calculateSubtotal("0"), "$0.00");
});

test("invalid quantities have no total", () => {
    for (const quantity of ["", "-1", "1.5", "1e2"]) {
        assert.equal(calculateSubtotal(quantity), null);
    }
});

test("submitting the form displays the current subtotal or a validation message", async () => {
    const quantity = { value: "", setAttribute() {} };
    const error = { hidden: true };
    const subtotal = {};
    let onSubmit;
    const form = {
        addEventListener(event, handler) {
            assert.equal(event, "submit");
            onSubmit = handler;
        },
    };
    const elements = {
        "#calculator": form,
        "#quantity": quantity,
        "#quantity-error": error,
        "#subtotal": subtotal,
    };
    globalThis.document = { querySelector: (selector) => elements[selector] };
    try {
        await import("../docs/shop.js?form");
        for (const [value, expected] of [["10", "$20.00"], ["0", "$0.00"]]) {
            quantity.value = value;
            onSubmit({ preventDefault() {} });
            assert.equal(subtotal.textContent, `Subtotal: ${expected}`);
            assert.equal(error.hidden, true);
        }
        quantity.value = "-1";
        onSubmit({ preventDefault() {} });
        assert.equal(subtotal.textContent, "");
        assert.equal(error.hidden, false);
    } finally {
        delete globalThis.document;
    }
});
