"""Filesystem helpers for project generation."""

from __future__ import annotations

import shutil
from pathlib import Path


def ensure_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=False)


def copy_directory(source: Path, destination: Path) -> None:
    shutil.copytree(source, destination)


def remove_path(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()
