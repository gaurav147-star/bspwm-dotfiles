#!/bin/sh
# showcase mode uses its own throwaway history
flag="$XDG_RUNTIME_DIR/showcase"
[ -e "$flag" ] && export CM_DIR="$(cat "$flag")/clip"

if [ "$1" = clear ]; then
    a=$(printf 'No\nYes\n' | rofi -dmenu -i -no-custom -p 'Clear clipboard history?')
    [ "$a" = Yes ] && clipdel -d '.*' && notify-send Clipboard 'History cleared'
    exit 0
fi
CM_LAUNCHER=rofi exec clipmenu -i -p Clipboard
