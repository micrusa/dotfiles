# If not running interactively, don't do anything
case $- in
    *i*) ;;
      *) return;;
esac

#########################################
#					#
#          START OF MY STUFF		#
#					#
#########################################

# OR if installed via the Microsoft dotnet-install script:
export DOTNET_ROOT=$HOME/.dotnet
export PATH=$PATH:$DOTNET_ROOT:$DOTNET_ROOT/tools

alias cb="clipboard"
alias xap="xrandrx -ap"

# Cloudflare Warp Aliases
alias warp-connect="warp-cli connect"
alias warp-dns="warp-cli mode doh"
alias warp-vpn="warp-cli mode warp+doh"
alias warp-disconnect="warp-cli disconnect"
alias warp-status="warp-cli status"

# Git Aliases
alias g="git"
alias ga="git add"
alias gaa="git add -A"
alias gc="git commit"
alias gbm="git branch -m"
alias gbc="git branch -c"
alias gco="git checkout"
alias gl="git pull"
alias glr="git pull --rebase"
alias gp="git push"
alias gs="git status"
alias gd="git diff"

# Ls / eza aliases (modern Rust ls with Nerd Font icons & git status)
if command -v eza >/dev/null 2>&1; then
    alias ls='eza --icons=auto --group-directories-first'
    alias ll='eza -la --icons=auto --group-directories-first --git'
    alias la='eza -a --icons=auto --group-directories-first'
    alias l='eza -l --icons=auto --group-directories-first'
    alias lt='eza --tree --level=2 --icons=auto --group-directories-first'
else
    alias ll='ls -alF'
    alias la='ls -A'
    alias l='ls -CF'
fi

# bat (Ubuntu ships as batcat) + colored manpages
if command -v batcat >/dev/null 2>&1; then
    alias bat='batcat'
    export MANPAGER="sh -c 'col -bx | batcat -l man -p'"
fi

export LIBVA_DRIVER_NAME=iHD

# Alert (Usage: sleep 10; alert)
alias alert='notify-send --urgency=low -i "$([ $? = 0 ] && echo terminal || echo error)" "$(history|tail -n1|sed -e '\''s/^\s*[0-9]\+\s*//;s/[;&|]\s*alert$//'\'')"'

# Apt
alias apti="sudo apt install -y"
alias aptud="sudo apt update"
alias aptu="sudo apt update && sudo apt upgrade"

# Flutter & Dart
alias fr="flutter run"
alias fpa="flutter pub add"
alias fpg="flutter pub get"
alias fpu="flutter pub upgrade"
alias dr="dart run"
alias drbr="dart run build_runner watch --delete-conflicting-outputs"

# (zoxide initialized at the very end of ~/.bashrc so PROMPT_COMMAND hooks stay intact)

# fix gemini cli bug
alias gemini="npx @google/gemini-cli@latest"

#########################################
#					#
#           END OF MY STUFF		#
#					#
#########################################

# ~/.bashrc: executed by bash(1) for non-login shells.
# see /usr/share/doc/bash/examples/startup-files (in the package bash-doc)
# for examples

# don't put duplicate lines or lines starting with space in the history.
# See bash(1) for more options
HISTCONTROL=ignoreboth

# append to the history file, don't overwrite it
shopt -s histappend

# for setting history length see HISTSIZE and HISTFILESIZE in bash(1)
HISTSIZE=1000
HISTFILESIZE=2000

# check the window size after each command and, if necessary,
# update the values of LINES and COLUMNS.
shopt -s checkwinsize

# If set, the pattern "**" used in a pathname expansion context will
# match all files and zero or more directories and subdirectories.
#shopt -s globstar

# make less more friendly for non-text input files, see lesspipe(1)
[ -x /usr/bin/lesspipe ] && eval "$(SHELL=/bin/sh lesspipe)"

# set variable identifying the chroot you work in (used in the prompt below)
if [ -z "${debian_chroot:-}" ] && [ -r /etc/debian_chroot ]; then
    debian_chroot=$(cat /etc/debian_chroot)
fi

# set a fancy prompt (non-color, unless we know we "want" color)
case "$TERM" in
    xterm-color|*-256color) color_prompt=yes;;
esac

# uncomment for a colored prompt, if the terminal has the capability; turned
# off by default to not distract the user: the focus in a terminal window
# should be on the output of commands, not on the prompt
#force_color_prompt=yes

if [ -n "$force_color_prompt" ]; then
    if [ -x /usr/bin/tput ] && tput setaf 1 >&/dev/null; then
	# We have color support; assume it's compliant with Ecma-48
	# (ISO/IEC-6429). (Lack of such support is extremely rare, and such
	# a case would tend to support setf rather than setaf.)
	color_prompt=yes
    else
	color_prompt=
    fi
fi

if [ "$color_prompt" = yes ]; then
    __aurora_prompt() {
        local exit_code=$?
        local c_mint='\[\e[38;2;108;242;194m\]'
        local c_lav='\[\e[38;2;187;160;221m\]'
        local c_em='\[\e[38;2;66;217;154m\]'
        local c_err='\[\e[38;2;255;107;139m\]'
        local c_rst='\[\e[0m\]'
        local git_info=""
        local branch
        branch="$(git symbolic-ref --short HEAD 2>/dev/null || git rev-parse --short HEAD 2>/dev/null)"
        if [ -n "$branch" ]; then
            local dirty=""
            git diff-index --quiet HEAD -- 2>/dev/null || dirty="*"
            git_info=" ${c_lav} ${branch}${dirty}${c_rst}"
        fi
        local sym_col="$c_em"
        [ "$exit_code" -ne 0 ] && sym_col="$c_err"
        PS1="${debian_chroot:+($debian_chroot)}${c_mint}\w${c_rst}${git_info} ${sym_col}❯${c_rst} "
    }
    PROMPT_COMMAND=__aurora_prompt
else
    PS1='${debian_chroot:+($debian_chroot)}\u@\h:\w\$ '
fi
unset color_prompt force_color_prompt

# If this is an xterm set the title to user@host:dir
case "$TERM" in
xterm*|rxvt*)
    PS1="\[\e]0;${debian_chroot:+($debian_chroot)}\u@\h: \w\a\]$PS1"
    ;;
*)
    ;;
esac

# enable color support of ls and also add handy aliases
if [ -x /usr/bin/dircolors ]; then
    test -r ~/.dircolors && eval "$(dircolors -b ~/.dircolors)" || eval "$(dircolors -b)"
    command -v eza >/dev/null 2>&1 || alias ls='ls --color=auto'
    #alias dir='dir --color=auto'
    #alias vdir='vdir --color=auto'

    alias grep='grep --color=auto'
    alias fgrep='fgrep --color=auto'
    alias egrep='egrep --color=auto'
fi

# colored GCC warnings and errors
#export GCC_COLORS='error=01;31:warning=01;35:note=01;36:caret=01;32:locus=01:quote=01'

# Alias definitions.
# You may want to put all your additions into a separate file like
# ~/.bash_aliases, instead of adding them here directly.
# See /usr/share/doc/bash-doc/examples in the bash-doc package.

if [ -f ~/.bash_aliases ]; then
    . ~/.bash_aliases
fi

# enable programmable completion features (you don't need to enable
# this, if it's already enabled in /etc/bash.bashrc and /etc/profile
# sources /etc/bash.bashrc).
if ! shopt -oq posix; then
  if [ -f /usr/share/bash-completion/bash_completion ]; then
    . /usr/share/bash-completion/bash_completion
  elif [ -f /etc/bash_completion ]; then
    . /etc/bash_completion
  fi
fi

export NVM_DIR="$HOME/.nvm"
# Add default Node bin directly to PATH (~0ms) and lazy-load nvm on demand
if [ -r "$NVM_DIR/alias/default" ]; then
    _nvm_default="$(cat "$NVM_DIR/alias/default")"
    for _nvm_bin in "$NVM_DIR"/versions/node/v${_nvm_default#v}*/bin; do
        [ -d "$_nvm_bin" ] && PATH="$_nvm_bin:$PATH"
    done
    unset _nvm_default _nvm_bin
fi
nvm() {
    unset -f nvm
    [ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
    [ -s "$NVM_DIR/bash_completion" ] && \. "$NVM_DIR/bash_completion"
    nvm "$@"
}

export PATH="$PATH":"$HOME/.pub-cache/bin"

# >>> conda initialize (lazy-loaded for fast shell startup) >>>
_load_conda() {
    unset -f conda mamba _load_conda
    __conda_setup="$('/home/micrusa/mambaforge/bin/conda' 'shell.bash' 'hook' 2> /dev/null)"
    if [ $? -eq 0 ]; then
        eval "$__conda_setup"
    elif [ -f "/home/micrusa/mambaforge/etc/profile.d/conda.sh" ]; then
        . "/home/micrusa/mambaforge/etc/profile.d/conda.sh"
    else
        export PATH="/home/micrusa/mambaforge/bin:$PATH"
    fi
    unset __conda_setup
}
conda() { _load_conda; conda "$@"; }
mamba() { _load_conda; mamba "$@"; }
# <<< conda initialize <<<


export PATH=~/.npm-global/bin:$PATH
export PATH=~/.local/bin:$PATH

export PATH=~/.cargo/bin:$PATH

export PATH=$PATH:/home/micrusa/.spicetify

# Golang environment variables
export GOROOT=/usr/local/go
export GOPATH=$HOME/go

# Update PATH to include GOPATH and GOROOT binaries
export PATH=$GOPATH/bin:$GOROOT/bin:$HOME/.local/bin:$PATH
export PATH="$HOME/development/flutter/bin:$PATH"

# pnpm
export PNPM_HOME='/home/micrusa/.local/share/pnpm'
case ":$PATH:" in
  ":$PNPM_HOME/bin:"*) ;;
  *) export PATH="$PNPM_HOME/bin:$PATH" ;;
esac
# pnpm end

# Added by LM Studio CLI (lms)
export PATH="$PATH:/home/micrusa/.lmstudio/bin"
# End of LM Studio CLI section


[ -f ~/.fzf.bash ] && source ~/.fzf.bash


# Added by Antigravity CLI installer
export PATH="/home/micrusa/.local/bin:$PATH"
. "$HOME/.cargo/env"

# opencode
export PATH=/home/micrusa/.opencode/bin:$PATH

alias ssh='msshx'

# Deduplicate PATH (keep first occurrence of each entry)
_dedup_path() {
    local IFS=':' new_path="" p
    for p in $PATH; do
        [ -z "$p" ] && continue
        case ":$new_path:" in
            *":$p:"*) ;;
            *) new_path="${new_path:+$new_path:}$p" ;;
        esac
    done
    PATH="$new_path"
}
_dedup_path
unset -f _dedup_path

# On-demand VPN wrappers (keep daemons stopped until needed)
warp-cli() {
    case "${1:-}" in
        connect)
            if ! systemctl is-active --quiet warp-svc.service; then
                sudo systemctl start warp-svc.service || return $?
                sleep 1
            fi
            command warp-cli "$@"
            ;;
        disconnect)
            if systemctl is-active --quiet warp-svc.service; then
                command warp-cli "$@"
                sudo systemctl stop warp-svc.service 2>/dev/null || true
                sudo ln -sf /run/systemd/resolve/stub-resolv.conf /etc/resolv.conf
                sudo systemctl restart systemd-resolved.service 2>/dev/null || true
            else
                echo "WARP daemon is already stopped."
            fi
            ;;
        status)
            if ! systemctl is-active --quiet warp-svc.service; then
                echo "Status: Disconnected (warp-svc stopped; native DoT active)"
                return 0
            fi
            command warp-cli "$@"
            ;;
        *)
            if ! systemctl is-active --quiet warp-svc.service && [ -n "${1:-}" ] && [ "${1}" != "--help" ] && [ "${1}" != "-h" ]; then
                sudo systemctl start warp-svc.service || return $?
                sleep 1
            fi
            command warp-cli "$@"
            ;;
    esac
}

nordvpn() {
    case "${1:-}" in
        connect|c)
            if ! systemctl is-active --quiet nordvpnd.service; then
                sudo systemctl start nordvpnd.service || return $?
                for _ in {1..25}; do
                    [ -S /run/nordvpn/nordvpnd.sock ] && break
                    sleep 0.2
                done
            fi
            command nordvpn "$@"
            ;;
        disconnect|d)
            if systemctl is-active --quiet nordvpnd.service; then
                command nordvpn "$@"
                sudo systemctl stop nordvpnd.service nordvpnd.socket 2>/dev/null || true
            else
                echo "NordVPN daemon is already stopped."
            fi
            ;;
        status)
            if ! systemctl is-active --quiet nordvpnd.service; then
                echo "Status: Disconnected (nordvpnd stopped)"
                return 0
            fi
            command nordvpn "$@"
            ;;
        *)
            if ! systemctl is-active --quiet nordvpnd.service && [ -n "${1:-}" ] && [ "${1}" != "--help" ] && [ "${1}" != "-h" ] && [ "${1}" != "help" ] && [ "${1}" != "--version" ] && [ "${1}" != "-v" ]; then
                sudo systemctl start nordvpnd.service || return $?
                for _ in {1..25}; do
                    [ -S /run/nordvpn/nordvpnd.sock ] && break
                    sleep 0.2
                done
            fi
            command nordvpn "$@"
            ;;
    esac
}

tailscale() {
    case "${1:-}" in
        up)
            if ! systemctl is-active --quiet snap.tailscale.tailscaled.service; then
                sudo systemctl start snap.tailscale.tailscaled.service || return $?
                for _ in {1..25}; do
                    [ -S /var/snap/tailscale/common/tailscaled.sock ] || [ -S /run/tailscale/tailscaled.sock ] && break
                    sleep 0.2
                done
            fi
            command tailscale "$@"
            ;;
        down)
            if systemctl is-active --quiet snap.tailscale.tailscaled.service; then
                command tailscale "$@"
                sudo systemctl stop snap.tailscale.tailscaled.service 2>/dev/null || true
            else
                echo "Tailscale daemon is already stopped."
            fi
            ;;
        status)
            if ! systemctl is-active --quiet snap.tailscale.tailscaled.service; then
                echo "Tailscale is stopped (tailscaled inactive)."
                return 0
            fi
            command tailscale "$@"
            ;;
        *)
            command tailscale "$@"
            ;;
    esac
}

# Zoxide (initialized last so its PROMPT_COMMAND hook is preserved; cached for ~0ms startup)
if [ ! -f "$HOME/.cache/zoxide-init.bash" ]; then
    mkdir -p "$HOME/.cache"
    zoxide init bash > "$HOME/.cache/zoxide-init.bash" 2>/dev/null
fi
[ -f "$HOME/.cache/zoxide-init.bash" ] && . "$HOME/.cache/zoxide-init.bash"
