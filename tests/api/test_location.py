from pathlib import Path

import pytest

from awww_picker.api.custom_types import Location


@pytest.fixture()
def existing_folder(tmp_path: Path) -> Path:
    res = tmp_path / "wallpapers"
    res.mkdir(parents=True, exist_ok=True)
    return res


@pytest.fixture()
def non_existent_folder(tmp_path: Path) -> Path:
    return tmp_path / "some-non-existent-wallpaper-folder"


@pytest.fixture()
def existent_file(tmp_path: Path) -> Path:
    res = tmp_path / "wallpaper-file"
    res.touch(exist_ok=True)
    return res


@pytest.fixture()
def non_existent_file(tmp_path: Path) -> Path:
    return tmp_path / "non-existent-wallpaper-file"


def test_location_is_alive(tmp_path: Path):
    wallpaper_path = tmp_path / "something"
    wallpaper_path.touch(exist_ok=True)
    location = Location(path=wallpaper_path)
    assert location.is_alive is True


def test_location_not_alive(tmp_path: Path):
    wallpaper_path = tmp_path / "something"
    location = Location(path=wallpaper_path)
    assert location.is_alive is False
