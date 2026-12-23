# dotfiles

A complete bspwm desktop for EndeavourOS / Arch Linux (X11), managed with GNU Stow: window manager,
bar, menus, dashboard, terminal, shell, lock and boot screens, with one theme switcher for the colours.

## Screenshots

| Terminal tiling | Another theme (Gruvbox) |
|---|---|
| ![Terminal tiling](docs/images/terminal.jpg) | ![Another theme (Gruvbox)](docs/images/theme.jpg) |

| Launcher | Dashboard |
|---|---|
| ![Launcher](docs/images/launcher.jpg) | ![Dashboard](docs/images/dashboard.jpg) |

| Wallpaper picker | Searchable help |
|---|---|
| ![Wallpaper picker](docs/images/wallpapers.jpg) | ![Searchable help](docs/images/help.jpg) |

## What is inside

| Part | Tool | What you get |
|---|---|---|
| Window manager | bspwm, sxhkd | ten workspaces over one or two monitors, gaps, themed borders, keyboard driven |
| Bar | Polybar | 17 designs, clickable popups, media, updates and status icons |
| Menus | Rofi | launcher for apps, windows and files; Wi-Fi, Bluetooth, clipboard, calculator, wallpaper, power |
| Dashboard | Eww | control centre, plus popups for sound, brightness, system, battery and calendar |
| Compositor | picom | blur, rounded corners, shadows, animations |
| Notifications | dunst | themed, with volume and brightness popups |
| Terminal | Kitty | splits, tabs, themed colours |
| Shell | Zsh, Starship | autosuggestions, syntax highlighting, fzf search, zoxide, eza and bat aliases |
| Terminal tools | btop, cava, fastfetch, ripgrep | themed or preconfigured |
| Look | GTK, fonts, cursor | Catppuccin GTK, JetBrainsMono Nerd Font, Papirus icons, Bibata cursor |
| Lock, login, boot | i3lock-color, LightDM, GRUB | blurred wallpaper and theme colours |
| Extras | own scripts | searchable help, screenshot previews, touchpad gestures, recorded desktop tour |

## Themes

`super + shift + w` switches between Catppuccin, Gruvbox, Nord, Tokyo Night, Rose Pine and
**auto**, which takes its colours from the current wallpaper. `super + w` picks a wallpaper.
Wallpapers are not stored in the repo; put yours in `~/Pictures/Wallpapers`.

## Polybar designs

Switch with `super + shift + b`.

**islands, minimal, powerline, notch, candy, meters, classic**

![Seven original bar designs](docs/images/bars-original.png)

**dock, underline, blocks, capsules, slant, outline, zen, terminal, roman, lines**

![Ten newer bar designs](docs/images/bars.png)

## Scripts

| Command | Does |
|---|---|
| `deskhelp` (`super + /`) | searches every shortcut, command and setting, read from the live configs |
| `theme.py` | applies a theme or opens the theme menu |
| `lock` | lock screen with clock |
| `boot-look` | themes the login screen and GRUB; `--undo` restores |
| `osd`, `shot` | volume/brightness popups; screenshot to clipboard with a save option |
| `showcase` (`super + shift + o`) | self-running desktop tour for screen recording |

## Install

This was built on one laptop with an NVIDIA GPU. Read [Before you install](#before-you-install) first.

    sudo pacman -Syu git
    git clone https://github.com/gaurav147-star/bspwm-dotfiles ~/dotfiles
    ~/dotfiles/install.sh --dry-run
    ~/dotfiles/install.sh

Run the real install from a terminal: pacman, yay and sudo ask for confirmation.
`yay` is needed for the AUR packages. If `i3lock` is already installed, say yes when asked
to replace it with `i3lock-color`. Files that would collide are moved to
`~/dotfiles-backup-<date>/`, never deleted.
Options: `--no-packages`, `--no-downloads`, `--dry-run`.

Then log out and choose **bspwm**.

### Optional steps

- **Touchpad gestures:** `sudo gpasswd -a $USER input`, then reboot. Members of `input` can read
  all keyboard and mouse events, so any program you run could too.
- **Login screen:** `sudo scripts/greeter.sh` (Catppuccin), then `boot-look` to follow your theme.
- **GRUB theme:** `boot-look` changes the GRUB config too. It backs up the old settings,
  and `boot-look --undo` restores them. Run it again after changing theme or wallpaper.

## Before you install

Change these to match your hardware:

| What | Where | Value here |
|---|---|---|
| Monitor names | `stow/bspwm/.config/bspwm/bspwmrc` | `HDMI-0`, `DP-2` |
| Network, battery, adapter | `stow/polybar/.config/polybar/` (`config.ini` and `designs/`) | `wlan0`, `BAT1`, `ACAD` |
| Backlight | polybar designs | `nvidia_0` |
| GPU tuning | `stow/picom/.config/picom/picom.conf` | NVIDIA |

Graphics drivers are not installed for you.

## Keys

| Key | Action |
|---|---|
| `super + Return` | Terminal |
| `super + d` | App launcher |
| `super + a` | Dashboard |
| `super + w` / `super + shift + w` | Wallpaper / theme |
| `super + shift + b` | Bar design |
| `super + Escape` | Lock |
| `Print` / `super + Print` | Screenshot a region / full screen |
| `super + /` | Help |

Full list: [shortcuts](docs/SHORTCUTS.md).

## Layout

    stow/<package>/...   mirrors $HOME; each file is symlinked into place
    packages/            pacman and AUR package lists
    scripts/             extra setup
    docs/                dependencies, configuration, shortcuts

Editing a linked file edits the repo. After adding a new file, run
`install.sh --no-packages --no-downloads` to link it.

More: [dependencies](docs/DEPENDENCIES.md), [configuration](docs/CONFIGURATION.md)

## Credits

GTK theme by [Catppuccin](https://github.com/catppuccin/gtk), cursor by
[Bibata](https://github.com/ful1e5/Bibata_Cursor). `templates/eza.yml` and
`templates/btop.theme` come from the Catppuccin project (MIT).
