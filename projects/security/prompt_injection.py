# security/prompt_injection.py
"""
Simple stub for promptâ€‘injection detection.
Real implementations would scan the request body for known injection patterns.
"""
from fastapi import Request, HTTPException

class PromptInjectionMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        # placeholder â€“ expand with actual check when needed
        if scope["type"] == "http" and scope["path"] == "/chat" and scope["method"] == "POST":
            pass
        await self.app(scope, receive, send)
