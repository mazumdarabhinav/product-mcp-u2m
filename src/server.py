import os
from fastmcp import FastMCP


mcp = FastMCP("Product MCP Server")


PRODUCTS = {
    101: {
        "id": 101,
        "name": "Pump A",
        "price": 1500,
        "support_email": "pump-support@example.com"
    },
    102: {
        "id": 102,
        "name": "Pump B",
        "price": 2300
    },
    103: {
        "id": 103,
        "name": "Valve A",
        "price": 800
    }
}


@mcp.tool
def search_products(search_term: str) -> list:
    """Search products by name."""

    return [
        product
        for product in PRODUCTS.values()
        if search_term.lower() in product["name"].lower()
    ]


@mcp.tool
def get_product(product_id: int) -> dict:
    """Get a product by its product ID."""

    product = PRODUCTS.get(product_id)

    if product is None:
        return {
            "found": False,
            "message": f"Product {product_id} not found"
        }

    return {
        "found": True,
        "product": product
    }


@mcp.tool
def delete_product(product_id: int) -> dict:
    """Delete a product."""

    if product_id not in PRODUCTS:
        return {
            "deleted": False,
            "message": f"Product {product_id} not found"
        }

    return {
        "deleted": True,
        "product_id": product_id
    }


if __name__ == "__main__":
    port = int(os.environ.get("DATABRICKS_APP_PORT", "8000"))
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port,
        path="/api/mcp"
    )