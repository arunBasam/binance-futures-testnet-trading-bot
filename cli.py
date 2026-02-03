import argparse
from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.models import OrderRequest
from bot.validators import validate_order

def main():
    parser = argparse.ArgumentParser("Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--order-type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()

    order = OrderRequest(
        symbol=args.symbol,
        side=args.side.upper(),
        order_type=args.order_type.upper(),
        quantity=args.quantity,
        price=args.price,
        dry_run=args.dry_run
    )

    validate_order(order)

    # ⭐ Bonus: Enhanced CLI UX (confirmation prompt)
    if not order.dry_run:
        confirm = input("Confirm order placement? (y/n): ").lower()
        if confirm != "y":
            print("Order cancelled by user.")
            return

    client = BinanceFuturesClient()
    result = place_order(client, order)

    print("\nOrder Summary")
    print("----------------")
    print(result)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ {e}")
