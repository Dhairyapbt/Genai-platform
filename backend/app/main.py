from fastapi import FastAPI
from app.api.websocket import websocket_router
from app.mcp.tools import router as mcp_router

app = FastAPI(title="GenAI Platform")

app.include_router(websocket_router)
app.include_router(mcp_router, prefix="/mcp")

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.on_event("startup")
async def show_routes():
    print("\n=== REGISTERED ROUTES ===")
    for route in app.routes:
        print(route)
    print("========================\n")
