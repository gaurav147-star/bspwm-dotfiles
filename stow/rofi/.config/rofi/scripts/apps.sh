#!/bin/sh
# Spotlight launcher. All = apps + open windows; Ctrl+Tab switches to Windows or Files.
# showcase mode: no window list (titles) and a demo folder instead of $HOME
modes=combi,window,recursivebrowser; combined=drun,window; files=$HOME
flag="$XDG_RUNTIME_DIR/showcase"
[ -e "$flag" ] && { modes=combi,recursivebrowser; combined=drun; files="$(cat "$flag")/files"; }
exec rofi -show "${1:-combi}" -modes $modes -combi-modes $combined \
  -theme "$HOME/.config/rofi/launchers/spotlight.rasi" -show-icons -icon-theme Papirus-Dark \
  -display-combi All -display-window Windows -display-drun Apps -display-recursivebrowser Files \
  -drun-display-format "{name}" -window-format "{c}  {t}" -combi-display-format "{text}" \
  -recursivebrowser-directory "$files"
