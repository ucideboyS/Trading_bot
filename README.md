<<<<<<< HEAD
# Binance Futures Testnet -- CLI Trading Bot

A Python 3 command-line trading bot that places **MARKET**, **LIMIT**, and
**STOP_LIMIT** orders on the Binance USDT-M Futures Testnet.

---

## Features

- Place MARKET, LIMIT, and STOP_LIMIT (bonus) orders via a clean CLI
- Input validation with descriptive error messages
- Structured logging to `logs/trading_bot.log` (request payloads, API responses, exceptions)
- Separate error handling for API errors, network errors, and validation errors
- Testnet-only -- no real funds at risk

---

## Setup

> **Python Version:** Python **3.10 or later** is required. The codebase uses the
> `float | None` union type syntax (PEP 604), which is only supported from Python 3.10
> onward. If you are on an older Python version, either upgrade or replace `float | None`
> with `Optional[float]` from the `typing` module in `bot/validators.py`.

### 1. Clone / navigate to the project

```bash
cd Trading_bot
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate Testnet API Keys

1. Go to **[https://testnet.binancefuture.com](https://testnet.binancefuture.com)**
2. Log in with your GitHub account
3. Click **"API Key"** in the bottom-left panel
4. Click **"Generate HMAC_SHA256 Key"**
5. Copy the **API Key** and **Secret Key**

### 5. Set Your API Keys

Open the `.env` file in the project root and replace the placeholder values with your actual keys:

```env
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

The bot automatically loads this file on startup -- no need to set environment variables manually.

> **IMPORTANT: Never commit your `.env` file to version control.** The included
> `.gitignore` already excludes it. Before your first commit, always run `git status`
> to confirm `.env` is **not** staged. If it appears in the staged list, run
> `git rm --cached .env` to remove it before committing.

---

## Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### STOP_LIMIT Order (Bonus)

```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 130000 --stop-price 129000
```

A STOP_LIMIT order triggers when the market price reaches `--stop-price`, then places a
LIMIT order at `--price`. Useful for automated stop-loss and entry strategies.

### Help

```bash
python cli.py --help
```

---

## Example Output

```
====================================================
  [*]  ORDER REQUEST SUMMARY
====================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.001
====================================================

====================================================
  [>]  ORDER RESULT
====================================================
  Order ID     : 18734073777
  Status       : NEW
  Executed Qty : 0.0000
  Avg Price    : N/A
====================================================
  [OK]  SUCCESS -- Order accepted by Binance Futures Testnet
====================================================
```

---

## Logs

All activity is logged to `logs/trading_bot.log`:

- **Outgoing requests** -- full order payload
- **API responses** -- raw response dict
- **Exceptions** -- full stack trace

### Log files

| File | Purpose |
|------|---------|
| `logs/trading_bot.log` | Full run history including early debugging attempts (invalid API key format, notional-too-small errors). This file is `.gitignore`d and local-only. |
| `logs/sample_success.log` | Clean successful order evidence being submitted as proof. Contains only the working MARKET BUY, LIMIT BUY, LIMIT SELL, MARKET SELL, and STOP_LIMIT BUY entries. This file is tracked in git. |

### Example log entry

```
2026-07-03 19:49:01 | INFO | bot.client | >>> Outgoing order request: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
2026-07-03 19:49:01 | INFO | bot.client | <<< API response: {'orderId': 18734073777, 'status': 'NEW', ...}
```

---

## Project Structure

```
Trading_bot/
├── bot/
│   ├── __init__.py          # Package init
│   ├── client.py            # Binance Futures Testnet client wrapper
│   ├── orders.py            # place_market_order, place_limit_order, place_stop_limit_order
│   ├── validators.py        # Input validation + ValidationError
│   └── logging_config.py    # Structured file logging setup
├── logs/
│   ├── trading_bot.log      # Auto-created full log (gitignored)
│   └── sample_success.log   # Clean successful entries for submission
├── cli.py                   # CLI entry point (argparse)
├── .env                     # API keys (gitignored -- never commit!)
├── .gitignore               # Excludes .env, venv/, __pycache__, logs/*.log
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## Assumptions

- **USDT-M Perpetual Futures only** -- this bot targets USDT-margined perpetual contracts
- **No leverage or margin configuration** -- uses account defaults
- **Testnet only** -- all orders are routed to `https://testnet.binancefuture.com`; never connects to the production Binance API
- **Single order at a time** -- no batch ordering, no order management (cancel/modify)
- **GTC for LIMIT and STOP_LIMIT orders** -- these orders use Good-Til-Cancelled time-in-force
- **Python 3.10+** -- uses `float | None` union syntax (PEP 604)
=======
# Trading_bot
>>>>>>> 1051f98890433d733d905bc954e0bd990159a988
