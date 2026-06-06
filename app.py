"""
This script is for testing the security scan pipeline.

It contains:
1. An intentionally vulnerable endpoint demonstrating Remote Code Execution (RCE).
2. A secure endpoint that avoids command injection and RCE risks.

DO NOT deploy this application in production.
"""

from fastapi import FastAPI
from pydantic import BaseModel
import subprocess

app = FastAPI()


class CommandRequest(BaseModel):
    command: str


@app.post("/vulnerable/rce")
def vulnerable_rce(req: CommandRequest):
    """
    WARNING: Intentionally vulnerable endpoint.

    This script is for testing the sec scan pipeline.

    The endpoint executes user-supplied input directly through the shell,
    making it vulnerable to Remote Code Execution (RCE).
    """
    result = subprocess.check_output(
        req.command,
        shell=True,  # Vulnerable
        text=True,
        stderr=subprocess.STDOUT,
    )

    return {"output": result}


@app.get("/safe/health")
def safe_health():
    """
    Secure endpoint.

    This script is for testing the sec scan pipeline.

    Returns a simple health response and does not execute
    any user-controlled input.
    """
    return {
        "status": "ok",
        "message": "Safe endpoint"
    }
