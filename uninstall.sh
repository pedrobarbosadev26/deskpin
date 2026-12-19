#!/bin/sh
set -eu

applications="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
rm -f -- "$applications/deskpin.desktop" \
    "$applications/desktop-shortcut-manager-local.desktop"
printf '%s\n' 'DeskPin is no longer registered in the application menu.'
