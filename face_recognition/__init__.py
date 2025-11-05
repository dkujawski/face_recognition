from __future__ import annotations

from importlib import metadata

from .api import (
    batch_face_locations,
    compare_faces,
    face_distance,
    face_encodings,
    face_landmarks,
    face_locations,
    load_image_file,
)

__all__ = [
    "batch_face_locations",
    "compare_faces",
    "face_distance",
    "face_encodings",
    "face_landmarks",
    "face_locations",
    "load_image_file",
    "__version__",
]

try:
    __version__ = metadata.version("face_recognition")
except metadata.PackageNotFoundError:  # pragma: no cover - used during local development
    __version__ = "0.0.0"
