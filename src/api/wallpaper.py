import os
from typing import Any, Generator

from api.custom_types import Directory, Wallpaper
from api.errors import DirectoryNotFoundError
from api.file_magic import FileMagic


class WallpaperService:
    def __init__(self, wallpaper_dir: Directory):
        """Wallpaper service, that loads wallpapers into the memory

        Args:
            wallpaper_dir (Directory): The directory path for which we will look for wallpapers
        """
        self._directory = wallpaper_dir
        self._magic = FileMagic()

    @property
    def directory(self) -> Directory:
        return self._directory

    def load_wallpapers(self, filter: bool = True) -> Generator[Wallpaper, Any, None]:
        """Loads and yields the Wallpapers

        Args:
            filter (bool, optional): Flag to allow only the allowed File Types. Defaults to True.

        Raises:
            DirectoryNotFoundError: Raised when the provided directory is not to be found

        Yields:
            Generator[Wallpaper, Any, None]: The Generator that is yielding our wallpaper
        """

        if not self._directory.is_alive:
            raise DirectoryNotFoundError(self.directory.path)
        for each in os.listdir(self.directory.path):
            if self._magic.get_file_type(
                location=Wallpaper(path=self.directory.path / each)
            ):
                yield Wallpaper(path=self.directory.path / each)
