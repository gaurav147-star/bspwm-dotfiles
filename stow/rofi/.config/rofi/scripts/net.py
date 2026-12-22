#!/usr/bin/env python3
"""Wi-Fi and Bluetooth menus.  usage: net.py wifi|bluetooth"""
import re, subprocess, sys, time

def out(*c, **kw):
    try: return subprocess.run(c, capture_output=True, text=True, timeout=kw.pop("timeout", 40), **kw)
    except (OSError, subprocess.TimeoutExpired): return subprocess.CompletedProcess(c, 1, "", "timed out")

def note(title, text): out("notify-send", title, text)

def rofi(prompt, rows, extra=()):
    r = out("rofi", "-dmenu", "-i", "-p", prompt, *extra, input="\n".join(rows), timeout=None)
    return r.stdout.rstrip("\n") if r.returncode == 0 else None

def pick(prompt, items):
    """items: list of (text, action)"""
    i = rofi(prompt, [t for t, _ in items], ["-no-custom", "-format", "i", "-theme-str",
             f"window {{ width: 460px; }} listview {{ lines: {min(len(items), 12)}; }}"])
    if i and i.isdigit(): items[int(i)][1]()

def saved(): return out("nmcli", "-g", "NAME", "connection", "show").stdout.splitlines()

def join(ssid, secure):
    known = ssid in saved()
    if known:
        r = out("nmcli", "connection", "up", "id", ssid)
    elif secure:
        pw = rofi("Password", [], ["-password", "-theme-str", "window { width: 460px; } listview { lines: 0; }"])
        if not pw: return
        # typed on stdin, so the password never appears in the process list
        r = out("nmcli", "--ask", "device", "wifi", "connect", ssid, input=pw + "\n")
    else:
        r = out("nmcli", "device", "wifi", "connect", ssid)
    if r.returncode == 0: note("Wi-Fi", f"Connected to {ssid}")
    else:
        if not known: out("nmcli", "connection", "delete", "id", ssid)   # no half-made profile
        note("Wi-Fi", f"Could not connect to {ssid}")

def wifi(rescan="no"):
    on = out("nmcli", "radio", "wifi").stdout.strip() == "enabled"
    items = [("󰖪  Turn Wi-Fi off" if on else "󰖩  Turn Wi-Fi on",
              lambda: out("nmcli", "radio", "wifi", "off" if on else "on"))]
    if on:
        items.append(("󰑐  Rescan", lambda: wifi("yes")))
        seen = {}
        for l in out("nmcli", "-t", "-f", "IN-USE,SIGNAL,SECURITY,SSID", "device", "wifi", "list", "--rescan", rescan).stdout.splitlines():
            f = [x.replace("\\:", ":") for x in re.split(r"(?<!\\):", l, maxsplit=3)]
            if len(f) == 4 and f[3] and (f[3] not in seen or f[0] == "*"): seen[f[3]] = f
        for ssid, (use, sig, sec, _) in sorted(seen.items(), key=lambda kv: (kv[1][0] != "*", -int(kv[1][1] or 0))):
            bars = "󰤯󰤟󰤢󰤥󰤨"[min(int(sig or 0) // 20, 4)]
            label = f"{bars}  {ssid}  {'󰌾' if sec else ''}{'   connected, click to disconnect' if use == '*' else ''}"
            act = (lambda s=ssid: out("nmcli", "connection", "down", "id", s)) if use == "*" else (lambda s=ssid, x=sec: join(s, x))
            items.append((label, act))
    items.append(("󰒓  Edit connections", lambda: subprocess.Popen(["nm-connection-editor"], start_new_session=True)))
    pick("Wi-Fi", items)

def bt(*a, **kw): return out("bluetoothctl", *a, **kw)
def devices(*f): return dict(l.split(" ", 2)[1:] for l in bt("devices", *f).stdout.splitlines() if l.startswith("Device "))

def act(mac, name, what):
    note("Bluetooth", f"{what.capitalize()}ing {name}…")
    if what == "pair":
        ok = bt("pair", mac).returncode == 0 and bt("trust", mac).returncode == 0 and bt("connect", mac).returncode == 0
    else: ok = bt(what, mac).returncode == 0
    note("Bluetooth", f"{name}: {what}ed" if ok else f"Could not {what} {name}")

def scan():
    note("Bluetooth", "Scanning for 10 seconds…")
    bt("--timeout", "10", "scan", "on"); bluetooth(found=True)

def bluetooth(found=False):
    on = "Powered: yes" in bt("show").stdout
    items = [("󰂲  Turn Bluetooth off" if on else "󰂯  Turn Bluetooth on", lambda: bt("power", "off" if on else "on"))]
    if on:
        items.append(("󰑐  Scan for new devices", scan))
        paired, linked = devices("Paired"), devices("Connected")
        for mac, name in paired.items():
            c = mac in linked
            items.append((f"{'󰂱' if c else '󰂯'}  {name}{'   connected, click to disconnect' if c else ''}",
                          lambda m=mac, n=name, c=c: act(m, n, "disconnect" if c else "connect")))
        if found:
            for mac, name in devices().items():
                if mac not in paired and name.replace("-", ":") != mac:
                    items.append((f"󰐕  {name}   new, click to pair", lambda m=mac, n=name: act(m, n, "pair")))
    items.append(("󰒓  Open Blueman", lambda: subprocess.Popen(["blueman-manager"], start_new_session=True)))
    pick("Bluetooth", items)

if __name__ == "__main__":
    bluetooth() if sys.argv[1:] == ["bluetooth"] else wifi()
