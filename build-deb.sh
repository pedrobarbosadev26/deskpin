#!/bin/sh
set -eu
umask 022

if [ "$#" -ne 1 ] || ! printf '%s\0' "$1" | grep -zEq '^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$'; then
    printf '%s\n' 'Usage: ./build-deb.sh MAJOR.MINOR.PATCH' >&2
    exit 2
fi

version=$1
cd -- "$(dirname -- "$0")"
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
chmod 755 "$stage"
app_dir="$stage/usr/lib/deskpin"
mkdir -p "$stage/DEBIAN" "$app_dir/app" "$app_dir/assets" \
    "$stage/usr/bin" "$stage/usr/share/applications" \
    "$stage/usr/share/icons/hicolor/scalable/apps" dist

install -m 644 main.py "$app_dir/main.py"
install -m 644 app/*.py "$app_dir/app/"
install -m 644 assets/deskpin.svg "$app_dir/assets/deskpin.svg"
install -m 644 assets/deskpin.svg "$stage/usr/share/icons/hicolor/scalable/apps/deskpin.svg"

cat > "$stage/usr/bin/deskpin" <<'LAUNCHER'
#!/bin/sh
exec /usr/bin/python3 -B /usr/lib/deskpin/main.py "$@"
LAUNCHER
chmod 755 "$stage/usr/bin/deskpin"

cat > "$stage/usr/share/applications/deskpin.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=DeskPin
Comment=Create desktop shortcuts for your applications
Exec=/usr/bin/deskpin
Icon=deskpin
Terminal=false
Categories=Utility;
DESKTOP

cat > "$stage/DEBIAN/control" <<CONTROL
Package: deskpin
Version: $version
Section: utils
Priority: optional
Architecture: all
Maintainer: DeskPin Maintainers <pedrobarbosadev26@users.noreply.github.com>
Depends: python3, python3-gi, gir1.2-gtk-3.0
Homepage: https://github.com/pedrobarbosadev26/deskpin
Description: Create desktop shortcuts for installed applications
 Search installed applications and copy their launchers to the desktop
 without overwriting existing shortcuts.
CONTROL

dpkg-deb --root-owner-group --build "$stage" "dist/deskpin_${version}_all.deb"
