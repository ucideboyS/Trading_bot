"""
Input validation for trading bot CLI arguments.

Raises ValidationError with clear, actionable messages on any failure.
"""


class ValidationError(Exception):
    """Raised when a CLI argument fails validation."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate that the trading symbol is a non-empty uppercase string.

    Args:
        symbol: The trading pair symbol (e.g. "BTCUSDT").

    Returns:
        The validated symbol string.

    Raises:
        ValidationError: If the symbol is empty or not uppercase.
    """
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string (e.g. 'BTCUSDT').")
    if symbol != symbol.upper():
        raise ValidationError(
            f"Symbol must be uppercase. Got '{symbol}', expected '{symbol.upper()}'."
        )
    return symbol


def validate_side(side: str) -> str:
    """
    Validate that the order side is exactly 'BUY' or 'SELL'.

    Args:
        side: The order side string.

    Returns:
        The validated side string.

    Raises:
        ValidationError: If side is not BUY or SELL.
    """
    valid_sides = ("BUY", "SELL")
    if side not in valid_sides:
        raise ValidationError(
            f"Side must be one of {valid_sides}. Got '{side}'."
        )
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate that the order type is MARKET, LIMIT, or STOP_LIMIT.

    Args:
        order_type: The order type string.

    Returns:
        The validated order type string.

    Raises:
        ValidationError: If order_type is not a supported type.
    """
    valid_types = ("MARKET", "LIMIT", "STOP_LIMIT")
    if order_type not in valid_types:
        raise ValidationError(
            f"Order type must be one of {valid_types}. Got '{order_type}'."
        )
    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate that the quantity is a positive number.

    Args:
        quantity: The order quantity.

    Returns:
        The validated quantity.

    Raises:
        ValidationError: If quantity is not positive.
    """
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        raise ValidationError(
            f"Quantity must be a valid number. Got '{quantity}'."
        )
    if quantity <= 0:
        raise ValidationError(
            f"Quantity must be positive. Got {quantity}."
        )
    return quantity


def validate_price(price, order_type: str) -> float | None:
    """
    Validate the price field. Required and must be positive for LIMIT and
    STOP_LIMIT orders. Ignored for MARKET orders.

    Args:
        price: The limit price (may be None for MARKET orders).
        order_type: The order type ('MARKET', 'LIMIT', or 'STOP_LIMIT').

    Returns:
        The validated price as a float, or None for MARKET orders.

    Raises:
        ValidationError: If price is missing/invalid for a LIMIT/STOP_LIMIT order.
    """
    if order_type == "MARKET":
        return None

    # LIMIT and STOP_LIMIT orders — price is required
    if price is None:
        raise ValidationError(
            f"Price is required for {order_type} orders. Use --price to specify."
        )
    try:
        price = float(price)
    except (TypeError, ValueError):
        raise ValidationError(
            f"Price must be a valid number. Got '{price}'."
        )
    if price <= 0:
        raise ValidationError(
            f"Price must be positive for {order_type} orders. Got {price}."
        )
    return price


def validate_stop_price(stop_price, order_type: str) -> float | None:
    """
    Validate the stop price field. Required and must be positive for STOP_LIMIT
    orders. Ignored for MARKET and LIMIT orders.

    Args:
        stop_price: The stop/trigger price (may be None for non-stop orders).
        order_type: The order type.

    Returns:
        The validated stop price as a float, or None for non-stop orders.

    Raises:
        ValidationError: If stop_price is missing/invalid for a STOP_LIMIT order.
    """
    if order_type != "STOP_LIMIT":
        return None

    if stop_price is None:
        raise ValidationError(
            "Stop price is required for STOP_LIMIT orders. Use --stop-price to specify."
        )
    try:
        stop_price = float(stop_price)
    except (TypeError, ValueError):
        raise ValidationError(
            f"Stop price must be a valid number. Got '{stop_price}'."
        )
    if stop_price <= 0:
        raise ValidationError(
            f"Stop price must be positive for STOP_LIMIT orders. Got {stop_price}."
        )
    return stop_price


def validate_all(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price=None,
    stop_price=None,
) -> dict:
    """
    Run all validators in sequence. Raises on the first failure.

    Args:
        symbol: Trading pair symbol.
        side: Order side (BUY/SELL).
        order_type: Order type (MARKET/LIMIT/STOP_LIMIT).
        quantity: Order quantity.
        price: Limit price (required for LIMIT and STOP_LIMIT orders).
        stop_price: Stop/trigger price (required for STOP_LIMIT orders).

    Returns:
        A dict of validated parameters.

    Raises:
        ValidationError: On the first validation failure.
    """
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_type = validate_order_type(order_type)
    validated_qty = validate_quantity(quantity)
    validated_price = validate_price(price, validated_type)
    validated_stop_price = validate_stop_price(stop_price, validated_type)

    return {
        "symbol": validated_symbol,
        "side": validated_side,
        "order_type": validated_type,
        "quantity": validated_qty,
        "price": validated_price,
        "stop_price": validated_stop_price,
    }
