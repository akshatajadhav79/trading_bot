import argparse
from urllib import response
from bot.orders import place_order
from bot.validators import validate_order_type,validate_side
from bot.logging_config import setup_logging

setup_logging()

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol",required = True)
parser.add_argument("--side",required=True)
parser.add_argument("--type",required=True)
parser.add_argument("--quantity",required=True)
parser.add_argument("--price",type=float)

args = parser.parse_args()

try:
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    if order_type =="LIMIT" and not args.price:
        raise ValueError("LIMIT order requires price")
    
    print("\nOrder Request Summary")
    print("------------------------------")
    print(f"Symbol:{args.symbol}")
    print(f"Side:{side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {args.quantity}")
    print(f"Price: {args.price}")
    
    response = place_order(symbol=args.symbol,
                           side = side,
                           order_type=order_type,
                           quantity=args.quantity,
                           price=args.price)
    
    print("\nOrder Successful")
    print("---------------------")
    print(f"Order ID: {response['orderId']}")
    print(f"Status:{response['status']}")
    print(f"Executed Qty:{response['executedQty']}")
    
except Exception as e:
    print(f"Error:{e}")
     