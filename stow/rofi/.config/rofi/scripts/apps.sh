#!/bin/sh
# Spotlight launcher. All = apps + open windows; Ctrl+Tab switches to Windows or Files.
exec rofi -show "${1:-combi}" -modes combi,window,recursivebrowser -combi-modes drun,window \
  -theme "$HOME/.config/rofi/launchers/spotlight.rasi" -show-icons -icon-theme Papirus-Dark \
  -display-combi All -display-window Windows -display-drun Apps -display-recursivebrowser Files \
  -drun-display-format "{name}" -window-format "{c}  {t}" -combi-display-format "{text}" \
  -recursivebrowser-directory "$HOME"
