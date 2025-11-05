# Command Line Interface

Two executables are installed with the package:

- `face_recognition` — compare unknown faces against a directory of known images.
- `face_detection` — locate faces and output bounding boxes.

Both commands accept files or directories of images (`.jpg`, `.jpeg`, `.png`).

## `face_recognition`

```bash
face_recognition KNOWN_PEOPLE_DIR TARGET_PATH [options]
```

### Options

| Option | Description |
| --- | --- |
| `--cpus INTEGER` | Number of CPU cores to use (`-1` uses all cores). Defaults to `1`. |
| `--tolerance FLOAT` | Matching tolerance; lower is stricter. Defaults to `0.6`. |
| `--show-distance` | Include the face distance column in the output. |

### Example

```bash
face_recognition ./examples/know ./examples/unknowns --cpus -1 --show-distance
```

Each result is a CSV row: `path,name[,distance]`. When no match is found, `unknown_person` is emitted; when no face is detected, `no_persons_found` is emitted.

## `face_detection`

```bash
face_detection TARGET_PATH [options]
```

### Options

| Option | Description |
| --- | --- |
| `--cpus INTEGER` | Number of CPU cores to use (`-1` uses all cores). Defaults to `1`. |
| `--model {hog,cnn}` | Selects the detector backend. Defaults to `hog`. |
| `--upsample INTEGER` | Number of image upsampling steps prior to detection. Defaults to `0`. |

### Example

```bash
face_detection ./examples/unknown.jpg --model cnn --upsample 1
```

Output rows follow the format `path,top,right,bottom,left`.

## Parallel Execution Notes

- When processing directories on macOS, the CLI uses the `forkserver` start method to avoid [libdispatch](https://bugs.python.org/issue33725) issues.
- Batch mode is primarily beneficial when using the CNN model with GPU acceleration.

## Programmatic Access

Both CLIs are thin wrappers around the Python API. For more control, call the functions in `face_recognition.api` directly—see the [library usage guide](usage.md).
