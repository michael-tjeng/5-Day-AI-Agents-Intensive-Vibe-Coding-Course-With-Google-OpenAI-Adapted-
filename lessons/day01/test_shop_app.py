import pytest


@pytest.mark.parametrize(
    ("quantity", "subtotal"),
    [("10", "$20.00"), ("0", "$0.00")],
    ids=["ten-noodles", "zero-noodles"],
)
def test_shop_shows_subtotal(quantity, subtotal):
    from shop_app import app

    response = app.test_client().post("/", data={"quantity": quantity})

    assert response.status_code == 200
    assert f"Subtotal: {subtotal}" in response.get_data(as_text=True)
