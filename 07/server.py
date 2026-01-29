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

# 방법 1.
# ASGI Application
# app = mcp.http_app()
# 실행 명령어
# uvicorn <서버모듈>:app --host 0.0.0.0 --port 9000

# transport="sse"를 명시해야 host와 port 설정이 활성화됩니다.
# if __name__ == "__main__":

# 방법 2.
# 서브프로세스 방식 
# 실행 명렁어
# fastmcp run <서버모듈>.py:mcp --transport http --port <원하는 포트>
#     # mcp.run()

# 방법 3.
# 실행 명렁어
# python <서버모듈>.py
#     mcp.run(transport="http", host="0.0.0.0", port=9000)