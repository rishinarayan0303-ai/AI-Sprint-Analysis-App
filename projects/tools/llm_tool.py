# tools/llm_tool.py
import json
import logging
import os
from typing import Dict

from groq import Groq
from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

def get_groq_client() -> Groq | None:
    api_key = os.getenv("GROQ_API_KEY")
    return Groq(api_key=api_key) if api_key else None

async def translate_to_natural_language(data: Dict, mode: str) -> str:
    """
    Convert structured analysis JSON into humanâ€‘readable coaching prose.
    """
    logger.info("Tool 'translate_to_natural_language' invoked â€“ mode=%s", mode)

    fallback_feedback = str(data.get("feedback", "Analysis completed, but no feedback was provided."))

    client = get_groq_client()
    if client is None:
        logger.warning("Groq client not available â€“ returning fallback feedback")
        return fallback_feedback

    prompt = f"""
You are a sports and health AI coach.

Convert this JSON into clear, actionable advice for a user.

Mode: {mode}
JSON: {json.dumps(data)}

Requirements:
- Provide a short explanation.
- Give concrete tips for improvement.
- Avoid technical jargon.
- Do not invent findings not present in the JSON.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )
        content = response.choices[0].message.content
        result = content or fallback_feedback
        logger.info("Tool 'translate_to_natural_language' succeeded")
        return result
    except Exception as exc:
        logger.exception("Tool 'translate_to_natural_language' failed unexpectedly")
        return fallback_feedback
