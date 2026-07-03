#!/usr/bin/env python3
"""
CLI entry point for the Binance Futures Testnet trading bot.

Usage:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
    python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 20000
    python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 50000 --stop-price 49500
"""

import argparse
import sys

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.logging_config import setup_logging
from bot.orders import place_market_order, place_limit_order, place_stop_limit_order
from bot.validators import ValidationError, validate_all


# ── Pretty-printing helpers ──────────────────────────────────────────────────

def print_divider():
    print("=" * 52)


def print_order_summary(symbol, side, order_type, quantity, price, stop_price=None):
    """Print a formatted block summarizing the order request."""
    print()
    print_divider()
    print("  [*]  ORDER REQUEST SUMMARY")
    print_divider()
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if order_type in ("LIMIT", "STOP_LIMIT"):
        print(f"  Price      : {price}")
    if order_type == "STOP_LIMIT":
        print(f"  Stop Price : {stop_price}")
    print_divider()
    print()


def print_order_result(result: dict):
    """Print a formatted block showing the order result."""
    status = result.get("status", "UNKNOWN")
    success = status in ("NEW", "FILLED", "PARTIALLY_FILLED", "EXPIRED")

    print()
    print_divider()
    print("  [>]  ORDER RESULT")
    print_divider()
    print(f"  Order ID     : {result.get('orderId', 'N/A')}")
    print(f"  Status       : {status}")
    print(f"  Executed Qty : {result.get('executedQty', '0')}")
    print(f"  Avg Price    : {result.get('avgPrice', 'N/A')}")
    print_divider()

    if success:
        print("  [OK]  SUCCESS -- Order accepted by Binance Futures Testnet")
    else:
        print(f"  [!!]  FAILURE -- Order status: {status}")

    print_divider()
    print()


# ── CLI ──────────────────────────────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    """Build and return the argument parser."""
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot -- place MARKET, LIMIT, and STOP_LIMIT orders.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001\n"
            "  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 3000\n"
            "  python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 50000 --stop-price 49500\n"
        ),
    )
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="Order type: MARKET, LIMIT, or STOP_LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity (positive number)")
    parser.add_argument("--price", type=float, default=None, help="Limit price (required for LIMIT and STOP_LIMIT orders)")
    parser.add_argument("--stop-price", type=float, default=None, dest="stop_price", help="Stop/trigger price (required for STOP_LIMIT orders)")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    # Initialise logging first so any subsequent errors are captured
    setup_logging()

    try:
        # ── Step 1: Validate inputs ──────────────────────────────────────
        validated = validate_all(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
        )

        symbol = validated["symbol"]
        side = validated["side"]
        order_type = validated["order_type"]
        quantity = validated["quantity"]
        price = validated["price"]
        stop_price = validated["stop_price"]

        # ── Step 2: Print order summary ──────────────────────────────────
        print_order_summary(symbol, side, order_type, quantity, price, stop_price)

        # ── Step 3: Place the order ──────────────────────────────────────
        if order_type == "MARKET":
            result = place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            result = place_limit_order(symbol, side, quantity, price)
        elif order_type == "STOP_LIMIT":
            result = place_stop_limit_order(symbol, side, quantity, price, stop_price)

        # ── Step 4: Print result ─────────────────────────────────────────
        print_order_result(result)

    except ValidationError as exc:
        print(f"\n[!] Validation Error: {exc}\n")
        sys.exit(1)

    except BinanceAPIException as exc:
        print(f"\n[X] Binance API Error [{exc.status_code}]: {exc.message}\n")
        sys.exit(2)

    except BinanceRequestException as exc:
        print(f"\n[X] Network / Request Error: {exc}\n")
        sys.exit(3)

    except ConnectionError as exc:
        print(f"\n[X] Connection Error: Could not reach Binance servers.\n    {exc}\n")
        sys.exit(3)

    except ValueError as exc:
        print(f"\n[!] Configuration Error: {exc}\n")
        sys.exit(4)

    except Exception as exc:
        print(f"\n[X] Unexpected Error: {exc}\n")
        sys.exit(99)


if __name__ == "__main__":
    main()
