#!/bin/sh
# usage: launch.sh grid|spotlight|panel
dir=${0%/*}
modes=drun
[ "$1" = panel ] && modes=drun,run,window,filebrowser
exec rofi -show drun -modes "$modes" -theme "$dir/$1.rasi" -show-icons -icon-theme Papirus-Dark \
  -drun-display-format "{name}" -display-drun Apps -display-run Run -display-window Windows -display-filebrowser Files
