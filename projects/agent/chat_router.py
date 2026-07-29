# agent/chat_router.py
import logging
from typing import Dict, Any

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.requests import Request
from tools.registry import ToolRegistry

router = APIRouter(tags=["ai-agent"])
logger = logging.getLogger(__name__)

_registry = ToolRegistry()

@router.get("/tools")
async def list_tools() -> Dict[str, Any]:
    """Return all registered tool names â€“ useful for UI discovery."""
    return {"tools": _registry.list()}

@router.post("/chat")
async def chat(
    request: Request,
    message: str = Form(...),
    session_id: str | None = Form(None),
    video: UploadFile | None = File(None),
) -> Dict[str, Any]:
    """
    Accept a naturalâ€‘language user message (with optional video) and reply with a
    stubbed response for now.  This is the entry point for the conversational AI.
    """
    logger.info(
        "Chat request - session=%s, message=%s, video_present=%s",
        session_id,
        message[:100],
        video is not None,
    )

    if "sprint" in message.lower() and video:
        response_text = (
            "Got your request for a sprint analysis. "
            "The video was received. "
            "The agent will run the full pipeline in the next phase."
        )
    else:
        response_text = f"Agent received: {message}"
