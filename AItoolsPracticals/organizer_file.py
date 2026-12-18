"""Sort files from input_files into type-based folders without overwriting."""

from pathlib import Path
import shutil


INPUT_DIR = Path(__file__).parent / "input_files"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".tiff"}


def get_folder_name(file_path: Path) -> str:
    """Return the destination folder for a file based on its extension."""
    extension = file_path.suffix.lower()

    if extension == ".txt":
        return "text_files"
    if extension == ".pdf":
        return "PDF_files"
    if extension in IMAGE_EXTENSIONS:
        return "image_files"
    return "other_files"


def get_unique_path(folder: Path, file_path: Path) -> Path:
    """Choose a filename that does not already exist in the destination."""
    destination = folder / file_path.name
    number = 1

    while destination.exists():
        destination = folder / f"{file_path.stem}_{number}{file_path.suffix}"
        number += 1

    return destination


def organize_files() -> None:
    """Move files from input_files into folders inside input_files."""
    if not INPUT_DIR.is_dir():
        print(f"Input folder not found: {INPUT_DIR}")
        return

    files = sorted(path for path in INPUT_DIR.iterdir() if path.is_file())
    if not files:
        print(f"No files to organize in: {INPUT_DIR}")
        return

    for file_path in files:
        folder = INPUT_DIR / get_folder_name(file_path)
        folder.mkdir(exist_ok=True)
        destination = get_unique_path(folder, file_path)
        shutil.move(str(file_path), str(destination))
        print(f"Moved: {file_path.name} -> {destination.relative_to(INPUT_DIR)}")


if __name__ == "__main__":
    organize_files()