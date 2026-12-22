#!/bin/sh
menu() { rofi -dmenu -i -no-custom -p "$1" -theme-str 'window { width: 320px; } listview { lines: '"$2"'; }'; }
choice=$(printf '%s\n' Lock Suspend 'Log out' Reboot 'Shut down' | menu Power 5)
[ -n "$choice" ] || exit 0
case "$choice" in
    Lock) exec ~/.local/bin/lock ;;
    Suspend) exec systemctl suspend ;;
esac
# "No" is preselected so a double Enter does nothing
[ "$(printf 'No\nYes\n' | menu "$choice?" 2)" = Yes ] || exit 0
case "$choice" in
    'Log out') bspc quit ;;
    Reboot) systemctl reboot ;;
    'Shut down') systemctl poweroff ;;
esac
