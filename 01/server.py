from fastmcp import FastMCP

mcp = FastMCP("my-frist-mcp")

@mcp.tool()
def add(a: int, b: int) -> int:
    """
    두 숫자를 더합니다.
    """

    return a + b

if __name__ == "__main__":
    # stdio 방식으로 MCP 서버 실행
    # stdin / stdout 방식으로 JSON-RPC 요청을 기다린다
    # Fastapi 처럼 엔드포인트가 있는거이 아니라
    # LLM(Client) 가 JSON-RPC 로 호출을 해야 의미가 있음
    mcp.run()