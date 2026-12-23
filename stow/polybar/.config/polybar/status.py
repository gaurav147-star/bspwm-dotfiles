#!/usr/bin/env python3
"""Bar pills that only appear when there is something to show.  usage: status.py media|status"""
import os, re, subprocess, sys, time
from pathlib import Path

HOME = Path.home(); RUN = Path(os.environ.get("XDG_RUNTIME_DIR", "/tmp"))

def out(*c, timeout=5):
    try: return subprocess.run(c, capture_output=True, text=True, timeout=timeout).stdout.strip()
    except (OSError, subprocess.TimeoutExpired): return ""

def colours():
    try: return dict(re.findall(r"(?m)^(\w+) = (#\w+)", (HOME / ".config/polybar/colors.ini").read_text()))
    except OSError: return {}

def act(cmds, text):
    for button, cmd in cmds: text = f"%{{A{button}:{cmd}:}}{text}%{{A}}"
    return text

def pill(body, c):
    if not body: return ""
    if os.environ.get("BAR_PLAIN"): return f" {body} "   # designs without pills
    s = c.get("surface0", "#313244")
    return f"%{{T2}}%{{F{s}}}\ue0b6%{{F-}}%{{T-}}%{{B{s}}} {body} %{{B-}}%{{T2}}%{{F{s}}}\ue0b4%{{F-}}%{{T-}}"

FRAMES = ("▂▅▃", "▅▃▇", "▃▇▅", "▇▂▄")   # little equaliser, moves only while playing
track, asked, frame, playing = [], 0, 0, False

def media(c):
    global track, asked, frame, playing
    playing = False
    if (RUN / "showcase").exists(): return ""          # never put a track title in a recording
    if time.time() - asked >= 1.5:                     # animation frames reuse the last answer
        asked = time.time()
        track = out("playerctl", "metadata", "--format", "{{status}}\t{{artist}}\t{{title}}").split("\t")
    info = track
    if len(info) != 3 or info[0] not in ("Playing", "Paused"): return ""
    name = " - ".join(x for x in info[1:] if x)
    name = name.replace("%{", "% {").replace("\n", " ")   # a title must not become a bar command
    name = name[:32] + "…" if len(name) > 33 else name
    playing = info[0] == "Playing"
    frame += 1
    icon = FRAMES[frame % len(FRAMES)] if playing else "󰏤"
    body = act([(1, "playerctl play-pause"), (4, "playerctl next"), (5, "playerctl previous")],
               f"%{{F{c.get('accent', '#cba6f7')}}}" + (icon if playing else f"%{{T3}}{icon}%{{T-}}") + f"%{{F-}} {name or 'Media'}")
    return "  " + pill(body, c)

updates, checked = 0, 0

def status(c):
    global updates, checked
    if time.time() - checked > 3600:
        checked = time.time(); updates = len(out("checkupdates", timeout=60).splitlines())
    col = lambda n, i: f"%{{F{c.get(n, '#cdd6f4')}}}%{{T3}}{i}%{{T-}}%{{F-}}"
    parts = []
    if "MUTED" in out("wpctl", "get-volume", "@DEFAULT_AUDIO_SOURCE@"):
        parts.append(act([(1, "wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle")], col("red", "󰍭")))
    if out("dunstctl", "is-paused") == "true":
        parts.append(act([(1, "dunstctl set-paused false")], col("yellow", "󰂛")))
    if (RUN / "caffeine").exists():
        parts.append(act([(1, "~/.config/eww/scripts/popups.sh awake")], col("teal", "󰅶")))
    if updates:
        parts.append(act([(1, "~/.config/rofi/scripts/updates.sh")], col("yellow" if updates >= 50 else "blue", "󰚰") + f" {updates}"))
    body = "  ".join(parts)
    return pill(body, c) + "  " if body else ""

if __name__ == "__main__":
    fn = media if sys.argv[1:] == ["media"] else status
    last = None
    while True:
        line = fn(colours())
        try:
            if line != last: print(line, flush=True); last = line
            elif os.getppid() == 1: break
        except BrokenPipeError: break
        time.sleep(0.4 if fn is media and playing else 1.5)
