#!/usr/bin/env bash
# Install packages and themes, then link the dotfiles into $HOME with GNU Stow.
# Usage: ./install.sh [--dry-run] [--no-packages] [--no-downloads]
set -euo pipefail
REPO=$(cd "$(dirname "$(readlink -f "$0")")" && pwd)
DRY=0 PKGS=1 DL=1
for a in "$@"; do case $a in
    --dry-run) DRY=1 ;; --no-packages) PKGS=0 ;; --no-downloads) DL=0 ;;
    -h|--help) sed -n '2,3p' "$0"; exit 0 ;;
    *) echo "unknown option: $a" >&2; exit 1 ;;
esac; done
[[ $EUID -ne 0 ]] || { echo "Run as your normal user, not root." >&2; exit 1; }
run() { if ((DRY)); then echo "would run: $*"; else "$@"; fi; }
list() { grep -vE '^\s*(#|$)' "$REPO/packages/$1"; }

if ((PKGS)); then
    echo "== Packages"
    mapfile -t repo < <(list pacman.txt); mapfile -t aur < <(list aur.txt)
    run sudo pacman -S --needed "${repo[@]}"
    if command -v yay >/dev/null; then run yay -S --needed "${aur[@]}"
    else echo "yay not found; install these AUR packages yourself: ${aur[*]}"; fi
    run sudo systemctl enable NetworkManager bluetooth power-profiles-daemon
fi

fetch() { # url sha256 file
    curl -fsSL -o "$3" "$1"
    echo "$2  $3" | sha256sum -c --quiet || { echo "checksum mismatch: $1" >&2; exit 1; }
}
if ((DL)); then
    echo "== Themes"
    gtk="$HOME/.local/share/themes/catppuccin-mocha-mauve-standard+default"
    cur="$HOME/.icons/Bibata-Modern-Ice"
    if ((DRY)); then echo "would download any missing GTK and cursor theme"
    else
        tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
        mkdir -p "$HOME/.local/share/themes" "$HOME/.icons"
        if [[ ! -d $gtk ]]; then
            fetch 'https://github.com/catppuccin/gtk/releases/download/v1.0.3/catppuccin-mocha-mauve-standard%2Bdefault.zip' cbacdac6161f98c315fb86740e21426ef6dda64f0ad69157cf28f3a1dda446fe "$tmp/gtk.zip"
            unzip -q "$tmp/gtk.zip" -d "$HOME/.local/share/themes"
        fi
        if [[ ! -d $cur ]]; then
            fetch https://github.com/ful1e5/Bibata_Cursor/releases/download/v2.0.7/Bibata-Modern-Ice.tar.xz a68cae60c4dc706350e194ebc91c5fe48bc7bc9d59e119555834a2a7ee5078ef "$tmp/cursor.tar.xz"
            tar -xJf "$tmp/cursor.tar.xz" -C "$HOME/.icons"
        fi
    fi
fi

echo "== Linking"
command -v stow >/dev/null || ((DRY)) || { echo "GNU Stow is missing: sudo pacman -S stow" >&2; exit 1; }
backup="$HOME/dotfiles-backup-$(date +%Y%m%d-%H%M%S)"
mapfile -t pkgs < <(find "$REPO/stow" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | sort)
# move aside anything Stow would collide with
for p in "${pkgs[@]}"; do
    while IFS= read -r -d '' rel; do
        target="$HOME/$rel"
        [[ -e $target || -L $target ]] || continue
        [[ $(readlink -f "$target") == "$REPO/stow/$p/$rel" ]] && continue
        cmp -s "$target" "$REPO/stow/$p/$rel" || echo "differs from repo, saved in backup: ~/$rel"
        run mkdir -p "$backup/$(dirname "$rel")"
        run mv "$target" "$backup/$rel"
    done < <(cd "$REPO/stow/$p" && find . -type f -printf '%P\0')
done
# --no-folding: link files, not whole folders, so generated files stay out of the repo
run stow --no-folding --restow -d "$REPO/stow" -t "$HOME" "${pkgs[@]}"

echo "== Theme and defaults"
run mkdir -p "$HOME/.local/share/backgrounds" "$HOME/Pictures/Wallpapers"
theme=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["theme"])' "$HOME/.config/theme/state.json" 2>/dev/null || echo catppuccin)
run "$HOME/.config/theme/theme.py" apply "$theme"
command -v google-chrome-stable >/dev/null && run xdg-settings set default-web-browser google-chrome.desktop || true

echo
echo "Done. Log out and choose bspwm."
[[ $(getent passwd "$USER" | cut -d: -f7) == */zsh ]] || echo "To use Zsh: chsh -s /usr/bin/zsh"
[[ -d $backup ]] && echo "Replaced files are in $backup" || true
