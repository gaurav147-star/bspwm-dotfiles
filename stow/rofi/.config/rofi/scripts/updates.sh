#!/bin/sh
# list pending package updates; the first row runs the upgrade in a terminal
list=$(checkupdates 2>/dev/null)
[ -n "$list" ] || { notify-send Updates "Everything is up to date"; exit 0; }
i=$(printf '󰚰  Update now\n%s\n' "$list" | rofi -dmenu -i -no-custom -format i -p Updates -theme-str 'window { width: 620px; } listview { lines: 12; }')
[ "$i" = 0 ] && exec kitty --class barpop -e sh -c 'sudo pacman -Syu; printf "\nPress Enter to close "; read _'
