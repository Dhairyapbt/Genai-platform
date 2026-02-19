from langchain_openai import ChatOpenAI
from langchain.tools import StructuredTool
from app.mcp.schemas import order_status_tool
import requests

llm = ChatOpenAI(
    model="gpt-4o-mini",
    streaming=True
)

# Tool execution wrapper
def call_order_status(order_id: str):
    response = requests.post(
        "http://localhost:8000/mcp/get_order_status",
        json={"order_id": order_id}
    )
    return response.json()

order_tool = StructuredTool.from_function(
    func=call_order_status,
    name=order_status_tool["name"],
    description=order_status_tool["description"]
)
