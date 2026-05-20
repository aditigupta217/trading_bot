from bot.logging_config import setup_logger

logger = setup_logger()

VALID_SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"]
VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if symbol not in VALID_SYMBOLS:
        logger.error(f"Invalid symbol: {symbol}")
        raise ValueError(f"Invalid symbol '{symbol}'. Valid symbols: {', '.join(VALID_SYMBOLS)}")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper().strip()
    if side not in VALID_SIDES:
        logger.error(f"Invalid side: {side}")
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    if order_type not in VALID_ORDER_TYPES:
        logger.error(f"Invalid order type: {order_type}")
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT")
    return order_type

def validate_quantity(quantity: str) -> float:
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0")
        if qty > 1000:
            raise ValueError("Quantity too large. Maximum is 1000")
        return qty
    except ValueError as e:
        logger.error(f"Invalid quantity: {quantity}")
        raise ValueError(f"Invalid quantity '{quantity}': {str(e)}")

def validate_price(price: str) -> float:
    try:
        p = float(price)
        if p <= 0:
            raise ValueError("Price must be greater than 0")
        return p
    except ValueError as e:
        logger.error(f"Invalid price: {price}")
        raise ValueError(f"Invalid price '{price}': {str(e)}")

def validate_inputs(symbol: str, side: str, order_type: str, quantity: str, price: str = None) -> dict:
    logger.info("Validating user inputs...")
    
    validated = {
        "symbol": validate_symbol(symbol),
        "side": validate_side(side),
        "order_type": validate_order_type(order_type),
        "quantity": validate_quantity(quantity),
    }
    
    # Price is required for LIMIT orders
    if validated["order_type"] == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders. Use --price flag")
        validated["price"] = validate_price(price)
    
    logger.info(f"Validation passed: {validated}")
    return validated