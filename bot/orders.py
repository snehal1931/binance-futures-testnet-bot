from decimal import Decimal
from typing import Dict, Any, Optional
from .client import BinanceFuturesClient

class OrderService:
    """Service class for building and placing orders."""

    def __init__(self, client: BinanceFuturesClient):
        self.client = client

    def build_order_payload(self, symbol: str, side: str, order_type: str, quantity: Decimal, price: Optional[Decimal] = None) -> Dict[str, Any]:
        """Construct the parameter dictionary for the Binance order API."""
        payload = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": str(quantity),
            "newOrderRespType": "RESULT"  # Get more details in response
        }

        if order_type == "LIMIT":
            payload["price"] = str(price)
            payload["timeInForce"] = "GTC"  # Good Till Canceled

        return payload

    def place_market_order(self, symbol: str, side: str, quantity: Decimal) -> Dict[str, Any]:
        """Place a market order."""
        payload = self.build_order_payload(symbol, side, "MARKET", quantity)
        return self.client.place_order(payload)

    def place_limit_order(self, symbol: str, side: str, quantity: Decimal, price: Decimal) -> Dict[str, Any]:
        """Place a limit order."""
        payload = self.build_order_payload(symbol, side, "LIMIT", quantity, price)
        return self.client.place_order(payload)

    def place_order(self, symbol: str, side: str, order_type: str, quantity: Decimal, price: Optional[Decimal] = None) -> Dict[str, Any]:
        """Generic method to place an order based on type."""
        payload = self.build_order_payload(symbol, side, order_type, quantity, price)
        return self.client.place_order(payload)
