# tools/video_tool.py
import logging
from typing import List
import numpy as np

from core.video_processor import process_video as _process_video
from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

async def process_video(
    file_bytes: bytes | bytearray,
    target_fps: int = 10,
    target_height: int = 512,
) -> List[np.ndarray]:
    """
    Decode video bytes into sampled BGR frames.
    """
    logger.info("Tool 'process_video' invoked â€“ %d bytes, fps=%d, height=%d",
                len(file_bytes), target_fps, target_height)

    if not isinstance(file_bytes, (bytes, bytearray)):
        raise ToolError("file_bytes must be bytes or bytearray")
    if target_fps <= 0:
        raise ToolError("target_fps must be a positive integer")
    if target_height <= 0:
        raise ToolError("target_height must be a positive integer")

    try:
        frames = _process_video(file_bytes, target_fps, target_height)
        logger.info("Tool 'process_video' succeeded â€“ returned %d frames", len(frames))
        return frames
    except Exception as exc:
        logger.exception("Tool 'process_video' failed unexpectedly")
        raise ToolError(f"Video processing failed: {exc}") from exc
