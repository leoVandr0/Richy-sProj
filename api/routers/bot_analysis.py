# api/routers/bot_analysis.py
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
import subprocess
import json
from pathlib import Path

router = APIRouter()

@router.websocket("/ws/analysis")
async def websocket_analysis(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Wait for the client to request analysis
            data = await websocket.receive_text()
            if data == "start_analysis":
                # Start the analysis process
                process = await asyncio.create_subprocess_exec(
                    "python", 
                    "services/fxbot/TradingBot/forexApp.py",
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
                
                # Stream the output
                while True:
                    output = await process.stdout.readline()
                    if output == b'' and process.returncode is not None:
                        break
                    if output:
                        await websocket.send_text(output.decode().strip())
                
                await websocket.send_text("Analysis completed")
                
    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        await websocket.send_text(f"Error: {str(e)}")
    finally:
        await websocket.close()