# Mohit Saha Chowdury Binance Futures Bot

## Overview
Command-line bot to place Market, Limit, Stop-Limit, OCO and TWAP orders on Binance USDT-M Futures (Testnet).

## Requirements
- Python 3.9+ (I have used 25.2)
- API keys (Futures Testnet recommended)

## Setup
1. Create virtualenv and install:
   $ python -m venv venv
   $ source venv/bin/activate
   $ pip install -r requirements.txt

2. Copy .env.example to .env and fill BINANCE_API_KEY and BINANCE_SECRET.

3. Run examples:
   $ python src/market_orders.py BTCUSDT BUY 0.001
   $ python src/limit_orders.py BTCUSDT SELL 0.001 62000
   $ python src/advanced/stop_limit.py BTCUSDT SELL 0.001 63000 62950

## Logging
All operations and errors are saved to `bot.log`.

## Notes
- Use testnet keys while testing.
- Advanced scripts (OCO/TWAP) are simplified examples and may need additional polling/cancellation logic for production.
