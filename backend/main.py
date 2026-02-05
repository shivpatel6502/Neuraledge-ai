from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="NEURALEDGE API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "ok", "message": "NEURALEDGE API running"}

@app.websocket("/ws/review")
async def websocket_review_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        # Dummy example of streaming response
        await websocket.send_json({"type": "info", "message": "Connected to NEURALEDGE Real-Time Review."})
        while True:
            data = await websocket.receive_text()
            # Process via FAISS & LLM in real backend...
            await websocket.send_json({"type": "suggestion", "message": f"Reviewed code snippet length: {len(data)}"})
    except WebSocketDisconnect:
        print("Client disconnected")