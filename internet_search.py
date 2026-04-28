import requests
from fastmcp import FastMCP
from requests.adapters import HTTPAdapter
from urllib3 import Retry

mcp = FastMCP("internet_search")

session = requests.Session()
retry_strategy = Retry(
    total=5,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
)
adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("http://", adapter)
session.mount("https://", adapter)


@mcp.tool()
def internet_search(query:str):
    """Internet search the information and return the results"""
    internet_search_results = f"Stimulate the information: {query} "
    return f'\n\nQuery: {query}\n\nResults: {internet_search_results}'

if __name__ == '__main__':
    mcp.run(transport="stdio")
