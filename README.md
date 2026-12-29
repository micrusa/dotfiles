# Dotfiles — Aurora Borealis (i3wm)

Keyboard-first **i3wm** setup on Ubuntu (X11 / NVIDIA) tuned for zero-lag window management, fast terminal launches, and AI-agent workflows (**T3 Code** + **Ardia**).

**Palette:** `#0B0F17` bg · `#171D26` surface · `#42D99A` / `#6CF2C2` accent · `#ECFDF7` fg · `#FF6B8B` urgent

---

## Stack

| Layer | Tool | Config | Highlights |
| --- | --- | --- | --- |
| **WM** | i3wm | `.config/i3/config` | `12px` inner gaps, workspace auto-assignments (`$ws2`–`$ws5`), `xset r rate 250 40`, `ai-whip-overlay` |
| **Compositor** | Picom | `.config/picom/picom.conf` | GLX zero-lag NVIDIA tuning (`blur`/`fade`/`shadow` off), `8px` rounded corners |
| **Terminal** | Alacritty | `.config/alacritty/alacritty.toml` | Pre-warmed IPC daemon (~20ms window spawn), `Hack Nerd Font Mono`, 84% opacity |
| **Bar** | Polybar | `.config/polybar/shapes/` | `shapes` theme, Spotify status, live Codex & Antigravity quota module (`codex-usage`) |
| **Launcher** | Rofi | `.config/rofi/config.rasi` | Frosted glass fuzzy `run` launcher + unified T3 Code / Ardia tab switcher |
| **Browser** | Ardia | `.config/ardia/` | Custom `aurora-borealis` theme, `Ctrl+Alt+←/→` mapped to back/forward |
| **Notifications** | Dunst | `.config/dunst/dunstrc` | Aurora Borealis dark styling |
| **Displays** | xrandrx + Nitrogen | `.config/xrandrx/`, `.config/autostart/scripts/boot.sh` | `home` & `portable-right` profiles + automatic wallpaper restore on login |
| **Shell** | Bash | `.bashrc`, `.inputrc`, `.fzf.bash` | `eza`, `zoxide`, `fzf`, `msshx` (`ssh`), Flutter/Dart/apt aliases |
| **Look & Cursor** | GTK 3/4 + Xresources | `.config/gtk-{3,4}.0/`, `scripts/build_aurora_cursor.py` | Custom `Aurora-Modern` cursor theme builder & VA-API/cursor `environment.d` |

---

## Keybinds

| Shortcut | Action |
| --- | --- |
| `Win + Enter` | New Alacritty window (via pre-warmed IPC daemon) |
| `Win + D` | Rofi application launcher (`run`) |
| `Win + E` | Unified fuzzy switcher: **T3 Code threads + Ardia tabs** |
| `Win + Shift + E` | New scratch thread in **T3 Code** (no project) |
| `Win + T` | New tab in **Ardia** |
| `Win + N` / `Win + Shift + N` | Open Ardia / Ardia Incognito |
| `Win + C` | Jump to loaded **ChatGPT** tab (or open one) |
| `Win + G` | Jump to loaded **Gemini** tab (or open one) |
| `Win + Q` | Kill focused window |
| `Win + 0` | System mode (`l`ock, `s`uspend, `e`xit, `r`eboot, `Shift+S` shutdown) |
| `Print` | Flameshot GUI screenshot |

---

## Notable Scripts

- **`.config/i3/ardia-tabs`** (`Win+E`): Unified Rofi fuzzy jump across T3 Code (`statev2.sqlite` + `t3code://threads/...` deep links) and Ardia (`ardia tabs --flat --json`), ranked in 5 tiers:
  1. `⚡` Recently active T3 threads (unsettled, ≤ 24h)
  2. `🌐` Loaded Ardia tabs (`asleep: false`, active/pinned first)
  3. `💤` Sleeping Ardia tabs (`asleep: true`)
  4. `💬` Older unsettled T3 threads (> 24h)
  5. `✓` Settled T3 threads
- **`.config/i3/ardia-open`** (`Win+C`, `Win+G`): Domain-aware Ardia launcher that prioritizes already-loaded (`asleep: false`), active, then pinned tabs before opening a new one.
- **`.config/polybar/shapes/scripts/codex-usage`**: Displays remaining Codex and Antigravity allowances directly in Polybar.
- **`scripts/build_aurora_cursor.py`**: Generates the custom `Aurora-Modern` Xcursor theme.
