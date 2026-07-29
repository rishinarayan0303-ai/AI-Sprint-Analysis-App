# tools/angle_tool.py
import logging
from typing import List, Tuple, Union
import numpy as np

from core.angle_engine import calculate_angle as _calculate_angle
from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

def _to_xy(pt):
    if isinstance(pt, (list, tuple)) and len(pt) >= 2:
        return (float(pt[0]), float(pt[1]))
    raise ToolError(f"Invalid point format: {pt}")

async def calculate_angle(
    point_a: Union[List[float], Tuple[float, ...]],
    point_b: Union[List[float], Tuple[float, ...]],
    point_c: Union[List[float], Tuple[float, ...]],
) -> float:
    """
    Compute interior angle (degrees) between three points Aâ€‘Bâ€‘C.
    """
    logger.info("Tool 'calculate_angle' invoked")
    try:
        a = _to_xy(point_a)
        b = _to_xy(point_b)
        c = _to_xy(point_c)
        angle = _calculate_angle(a, b, c)
        logger.info("Tool 'calculate_angle' succeeded â€“ result: %.2fÂ°", angle)
        return angle
    except Exception as exc:
        logger.exception("Tool 'calculate_angle' failed unexpectedly")
        raise ToolError(f"Angle calculation failed: {exc}") from exc
