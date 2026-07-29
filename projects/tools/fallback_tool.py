# tools/fallback_tool.py
import logging
from typing import List
import numpy as np

from fallback.gemini_service import analyze_with_gemini as _fallback
from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

async def fallback_analysis(frames: List[np.ndarray], mode: str) -> Dict:
    """
    Fallback analysis stub (Gemini placeholder).
    """
    logger.info("Tool 'fallback_analysis' invoked â€“ mode=%s, frames=%d", mode, len(frames))
    try:
        result = _fallback(frames, mode)
        logger.info("Tool 'fallback_analysis' succeeded")
        return result
    except Exception as exc:
        logger.exception("Tool 'fallback_analysis' failed unexpectedly")
        raise ToolError(f"Fallback analysis failed: {exc}") from exc
