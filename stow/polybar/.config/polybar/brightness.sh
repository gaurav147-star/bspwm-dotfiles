#!/bin/bash
# usage: brightness.sh [up|down]   no argument: print the level whenever it changes (for the bar)
case "$1" in
up)   exec brightnessctl -q -c backlight set 5%+ ;;
down) [ "$(brightnessctl -c backlight -m | awk -F, 'NR==1{print $4+0}')" -gt 5 ] && exec brightnessctl -q -c backlight set 5%-; exit 0 ;;
esac
d=$(echo /sys/class/backlight/* | cut -d' ' -f1); max=$(<"$d/max_brightness"); last=
exec {wait}<> <(:)          # a sleep that starts no processes
while :; do
    v=$(<"$d/brightness")
    [ "$v" != "$last" ] && { last=$v; echo "󰃠 $(( (v * 100 + max / 2) / max ))%" || exit; }
    read -rt 0.25 -u "$wait"
done
