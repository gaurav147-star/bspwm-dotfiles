#!/bin/sh
# Theme the LightDM login screen with Catppuccin. Run: sudo scripts/greeter.sh
set -e
[ -n "$SUDO_USER" ] || { echo "run with sudo"; exit 1; }
home=$(getent passwd "$SUDO_USER" | cut -d: -f6)
gtk=catppuccin-mocha-mauve-standard+default
cp -r "$home/.local/share/themes/$gtk" /usr/share/themes/
cp -r "$home/.icons/Bibata-Modern-Ice" /usr/share/icons/
cp "$home/Pictures/Wallpapers/catppuccin/catppuccin-dark.png" /usr/share/pixmaps/catppuccin-mocha.png
f=/etc/lightdm/slick-greeter.conf
cp "$f" "$f.bak"
sed -i "s|^background=.*|background=/usr/share/pixmaps/catppuccin-mocha.png|
s|^theme-name=.*|theme-name=$gtk|
s|^icon-theme-name=.*|icon-theme-name=Papirus-Dark|
s|^cursor-theme-name=.*|cursor-theme-name=Bibata-Modern-Ice|
s|^background-color=.*|background-color=#1e1e2e|
s|^draw-grid=.*|draw-grid=false|" "$f"
