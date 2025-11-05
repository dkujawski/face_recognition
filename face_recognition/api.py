from __future__ import annotations

from collections.abc import Iterable, Sequence
from functools import lru_cache
from pathlib import Path
from typing import IO, Literal, Tuple, Union, overload

import dlib
import numpy as np
from numpy.typing import NDArray
from PIL import Image, ImageFile

try:
    import face_recognition_models
except ImportError as exc:  # pragma: no cover - used to provide a better error for users
    raise ImportError(
        "face_recognition requires the optional 'face_recognition_models' package. "
        "Install it with `pip install face_recognition_models` to download the "
        "pre-trained model weights."
    ) from exc

ImageFile.LOAD_TRUNCATED_IMAGES = True

FaceLocation = Tuple[int, int, int, int]
ImageArray = NDArray[np.uint8]
EncodingArray = NDArray[np.float32]

__all__ = [
    "batch_face_locations",
    "compare_faces",
    "face_distance",
    "face_encodings",
    "face_landmarks",
    "face_locations",
    "load_image_file",
]


def _rect_to_css(rect: dlib.rectangle) -> FaceLocation:
    """Convert a dlib rectangle into (top, right, bottom, left) tuple ordering."""
    return rect.top(), rect.right(), rect.bottom(), rect.left()


def _css_to_rect(css: Sequence[int]) -> dlib.rectangle:
    """Convert a CSS-style tuple into a dlib rectangle."""
    top, right, bottom, left = css
    return dlib.rectangle(left, top, right, bottom)


def _trim_css_to_bounds(css: FaceLocation, image_shape: Sequence[int]) -> FaceLocation:
    """Ensure a face location tuple stays within the bounds of an image."""
    top, right, bottom, left = css
    height, width = image_shape[0], image_shape[1]
    return max(top, 0), min(right, width), min(bottom, height), max(left, 0)


@lru_cache(maxsize=None)
def _hog_face_detector() -> dlib.fhog_object_detector:
    return dlib.get_frontal_face_detector()


@lru_cache(maxsize=None)
def _cnn_face_detector() -> dlib.cnn_face_detection_model_v1:
    model_path = Path(face_recognition_models.cnn_face_detector_model_location())
    return dlib.cnn_face_detection_model_v1(str(model_path))


@lru_cache(maxsize=None)
def _pose_predictor_large() -> dlib.shape_predictor:
    model_path = Path(face_recognition_models.pose_predictor_model_location())
    return dlib.shape_predictor(str(model_path))


@lru_cache(maxsize=None)
def _pose_predictor_small() -> dlib.shape_predictor:
    model_path = Path(face_recognition_models.pose_predictor_five_point_model_location())
    return dlib.shape_predictor(str(model_path))


@lru_cache(maxsize=None)
def _face_encoder() -> dlib.face_recognition_model_v1:
    model_path = Path(face_recognition_models.face_recognition_model_location())
    return dlib.face_recognition_model_v1(str(model_path))


@overload
def load_image_file(file: Union[str, Path], mode: Literal["RGB", "L", None] = "RGB") -> ImageArray: ...


@overload
def load_image_file(file: IO[bytes], mode: Literal["RGB", "L", None] = "RGB") -> ImageArray: ...


def load_image_file(file: Union[str, Path, IO[bytes]], mode: Literal["RGB", "L", None] = "RGB") -> ImageArray:
    """
    Load an image file into a numpy array.

    Parameters
    ----------
    file:
        A filesystem path or file-like object.
    mode:
        Optional Pillow conversion mode. Only 'RGB', 'L', or None are supported.
    """
    with Image.open(file) as im:  # type: ignore[arg-type]
        if mode:
            im = im.convert(mode)
        return np.asarray(im)


def _raw_face_locations(
    img: ImageArray, number_of_times_to_upsample: int = 1, model: Literal["hog", "cnn"] = "hog"
) -> Iterable[Union[dlib.rectangle, dlib.mmod_rectangle]]:
    """
    Locate faces in an image using either the HOG or CNN based detector.
    """
    if model == "cnn":
        detector = _cnn_face_detector()
        return detector(img, number_of_times_to_upsample)
    if model == "hog":
        detector = _hog_face_detector()
        return detector(img, number_of_times_to_upsample)
    raise ValueError("Invalid detection model. Supported values are 'hog' and 'cnn'.")


def face_locations(
    img: ImageArray,
    number_of_times_to_upsample: int = 1,
    model: Literal["hog", "cnn"] = "hog",
) -> list[FaceLocation]:
    """
    Return face bounding boxes in CSS (top, right, bottom, left) order.
    """
    if model == "cnn":
        return [
            _trim_css_to_bounds(_rect_to_css(face.rect), img.shape)
            for face in _raw_face_locations(img, number_of_times_to_upsample, "cnn")
        ]
    return [
        _trim_css_to_bounds(_rect_to_css(face), img.shape)
        for face in _raw_face_locations(img, number_of_times_to_upsample, model)
    ]


def _raw_face_locations_batched(
    images: Sequence[ImageArray], number_of_times_to_upsample: int = 1, batch_size: int = 128
) -> Iterable[Iterable[dlib.mmod_rectangle]]:
    """
    Locate faces in batches of images using the CNN detector.
    """
    return _cnn_face_detector()(images, number_of_times_to_upsample, batch_size=batch_size)


def batch_face_locations(
    images: Sequence[ImageArray],
    number_of_times_to_upsample: int = 1,
    batch_size: int = 128,
) -> list[list[FaceLocation]]:
    """
    Locate faces in batches of images using the CNN detector.
    """

    def convert_cnn_detections_to_css(
        detections: Iterable[dlib.mmod_rectangle],
    ) -> list[FaceLocation]:
        first_image = images[0]
        return [_trim_css_to_bounds(_rect_to_css(face.rect), first_image.shape) for face in detections]

    raw_detections_batched = _raw_face_locations_batched(images, number_of_times_to_upsample, batch_size)
    return [convert_cnn_detections_to_css(detections) for detections in raw_detections_batched]


def _raw_face_landmarks(
    face_image: ImageArray,
    face_locations: Sequence[FaceLocation] | None = None,
    model: Literal["large", "small"] = "large",
) -> list[dlib.full_object_detection]:
    if face_locations is None:
        raw_face_locations = _raw_face_locations(face_image)
    else:
        raw_face_locations = [_css_to_rect(face_location) for face_location in face_locations]

    if model == "small":
        pose_predictor = _pose_predictor_small()
    elif model == "large":
        pose_predictor = _pose_predictor_large()
    else:
        raise ValueError("Invalid landmarks model type. Supported models are ['small', 'large'].")

    return [pose_predictor(face_image, face_location) for face_location in raw_face_locations]


def face_landmarks(
    face_image: ImageArray,
    face_locations: Sequence[FaceLocation] | None = None,
    model: Literal["large", "small"] = "large",
) -> list[dict[str, list[tuple[int, int]]]]:
    """
    Given an image, return dictionaries of facial feature locations.
    """
    landmarks = _raw_face_landmarks(face_image, face_locations, model)
    landmarks_as_tuples = [[(point.x, point.y) for point in landmark.parts()] for landmark in landmarks]

    if model == "large":
        return [
            {
                "chin": points[0:17],
                "left_eyebrow": points[17:22],
                "right_eyebrow": points[22:27],
                "nose_bridge": points[27:31],
                "nose_tip": points[31:36],
                "left_eye": points[36:42],
                "right_eye": points[42:48],
                "top_lip": points[48:55] + [points[64], points[63], points[62], points[61], points[60]],
                "bottom_lip": points[54:60] + [points[48], points[60], points[67], points[66], points[65], points[64]],
            }
            for points in landmarks_as_tuples
        ]
    if model == "small":
        return [
            {
                "nose_tip": [points[4]],
                "left_eye": points[2:4],
                "right_eye": points[0:2],
            }
            for points in landmarks_as_tuples
        ]
    raise ValueError("Invalid landmarks model type. Supported models are ['small', 'large'].")


def face_encodings(
    face_image: ImageArray,
    known_face_locations: Sequence[FaceLocation] | None = None,
    num_jitters: int = 1,
    model: Literal["large", "small"] = "small",
) -> list[EncodingArray]:
    """
    Generate 128-dimension face encodings for each face in an image.
    """
    raw_landmarks = _raw_face_landmarks(face_image, known_face_locations, model)
    encoder = _face_encoder()
    return [
        np.asarray(
            encoder.compute_face_descriptor(face_image, raw_landmark_set, num_jitters),
            dtype=np.float32,
        )
        for raw_landmark_set in raw_landmarks
    ]


def face_distance(
    face_encodings: Sequence[Sequence[float]] | NDArray[np.float32 | np.float64],
    face_to_compare: Sequence[float] | NDArray[np.float32 | np.float64],
) -> NDArray[np.float32]:
    """
    Compute the Euclidean distance between known encodings and a candidate encoding.
    """
    if len(face_encodings) == 0:
        return np.empty((0,), dtype=np.float32)

    known_encodings = np.atleast_2d(np.asarray(face_encodings, dtype=np.float32))
    candidate = np.asarray(face_to_compare, dtype=np.float32)
    return np.linalg.norm(known_encodings - candidate, axis=1)


def compare_faces(
    known_face_encodings: Sequence[Sequence[float]] | NDArray[np.float32 | np.float64],
    face_encoding_to_check: Sequence[float] | NDArray[np.float32 | np.float64],
    tolerance: float = 0.6,
) -> list[bool]:
    """
    Compare a candidate encoding against a list of known encodings.
    """
    return list(face_distance(known_face_encodings, face_encoding_to_check) <= tolerance)
