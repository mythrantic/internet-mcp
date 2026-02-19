import json
import requests
from duckduckgo_search import DDGS
from fastmcp import FastMCP

mcp = FastMCP(name="internet-mcp")


@mcp.tool()
def fetch_url(url: str, method: str = "GET", headers: dict = None, body: str = None) -> str:
    """Fetch the content of any URL and return the response body as text."""
    resp = requests.request(method.upper(), url, headers=headers or {}, data=body,
                            allow_redirects=True, timeout=15)
    resp.raise_for_status()
    return resp.text[:8000]


@mcp.tool()
def search_web(query: str, max_results: int = 5) -> str:
    """Search the web using DuckDuckGo and return results as JSON."""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=max_results))
    return json.dumps(results, indent=2)


@mcp.tool()
def get_json(url: str, headers: dict = None) -> str:
    """Fetch a URL and return the parsed JSON response."""
    resp = requests.get(url, headers=headers or {}, allow_redirects=True, timeout=15)
    resp.raise_for_status()
    return json.dumps(resp.json(), indent=2)[:8000]


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8081)