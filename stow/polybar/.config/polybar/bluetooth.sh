#!/bin/sh
# usage: bluetooth.sh [toggle]   icon for the bar: grey = off, plain = on, blue = connected
on() { bluetoothctl show | grep -q 'Powered: yes'; }
if [ "$1" = toggle ]; then
    if on; then bluetoothctl power off; else bluetoothctl power on; fi
    exit
fi
colour() { sed -n "s/^$1 = //p" "$HOME/.config/polybar/colors.ini"; }
show() { printf '%%{F%s}%s%%{F-}\n' "$(colour "$1")" "$2"; }
on || { show overlay 󰂲; exit 0; }
if bluetoothctl devices Connected | grep -q .; then show blue 󰂱; else show text 󰂯; fi
