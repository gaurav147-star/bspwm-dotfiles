#!/bin/sh
# usage: bluetooth.sh [toggle]   icon for the bar; exit status 1 means Bluetooth is off
on() { bluetoothctl show | grep -q 'Powered: yes'; }
if [ "$1" = toggle ]; then
    if on; then bluetoothctl power off; else bluetoothctl power on; fi
    exit
fi
on || { echo 󰂲; exit 1; }
if bluetoothctl devices Connected | grep -q .; then echo 󰂱; else echo 󰂯; fi
