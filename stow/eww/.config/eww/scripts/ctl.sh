#!/bin/bash
# Data and actions for the Eww dashboard
SINK=@DEFAULT_AUDIO_SINK@
case "$1" in
status)
    ssid_override= track_override=
    [ -e "$XDG_RUNTIME_DIR/showcase" ] && ssid_override="Wi-Fi" track_override="Showcase"
    vol=$(wpctl get-volume $SINK)
    jq -nc \
      --argjson volume "$(awk '{printf "%d", $2*100+0.5}' <<<"$vol")" \
      --argjson muted "$([[ $vol == *MUTED* ]] && echo true || echo false)" \
      --argjson bright "$(brightnessctl -c backlight -m | awk -F, 'NR==1{print $4+0}')" \
      --argjson wifi "$([ "$(nmcli radio wifi)" = enabled ] && echo true || echo false)" \
      --arg ssid "${ssid_override:-$(nmcli -t -f active,ssid dev wifi list --rescan no | sed -n 's/^yes://p' | head -1)}" \
      --argjson bt "$(timeout 1 bluetoothctl show | grep -q 'Powered: yes' && echo true || echo false)" \
      --argjson dnd "$(dunstctl is-paused)" \
      --argjson comp "$(pgrep -x picom >/dev/null && echo true || echo false)" \
      --arg profile "$(powerprofilesctl get)" \
      --arg gpu "$(timeout 2 nvidia-smi --query-gpu=utilization.gpu,temperature.gpu --format=csv,noheader,nounits | awk -F', ' '{print $1"% · "$2"°C"}')" \
      --arg track "${track_override:-$(playerctl metadata --format '{{artist}} - {{title}}' 2>/dev/null)}" \
      --arg uptime "$(uptime -p)" \
      '$ARGS.named' ;;
volume)  wpctl set-volume -l 1 $SINK "${2%.*}%" ;;
mute)    wpctl set-mute $SINK toggle ;;
bright)  v=${2%.*}; (( v < 5 )) && v=5; brightnessctl -q -c backlight set "$v%" ;;
wifi)    [ "$(nmcli radio wifi)" = enabled ] && nmcli radio wifi off || nmcli radio wifi on ;;
bt)      bluetoothctl show | grep -q 'Powered: yes' && bluetoothctl power off || bluetoothctl power on ;;
dnd)     dunstctl set-paused toggle ;;
comp)    pkill -x picom || { setsid -f picom >/dev/null 2>&1; } ;;
profile) powerprofilesctl set "$2" ;;
esac
