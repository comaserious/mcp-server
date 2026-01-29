from fastapi import FastAPI
from pydantic import BaseModel
from fastmcp import Client
from server import mcp
from icecream import ic

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

from openai import OpenAI
from fastmcp import Client
from server import mcp

from dotenv import load_dotenv
load_dotenv()
MCP_SERVER_URL = "http://localhost:9000/mcp"

llm = OpenAI()
from utils import mcp_tools_to_openai_tools
import json

@app.post("/chat")
async def chat(req: ChatRequest):
    print(req.message)
    client = Client(MCP_SERVER_URL)
    try:
        async with client:
            # 1️⃣ MCP → OpenAI tool 변환
            try:
                mcp_tools = await client.list_tools()
            except Exception as e:
                ic(e)
                return {"answer": "도구 목록을 가져오는데 실패했습니다."}

            ic(mcp_tools)
            openai_tools = mcp_tools_to_openai_tools(mcp_tools)
            ic(openai_tools)

            # 2️⃣ 1차 LLM 호출 (Tool 선택)
            # 1️⃣ 1차 LLM 호출
            response = llm.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": "필요하면 도구를 사용하세요."},
                    {"role": "user", "content": req.message}
                ],
                tools=openai_tools
            )

            msg = response.choices[0].message

            # 2️⃣ Tool이 선택된 경우
            if msg.tool_calls:
                call = msg.tool_calls[0]
                tool_args = json.loads(call.function.arguments)

                tool_result = await client.call_tool(
                    name=call.function.name,
                    arguments=tool_args
                )

                # ⭐ 핵심: messages를 “누적”해서 다시 전달
                final = llm.chat.completions.create(
                    model="gpt-4.1-mini",
                    messages=[
                        {"role": "system", "content": "필요하면 도구를 사용하세요."},
                        {"role": "user", "content": req.message},
                        msg,  # ← tool_calls가 포함된 assistant 메시지
                        {
                            "role": "tool",
                            "tool_call_id": call.id,
                            "content": str(tool_result.data)
                        }
                    ]
                )

                return {"answer": final.choices[0].message.content}

        # 5️⃣ Tool 필요 없는 경우
        return {"answer": msg.content}

    except Exception as e:
        ic(f"Error during MCP communication: {e}")
        return {"error": str(e)}