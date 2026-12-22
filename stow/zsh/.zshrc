# ~/.zshrc
[[ -o interactive ]] || return
typeset -U path
path=("$HOME/.local/bin" $path)
export EDITOR=vim
export RIPGREP_CONFIG_PATH="$HOME/.config/ripgrep/config"
export MANPAGER="sh -c 'col -bx | bat -l man -p'"
(( $+commands[bat] )) || unset MANPAGER

# history
HISTFILE=~/.zsh_history
HISTSIZE=50000
SAVEHIST=50000
setopt SHARE_HISTORY HIST_IGNORE_ALL_DUPS HIST_IGNORE_SPACE HIST_REDUCE_BLANKS
setopt AUTO_CD INTERACTIVE_COMMENTS

# completion (dump is cached; rebuilt at most once a day)
autoload -Uz compinit
mkdir -p ~/.cache/zsh
if [[ -n ~/.cache/zsh/zcompdump(#qN.mh-24) ]]; then compinit -C -d ~/.cache/zsh/zcompdump
else compinit -d ~/.cache/zsh/zcompdump; fi
zstyle ':completion:*' menu select
zstyle ':completion:*' matcher-list 'm:{a-z}={A-Z}'

# keys
bindkey -e
bindkey '^[[1;5C' forward-word
bindkey '^[[1;5D' backward-word
bindkey '^[[3~' delete-char
bindkey '^[[H' beginning-of-line
bindkey '^[[F' end-of-line

# fzf: Ctrl+R history, Ctrl+T files, Alt+C directories
source ~/.config/theme/fzf.sh
if (( $+commands[fd] )); then
    export FZF_DEFAULT_COMMAND='fd --type f --hidden --exclude .git'
    export FZF_CTRL_T_COMMAND="$FZF_DEFAULT_COMMAND"
    export FZF_ALT_C_COMMAND='fd --type d --hidden --exclude .git'
fi
(( $+commands[bat] )) && export FZF_CTRL_T_OPTS="--preview 'bat --color=always --line-range=:200 {}'"
(( $+commands[fzf] )) && source <(fzf --zsh)
(( $+commands[zoxide] )) && eval "$(zoxide init zsh)"      # z <dir>, zi to pick

# aliases
if (( $+commands[eza] )); then
    alias ls='eza --icons=auto --group-directories-first'
    alias ll='eza -lah --icons=auto --git --group-directories-first'
    alias la='eza -a --icons=auto --group-directories-first'
    alias tree='eza --tree --icons=auto --level=3'
else
    alias ls='ls --color=auto'; alias ll='ls -lah'
fi
(( $+commands[bat] )) && alias cat='bat --paging=never'
alias grep='grep --color=auto'
alias ..='cd ..'
alias ...='cd ../..'
alias g=git gs='git status -sb' gd='git diff' gl='git log --oneline --graph -20'
alias top=btop
alias ff=fastfetch
alias update='sudo pacman -Syu'
alias ports='ss -tulpn'
mkcd() { mkdir -p -- "$1" && cd -- "$1"; }
# search file contents, pick a match, open it at that line
rgf() {
    local hit=$(rg --line-number --no-heading --color=always "$@" | fzf --ansi)
    [[ -n $hit ]] && ${EDITOR} "+${${(s.:.)hit}[2]}" "${hit%%:*}"
}

(( $+commands[starship] )) && eval "$(starship init zsh)"

# plugins (syntax highlighting must be sourced last)
p=/usr/share/zsh/plugins
[[ -r $p/zsh-autosuggestions/zsh-autosuggestions.zsh ]] && {
    ZSH_AUTOSUGGEST_HIGHLIGHT_STYLE='fg=8'
    source $p/zsh-autosuggestions/zsh-autosuggestions.zsh
}
[[ -r $p/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh ]] && {
    source $p/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh
    ZSH_HIGHLIGHT_STYLES[command]='fg=green'
    ZSH_HIGHLIGHT_STYLES[alias]='fg=green'
    ZSH_HIGHLIGHT_STYLES[builtin]='fg=magenta'
    ZSH_HIGHLIGHT_STYLES[unknown-token]='fg=red'
    ZSH_HIGHLIGHT_STYLES[path]='underline'
}
unset p
