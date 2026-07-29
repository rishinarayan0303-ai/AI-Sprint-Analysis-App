# tools/confidence_tool.py
import logging
from typing import List, Dict

from core.confidence import is_low_confidence as _is_low_confidence
from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

async def is_low_confidence(
    keypoints: List[Dict],
    min_average_visibility: float = 0.55,
    max_empty_frame_ratio: float = 0.35,
    max_low_visibility_ratio: float = 0.30,
) -> bool:
    """
    Determine whether the supplied keypoints indicate low detection confidence.
    """
    logger.info("Tool 'is_low_confidence' invoked â€“ %d frames", len(keypoints))
    try:
        result = _is_low_confidence(
            keypoints,
            min_average_visibility,
            max_empty_frame_ratio,
            max_low_visibility_ratio,
        )
        logger.info("Tool 'is_low_confidence' succeeded â€“ low_confidence=%s", result)
        return result
    except Exception as exc:
        logger.exception("Tool 'is_low_confidence' failed unexpectedly")
        raise ToolError(f"Confidence check failed: {exc}") from exc
