# Binance Futures Testnet Trading Bot

## Setup

1. Clone repo
2. Install dependencies

pip install -r requirements.txt

3. Add API keys in .env

BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

## Run

Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## Features

- Market & Limit orders
- BUY / SELL
- CLI input validation
- Logging
- Error handling
- Structured code