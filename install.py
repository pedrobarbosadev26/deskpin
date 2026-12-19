#!/usr/bin/python3
"""Register DeskPin in the Ubuntu application menu for the current user."""
from pathlib import Path
import sys

try:
    from gi.repository import GLib
except ImportError:
    sys.exit("Install the dependencies: sudo apt install python3-gi gir1.2-gtk-3.0")

from app.branding import APP_NAME, ICON_PATH


def exec_arg(value):
    """Quote an argument for the Desktop Entry Exec field."""
    escaped = str(value).replace("\\", "\\\\").replace('"', '\\"')
    escaped = escaped.replace("$", "\\$").replace("`", "\\`").replace("%", "%%")
    return f'"{escaped}"'


def main():
    root = Path(__file__).resolve().parent
    applications = Path(GLib.get_user_data_dir()) / "applications"
    applications.mkdir(parents=True, exist_ok=True)
    launcher = applications / "deskpin.desktop"

    key = GLib.KeyFile()
    group = "Desktop Entry"
    key.set_string(group, "Type", "Application")
    key.set_string(group, "Name", APP_NAME)
    key.set_string(group, "Comment", "Create desktop shortcuts for your applications")
    key.set_string(group, "Exec", "/usr/bin/python3 " + exec_arg(root / "main.py"))
    key.set_string(group, "Icon", str(ICON_PATH))
    key.set_boolean(group, "Terminal", False)
    key.set_string_list(group, "Categories", ["Utility"])
    key.save_to_file(str(launcher))

    (applications / "desktop-shortcut-manager-local.desktop").unlink(missing_ok=True)
    print(f"Find {APP_NAME} in the application menu.\n{launcher}")


if __name__ == "__main__":
    main()
