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
`~/.config/theme/theme.py apply <catppuccin|gruvbox|nord|tokyonight|rosepine>`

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
