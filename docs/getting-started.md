# Getting Started

Face Recognition relies on [dlib](http://dlib.net/) and a handful of native libraries. Installation involves two steps:

1. Install the system packages required to compile dlib and Pillow.
2. Install the Python project dependencies using [`uv`](https://github.com/astral-sh/uv).

## Prerequisites

- Python 3.9 or later.
- C/C++ toolchain (GCC/Clang) with CMake.
- libjpeg, libpng, and other image codecs.
- [`uv`](https://github.com/astral-sh/uv) (install with the official installer script or `pipx install uv`).

### macOS

```bash
xcode-select --install
brew install cmake pkg-config jpeg libpng openblas
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Debian/Ubuntu

```bash
sudo apt update
sudo apt install -y build-essential cmake gfortran pkg-config \
    libatlas-base-dev liblapack-dev libjpeg-dev libpng-dev \
    libswscale-dev libavcodec-dev libavformat-dev libgtk-3-dev \
    python3-dev curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows

- Install the latest [Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio).
- Install [CMake](https://cmake.org/download/).
- Install `uv` via PowerShell:

  ```powershell
  irm https://astral.sh/uv/install.ps1 | iex
  ```

## Installing the Project

Clone the repository and install dependencies into a managed `.venv`:

```bash
git clone https://github.com/ageitgey/face_recognition.git
cd face_recognition
uv sync --group dev --group docs
```

This command resolves the dependencies listed in `pyproject.toml`, creates `.venv/`, and installs the project in editable mode.

## First Run

Activate the environment (optional—`uv run` automatically activates it) and run the test suite:

```bash
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate     # Windows PowerShell

uv run pytest
```

You are now ready to explore the examples or integrate the library into your project.

## Installing from PyPI

```bash
uv pip install face_recognition
```

The wheel bundles Python sources only; `dlib` is compiled during installation.

## GPU Support

To use the GPU-accelerated CNN detector, compile `dlib` with CUDA enabled. Refer to the [`Dockerfile.gpu`](https://github.com/ageitgey/face_recognition/blob/master/Dockerfile.gpu) for the required system packages and CMake arguments, or follow the [official dlib documentation](http://dlib.net/compile.html).
