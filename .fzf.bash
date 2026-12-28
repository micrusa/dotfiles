# Setup fzf
# ---------
if [[ ! "$PATH" == */home/micrusa/.fzf/bin* ]]; then
  PATH="${PATH:+${PATH}:}/home/micrusa/.fzf/bin"
fi

if [ -f /home/micrusa/.fzf/shell/completion.bash ]; then
  source /home/micrusa/.fzf/shell/completion.bash 2>/dev/null
fi
if [ -f /home/micrusa/.fzf/shell/key-bindings.bash ]; then
  source /home/micrusa/.fzf/shell/key-bindings.bash 2>/dev/null
elif [ -f /usr/share/doc/fzf/examples/key-bindings.bash ]; then
  source /usr/share/doc/fzf/examples/key-bindings.bash 2>/dev/null
fi
