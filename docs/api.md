# API Reference

The library exposes its public API from the `face_recognition` package root. Key functions are summarised below.

## `load_image_file(path, mode="RGB")`

Load an image from a filesystem path or file-like object and return a NumPy array. Set `mode="L"` for greyscale or `mode=None` to preserve the source mode.

## `face_locations(image, number_of_times_to_upsample=1, model="hog")`

Detect faces in an image and return bounding boxes as `(top, right, bottom, left)` tuples. Choose `model="cnn"` to use the GPU-accelerated detector (requires CUDA-enabled dlib).

## `batch_face_locations(images, number_of_times_to_upsample=1, batch_size=128)`

Run the CNN detector across a list of images in a single batch. Primarily useful with GPU acceleration.

## `face_landmarks(image, face_locations=None, model="large")`

Extract facial landmarks. Returns a list of dictionaries mapping feature names (eyes, nose, lips, chin) to coordinate lists. Use `model="small"` for a fast 5-point predictor.

## `face_encodings(image, known_face_locations=None, num_jitters=1, model="small")`

Generate 128-dimensional embeddings for each detected face. Provide `known_face_locations` to skip an extra detection pass. Increasing `num_jitters` improves stability but increases runtime.

## `face_distance(known_face_encodings, face_encoding_to_check)`

Compute Euclidean distances between a candidate encoding and known encodings. Returns a NumPy array of distances.

## `compare_faces(known_face_encodings, face_encoding_to_check, tolerance=0.6)`

Return a list of booleans indicating whether each known encoding is within `tolerance` of the candidate encoding.

### Typing Support

The package ships with a `py.typed` marker and type annotations. Type checkers such as mypy can be run directly against the installed package.
