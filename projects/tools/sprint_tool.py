# tools/sprint_tool.py
import logging
from typing import List, Dict

from modules.sprint_analysis import run as _sprint_run
from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

async def run_sprint_analysis(keypoints: List[Dict]) -> Dict:
    """
    Execute sprint biomechanics analysis.
    """
    logger.info("Tool 'run_sprint_analysis' invoked â€“ %d frames", len(keypoints))
    try:
        result = _sprint_run(keypoints)
        logger.info("Tool 'run_sprint_analysis' succeeded")
        return result
    except Exception as exc:
        logger.exception("Tool 'run_sprint_analysis' failed unexpectedly")
        raise ToolError(f"Sprint analysis failed: {exc}") from exc
