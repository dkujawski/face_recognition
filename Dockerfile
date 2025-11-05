FROM ghcr.io/astral-sh/uv:python3.12-bookworm

WORKDIR /app

# System dependencies required to compile dlib and Pillow.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    gfortran \
    git \
    wget \
    curl \
    graphicsmagick \
    libgraphicsmagick1-dev \
    libatlas-base-dev \
    libavcodec-dev \
    libavformat-dev \
    libgtk2.0-dev \
    libjpeg-dev \
    liblapack-dev \
    libswscale-dev \
    pkg-config \
    python3-dev \
    software-properties-common \
    zip \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency metadata and install without development extras.
COPY pyproject.toml ./
RUN uv sync --no-dev

# Copy the project files and install the package editable inside the uv-managed venv.
COPY . .
RUN uv sync --no-dev

# Add the uv virtual environment to PATH for runtime commands.
ENV PATH="/app/.venv/bin:${PATH}"

CMD ["uv", "run", "python", "examples/recognize_faces_in_pictures.py"]
