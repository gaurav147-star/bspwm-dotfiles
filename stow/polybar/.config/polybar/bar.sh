#!/bin/sh
# usage: bar.sh [islands|minimal|powerline|notch|candy|meters|classic]   (no argument opens a menu)
dir="$HOME/.config/polybar"
name=$1
[ -n "$name" ] || name=$(printf '%s\n' islands minimal powerline notch candy meters classic |
    rofi -dmenu -i -no-custom -p Bar -theme-str 'window { width: 320px; } listview { lines: 7; }')
[ -n "$name" ] && [ -f "$dir/designs/$name.ini" ] || exit 0
ln -sfn "designs/$name.ini" "$dir/current.ini"
exec bspc wm -r    # bspwmrc restarts the bars
