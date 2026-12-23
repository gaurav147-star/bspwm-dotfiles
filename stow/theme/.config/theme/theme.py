#!/usr/bin/env python3
"""Theme and wallpaper switcher.  theme.py [menu | wallpaper | apply NAME]
"apply auto" takes the colours from the wallpaper and follows it when you change it.
Files in templates/ are Catppuccin Mocha; other themes are made by swapping colours.
Edit a template (not the generated file) to keep a change."""
import colorsys, json, re, shutil, subprocess, sys
from pathlib import Path

HOME = Path.home(); CFG = HOME / ".config"; ME = CFG / "theme"; TPL = ME / "templates"
WALLS = HOME / "Pictures/Wallpapers"; CURRENT = HOME / ".local/share/backgrounds/current"
THEMES = HOME / ".local/share/themes"; MOCHA_GTK = THEMES / "catppuccin-mocha-mauve-standard+default"
ROLES = "base mantle crust surface0 surface1 surface2 overlay text sub accent red green yellow blue pink teal".split()
def pal(s): return dict(zip(ROLES, ("#" + c for c in s.split())))
PALETTES = {
 "catppuccin": ("Catppuccin Mocha", pal("1e1e2e 181825 11111b 313244 45475a 585b70 6c7086 cdd6f4 a6adc8 cba6f7 f38ba8 a6e3a1 f9e2af 89b4fa f5c2e7 94e2d5")),
 "gruvbox":    ("Gruvbox Dark",     pal("282828 1d2021 171919 3c3836 504945 665c54 7c6f64 ebdbb2 a89984 fe8019 fb4934 b8bb26 fabd2f 83a598 d3869b 8ec07c")),
 "nord":       ("Nord",             pal("2e3440 292e39 242933 3b4252 434c5e 4c566a 616e88 eceff4 d8dee9 88c0d0 bf616a a3be8c ebcb8b 81a1c1 b48ead 8fbcbb")),
 "tokyonight": ("Tokyo Night",      pal("1a1b26 16161e 101014 292e42 3b4261 414868 565f89 c0caf5 a9b1d6 7aa2f7 f7768e 9ece6a e0af68 7dcfff bb9af7 73daca")),
 "rosepine":   ("Rosé Pine",        pal("191724 1f1d2e 13111c 26233a 403d52 524f67 6e6a86 e0def4 908caa c4a7e7 eb6f92 31748f f6c177 9ccfd8 ebbcba 9ccfd8")),
}
# every Mocha colour that appears in a template -> role
MOCHA = {"1e1e2e":"base","181825":"mantle","11111b":"crust","313244":"surface0","393947":"surface0","282938":"surface0",
 "45475a":"surface1","585b70":"surface2","6c7086":"overlay","7f849c":"overlay","9399b2":"sub","a6adc8":"sub","bac2de":"sub",
 "cdd6f4":"text","eff1f5":"text","cba6f7":"accent","b4befe":"accent","f38ba8":"red","eba0ac":"red","fab387":"yellow",
 "f9e2af":"yellow","a6e3a1":"green","94e2d5":"teal","89dceb":"teal","74c7ec":"blue","89b4fa":"blue","f5c2e7":"pink",
 "f2cdcd":"pink","f5e0dc":"pink"}

def rgb(h): return tuple(int(h.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))

def recolor(text, p):
    text = re.sub(r"#([0-9a-fA-F]{6})", lambda m: p[MOCHA[m[1].lower()]] if m[1].lower() in MOCHA else m[0], text)
    trip = {rgb(k): rgb(p[r]) for k, r in MOCHA.items()}
    def sub(m):
        new = trip.get((int(m[2]), int(m[3]), int(m[4])))
        return f"{m[1]}{new[0]}, {new[1]}, {new[2]}" if new else m[0]
    return re.sub(r"(rgba?\()\s*(\d+),\s*(\d+),\s*(\d+)", sub, text)

def run(*cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)

def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text)

def state():
    try: return json.loads((ME / "state.json").read_text())
    except (OSError, ValueError): return {"theme": "catppuccin", "walls": {}}

def save(s): put(ME / "state.json", json.dumps(s, indent=1))

AUTO = "Auto (from wallpaper)"
PALETTES["auto"] = (AUTO, state().get("auto") or PALETTES["catppuccin"][1])   # last generated colours

def luminance(c):
    r, g, b = (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in (x / 255 for x in rgb(c)))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)

def hsl(h, s, l):
    return "#" + "".join(f"{round(v * 255):02x}" for v in colorsys.hls_to_rgb(h % 1, l, s))

def readable(h, s, l, bg, ratio):
    """Lighten until the colour stands out enough from the background."""
    while contrast(hsl(h, s, l), bg) < ratio and l < 0.95: l += 0.02
    return hsl(h, s, l)

def from_image(path):
    """A dark palette tinted by the picture. Red, green, etc. keep their meaning."""
    ppm = subprocess.run(["gm", "convert", "-", "-resize", "160x160", "-depth", "8", "ppm:-"],
                         input=Path(path).read_bytes(), capture_output=True, check=True).stdout
    head = re.match(rb"P6\s+(?:#[^\n]*\n\s*)*\d+\s+\d+\s+255\s", ppm)
    px = ppm[head.end():]
    area, vivid, total = [0.0] * 36, [0.0] * 36, 0.0
    for i in range(0, len(px) - 2, 3):
        r, g, b = (v / 255 for v in px[i:i+3])
        chroma = max(r, g, b) - min(r, g, b)
        k = int(colorsys.rgb_to_hls(r, g, b)[0] * 36) % 36
        area[k] += chroma; vivid[k] += chroma ** 3; total += chroma
    peak = lambda w: max(range(36), key=lambda k: w[k-1] + 2 * w[k] + w[(k+1) % 36]) / 36 + 1 / 72
    main, hue = peak(area), peak(vivid)                       # most common colour, most striking colour
    tint = min(1.0, total / (len(px) / 3) / 0.12)             # near 0 for black-and-white pictures
    p = {r: hsl(main, s * tint, l) for r, s, l in (
        ("base", .22, .11), ("mantle", .22, .085), ("crust", .22, .065), ("surface0", .18, .18),
        ("surface1", .16, .25), ("surface2", .14, .33), ("overlay", .12, .47))}
    bg = p["base"]
    p["text"] = readable(main, .30 * tint, .88, bg, 11)
    p["sub"] = readable(main, .18 * tint, .70, bg, 6)
    p["accent"] = readable(hue, .70 * tint, .70, bg, 6.5)
    for role, h in (("red", 350), ("yellow", 40), ("green", 110), ("teal", 172), ("blue", 217), ("pink", 318)):
        p[role] = readable(h / 360, .25 + .40 * tint, .72, bg, 6)
    return {r: p[r] for r in ROLES}

def rofi(prompt, rows, extra=()):
    r = subprocess.run(["rofi", "-dmenu", "-i", "-no-custom", "-p", prompt, *extra],
                       input="\n".join(rows), capture_output=True, text=True)
    return r.stdout.rstrip("\n") if r.returncode == 0 else ""

def set_wall(path):
    CURRENT.unlink(missing_ok=True); CURRENT.symlink_to(path)
    run("feh", "--no-fehbg", "--bg-fill", str(CURRENT))

def make_walls(name, p):
    d = WALLS / name; d.mkdir(parents=True, exist_ok=True)
    for label, a, b in (("accent", "accent", "base"), ("dark", "base", "crust"), ("blue", "blue", "crust")):
        f = d / f"{name}-{label}.png"
        if not f.exists():
            run("gm", "convert", "-size", "2560x1440", f"gradient:{p[a]}-{p[b]}", str(f))

def gtk(name, p):
    if name == "catppuccin":
        theme = MOCHA_GTK
    else:
        theme = THEMES / f"switcher-{name}"
        for part in ("gtk-3.0", "gtk-4.0"):
            shutil.copytree(MOCHA_GTK / part, theme / part, dirs_exist_ok=True)
            for css in (theme / part).rglob("*.css"):
                css.write_text(recolor(css.read_text(), p))
    shutil.copytree(theme / "gtk-4.0", CFG / "gtk-4.0", dirs_exist_ok=True)
    for f, q in ((CFG/"gtk-3.0/settings.ini", ""), (CFG/"gtk-4.0/settings.ini", ""), (HOME/".gtkrc-2.0", '"')):
        f.write_text(re.sub(r"(?m)^gtk-theme-name=.*$", f"gtk-theme-name={q}{theme.name}{q}", f.read_text()))
    run("gsettings", "set", "org.gnome.desktop.interface", "gtk-theme", theme.name)

def apply(name):
    title, p = PALETTES[name]; s = state()
    if CURRENT.exists(): s["walls"][s["theme"]] = str(CURRENT.resolve())
    if name == "auto":   # colours of whatever wallpaper is showing
        wall = CURRENT.resolve() if CURRENT.exists() else WALLS / "catppuccin/catppuccin-accent.png"
        try: p = from_image(wall)
        except (OSError, subprocess.CalledProcessError, AttributeError):
            run("notify-send", "Theme", f"Could not read colours from {wall.name}"); return
        s["auto"] = p; s["walls"]["auto"] = str(wall)
    else:
        make_walls(name, p)
    n = {k: v.lstrip("#") for k, v in p.items()}

    put(ME / "colors.sh", f'BORDER_FOCUS="{p["accent"]}"\nBORDER_NORMAL="{p["surface1"]}"\nLOCK="{n["base"]}"\n')
    put(CFG / "polybar/colors.ini", "[colors]\n" + "".join(f"{k} = {v}\n" for k, v in p.items()))
    put(CFG / "rofi/colors.rasi", "* {\n" + "".join(f"    c-{k}: {v};\n" for k, v in p.items()) + "}\n")
    put(CFG / "eww/colors.scss", f'$base: {p["base"]}; $crust: {p["crust"]}; $surface: {p["surface0"]}; $surface1: {p["surface1"]};\n'
        f'$text: {p["text"]}; $sub: {p["sub"]}; $mauve: {p["accent"]}; $red: {p["red"]};\n')
    level = lambda fg, frame: f'    background = "{p["base"]}"\n    foreground = "{p[fg]}"\n    frame_color = "{p[frame]}"\n'
    put(CFG / "dunst/dunstrc.d/50-theme.conf", "[urgency_low]\n" + level("text","accent") +
        "[urgency_normal]\n" + level("text","accent") + "[urgency_critical]\n" + level("text","red"))

    kitty = {"foreground":"text","background":"base","selection_foreground":"base","selection_background":"accent",
             "cursor":"accent","cursor_text_color":"base","url_color":"accent","active_border_color":"accent",
             "inactive_border_color":"overlay","active_tab_background":"accent","active_tab_foreground":"crust",
             "inactive_tab_background":"mantle","inactive_tab_foreground":"text","tab_bar_background":"crust"}
    ansi = "surface1 red green yellow blue pink teal sub surface2 red green yellow blue pink teal text".split()
    put(CFG / "kitty/theme.conf", "".join(f"{k} {p[v]}\n" for k, v in kitty.items())
        + "".join(f"color{i} {p[r]}\n" for i, r in enumerate(ansi)))
    put(ME / "fzf.sh", 'export FZF_DEFAULT_OPTS="--height=40% --layout=reverse --border=rounded '
        f'--color=bg:{p["base"]},bg+:{p["surface0"]},fg:{p["text"]},fg+:{p["text"]},hl:{p["red"]},hl+:{p["red"]},'
        f'info:{p["accent"]},prompt:{p["accent"]},pointer:{p["accent"]},marker:{p["green"]},spinner:{p["pink"]},header:{p["red"]}"\n')

    for src, dst in (("starship.toml", CFG/"starship.toml"), ("cava", CFG/"cava/config"),
                     ("eza.yml", CFG/"eza/theme.yml"), ("btop.theme", CFG/"btop/themes/current.theme")):
        put(dst, recolor((TPL / src).read_text(), p))
    btop = CFG / "btop/btop.conf"
    btop.write_text(re.sub(r"(?m)^color_theme = .*$", 'color_theme = "current"', btop.read_text()))
    bat = CFG / "bat/config"
    bat.write_text(re.sub(r"(?m)^--theme=.*$", f'--theme="{"Catppuccin Mocha" if name == "catppuccin" else "ansi"}"', bat.read_text()))
    gtk(name, p)

    s["theme"] = name
    if name != "auto":
        wall = Path(s["walls"].get(name) or WALLS / name / f"{name}-accent.png")
        wall = wall if wall.exists() else WALLS / name / f"{name}-accent.png"
    set_wall(wall)
    save(s)

    run("bspc", "config", "focused_border_color", p["accent"])
    run("bspc", "config", "normal_border_color", p["surface1"])
    run("bspc", "config", "presel_feedback_color", p["accent"])
    run("bspc", "wm", "-r")   # bspwmrc restarts the bars, primary first (keeps the tray there)
    run("dunstctl", "reload")
    run("pkill", "-USR1", "-x", "kitty")
    if subprocess.run(["pgrep", "-x", "eww"], capture_output=True).returncode == 0: run("eww", "reload")
    run("notify-send", "Theme", title)

def menu():
    cur = state()["theme"]
    rows = [f"{t}{'  (current)' if k == cur else ''}" for k, (t, _) in PALETTES.items()]
    choice = rofi("Theme", rows, ["-format", "i", "-theme-str", "window { width: 380px; } listview { lines: 6; }"])
    if choice: apply(list(PALETTES)[int(choice)])

def wallpaper():
    s = state(); ext = {".png", ".jpg", ".jpeg", ".webp"}
    if s["theme"] == "auto":   # any picture can be the source, so list them all
        files = sorted((f for f in WALLS.rglob("*") if f.suffix.lower() in ext), key=lambda f: (f.parent != WALLS, str(f)))
    else:
        files = [f for d in (WALLS / s["theme"], WALLS) if d.is_dir() for f in sorted(d.iterdir()) if f.suffix.lower() in ext]
    rows = [f"{f.name}\0icon\x1f{f}" for f in files]
    choice = rofi("Wallpaper", rows, ["-show-icons", "-format", "i", "-theme-str",
        "window { width: 900px; } listview { columns: 3; lines: 2; fixed-columns: true; } "
        "element { orientation: vertical; } element-icon { size: 150px; } element-text { horizontal-align: 0.5; }"])
    if choice:
        set_wall(files[int(choice)]); s["walls"][s["theme"]] = str(files[int(choice)]); save(s)
        if s["theme"] == "auto": apply("auto")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "menu"
    if cmd == "apply": apply(sys.argv[2])
    elif cmd == "wallpaper": wallpaper()
    else: menu()
