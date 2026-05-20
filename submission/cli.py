import argparse
import sys
from bot.validators import validate_inputs
from bot.client import BinanceClient
from bot.orders import (
    place_market_order,
    place_limit_order,
    print_order_summary,
    print_order_response
)
from bot.logging_config import setup_logger

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""
Examples:
  Market BUY order:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

  Limit SELL order:
    python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 95000
        """
    )

    parser.add_argument("--symbol",   required=True,  help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side",     required=True,  help="BUY or SELL")
    parser.add_argument("--type",     required=True,  help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True,  help="Order quantity e.g. 0.01")
    parser.add_argument("--price",    required=False, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    print("\n🤖 Binance Futures Trading Bot Starting...\n")
    logger.info("Trading bot started")
    logger.info(f"Input received | symbol={args.symbol} side={args.side} type={args.type} quantity={args.quantity} price={args.price}")

    # Validate inputs
    try:
        validated = validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
    except ValueError as e:
        print(f"\n❌ Validation Error: {str(e)}\n")
        logger.error(f"Validation failed: {str(e)}")
        sys.exit(1)

    # Print order summary
    print_order_summary(
        symbol=validated["symbol"],
        side=validated["side"],
        order_type=validated["order_type"],
        quantity=validated["quantity"],
        price=validated.get("price")
    )

    # Initialize client
    try:
        client = BinanceClient()
    except ValueError as e:
        print(f"\n❌ Client Error: {str(e)}\n")
        logger.error(f"Client initialization failed: {str(e)}")
        sys.exit(1)

    # Place order
    if validated["order_type"] == "MARKET":
        result = place_market_order(
            client=client,
            symbol=validated["symbol"],
            side=validated["side"],
            quantity=validated["quantity"]
        )
    else:
        result = place_limit_order(
            client=client,
            symbol=validated["symbol"],
            side=validated["side"],
            quantity=validated["quantity"],
            price=validated["price"]
        )

    # Print response
    print_order_response(result)
    logger.info("Trading bot finished")

if __name__ == "__main__":
    main()