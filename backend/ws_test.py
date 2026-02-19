import asyncio
import websockets

async def test():
    uri = "ws://127.0.0.1:8001/ws/chat"
    print("Connecting to", uri)

    async with websockets.connect(uri) as ws:
        print("Connected!")

        await ws.send("What is the status of order ORD123?")
        print("Sent message")

        try:
            while True:
                msg = await ws.recv()
                print("AI:", msg)
        except websockets.exceptions.ConnectionClosed:
            print("Connection closed")

asyncio.run(test())
