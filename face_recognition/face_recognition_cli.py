from __future__ import annotations

import itertools
from pathlib import Path
from typing import Iterable

import click
import numpy as np
from PIL import Image

import face_recognition.api as face_recognition
from face_recognition.cli_utils import get_multiprocessing_context, image_files_in_folder


def scan_known_people(known_people_folder: Path) -> tuple[list[str], list[np.ndarray]]:
    """Load known people encodings from a directory of images."""
    known_names: list[str] = []
    known_face_encodings: list[np.ndarray] = []

    for image_path in image_files_in_folder(known_people_folder):
        basename = image_path.stem
        img = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(img)

        if len(encodings) > 1:
            click.echo(
                f"WARNING: More than one face found in {image_path}. Only considering the first face.",
                err=True,
            )

        if not encodings:
            click.echo(f"WARNING: No faces found in {image_path}. Ignoring file.", err=True)
            continue

        known_names.append(basename)
        known_face_encodings.append(encodings[0])

    return known_names, known_face_encodings


def print_result(filename: Path, name: str, distance: float | None, show_distance: bool = False) -> None:
    """Print a formatted result row."""
    if show_distance:
        click.echo(f"{filename},{name},{distance}")
        return
    click.echo(f"{filename},{name}")


def _shrink_image_if_needed(image: np.ndarray, max_size: int = 1600) -> np.ndarray:
    """Downscale the image if it is much larger than necessary."""
    if max(image.shape) <= max_size:
        return image
    pil_img = Image.fromarray(image)
    pil_img.thumbnail((max_size, max_size), Image.LANCZOS)
    return np.asarray(pil_img)


def test_image(
    image_to_check: Path,
    known_names: Iterable[str],
    known_face_encodings: Iterable[np.ndarray],
    tolerance: float = 0.6,
    show_distance: bool = False,
) -> None:
    """Evaluate an image against known faces."""
    unknown_image = face_recognition.load_image_file(image_to_check)
    unknown_image = _shrink_image_if_needed(unknown_image)

    known_face_encodings_list = list(known_face_encodings)
    known_names_list = list(known_names)

    unknown_encodings = face_recognition.face_encodings(unknown_image)

    for unknown_encoding in unknown_encodings:
        distances = face_recognition.face_distance(known_face_encodings_list, unknown_encoding)
        matches = distances <= tolerance

        if matches.any():
            for is_match, name, distance in zip(matches, known_names_list, distances):
                if is_match:
                    print_result(image_to_check, name, float(distance), show_distance)
        else:
            print_result(image_to_check, "unknown_person", None, show_distance)

    if not unknown_encodings:
        print_result(image_to_check, "no_persons_found", None, show_distance)


def process_images_in_process_pool(
    images_to_check: list[Path],
    known_names: list[str],
    known_face_encodings: list[np.ndarray],
    number_of_cpus: int,
    tolerance: float,
    show_distance: bool,
) -> None:
    """Process images in parallel using a multiprocessing pool."""
    processes = None if number_of_cpus == -1 else number_of_cpus

    ctx = get_multiprocessing_context()
    with ctx.Pool(processes=processes) as pool:
        function_parameters = zip(
            images_to_check,
            itertools.repeat(known_names),
            itertools.repeat(known_face_encodings),
            itertools.repeat(tolerance),
            itertools.repeat(show_distance),
        )
        pool.starmap(test_image, function_parameters)


@click.command()
@click.argument(
    "known_people_folder",
    type=click.Path(exists=True, file_okay=False, readable=True, path_type=Path),
)
@click.argument(
    "image_to_check",
    type=click.Path(exists=True, readable=True, path_type=Path),
)
@click.option(
    "--cpus",
    default=1,
    type=int,
    show_default=True,
    help="Number of CPU cores to use in parallel (-1 uses all cores).",
)
@click.option(
    "--tolerance",
    default=0.6,
    type=float,
    show_default=True,
    help="Tolerance for face comparisons. Lower values are more strict.",
)
@click.option(
    "--show-distance",
    is_flag=True,
    default=False,
    help="Include face distance scores in the output.",
)
def main(
    known_people_folder: Path,
    image_to_check: Path,
    cpus: int,
    tolerance: float,
    show_distance: bool,
) -> None:
    """Command line tool for identifying known people in images."""
    known_names, known_face_encodings = scan_known_people(known_people_folder)

    if image_to_check.is_dir():
        images = image_files_in_folder(image_to_check)
        if cpus == 1 or len(images) <= 1:
            for image_file in images:
                test_image(image_file, known_names, known_face_encodings, tolerance, show_distance)
        else:
            process_images_in_process_pool(images, known_names, known_face_encodings, cpus, tolerance, show_distance)
    else:
        test_image(image_to_check, known_names, known_face_encodings, tolerance, show_distance)


if __name__ == "__main__":
    main()
