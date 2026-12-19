"""Cópia segura de atalhos, sem executar o aplicativo selecionado."""
from dataclasses import dataclass
from pathlib import Path
import os
import shutil

from gi.repository import Gio, GLib


@dataclass(frozen=True)
class CopyResult:
    path: Path
    trusted: bool


def desktop_directory():
    path = GLib.get_user_special_dir(GLib.UserDirectory.DIRECTORY_DESKTOP)
    if not path:
        raise RuntimeError("A pasta Área de Trabalho não está configurada.")
    return Path(path)


def copy_shortcut(source, destination_dir=None):
    source = Path(source)
    if source.suffix != ".desktop" or not source.is_file():
        raise ValueError("Arquivo de atalho inválido.")
    directory = Path(destination_dir) if destination_dir is not None else desktop_directory()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / source.name
    # Criação exclusiva evita sobrescrita, inclusive de links simbólicos.
    with source.open("rb") as original:
        with target.open("xb") as copy:
            try:
                shutil.copyfileobj(original, copy)
                copy.flush()
                os.fchmod(copy.fileno(), 0o755)
            except BaseException:
                target.unlink(missing_ok=True)
                raise
    try:
        trusted = Gio.File.new_for_path(str(target)).set_attribute_string(
            "metadata::trusted", "true", Gio.FileQueryInfoFlags.NONE, None)
    except GLib.Error:
        trusted = False
    return CopyResult(target, bool(trusted))
