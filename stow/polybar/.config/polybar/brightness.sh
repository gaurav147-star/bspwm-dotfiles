#!/bin/sh
# usage: brightness.sh up|down   (the bar shows the level with its own backlight module)
case "$1" in
up)   exec brightnessctl -q -c backlight set 5%+ ;;
down) [ "$(brightnessctl -c backlight -m | awk -F, 'NR==1{print $4+0}')" -gt 5 ] && exec brightnessctl -q -c backlight set 5%- ;;
esac
