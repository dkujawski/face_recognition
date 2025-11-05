from __future__ import annotations

import itertools
from pathlib import Path
from typing import Literal

import click

import face_recognition.api as face_recognition
from face_recognition.cli_utils import get_multiprocessing_context, image_files_in_folder


def print_result(filename: Path, location: tuple[int, int, int, int]) -> None:
    """Print the face detection result as CSV."""
    top, right, bottom, left = location
    click.echo(f"{filename},{top},{right},{bottom},{left}")


def test_image(image_to_check: Path, model: Literal["hog", "cnn"], upsample: int) -> None:
    """Run face detection on a single image."""
    unknown_image = face_recognition.load_image_file(image_to_check)
    face_locations = face_recognition.face_locations(unknown_image, number_of_times_to_upsample=upsample, model=model)

    for face_location in face_locations:
        print_result(image_to_check, face_location)


def process_images_in_process_pool(
    images_to_check: list[Path],
    number_of_cpus: int,
    model: Literal["hog", "cnn"],
    upsample: int,
) -> None:
    """Process multiple images in parallel using a multiprocessing pool."""
    processes = None if number_of_cpus == -1 else number_of_cpus

    ctx = get_multiprocessing_context()
    with ctx.Pool(processes=processes) as pool:
        function_parameters = zip(
            images_to_check,
            itertools.repeat(model),
            itertools.repeat(upsample),
        )
        pool.starmap(test_image, function_parameters)


@click.command()
@click.argument(
    "image_to_check",
    type=click.Path(exists=True, readable=True, path_type=Path),
)
@click.option(
    "--cpus",
    default=1,
    type=int,
    show_default=True,
    help='Number of CPU cores to use in parallel (use "-1" for all cores).',
)
@click.option(
    "--model",
    default="hog",
    type=click.Choice(["hog", "cnn"], case_sensitive=False),
    show_default=True,
    help='Face detection model to use ("hog" is CPU-friendly, "cnn" requires GPU/CUDA).',
)
@click.option(
    "--upsample",
    default=0,
    type=int,
    show_default=True,
    help="Number of times to upsample the image when searching for faces.",
)
def main(image_to_check: Path, cpus: int, model: str, upsample: int) -> None:
    """Command line tool for detecting faces in images."""
    selected_model = model.lower()

    if image_to_check.is_dir():
        images = image_files_in_folder(image_to_check)
        if cpus == 1 or len(images) <= 1:
            for image_file in images:
                test_image(image_file, selected_model, upsample)
        else:
            process_images_in_process_pool(images, cpus, selected_model, upsample)
    else:
        test_image(image_to_check, selected_model, upsample)


if __name__ == "__main__":
    main()
