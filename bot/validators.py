def validate_order(req):
    if req.side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")

    if req.order_type not in ("MARKET", "LIMIT"):
        raise ValueError("Order type must be MARKET or LIMIT")

    if req.quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if req.order_type == "LIMIT" and req.price is None:
        raise ValueError("Price is required for LIMIT orders")
