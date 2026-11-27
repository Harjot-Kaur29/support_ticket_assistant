from mcp.server.fastmcp import FastMCP
from app.mock_services import get_order_status, get_return_policy

mcp = FastMCP("support-ticket-tools")

@mcp.tool()
def order_status(order_id:str) -> dict:
    """Get the status and estimated delivery date for an order."""
    return get_order_status(order_id)

@mcp.tool()
def return_policy() -> str:
    """Get the store's return policy"""
    return get_return_policy()


if __name__ == "__main__":
    mcp.run(transport="stdio")

