# Configuration

| Stow package | What it holds |
|---|---|
| bspwm | monitors, workspaces, gaps, borders, window rules, autostart |
| sxhkd | every global keyboard shortcut |
| polybar | one bar per monitor; layouts in `designs/`, switch with `bar.sh` |
| picom | shadows, rounded corners, blur, animations (GLX, tuned for NVIDIA) |
| dunst | notifications |
| rofi | launcher, power, clipboard, calculator menus |
| eww | dashboard / control centre |
| kitty, zsh | terminal and shell |
| theme | theme and wallpaper switcher plus colour templates |
| terminal | bat, ripgrep, fastfetch, btop |
| gtk | GTK settings, cursor, fonts |
| bin | `lock`, `powermenu` |

## Change these on another machine
- `bspwmrc`: monitor names `EXT=HDMI-0`, `INT=DP-2` (see `xrandr`). Without both, one monitor gets all ten workspaces.
- `polybar/config.ini`: network `wlan0`, battery `BAT1`, adapter `ACAD`.

## Themes
`~/.config/theme/theme.py apply <catppuccin|gruvbox|nord|tokyonight|rosepine|auto>`
(`auto` takes the colours from the current wallpaper and follows it when you pick another with `super + w`)

Generated on each switch, not in the repo: `theme/colors.sh`, `theme/fzf.sh`, `theme/state.json`,
`polybar/colors.ini`, `rofi/colors.rasi`, `eww/colors.scss`, `kitty/theme.conf`,
`dunst/dunstrc.d/50-theme.conf`, `starship.toml`, `cava/config`, `eza/theme.yml`,
`btop/themes/current.theme`, wallpaper gradients. Edit the files in `theme/templates/` instead.

Switching themes also edits a line in the linked GTK settings, `bat/config` and `btop.conf`,
and btop rewrites `btop.conf` itself. Those changes show up in `git status`.

Wallpapers live in `~/Pictures/Wallpapers` and are not stored here.

## Known gaps
- The Eww dashboard has not yet been run or checked on screen.
- Picom has had only a short stress test. Toggle it with `super + shift + p`.
- The installer's package and download steps have not been run on a fresh system.

## Help menu
`super + slash` runs `deskhelp`, which reads the live configs each time it opens.
`docs/HELP.md` is generated from the same data: do not edit it. `deskhelp.path` (a systemd user
unit started by `bspwmrc`) rewrites it when configs or installed packages change.
To describe a new shortcut, put `#: your text` on the line above it in `sxhkdrc`.

## Bar icon states
Glyphs, animations and warning colours live in `polybar/icons.ini`; designs inherit them.

| Item | States |
|---|---|
| battery | 10 levels; animates while charging; yellow then red when low, blinking below 15% |
| volume | quiet, medium, loud; grey crossed icon when muted |
| Wi-Fi | signal strength (yellow or red when weak); red icon when offline |
| Bluetooth | grey off, plain on, blue connected |
| brightness | 3 levels |
| CPU, memory | gauge and pie fill with use; red from 80% / 85% |
| temperature | thermometer fills; red from 85 °C |
| media | moving bars while playing, pause sign when paused |
| updates | blue, yellow from 50 |

The candy design keeps dark icons on its coloured pills (CPU and memory get a red underline);
meters and minimal show warnings on their gauges or text.

## Bar controls (Islands)
| Item | Scroll | Left click | Right click |
|---|---|---|---|
| launcher | | apps | dashboard |
| media (while playing) | next / previous | play / pause | |
| date | | calendar | dashboard |
| updates (when pending) | | list, with "Update now" | |
| CPU, memory, temperature | | system popup | btop |
| Wi-Fi | | network menu | edit connections |
| Bluetooth | | device menu (middle: on / off) | Blueman |
| brightness (laptop screen) | level | slider | |
| volume | level | sound popup (middle: mute) | mixer |
| battery | | charge and power profile | power settings |
| power | | power menu | |

Icons for a muted mic, Do Not Disturb and "Keep awake" appear only while active; click one to undo it.
Popups close with the X or by clicking their bar item again.

### Battery charge limit (one-time setup)
The "Limit charge" button needs write access to the Lenovo conservation switch:

    echo 'z /sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/conservation_mode 0664 root wheel' | sudo tee /etc/tmpfiles.d/battery-care.conf && sudo systemd-tmpfiles --create /etc/tmpfiles.d/battery-care.conf

Undo with `sudo rm /etc/tmpfiles.d/battery-care.conf` and a reboot.
