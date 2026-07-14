"""
tools.py
Demonstrates "Function Calling (Introduction)" from this week's topics.

We expose a single mock tool, `check_order_status`, that the LLM can
decide to call when a customer asks about their order.
"""

from langchain_core.tools import tool

# Fake order database for demo purposes
_MOCK_ORDERS = {
    "BC1001": {"status": "Shipped", "eta": "2 days"},
    "BC1002": {"status": "Processing", "eta": "4-5 days"},
    "BC1003": {"status": "Delivered", "eta": "Already delivered"},
}


@tool
def check_order_status(order_id: str) -> str:
    """Look up the current shipping status of a customer's order given its order ID.
    Use this whenever the customer asks about the status, tracking, or ETA of an order.
    """
    order = _MOCK_ORDERS.get(order_id.strip().upper())
    if not order:
        return f"No order found with ID '{order_id}'. Please double-check the order ID."
    return f"Order {order_id.upper()} status: {order['status']}. Estimated arrival: {order['eta']}."


ALL_TOOLS = [check_order_status]