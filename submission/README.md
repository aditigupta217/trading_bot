# Binance Futures Trading Bot

A Python CLI trading bot for placing orders on Binance Futures Demo/Testnet (USDT-M).

## Project Structure

```
submition/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
├── logs/                  # Auto-generated log files
├── cli.py                 # CLI entry point
├── .env                   # API credentials
├── requirements.txt       # Dependencies
└── README.md
```

## Setup Steps

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/submition.git
cd submition
```

### 2. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 3. Configure API Keys
Edit the `.env` file and add your Binance Demo API credentials:
```
API_KEY=your_api_key_here
API_SECRET=your_secret_key_here
BASE_URL=https://testnet.binancefuture.com
```

## How to Run

### Market BUY Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Market SELL Order
```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.1
```

### Limit BUY Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 60000
```

### Limit SELL Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 95000
```

## Supported Symbols
- BTCUSDT
- ETHUSDT
- BNBUSDT
- SOLUSDT
- XRPUSDT

## Output Example
```
🤖 Binance Futures Trading Bot Starting...

==================================================
        ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Order Type : MARKET
  Quantity   : 0.01
==================================================

==================================================
        ORDER RESPONSE
==================================================
  Order ID     : 123456789
  Status       : FILLED
  Symbol       : BTCUSDT
  Side         : BUY
  Type         : MARKET
  Quantity     : 0.01
  Executed Qty : 0.01
  Avg Price    : 65432.10
==================================================

✅ ORDER PLACED SUCCESSFULLY!
```

## Logging
- All orders, responses and errors are logged to the `logs/` folder
- Each run creates a new log file with timestamp
- Format: `logs/trading_bot_YYYYMMDD_HHMMSS.log`

## Assumptions
- Uses Binance Demo Trading API (geo-restricted in India — use VPN for live testnet)
- LIMIT orders require `--price` flag
- Minimum quantity varies by symbol
- All orders use USDT-M futures

## Dependencies
- python-binance==1.0.19
- python-dotenv==1.0.0
- requests==2.31.0