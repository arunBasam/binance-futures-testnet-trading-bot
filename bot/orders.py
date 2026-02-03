from bot.logging_config import get_logger, generate_correlation_id

def place_order(client, order_request):
    cid = generate_correlation_id()
    logger = get_logger("order", cid)

    logger.info(f"Order request received: {order_request}")

    payload = {
        "symbol": order_request.symbol,
        "side": order_request.side,
        "type": order_request.order_type,
        "quantity": order_request.quantity,
    }

    if order_request.order_type == "LIMIT":
        payload["price"] = order_request.price
        payload["timeInForce"] = "GTC"

    if order_request.dry_run:
        logger.info("DRY RUN enabled — order not sent")
        return {"dry_run": True, "payload": payload}

    try:
        response = client.create_order(payload)
        logger.info(f"Order response: {response}")
        return response
    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        raise
