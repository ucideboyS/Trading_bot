"""
Thin wrapper around the python-binance Client for Binance Futures Testnet.

Authenticates using environment variables and exposes a generic send_order
method that logs every request and response.
"""

import logging
import os
import traceback

from dotenv import load_dotenv
from binance.client import Client

# Load .env file from project root (parent of bot/ package)
_env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
load_dotenv(_env_path)

logger = logging.getLogger("bot.client")


class BinanceFuturesClient:
    """
    Authenticated client for Binance USDT-M Futures Testnet.

    Reads API credentials from environment variables BINANCE_API_KEY and
    BINANCE_API_SECRET.  All orders are routed to the testnet endpoint
    (https://testnet.binancefuture.com).
    """

    def __init__(self):
        api_key = os.environ.get("BINANCE_API_KEY")
        api_secret = os.environ.get("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError(
                "Missing API credentials. Set the BINANCE_API_KEY and "
                "BINANCE_API_SECRET environment variables.\n"
                "Generate testnet keys at https://testnet.binancefuture.com"
            )

        logger.info("Initializing Binance Futures Testnet client")
        self._client = Client(api_key, api_secret, testnet=True)

    def send_order(self, **params) -> dict:
        """
        Send an order to Binance Futures Testnet.

        Args:
            **params: Order parameters forwarded directly to
                      ``client.futures_create_order()``.

        Returns:
            The raw response dict from the Binance API.

        Raises:
            Any exception raised by the underlying binance library.
        """
        logger.info(">>> Outgoing order request: %s", params)

        try:
            response = self._client.futures_create_order(**params)
            logger.info("<<< API response: %s", response)
            return response

        except Exception:
            logger.error(
                "!!! Exception during order placement:\n%s",
                traceback.format_exc(),
            )
            raise
