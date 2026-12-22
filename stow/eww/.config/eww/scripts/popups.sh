#!/bin/bash
# data and actions for the bar popups
care=$(echo /sys/bus/platform/drivers/ideapad_acpi/*/conservation_mode)
hw() { for d in /sys/class/hwmon/hwmon*; do [ "$(cat $d/name)" = "$1" ] && cat "$d/$2" && return; done; }
case "$1" in
audio)
    sinks=$(pactl -f json list sinks | jq -c --arg def "$(pactl get-default-sink)" \
        '[.[] | {name, label: (.description | sub(" *(High Definition Audio Controller|Audio Controller)";"")), on: (.name == $def)}]')
    src=$(wpctl get-volume @DEFAULT_AUDIO_SOURCE@); out=$(wpctl get-volume @DEFAULT_AUDIO_SINK@)
    jq -nc --argjson sinks "$sinks" \
      --argjson volume "$(awk '{printf "%d", $2*100+0.5}' <<<"$out")" \
      --argjson muted "$([[ $out == *MUTED* ]] && echo true || echo false)" \
      --argjson mic "$(awk '{printf "%d", $2*100+0.5}' <<<"$src")" \
      --argjson micmuted "$([[ $src == *MUTED* ]] && echo true || echo false)" '$ARGS.named' ;;
system)
    t=$(hw k10temp temp1_input); fan=$(hw acpi_fan fan1_input)
    jq -nc --arg temp "$((${t:-0} / 1000))°C" --arg fan "${fan:-?} rpm" \
      --arg gpu "$(timeout 2 nvidia-smi --query-gpu=utilization.gpu,temperature.gpu --format=csv,noheader,nounits | awk -F', ' '{print $1"% · "$2"°C"}')" '$ARGS.named' ;;
battery)
    d=/sys/class/power_supply/BAT1
    left=$(upower -i "$(upower -e | grep -m1 BAT)" | awk -F': +' '/time to/{print $2}')
    jq -nc --argjson level "$(cat $d/capacity)" --arg state "$(cat $d/status)" --arg left "$left" \
      --arg profile "$(powerprofilesctl get)" \
      --argjson care "$([ "$(cat $care 2>/dev/null)" = 1 ] && echo true || echo false)" \
      --argjson awake "$([ -e "$XDG_RUNTIME_DIR/caffeine" ] && echo true || echo false)" '$ARGS.named' ;;
sink)    pactl set-default-sink "$2" ;;
mic)     wpctl set-volume @DEFAULT_AUDIO_SOURCE@ "${2%.*}%" ;;
micmute) wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle ;;
care)
    if [ -w "$care" ]; then v=$((1 - $(cat "$care"))); echo $v > "$care"
    else notify-send "Battery care" "Needs a one-time setup: see docs/CONFIGURATION.md"; fi ;;
awake)
    f="$XDG_RUNTIME_DIR/caffeine"
    if [ -e "$f" ]; then rm "$f"; xset s 300 +dpms; p=false; else touch "$f"; xset s off -dpms; p=true; fi
    xfconf-query -c xfce4-power-manager -p /xfce4-power-manager/presentation-mode -n -t bool -s $p ;;
esac
