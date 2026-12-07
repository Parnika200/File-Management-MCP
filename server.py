
from mcp.server import MCPServer
from pathlib import Path

mcp = MCPServer("File Management Server")

# Define the folder Claude is allowed to access
BASE_DIR = Path(__file__).parent / "MCP_Workspace"


@mcp.tool()
def hello() -> str:
    """Check whether the server is working."""
    return "File Management MCP Server is running!"


@mcp.tool()
def list_files() -> list:
    """List all files and folders in the workspace."""

    items = []

    for item in BASE_DIR.iterdir():
        items.append(item.name)

    return items


if __name__ == "__main__":
    mcp.run()
