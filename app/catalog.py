"""Application discovery and search."""
from dataclasses import dataclass
from pathlib import Path
import unicodedata

from gi.repository import Gio, GLib


@dataclass(frozen=True)
class Application:
    name: str
    path: Path
    description: str
    keywords: str
    icon: object

    @property
    def searchable(self):
        text = normalize(" ".join((self.name, self.path.name,
                                   self.description, self.keywords)))
        if "visual studio code" in text or self.path.name in {"code.desktop", "code_code.desktop"}:
            text += " vs code vscode"
        return text


def normalize(value):
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold())
                   if not unicodedata.combining(c))


def search(applications, query):
    terms = normalize(query).split()
    return [app for app in applications
            if all(term in app.searchable for term in terms)]


def discover():
    """Find visible applications, including Snap and Flatpak entries."""
    entries = list(Gio.AppInfo.get_all())
    directories = [
        Path("/usr/share/applications"),
        Path(GLib.get_user_data_dir()) / "applications",
        Path("/var/lib/snapd/desktop/applications"),
        Path("/var/lib/flatpak/exports/share/applications"),
        Path.home() / ".local/share/flatpak/exports/share/applications",
    ]
    # GIO may already include entries from additional XDG directories.
    known = {entry.get_id() for entry in entries}
    for directory in directories:
        for path in sorted(directory.glob("*.desktop")):
            if path.name in known:
                continue
            try:
                entry = Gio.DesktopAppInfo.new_from_filename(str(path))
                if entry:
                    entries.append(entry)
                    known.add(path.name)
            except (GLib.Error, TypeError):
                continue

    apps = []
    seen = set()
    for entry in entries:
        if not isinstance(entry, Gio.DesktopAppInfo):
            continue
        filename = entry.get_filename()
        if not filename or not entry.should_show() or filename in seen:
            continue
        seen.add(filename)
        apps.append(Application(
            entry.get_display_name(), Path(filename),
            entry.get_description() or "",
            " ".join([entry.get_executable() or "", *(entry.get_keywords() or [])]),
            entry.get_icon(),
        ))
    return sorted(apps, key=lambda app: normalize(app.name))
