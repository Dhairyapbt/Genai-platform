from fastapi import WebSocket, WebSocketDisconnect
from app.ai.agent_runner import run_agent
from app.ai.memory import save_turn
import traceback

@websocket_router.websocket("/ws/chat")
async def chat_ws(ws: WebSocket):
    await ws.accept()
    session_id = "session-1"

    try:
        while True:
            user_message = await ws.receive_text()
            save_turn(session_id, "user", user_message)

            ai_text = ""

            try:
                async for token in run_agent(user_message):
                    ai_text += token
                    await ws.send_text(token)
            except Exception as e:
                traceback.print_exc()
                await ws.send_text("⚠️ Internal agent error")
                break

            save_turn(session_id, "assistant", ai_text)

    except WebSocketDisconnect:
        print("WebSocket disconnected")
