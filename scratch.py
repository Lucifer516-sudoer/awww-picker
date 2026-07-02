import subprocess as sr
from pathlib import Path
from typing import Any, Generator, List


def change_wallpaper(file_path: str) -> bool:
    # Check if it exists:
    file_path: Path = Path(file_path.strip()).expanduser().resolve()
    if not file_path.exists() and file_path.is_file():
        return False

    result = sr.run("caelestia wallpaper -f".split(" ") + [file_path])
    if result.returncode == 0:
        return True
    else:
        return False


class FolderNotFoundError(Exception):
    """Raised when the given path is not an valid directory"""

    pass


def load_all_wallpapers(dir_path: str) -> Generator[Path, Any, None]:
    dir_path: Path = Path(dir_path.strip()).expanduser().resolve()
    if not dir_path.exists() or not dir_path.is_dir():
        raise FolderNotFoundError(f"{str(dir_path)} is not an valid directory path")

    for each in dir_path.iterdir():
        if each.is_file() and each.suffix in [".png", ".jpg", ".jpeg"]:
            yield each


def extract_unslugged_names(
    dirs: Generator[Path, Any, None] | List,
) -> Generator[str, Any, None]:
    for each in dirs:
        yield (
            str(each.name)
            .removesuffix(each.suffix)
            .replace("-", " ")
            .replace("_", " ")
            .strip()
            .title()
        )


name = "~/Pictures/wallpapers/yh.png"
name2 = "~/Pictures/wallpapers/moon.png"
wp = "/home/lucifer/Pictures/wallpapers/"
