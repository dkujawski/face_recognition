# Changelog

## 1.5.0 (2025-11-04)

- Modernised the library to target Python 3.9+ and refreshed the core API with type hints and improved error handling.
- Switched packaging and build orchestration to [`uv`](https://github.com/astral-sh/uv) with a PEP 621 `pyproject.toml`.
- Replaced the Sphinx documentation site with a Markdown/MkDocs documentation stack.
- Updated CLI experience, Docker images, and developer tooling to align with the new workflow.

## 1.4.0 (2020-09-26)

- Dropped support for Python 2.x.
- Added `--upsample` parameter for the `face_recognition` CLI.

## 1.3.0 (2020-02-20)

- Dropped support for Python 3.4 and added Python 3.8.
- Added blink detection example.

## 1.2.3 (2018-08-21)

- Added `model="small"` option to `face_landmarks()` for the 5-point model.
- Official Python 3.7 support.
- New example demonstrating usage in a Jupyter Notebook.

## 1.2.2 (2018-04-02)

- Added the `face_detection` CLI command.
- Removed SciPy dependency to simplify installation.
- Cleaned up the KNN example and fixed font drawing when labelling faces.

## 1.2.1 (2018-02-01)

- Fixed version numbering inside module code.

## 1.2.0 (2018-02-01)

- Fixed batch size handling when using GPU-based batch detections.
- Updated OpenCV examples to perform proper BGR → RGB conversion.
- Refreshed webcam examples to avoid common mistakes.
- Added KNN classification and automatic blurring examples.
- Updated Dockerfile to use dlib v19.9 (no Boost dependency).

## 1.1.0 (2017-09-23)

- Prefer dlib's 5-point pose estimator when possible for performance.
- Raised minimum dlib version to 19.7.
- Raised minimum `face_recognition_models` version to 0.3.0.

## 1.0.0 (2017-08-29)

- Added support for dlib's CNN face detection model via `model="cnn"`.
- Added GPU batched face detections using dlib's CNN detector.
- Added several new examples (`find_faces_in_picture_cnn.py`, `find_faces_in_batches.py`, `face_rec_from_video_file.py`).
- Raised minimum dlib version to 19.5 and `face_recognition_models` to 0.2.0.

## 0.2.2 (2017-07-07)

- Added `--show-distance` to the CLI.
- Fixed CLI tolerance handling when processing single images.
- Added `benchmark.py` example.

## 0.2.1 (2017-07-03)

- Added `--tolerance` to the CLI.

## 0.2.0 (2017-06-03)

- Added multi-core support to the CLI via the `--cpus` option.
- Added `face_distance.py` example.
- Improved CLI tests and Raspberry Pi capture example.

## 0.1.14 (2017-04-22)

- Fixed a `ValueError` crash when using the CLI on Python 2.7.

## 0.1.13 (2017-04-20)

- Added Raspberry Pi support.

## 0.1.12 (2017-04-13)

- Fixed missing chin points in face landmarks output.

## 0.1.11 (2017-03-30)

- Fixed a minor bug in the CLI.

## 0.1.10 (2017-03-21)

- Performance improvements for face comparisons.
- Test updates.

## 0.1.9 (2017-03-16)

- Fixed minimum SciPy version.

## 0.1.8 (2017-03-16)

- Added missing Pillow dependency.

## 0.1.7 (2017-03-13)

- First working release.
