ORDERS = {
    "ORD-1001": {
        "status": "shipped",
        "estimated_delivery": "2026-11-29",
    },
    "ORD-1002": {
        "status": "delivered",
        "estimated_delivery": "2026-11-25",
    },
}

RETURN_POLICY = (
    "Items can be returned within 7 days of delivery, "
    "provided they are unused and in their original packaging."
)


def get_order_status(order_id: str) -> dict:
    order = ORDERS.get(order_id)

    if order is None:
        return {"found": False, "message": "Order not found."}

    return {"found": True, "order_id": order_id, **order}


def get_return_policy() -> str:
    return RETURN_POLICY