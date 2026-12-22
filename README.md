# dotfiles

bspwm desktop for EndeavourOS / Arch (X11), managed with GNU Stow.

## Install

    sudo pacman -Syu git          # on a fresh system
    git clone <your-remote> ~/dotfiles
    ~/dotfiles/install.sh --dry-run
    ~/dotfiles/install.sh

Run the real install from a terminal: pacman, yay and sudo ask for confirmation.
Files that would collide are moved to `~/dotfiles-backup-<date>/`, never deleted.
Options: `--no-packages`, `--no-downloads`, `--dry-run`.

Optional login screen theme: `sudo scripts/greeter.sh`

## Layout

    stow/<package>/...   mirrors $HOME; each file is symlinked into place
    packages/            pacman and AUR package lists
    scripts/             extra setup
    docs/                dependencies, configuration, shortcuts

Editing a linked file edits the repo. After adding a new file, run
`install.sh --no-packages --no-downloads` to link it.

Docs: [dependencies](docs/DEPENDENCIES.md), [configuration](docs/CONFIGURATION.md), [shortcuts](docs/SHORTCUTS.md)
