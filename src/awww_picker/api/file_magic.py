from enum import StrEnum

import magic

from awww_picker.api.custom_types import Wallpaper


class FileType(StrEnum):
    PNG = "image/png"  # PNG (Portable Network Graphics)
    JPG = "image/jpeg"  # JPEG (Joint Photographic Experts Group)
    JPEG = "image/jpeg"  # JPEG (Joint Photographic Experts Group)
    WEBP = "image/webp"  # WebP (Google WebP Image Format)
    GIF = "image/gif"  # GIF (Graphics Interchange Format)
    BMP = "image/bmp"  # BMP (Windows Bitmap Format)


class FileMagic:
    @staticmethod
    def get_file_type(location: Wallpaper) -> FileType:
        """Returns only if the file is of allowed types

        Args:
            location (Wallpaper): The location of the Wallpaper

        Returns:
            FileType: The mime type string enum
        """
        return FileType(magic.from_file(location.path, mime=True))  # type: ignore
