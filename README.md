# Binance Futures Testnet Trading Bot (Python)

A simplified Python trading bot that places **Market** and **Limit** orders on **Binance Futures Testnet (USDT-M)**.  
This project focuses on **correctness, clean structure, logging, validation, and safe CLI usage**, rather than trading strategies.

---

## Features

- Place **MARKET** and **LIMIT** orders on Binance Futures Testnet (USDT-M)
- Supports both **BUY** and **SELL** sides
- Command-line interface (CLI) using `argparse`
- Input validation with clear error messages
- Structured and reusable codebase
- Logging of API requests and responses
- **Dry-run mode** for safe testing without placing orders
- Confirmation prompt before placing live orders (Enhanced CLI UX)

---

## Project Structure

trading_bot/
├── bot/
│ ├── __init__.py
│ ├── client.py # Binance Futures client wrapper
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation
│ ├── logging_config.py # Logging setup
├── cli.py # CLI entry point
├── logs/
│ ├── market_order.log
│ └── limit_order.log
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt


---

## Setup Instructions

### 1. Binance Futures Testnet Setup
- Register or log in at: https://testnet.binancefuture.com
- Generate API credentials
- Enable **Futures (USDT-M)** permission
- Add testnet USDT using the faucet

---

### 2. Environment Variables

Create a `.env` file in the project root:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret

```
The .env file is excluded from version control for security reasons.

### 3. Install Dependencies

```bash

pip install -r requirements.txt

```

### How to Run

### Dry-Run (No Order Placement)

Use this to validate inputs without placing an order:

```bash

python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01 --dry-run

```

### Place a MARKET Order (Testnet)

```bash

python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01

```

### Place a LIMIT Order (Testnet)

```bash

python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.01 --price 90000

```


### Logging

API requests and responses are logged with correlation IDs for traceability

Logs are generated during runtime

For submission clarity, logs are separated into:

market_order.log

limit_order.log

### Testnet Notes

On Binance Futures Testnet, orders may return status=NEW due to simulated liquidity

Order acknowledgement and execution are logged separately, similar to real trading systems

All API keys used during development were revoked after testing

### Bonus Feature – Enhanced CLI UX

The CLI includes production-style safety features:

Dry-run mode to validate requests without placing orders

Explicit input validation with clear error messages

User confirmation prompt before placing live orders

These safeguards reflect real-world trading system practices.

### Why This Bot Is Different

Dry-run mode to prevent accidental trades

Correlation IDs for tracing requests in logs

Clean separation of concerns between CLI, validation, and API layers

Designed for safety and debuggability, not just execution

### Requirements

Python 3.x

Binance Futures Testnet account

Dependencies listed in requirements.txt