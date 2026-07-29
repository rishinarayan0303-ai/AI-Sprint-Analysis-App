# agent/memory.py
"""Simple inâ€‘memory store for conversation history and session context."""
from typing import Dict, List, Any

class SimpleMemoryStore:
    def __init__(self):
        self.sessions: Dict[str, Dict[str, Any]] = {}

    def get_session(self, session_id: str) -> Dict[str, Any]:
        return self.sessions.setdefault(session_id, {})

    def set(self, session_id: str, key: str, value: Any):
        self.get_session(session_id)[key] = value

    def get(self, session_id: str, key: str, default=None):
        return self.get_session(session_id).get(key, default)

    def append_history(self, session_id: str, message: Dict):
        history = self.get(session_id, "history", [])
        history.append(message)
        self.set(session_id, "history", history)

    def get_history(self, session_id: str) -> List[Dict]:
        return self.get(session_id, "history", [])

    def clear(self, session_id: str):
        self.sessions.pop(session_id, None)

memory_store = SimpleMemoryStore()
