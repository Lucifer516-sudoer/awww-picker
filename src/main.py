import flet as ft

from awww_picker.ui.theme_config import DEFAULT_COLOR_SCHEME


def main(page: ft.Page):
    page.theme = ft.Theme(color_scheme=DEFAULT_COLOR_SCHEME)
    page.title = "Awww Picker"
    page.appbar = ft.AppBar(
        title="✨️ Awww Picker",
        key="app-bar",
    )


if __name__ == "__main__":
    ft.run(main)  # type: ignore
