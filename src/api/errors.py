class DirectoryNotFoundError(Exception):
    """Raised whenever the given path is not a directory"""


class FileNotFoundError(Exception):
    """Actually this is araised, whenever the specified file is not found in the location"""
