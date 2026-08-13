from pathlib import Path

from api.custom_types import Location


def test_location_is_alive(tmp_path: Path):
    wallpaper_path = tmp_path / "something"
    wallpaper_path.touch(exist_ok=True)
    location = Location(path=wallpaper_path)
    assert location.is_alive is True
