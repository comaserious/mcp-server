from fastapi import FastAPI
from pydantic import BaseModel
from fastmcp import Client
from server import mcp

app = FastAPI()

client = Client(mcp)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(request: ChatRequest):
    async with client:
        # LLM 없이 어떻게 TOOL 을 사용하는지 시각적인 확인해보자
        if "더해" in request.message:
            result = await client.call_tool(
                name="add_numbers",
                arguments={"a": 3, "b": 5}
            )

            return {
                "answer" : f"결과는 {result.data} 입니다."
            }

        return {"answer" : "아직 이 요청은 처리하지 못해요"}

        
