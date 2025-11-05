from __future__ import annotations

import multiprocessing
from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def image_files_in_folder(folder: Path) -> list[Path]:
    """Return all supported image files in a folder."""
    return sorted(path for path in folder.iterdir() if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS)


def get_multiprocessing_context() -> multiprocessing.context.BaseContext:
    """Select the safest multiprocessing context available for the current platform."""
    methods = multiprocessing.get_all_start_methods()
    if "forkserver" in methods:
        return multiprocessing.get_context("forkserver")
    if "spawn" in methods:
        return multiprocessing.get_context("spawn")
    return multiprocessing.get_context()
