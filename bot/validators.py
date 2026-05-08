from typing import Tuple, Optional
from decimal import Decimal, InvalidOperation
from .exceptions import ValidationError

def validate_symbol(symbol: str) -> str:
    """Validate and normalize the trading symbol."""
    if not symbol or not symbol.strip():
        raise ValidationError("Symbol must not be empty.")
    return symbol.strip().upper()

def validate_side(side: str) -> str:
    """Validate and normalize the order side (BUY or SELL)."""
    side_upper = side.strip().upper()
    if side_upper not in ["BUY", "SELL"]:
        raise ValidationError(f"Invalid side '{side}'. Must be 'BUY' or 'SELL'.")
    return side_upper

def validate_order_type(order_type: str) -> str:
    """Validate and normalize the order type (MARKET or LIMIT)."""
    type_upper = order_type.strip().upper()
    if type_upper not in ["MARKET", "LIMIT"]:
        raise ValidationError(f"Invalid order type '{order_type}'. Must be 'MARKET' or 'LIMIT'.")
    return type_upper

def validate_quantity(quantity: str) -> Decimal:
    """Validate the order quantity."""
    try:
        qty_dec = Decimal(str(quantity))
    except (InvalidOperation, ValueError):
        raise ValidationError(f"Invalid quantity '{quantity}'. Must be a valid number.")
    
    if qty_dec <= 0:
        raise ValidationError(f"Quantity must be positive. Got {qty_dec}.")
    
    return qty_dec

def validate_price(price: Optional[str], order_type: str) -> Optional[Decimal]:
    """Validate the order price based on order type."""
    if order_type == "MARKET":
        return None # Price is ignored for market orders
    
    # It's a LIMIT order
    if price is None:
        raise ValidationError("Price is required for LIMIT orders.")
    
    try:
        price_dec = Decimal(str(price))
    except (InvalidOperation, ValueError):
        raise ValidationError(f"Invalid price '{price}'. Must be a valid number.")
        
    if price_dec <= 0:
        raise ValidationError(f"Price must be positive for LIMIT orders. Got {price_dec}.")
        
    return price_dec

def validate_order_input(symbol: str, side: str, order_type: str, quantity: str, price: Optional[str] = None) -> Tuple[str, str, str, Decimal, Optional[Decimal]]:
    """Validate all user inputs for an order and return normalized values."""
    v_symbol = validate_symbol(symbol)
    v_side = validate_side(side)
    v_type = validate_order_type(order_type)
    v_qty = validate_quantity(quantity)
    v_price = validate_price(price, v_type)
    
    return v_symbol, v_side, v_type, v_qty, v_price
