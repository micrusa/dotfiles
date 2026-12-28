#!/bin/bash

if ! "$HOME/.local/bin/xrandrx" -ap; then
    if xrandr | grep -q "^HDMI-1-0 connected"; then
        xrandr --output HDMI-1-0 --mode 2560x1440 --rate 99.95 --pos 0x0 --primary --output eDP-1 --mode 1920x1080 --rate 144.00 --pos 2560x0
    fi
fi
nitrogen --restore >/dev/null 2>&1 &
