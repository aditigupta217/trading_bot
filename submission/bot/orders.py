from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()

def place_market_order(client: BinanceClient, symbol: str, side: str, quantity: float) -> dict:
    logger.info(f"Placing MARKET {side} order | Symbol: {symbol} | Quantity: {quantity}")
    
    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity
    }
    
    result = client.place_order(params)
    return result

def place_limit_order(client: BinanceClient, symbol: str, side: str, quantity: float, price: float) -> dict:
    logger.info(f"Placing LIMIT {side} order | Symbol: {symbol} | Quantity: {quantity} | Price: {price}")
    
    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC"
    }
    
    result = client.place_order(params)
    return result

def print_order_summary(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    print("\n" + "="*50)
    print("        ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Order Type : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("="*50 + "\n")

def print_order_response(result: dict):
    print("\n" + "="*50)
    print("        ORDER RESPONSE")
    print("="*50)
    
    if result["success"]:
        data = result["data"]
        print(f"  Order ID     : {data.get('orderId', 'N/A')}")
        print(f"  Status       : {data.get('status', 'N/A')}")
        print(f"  Symbol       : {data.get('symbol', 'N/A')}")
        print(f"  Side         : {data.get('side', 'N/A')}")
        print(f"  Type         : {data.get('type', 'N/A')}")
        print(f"  Quantity     : {data.get('origQty', 'N/A')}")
        print(f"  Executed Qty : {data.get('executedQty', 'N/A')}")
        print(f"  Avg Price    : {data.get('avgPrice', 'N/A')}")
        print(f"  Time         : {data.get('updateTime', 'N/A')}")
        print("="*50)
        print("\n✅ ORDER PLACED SUCCESSFULLY!\n")
    else:
        print(f"  Error: {result.get('error', 'Unknown error')}")
        print("="*50)
        print("\n❌ ORDER FAILED!\n")