# agent/planner.py
"""Stub planner â€“ later this will be LLMâ€‘driven.  Returns a static sprint plan."""
from typing import List, Dict, Any

def stub_sprint_plan(user_intent: str) -> List[Dict[str, Any]]:
    intent = user_intent.lower()
    if "sprint" in intent:
        return [
            {"tool": "process_video", "params": {"target_fps": 10, "target_height": 512}},
            {"tool": "extract_keypoints", "params": {}},
            {"tool": "is_low_confidence", "params": {}},
            {"tool": "run_sprint_analysis", "params": {}},
            {"tool": "translate_to_natural_language", "params": {"mode": "sprint"}},
        ]
    return []
