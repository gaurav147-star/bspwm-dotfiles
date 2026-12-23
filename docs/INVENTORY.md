# What is installed, customized and configured

Live details (every package, binding and setting) are in [HELP.md](HELP.md).

## Installed for this desktop
- Window manager and X: bspwm, sxhkd, xorg tools, lightdm with slick greeter
- Bar, menus, effects: polybar, rofi, dunst, picom, eww (AUR), feh, i3lock-color, xss-lock, libinput-gestures
- Apps: Google Chrome (AUR), kitty, thunar, ristretto, mousepad, parole, file-roller
- Terminal: zsh, starship, autosuggestions, syntax highlighting, eza, bat, ripgrep, fd, fzf, zoxide, btop, cava, fastfetch
- System: NetworkManager, blueman, pipewire, pavucontrol, playerctl, brightnessctl, xfce4-power-manager, polkit
- Utilities: maim, xclip, clipmenu, stow, xdotool, jq, graphicsmagick
- Look: JetBrainsMono Nerd Font, Papirus Dark icons, Bibata Modern Ice cursor, Catppuccin GTK theme

## Customized
- bspwm: ten workspaces across two monitors, gaps, themed borders, floating rules, startup apps
- Polybar: islands, minimal, powerline, notch, candy, meters, classic, dock, underline, blocks, capsules, slant, outline, zen, terminal, roman, lines
- Rofi: Spotlight launcher (apps, windows, files), power, clipboard, calculator, wallpaper menus
- Themes: Catppuccin Mocha, Gruvbox, Nord, Tokyo Night, Rose Pine across bar, menus, terminal, prompt, GTK, borders
- Eww dashboard and control centre
- picom shadows, blur, rounded corners and animations
- Kitty splits and tabs; Zsh aliases, functions and history
- Default browser set to Chrome

## Custom scripts
deskhelp (searchable help), showcase (recorded tour), theme.py, bar.sh, lock, boot-look, osd, shot, clipimg, powermenu,
rofi scripts, eww scripts, install.sh

## Dotfiles
Git repository linked with GNU Stow.

## Showcase
`super + shift + o`, or `showcase --only bars,themes` (`showcase list` shows scene names).
It hides your windows, mutes other notifications and uses demo terminal history, clipboard and
files; the Wi-Fi name and track title are masked. Everything is restored afterwards.
If it is ever killed uncleanly, run `showcase restore`.
Not shown: lock screen (needs your password), log out / reboot / shut down, login greeter.
