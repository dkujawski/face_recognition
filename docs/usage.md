# Library Usage

The `face_recognition` package exposes a compact API for loading images, detecting faces, measuring landmarks, and comparing embeddings. All functions live under the `face_recognition` namespace.

```python
import face_recognition
```

## Loading Images

```python
image = face_recognition.load_image_file("my_photo.jpg")
```

`load_image_file` accepts filesystem paths or file-like objects and returns a NumPy array in RGB format (by default). Pass `mode="L"` for greyscale.

## Locating Faces

```python
face_locations = face_recognition.face_locations(image, model="hog")
```

- `model="hog"` (default) is CPU friendly.
- `model="cnn"` enables the GPU-accelerated detector if your environment supports CUDA.
- `number_of_times_to_upsample` controls detector sensitivity to smaller faces.

Each location is returned as `(top, right, bottom, left)` pixel coordinates.

### Batched Detection (GPU)

```python
locations_per_image = face_recognition.batch_face_locations(
    [image_a, image_b],
    number_of_times_to_upsample=1,
    batch_size=32,
)
```

This wraps the CNN detector and is most useful when running on a GPU.

## Facial Landmarks

```python
landmarks = face_recognition.face_landmarks(image, model="large")
```

- `model="large"` returns the full 68-point facial landmark set.
- `model="small"` returns a fast 5-point subset suitable for alignment.

Landmarks are dictionaries keyed by facial feature (eyes, nose, chin, lips) with lists of `(x, y)` tuples.

## Face Encodings

```python
encodings = face_recognition.face_encodings(
    image,
    known_face_locations=face_locations,
    model="small",
    num_jitters=1,
)
```

Each encoding is a 128-dimensional NumPy array. Passing `known_face_locations` avoids recomputing detections. Increasing `num_jitters` improves stability at the cost of runtime.

## Comparing Faces

```python
matches = face_recognition.compare_faces(
    known_face_encodings,
    candidate_encoding,
    tolerance=0.6,
)
```

or obtain the raw distances:

```python
distances = face_recognition.face_distance(
    known_face_encodings,
    candidate_encoding,
)
```

Distances are Euclidean norms; smaller values indicate closer matches. A tolerance of `0.6` is a good starting point and can be tuned for your dataset.

## Tips

- Cache encodings for known subjects on disk or in a database instead of recomputing them.
- Preprocess inputs (cropping, resizing, histogram equalisation) to improve detection quality.
- Use the examples under `examples/` as starting points for webcam streams, video processing, and custom pipelines.
