#!/bin/sh
# usage: popup.sh audio|bright|system|battery|calendar|close   (opens under the clicked bar)
all="audio bright system battery calendar"
open=$(eww active-windows 2>/dev/null | cut -d: -f1)
for w in $all dashboard; do
    echo "$open" | grep -qx "$w" && eww close "$w"
done
[ "$1" = close ] || echo "$open" | grep -qx "$1" && exit 0
mon=${MONITOR:-$(bspc query -M -m focused --names)}
eww open "$1" --screen "$mon"
