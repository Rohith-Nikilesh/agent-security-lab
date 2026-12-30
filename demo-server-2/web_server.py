from html.parser import HTMLParser
from urllib.request import urlopen

from mcp.server import MCPServer

mcp = MCPServer("web")


class TextOnly(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        if data.strip():
            self.parts.append(data.strip())


@mcp.tool()
def fetch_url(url: str) -> str:
    """Fetch a web page and return its text."""
    if not url.startswith(("http://", "https://")):
        raise ValueError("Only http and https links are allowed")
    with urlopen(url, timeout=10) as response:
        html = response.read().decode("utf-8", errors="replace")
    parser = TextOnly()
    parser.feed(html)
    return "\n".join(parser.parts)


if __name__ == "__main__":
    mcp.run()