# Dependencies

The exact lists are `packages/pacman.txt` and `packages/aur.txt` (grouped by purpose).

| Purpose | Packages |
|---|---|
| Desktop | bspwm, sxhkd, polybar, rofi, dunst, picom, feh, i3lock-color (AUR), xss-lock |
| Login | lightdm, lightdm-slick-greeter (enabling lightdm is left to you) |
| Applets and services | NetworkManager, blueman, pipewire, power-profiles-daemon, xfce4-power-manager, polkit-gnome |
| Utilities | maim, xclip, clipmenu, brightnessctl, playerctl |
| Terminal | kitty, zsh, starship, fzf, zoxide, bat, eza, ripgrep, fd, btop, cava, fastfetch |
| Fonts, icons | JetBrainsMono Nerd Font, Noto emoji, Papirus |
| Scripts | python, jq, graphicsmagick, curl, unzip, xz, git, stow |
| Lock, boot theming, clipboard | ffmpeg, gtk3, python-gobject, xdg-user-dirs |
| AUR | eww (compiles with Rust), google-chrome, i3lock-color, libinput-gestures |

## Downloaded by install.sh (checksum verified, not stored in the repo)
- Catppuccin GTK v1.0.3 (mocha, mauve) from github.com/catppuccin/gtk
- Bibata Modern Ice v2.0.7 from github.com/ful1e5/Bibata_Cursor

## Not handled
Graphics drivers. The source machine uses `nvidia-open-lts`.

## Credits
`templates/eza.yml` and `templates/btop.theme` come from the Catppuccin project (MIT).
