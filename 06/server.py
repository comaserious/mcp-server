from fastmcp import FastMCP
from icecream import ic

mcp = FastMCP("math-tools")

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """
    두 개의 숫자를 입력받아
    합계를 반환합니다.
    """
    ic(a, b)

    return a + b