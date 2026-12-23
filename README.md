# dotfiles

A themed bspwm desktop for EndeavourOS / Arch Linux (X11), managed with GNU Stow.
One command switches colours across the bar, menus, terminal, GTK apps, lock screen and more.

![The ten newest Polybar designs](docs/images/bars.png)

## Features

- **17 Polybar designs**, switched from a menu (`super + shift + b`)
- **Theme switcher:** Catppuccin, Gruvbox, Nord, Tokyo Night, Rose Pine, or colours taken from your wallpaper
- **Lock screen:** blurred wallpaper, clock and themed password ring
- **Login screen and GRUB** matched to the current theme with `boot-look`
- **Eww dashboard** and Rofi menus for apps, files, clipboard, calculator, wallpaper and power
- **Popups** for volume and brightness, and screenshot previews with save
- **Touchpad gestures** for workspaces, launcher, dashboard and fullscreen
- **picom** blur, rounded corners, shadows and animations
- **Searchable help** (`super + /`)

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
