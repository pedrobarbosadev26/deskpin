#!/usr/bin/python3
"""Ponto de entrada do Desktop Shortcut Manager."""
import sys

try:
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk
except (ImportError, ValueError):
    sys.exit("Instale as dependências: sudo apt install python3-gi gir1.2-gtk-3.0")

from app.window import ShortcutWindow


def main():
    window = ShortcutWindow()
    window.connect("destroy", Gtk.main_quit)
    window.show_all()
    Gtk.main()


if __name__ == "__main__":
    main()
