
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
def read_file(filename: str) -> str:
    """Read the contents of a file in the workspace."""

    file_path = (BASE_DIR / filename).resolve()

    if not file_path.is_relative_to(BASE_DIR.resolve()):
        return "Access denied."

    if not file_path.exists():
        return "File does not exist."

    if not file_path.is_file():
        return "This is not a file."

    return file_path.read_text(encoding="utf-8")


@mcp.tool()
def create_file(filename: str, content: str) -> str:

    file_path = (BASE_DIR / filename).resolve()

    if not file_path.is_relative_to(BASE_DIR.resolve()):
        return "Access denied."

    if file_path.exists():
        return "File already exists."

    file_path.write_text(content, encoding="utf-8")

    return f"{filename} created successfully."


@mcp.tool()
def delete_file(filename: str) -> str:
    """Delete a file from the workspace."""

    file_path = (BASE_DIR / filename).resolve()

    if not file_path.is_relative_to(BASE_DIR.resolve()):
        return "Access denied."

    if not file_path.exists():
        return "File does not exist."

    if not file_path.is_file():
        return "This is not a file."

    file_path.unlink()

    return f"{filename} deleted successfully."


@mcp.tool()
def search_files(keyword: str) -> list[str]:
    """search specific files"""

    results = []

    for file in BASE_DIR.iterdir():

        if keyword.lower() in file.name.lower():
            results.append(file.name)

    return results

@mcp.tool()
def append_file(filename: str, content: str) -> str:
    """Append new content to file."""

    file_path = (BASE_DIR / filename).resolve()

    if not file_path.is_relative_to(BASE_DIR.resolve()):
        return "Access denied."

    if not file_path.exists():
        return "File does not exist."

    if not file_path.is_file():
        return "This is not a file."

    with file_path.open("a", encoding="utf-8") as file:
        file.write("\n" + content)

    return f"Content added to {filename} successfully."


@mcp.tool()
def update_file(filename: str, content: str) -> str:
    """update files"""

    file_path = (BASE_DIR / filename).resolve()

    if not file_path.is_relative_to(BASE_DIR.resolve()):
        return "Access denied."

    if not file_path.exists():
        return "File does not exist."

    if not file_path.is_file():
        return "This is not a file."

    file_path.write_text(content, encoding="utf-8")

    return f"{filename} updated successfully."

if __name__ == "__main__":
    mcp.run()
