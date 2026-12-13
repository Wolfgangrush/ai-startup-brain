"""Index of the startup drafting plugins shipped under plugins/."""

from __future__ import annotations

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PLUGINS_DIR = REPO_ROOT / "plugins"


def list_startup_drafting_plugins() -> list[dict]:
    plugins: list[dict] = []
    if not PLUGINS_DIR.is_dir():
        return plugins
    for entry in sorted(PLUGINS_DIR.iterdir(), key=lambda p: p.name):
        if not entry.is_dir():
            continue
        manifest_path = entry / ".claude-plugin" / "manifest.json"
        if not manifest_path.is_file():
            continue
        try:
            with manifest_path.open("r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            continue
        plugins.append(
            {
                "name": data.get("name", entry.name),
                "description": data.get("description", ""),
                "vertical": data.get("vertical", ""),
                "jurisdiction": data.get("jurisdiction", ""),
                "skills": list(data.get("skills", []) or []),
                "agents": list(data.get("agents", []) or []),
            }
        )
    plugins.sort(key=lambda d: d.get("name", ""))
    return plugins


if __name__ == "__main__":
    import json
    import sys

    json.dump(list_startup_drafting_plugins(), sys.stdout, indent=2)
