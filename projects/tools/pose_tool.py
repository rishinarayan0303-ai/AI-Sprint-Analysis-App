# tools/pose_tool.py
import logging
from typing import List, Dict
import numpy as np

from core.pose_service import extract_keypoints as _extract_keypoints
from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

async def extract_keypoints(frames: List[np.ndarray]) -> List[Dict]:
    """
    Run MediaPipe pose detection on frames.
    """
    logger.info("Tool 'extract_keypoints' invoked â€“ %d frames", len(frames))
    try:
        keypoints = _extract_keypoints(frames)
        logger.info("Tool 'extract_keypoints' succeeded â€“ %d frames processed", len(keypoints))
        return keypoints
    except Exception as exc:
        logger.exception("Tool 'extract_keypoints' failed unexpectedly")
        raise ToolError(f"Pose extraction failed: {exc}") from exc
