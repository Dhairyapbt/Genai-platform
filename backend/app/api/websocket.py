from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.ai.agent_runner import run_agent

websocket_router = APIRouter()

@websocket_router.websocket("/ws/chat")
async def chat_ws(ws: WebSocket):
    await ws.accept()

    try:
        while True:
            user_message = await ws.receive_text()

            async for token in run_agent(user_message):
                await ws.send_text(token)

    except WebSocketDisconnect:
        print("WebSocket disconnected")
