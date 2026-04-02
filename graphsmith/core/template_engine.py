"""Small templating helper for bundled project files."""

from __future__ import annotations

from pathlib import Path


TEXT_FILE_NAMES = {
    ".env",
    "README.md",
    "requirements.txt",
    "config.py",
    "graph.py",
    "main.py",
    "nodes.py",
    "state.py",
}


def should_render(path: Path) -> bool:
    return path.name in TEXT_FILE_NAMES or path.suffix in {".py", ".md", ".txt"}


def render_text(content: str, replacements: dict[str, str]) -> str:
    rendered = content
    for key, value in replacements.items():
        rendered = rendered.replace(f"{{{{{key}}}}}", value)
    return rendered
