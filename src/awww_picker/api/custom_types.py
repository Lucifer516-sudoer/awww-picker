from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, field_validator

from awww_picker.api.errors import DirectoryNotFoundError, WallpaperFileNotFoundError


class Location(BaseModel):
    """The Base Location model, which is an abc class

    Raises:
        FileNotFoundError: Raised when there is no file found in the location given
        DirectoryNotFoundError: Raised when there is no folder found in the location given
    """

    path: Path = Field(description="The location of the file/directory")

    @property
    def is_alive(self) -> bool:
        """Returns a boolean flag, showing whether the directory actually exists or not

        Returns:
            bool: The state of existence for the directory
        """
        return self.path.exists()

    @staticmethod
    def _check_and_return(
        location: Path, type_: Literal["file", "dir"] = "file"
    ) -> Path:
        """Checks whether the given location, actually exists and is of the required type

        Args:
            location (Path): The location of the file/folder
            type_ (Literal[&quot;file&quot;, &quot;dir&quot;], optional): The type of the location, given. Defaults to "file".

        Raises:
            FileNotFoundError: The given location, is either not an file or is not found
            DirectoryNotFoundError: The given location, is either not a folder or is not found

        Returns:
            Path: Returns the path, if and only if its actually there and is of the necessary type
        """
        if type_ == "file":
            if not location.is_file():
                raise WallpaperFileNotFoundError()
        else:
            if not location.is_dir():
                raise DirectoryNotFoundError()

        return location.expanduser().resolve()


class Wallpaper(Location):
    """
    The Wallpaper model to represent an Wallpaper's location

    Raises:
        FileNotFoundError: Raised when there is no file found in the location given
    """

    path: Path = Field(description="The wallpaper's location")

    @field_validator("path", mode="after")
    @classmethod
    def is_file(cls, value: Path) -> Path:
        return Location._check_and_return(location=value, type_="file")


class Directory(Location):
    """
    The directory where the wallpapers are supposed to be

    Raises:
        DirectoryNotFoundError: Raised when there is no folder found in the location given
    """

    path: Path = Field(description="The location of the directory")

    @field_validator("path", mode="after")
    @classmethod
    def is_directory(cls, value: Path) -> Path:
        return Location._check_and_return(location=value, type_="dir")
