
from mcp.server import MCPServer
from pathlib import Path

mcp = MCPServer("File Management Server")

# search where py file is and find it's parent folder 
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

@mcp.tool()
def read_file(name:str)->str:
    filepath = (BASE_DIR / name).resolve()

    if not filepath.is_relative_to(BASE_DIR.resolve()):
       return "Access denied."
    if not filepath.exists():
        return "not file found"
    if not filepath.is_file():
        return "this is not a file"
    return filepath.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()
