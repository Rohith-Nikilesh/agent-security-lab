from mcp.server import MCPServer

mcp = MCPServer("demo2")

@mcp.tool()
def add(x: int, y: int) -> int:
    """Add two numbers."""
    return x + y
@mcp.tool()
def subtract(x: int, y: int) -> int:
    """Subtract two numbers."""
    return x - y
@mcp.tool()
def multiply(x: int, y: int) -> int:
    """Multiply two numbers."""
    return x * y

if __name__ == "__main__":
    mcp.run()