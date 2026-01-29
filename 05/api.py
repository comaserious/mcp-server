from fastapi import FastAPI
from pydantic import BaseModel
from fastmcp import Client
from server import mcp
from icecream import ic

app = FastAPI()

client = Client(mcp)

class ChatRequest(BaseModel):
    message: str

from openai import OpenAI
from fastmcp import Client
from server import mcp

from dotenv import load_dotenv
load_dotenv()

client = Client(mcp)
llm = OpenAI()
from utils import mcp_tools_to_openai_tools
import json

@app.post("/chat")
async def chat(req: ChatRequest):
    async with client:
        tools = await client.list_tools()
        openai_tools = mcp_tools_to_openai_tools(tools)

        response = llm.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "필요하면 도구를 사용하세요."},
                {"role": "user", "content": req.message}
            ],
            tools=openai_tools
        )

        msg = response.choices[0].message

        if msg.tool_calls:
            call = msg.tool_calls[0]

            tool_args = json.loads(call.function.arguments)
            ic(tool_args)

            result = await client.call_tool(
                name=call.function.name,
                arguments=tool_args
            )

            ic(result)

            return {
                "answer": f"결과는 {result.data} 입니다"
            }

        return {"answer": msg.content}

        
