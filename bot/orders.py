"""
Order placement functions for Binance Futures Testnet.

Each function builds the order payload, calls the client's send_order method,
and returns a parsed response dict with the most useful fields.
"""

import logging

from bot.client import BinanceFuturesClient

logger = logging.getLogger("bot.orders")


def _parse_response(raw: dict) -> dict:
    """
    Extract the key fields from a raw Binance order response.

    Handles both regular orders (orderId/status) and conditional/algo
    orders (algoId/algoStatus) which are returned for STOP orders.

    Args:
        raw: The full response dict from the Binance API.

    Returns:
        A dict containing orderId, status, executedQty, and avgPrice.
    """
    return {
        "orderId": raw.get("orderId") or raw.get("algoId"),
        "status": raw.get("status") or raw.get("algoStatus"),
        "executedQty": raw.get("executedQty", "0"),
        "avgPrice": raw.get("avgPrice", "N/A"),
    }


def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    """
    Place a MARKET order on Binance Futures Testnet.

    Args:
        symbol: Trading pair symbol (e.g. "BTCUSDT").
        side: Order side — "BUY" or "SELL".
        quantity: Order quantity.

    Returns:
        Parsed response dict with orderId, status, executedQty, avgPrice.
    """
    client = BinanceFuturesClient()

    logger.info(
        "Placing MARKET %s order: symbol=%s qty=%s",
        side, symbol, quantity,
    )

    raw = client.send_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity,
    )

    result = _parse_response(raw)
    logger.info("Parsed MARKET order result: %s", result)
    return result


def place_limit_order(
    symbol: str, side: str, quantity: float, price: float
) -> dict:
    """
    Place a LIMIT order (GTC) on Binance Futures Testnet.

    Args:
        symbol: Trading pair symbol (e.g. "BTCUSDT").
        side: Order side — "BUY" or "SELL".
        quantity: Order quantity.
        price: Limit price.

    Returns:
        Parsed response dict with orderId, status, executedQty, avgPrice.
    """
    client = BinanceFuturesClient()

    logger.info(
        "Placing LIMIT %s order: symbol=%s qty=%s price=%s",
        side, symbol, quantity, price,
    )

    raw = client.send_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        timeInForce="GTC",
        quantity=quantity,
        price=price,
    )

    result = _parse_response(raw)
    logger.info("Parsed LIMIT order result: %s", result)
    return result


def place_stop_limit_order(
    symbol: str, side: str, quantity: float, price: float, stop_price: float
) -> dict:
    """
    Place a STOP order (stop-limit with GTC) on Binance Futures Testnet.

    The order triggers when the market price reaches stop_price, then places
    a LIMIT order at the specified price.

    Args:
        symbol: Trading pair symbol (e.g. "BTCUSDT").
        side: Order side — "BUY" or "SELL".
        quantity: Order quantity.
        price: Limit price for the order once triggered.
        stop_price: Trigger/stop price.

    Returns:
        Parsed response dict with orderId, status, executedQty, avgPrice.
    """
    client = BinanceFuturesClient()

    logger.info(
        "Placing STOP_LIMIT %s order: symbol=%s qty=%s price=%s stopPrice=%s",
        side, symbol, quantity, price, stop_price,
    )

    raw = client.send_order(
        symbol=symbol,
        side=side,
        type="STOP",
        timeInForce="GTC",
        quantity=quantity,
        price=price,
        stopPrice=stop_price,
    )

    result = _parse_response(raw)
    logger.info("Parsed STOP_LIMIT order result: %s", result)
    return result
