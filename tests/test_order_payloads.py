import pytest
from decimal import Decimal
from bot.orders import OrderService
from bot.client import BinanceFuturesClient

@pytest.fixture
def order_service():
    # We don't need a real client for testing payload generation
    client = BinanceFuturesClient()
    return OrderService(client)

def test_build_market_order_payload(order_service):
    payload = order_service.build_order_payload(
        symbol="BTCUSDT",
        side="BUY",
        order_type="MARKET",
        quantity=Decimal("0.01")
    )
    
    assert payload["symbol"] == "BTCUSDT"
    assert payload["side"] == "BUY"
    assert payload["type"] == "MARKET"
    assert payload["quantity"] == "0.01"
    assert payload["newOrderRespType"] == "RESULT"
    
    # Ensure MARKET order does not contain LIMIT order fields
    assert "price" not in payload
    assert "timeInForce" not in payload

def test_build_limit_order_payload(order_service):
    payload = order_service.build_order_payload(
        symbol="ETHUSDT",
        side="SELL",
        order_type="LIMIT",
        quantity=Decimal("1.5"),
        price=Decimal("3000.50")
    )
    
    assert payload["symbol"] == "ETHUSDT"
    assert payload["side"] == "SELL"
    assert payload["type"] == "LIMIT"
    assert payload["quantity"] == "1.5"
    assert payload["newOrderRespType"] == "RESULT"
    
    # Ensure LIMIT order contains required fields
    assert payload["price"] == "3000.50"
    assert payload["timeInForce"] == "GTC"
