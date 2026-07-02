import subprocess as sr
from pathlib import Path
from typing import List

from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, Input, Label, ListItem, ListView, Log

# ==========================================
# Your Core Logic (Fixed & Preserved)
# ==========================================


def change_wallpaper(file_path: Path) -> bool:
    if not file_path.exists() or not file_path.is_file():
        return False
    result = sr.run(
        "caelestia wallpaper -f".split(" ") + [str(file_path)],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        return True
    return False


class FolderNotFoundError(Exception):
    """Raised when the given path is not a valid directory"""

    pass


def load_all_wallpapers(dir_path: str) -> List[Path]:
    dir_path_obj: Path = Path(dir_path.strip()).expanduser().resolve()
    if not dir_path_obj.exists() or not dir_path_obj.is_dir():
        raise FolderNotFoundError(f"{str(dir_path_obj)} is not a valid directory path")

    return [
        each
        for each in dir_path_obj.iterdir()
        if each.is_file() and each.suffix.lower() in [".png", ".jpg", ".jpeg", ".webp"]
    ]


def clean_name(path: Path) -> str:
    """Helper to convert a single path into an unslugged name"""
    return path.stem.replace("-", " ").replace("_", " ").strip().title()


# ==========================================
# Textual UI Application
# ==========================================


class WallpaperItem(ListItem):
    """A custom list item that bundles the raw file path with the UI widget."""

    def __init__(self, display_name: str, file_path: Path) -> None:
        super().__init__()
        self.file_path = file_path
        self.display_name = display_name

    def compose(self) -> ComposeResult:
        yield Label(f"🖼️  {self.display_name}")


class WallpaperApp(App):
    """The main Textual UI Layout with Real-time Search."""

    TITLE = "Caelestia Wallpaper Picker"

    # Pressing '/' focuses the search bar instantly
    BINDINGS = [
        ("q", "quit", "Quit Application"),
        ("/", "focus_search", "Search"),
    ]

    def __init__(self, wallpaper_dir: str):
        super().__init__()
        self.wallpaper_dir = wallpaper_dir
        self.wallpapers = load_all_wallpapers(self.wallpaper_dir)

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header(show_clock=True)

        # 1. Added a search input box at the top
        yield Input(
            placeholder="🔍 Type to search wallpapers... (Press '/' to focus)",
            id="search-box",
        )

        yield Label(
            "Select a wallpaper and press [Enter] or Click to apply:", id="instruction"
        )

        # 2. Build the list view
        items = [WallpaperItem(clean_name(path), path) for path in self.wallpapers]
        yield ListView(*items, id="wallpaper-list")

        yield Log(id="status-log")
        yield Footer()

    def on_ready(self) -> None:
        """Runs once when the UI starts up."""
        logger = self.query_one("#status-log", Log)
        logger.write_line(
            f"Loaded {len(self.wallpapers)} wallpapers from {self.wallpaper_dir}"
        )
        # Automatically focus the search bar when the app opens
        self.query_one("#search-box").focus()

    def action_focus_search(self) -> None:
        """Action triggered when pressing the '/' key."""
        self.query_one("#search-box").focus()

    def on_input_changed(self, event: Input.Changed) -> None:
        """Triggered automatically whenever you type into the search box."""
        search_term = event.value.lower().strip()
        list_view = self.query_one("#wallpaper-list", ListView)

        # Clear the current UI list entirely
        list_view.clear()

        # Filter and rebuild the list based on your search query
        for path in self.wallpapers:
            human_name = clean_name(path)
            if search_term in human_name.lower():
                list_view.append(WallpaperItem(human_name, path))

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        """Triggered when an item in ListView is clicked or Enter is pressed."""
        selected_item: WallpaperItem = event.item
        logger = self.query_one("#status-log", Log)

        logger.write_line(f"Applying: {selected_item.display_name}...")

        success = change_wallpaper(selected_item.file_path)

        # if success:
        #     logger.write_line(
        #         f"✅ Success! Wallpaper set to {selected_item.file_path.name}"
        #     )
        # else:
        #     logger.write_line(
        #         f"❌ Failed to set wallpaper for {selected_item.file_path.name}"
        #     )


def main():
    TARGET_DIR = "/home/lucifer/Pictures/wallpapers/"

    app = WallpaperApp(TARGET_DIR)
    app.run()


if __name__ == "__main__":
    main()
