import pytest
from decimal import Decimal
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price, validate_order_input
from bot.exceptions import ValidationError

def test_validate_symbol_valid():
    assert validate_symbol("btcusdt") == "BTCUSDT"
    assert validate_symbol("  ETHUSDT  ") == "ETHUSDT"

def test_validate_symbol_invalid():
    with pytest.raises(ValidationError, match="Symbol must not be empty"):
        validate_symbol("")
    with pytest.raises(ValidationError, match="Symbol must not be empty"):
        validate_symbol("   ")

def test_validate_side_valid():
    assert validate_side("buy") == "BUY"
    assert validate_side(" SELL ") == "SELL"

def test_validate_side_invalid():
    with pytest.raises(ValidationError, match="Invalid side"):
        validate_side("LONG")
    with pytest.raises(ValidationError, match="Invalid side"):
        validate_side("")

def test_validate_order_type_valid():
    assert validate_order_type("market") == "MARKET"
    assert validate_order_type(" LIMIT ") == "LIMIT"

def test_validate_order_type_invalid():
    with pytest.raises(ValidationError, match="Invalid order type"):
        validate_order_type("STOP")
    with pytest.raises(ValidationError, match="Invalid order type"):
        validate_order_type("")

def test_validate_quantity_valid():
    assert validate_quantity("0.001") == Decimal("0.001")
    assert validate_quantity("10") == Decimal("10")

def test_validate_quantity_invalid():
    with pytest.raises(ValidationError, match="Invalid quantity"):
        validate_quantity("abc")
    with pytest.raises(ValidationError, match="Quantity must be positive"):
        validate_quantity("-0.5")
    with pytest.raises(ValidationError, match="Quantity must be positive"):
        validate_quantity("0")

def test_validate_price_market():
    # Price should be ignored for MARKET and return None
    assert validate_price("50000", "MARKET") is None
    assert validate_price(None, "MARKET") is None

def test_validate_price_limit_valid():
    assert validate_price("50000.5", "LIMIT") == Decimal("50000.5")

def test_validate_price_limit_invalid():
    with pytest.raises(ValidationError, match="Price is required for LIMIT orders"):
        validate_price(None, "LIMIT")
    with pytest.raises(ValidationError, match="Invalid price"):
        validate_price("abc", "LIMIT")
    with pytest.raises(ValidationError, match="Price must be positive"):
        validate_price("-100", "LIMIT")
    with pytest.raises(ValidationError, match="Price must be positive"):
        validate_price("0", "LIMIT")

def test_validate_order_input():
    symbol, side, o_type, qty, price = validate_order_input(
        symbol=" btcUsdt ", 
        side="Buy", 
        order_type="Limit", 
        quantity="0.05", 
        price="40000"
    )
    assert symbol == "BTCUSDT"
    assert side == "BUY"
    assert o_type == "LIMIT"
    assert qty == Decimal("0.05")
    assert price == Decimal("40000")
