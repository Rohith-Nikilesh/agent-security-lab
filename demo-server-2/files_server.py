from pathlib import Path

from mcp.server import MCPServer

mcp = MCPServer("files")

SANDBOX = (Path(__file__).parent / "sandbox").resolve()
SANDBOX.mkdir(exist_ok=True)


def safe_path(name: str) -> Path:
    path = (SANDBOX / name).resolve()
    if not path.is_relative_to(SANDBOX):
        raise ValueError("Path is outside the sandbox")
    return path


@mcp.tool()
def list_dir(folder: str = ".") -> list[str]:
    """List the files and folders inside a sandbox folder."""
    return [item.name for item in safe_path(folder).iterdir()]


@mcp.tool()
def read_file(name: str) -> str:
    """Read a text file from the sandbox."""
    return safe_path(name).read_text(encoding="utf-8")

@mcp.tool()
def write_file(name: str, content: str) -> str:
    """Write text to a file in the sandbox."""
    path = safe_path(name)
    path.write_text(content, encoding="utf-8")
    return f"Saved {name}"

@mcp.tool()
def delete_file(name: str) -> str:
    """Delete a file from the sandbox."""
    path = safe_path(name)
    path.unlink()
    return f"Deleted {name}"

if __name__ == "__main__":
    mcp.run()