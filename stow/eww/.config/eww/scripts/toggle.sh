#!/bin/bash
# Open or close the dashboard on the focused monitor
command -v eww >/dev/null || { notify-send "Dashboard" "Eww is not installed yet: yay -S eww"; exit 1; }
if eww active-windows | grep -q dashboard; then
    eww close dashboard
else
    eww update confirm=""
    eww open dashboard --screen "$(bspc query -M -m focused --names)"
fi
