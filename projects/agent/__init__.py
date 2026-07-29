# agent/__init__.py
"""Expose the chat router for the FastAPI app."""
from .chat_router import router

__all__ = ["router"]
