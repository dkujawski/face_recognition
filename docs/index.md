# Face Recognition

Welcome to the Face Recognition documentation. This project provides a simple Python API and matching command-line tools for locating, encoding, and comparing human faces powered by [dlib](http://dlib.net/).

## What You Will Find Here

- [Getting started](getting-started.md) — system requirements and installation using `uv`.
- [Library usage](usage.md) — core API examples for loading images, locating faces, and generating encodings.
- [Command line interface](cli.md) — details on the `face_recognition` and `face_detection` utilities.
- [Development guide](development.md) — local development workflow, testing, and documentation tooling.
- [Changelog](changelog.md) — notable changes for each release.

If you are brand new to the project, start with the quick overview below and then head to the getting started guide.

## Highlights

- Detect faces in images (HOG or CNN-based detectors).
- Extract facial landmarks (68-point or 5-point models).
- Generate 128-dimensional embeddings for recognition tasks.
- Compare embeddings with configurable tolerances.
- Command line wrappers for batch processing folders of images.

## Community Resources

- [Source code](https://github.com/ageitgey/face_recognition)
- [Issue tracker](https://github.com/ageitgey/face_recognition/issues)
- [Examples](https://github.com/ageitgey/face_recognition/tree/master/examples)
