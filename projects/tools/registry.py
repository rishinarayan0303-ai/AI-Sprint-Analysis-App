# tools/registry.py
import importlib
import json
import logging
from pathlib import Path
from typing import Dict, Any

from tools.tools_error import ToolError

logger = logging.getLogger(__name__)

MANIFEST_PATH = Path(__file__).parent / "manifest.json"

class ToolRegistry:
    def __init__(self):
        self._tools: Dict[str, Dict[str, Any]] = {}
        self._load_manifest()

    def _load_manifest(self):
        with open(MANIFEST_PATH) as f:
            manifest = json.load(f)

        for name, spec in manifest.items():
            self._tools[name] = self._create_tool(name, spec)

    def _create_tool(self, name: str, spec: Dict) -> Dict[str, Any]:
        module_path = spec.get("handler")
        if not module_path:
            raise ToolError(f"Tool '{name}' missing a 'handler' entry.")
        try:
            module = importlib.import_module(module_path)
        except ImportError as exc:
            raise ToolError(f"Failed to import tool module '{module_path}': {exc}") from exc

        # Prefer an explicit 'call' method; otherwise fall back to the function named after the tool.
        if hasattr(module, "call"):
            callable_func = module.call
        elif hasattr(module, name):
            callable_func = getattr(module, name)
        else:
            raise ToolError(
                f"Tool '{name}' in module '{module_path}' does not expose a callable."
            )

        return {"spec": spec, "callable": callable_func}

    def get(self, name: str) -> Dict[str, Any]:
        if name not in self._tools:
            raise ToolError(f"Unknown tool: {name}")
        return self._tools[name]

    def list(self) -> list:
        return list(self._tools.keys())