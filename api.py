from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
import subprocess
import logging
import json
from datetime import datetime
from session_generator import SessionGenerator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Redroid Session API", version="1.0.0")

session_gen = SessionGenerator()

class SessionRequest(BaseModel):
    url: str
    user_agent: Optional[str] = None
    extra_headers: Optional[Dict[str, str]] = None

class SessionResponse(BaseModel):
    success: bool
    session_data: Optional[Dict[str, Any]] = None
    cookies: Optional[Dict[str, str]] = None
    headers: Optional[Dict[str, str]] = None
    error: Optional[str] = None
    logs: list[str]

@app.get("/")
async def root():
    return {
        "service": "Redroid Session API",
        "status": "running",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/health")
async def health():
    """Check if Redroid container is healthy"""
    try:
        result = subprocess.run(
            ["adb", "devices"],
            capture_output=True,
            text=True,
            timeout=5
        )
        devices = result.stdout
        logger.info(f"ADB devices: {devices}")
        
        # Check for any connected device
        device_lines = [line for line in devices.split('\n') if 'device' in line and 'List of devices' not in line]
        connected = len(device_lines) > 0
        
        return {
            "status": "healthy",
            "redroid_connected": connected,
            "adb_output": devices,
            "connected_devices": len(device_lines)
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/session/generate", response_model=SessionResponse)
async def generate_session(request: SessionRequest):
    """Generate a session by making a request through Redroid"""
    logs = []
    
    try:
        logs.append(f"Starting session generation for URL: {request.url}")
        logger.info(f"Generating session for URL: {request.url}")
        
        # Check ADB connection
        logs.append("Checking ADB connection...")
        adb_check = subprocess.run(
            ["adb", "devices"],
            capture_output=True,
            text=True,
            timeout=5
        )
        logs.append(f"ADB devices: {adb_check.stdout.strip()}")
        
        # Generate session
        logs.append("Generating session data...")
        session_data = session_gen.generate(
            url=request.url,
            user_agent=request.user_agent,
            extra_headers=request.extra_headers
        )
        
        logs.append("Session generation completed successfully")
        logger.info("Session generated successfully")
        
        return SessionResponse(
            success=True,
            session_data=session_data,
            cookies=session_data.get("cookies", {}),
            headers=session_data.get("headers", {}),
            logs=logs
        )
        
    except Exception as e:
        error_msg = str(e)
        logs.append(f"Error: {error_msg}")
        logger.error(f"Session generation failed: {error_msg}")
        
        return SessionResponse(
            success=False,
            error=error_msg,
            logs=logs
        )

@app.get("/logs")
async def get_logs():
    """Get recent container logs"""
    try:
        # Get logcat from Android
        result = subprocess.run(
            ["adb", "shell", "logcat", "-d", "-t", "100"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        return {
            "logs": result.stdout.split("\n"),
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        logger.error(f"Failed to get logs: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/adb/command")
async def run_adb_command(command: str):
    """Run arbitrary ADB command"""
    try:
        logger.info(f"Running ADB command: {command}")
        
        result = subprocess.run(
            f"adb shell {command}",
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return {
            "command": command,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }
    except Exception as e:
        logger.error(f"ADB command failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")

