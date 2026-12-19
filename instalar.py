#!/usr/bin/python3
"""Registra o inicializador no menu do Ubuntu, sem sudo."""
import os
from pathlib import Path
import sys

try:
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import GLib
except (ImportError, ValueError):
    sys.exit("Instale as dependências: sudo apt install python3-gi gir1.2-gtk-3.0")

root = Path(__file__).resolve().parent
app_dir = Path(GLib.get_user_data_dir()) / "applications"
app_dir.mkdir(parents=True, exist_ok=True)
launcher = app_dir / "desktop-shortcut-manager-local.desktop"
key = GLib.KeyFile()
group = "Desktop Entry"
key.set_string(group, "Type", "Application")
key.set_string(group, "Name", "Desktop Shortcut Manager")
key.set_string(group, "Comment", "Crie atalhos na área de trabalho")
# Exec segue a sintaxe de Desktop Entry, não é interpretado por um shell.
def exec_arg(value):
    escaped = str(value).replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`").replace("%", "%%")
    return '"' + escaped + '"'
key.set_string(group, "Exec", "/usr/bin/python3 " + exec_arg(root / "main.py"))
key.set_string(group, "Icon", "application-x-executable")
key.set_boolean(group, "Terminal", False)
key.set_string(group, "Categories", "Utility;")
key.save_to_file(str(launcher))
print(f"Pronto! Pesquise Desktop Shortcut Manager no menu de aplicativos.\n{launcher}")
