#!/usr/bin/env python3
"""Build the Aurora-Modern X11 cursor theme (Bibata Modern geometric reference)."""

import math
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import cairo

# Palette
FILL = (0x17 / 255, 0x1D / 255, 0x26 / 255)      # #171D26 Dark charcoal
MINT = (0xA6 / 255, 0xF5 / 255, 0xCF / 255)      # #A6F5CF Subtle mint outline
EMERALD = (0x42 / 255, 0xD9 / 255, 0x9A / 255)   # #42D99A Emerald secondary
LAVENDER = (0xBB / 255, 0xA0 / 255, 0xDD / 255)  # #BBA0DD Muted lavender

SIZES = [24, 32, 48]
ANIM_FRAMES = 24
ANIM_DELAY_MS = 35  # ~28.5 FPS smooth minimal spin

THEME_NAME = "Aurora-Modern"
OUT_DIR = Path.home() / ".icons" / THEME_NAME / "cursors"


def setup_ctx(surface, size):
    ctx = cairo.Context(surface)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    ctx.scale(size / 24.0, size / 24.0)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    return ctx


def stroke_and_fill(ctx, fill=FILL, stroke=MINT, lw=1.45):
    ctx.set_source_rgb(*fill)
    ctx.fill_preserve()
    ctx.set_source_rgb(*stroke)
    ctx.set_line_width(lw)
    ctx.stroke()


def draw_pointer_shape(ctx, scale=1.0, ox=0.0, oy=0.0):
    """Bibata Modern inspired compact, sharp, slightly rounded arrow (tip at 4,2)."""
    ctx.save()
    ctx.translate(ox, oy)
    ctx.scale(scale, scale)
    ctx.new_path()
    # Sharp tip at (4.0, 2.2), sleek angled body, slightly rounded corners
    ctx.move_to(4.0, 2.2)
    ctx.line_to(4.0, 18.2)
    ctx.curve_to(4.0, 18.9, 4.7, 19.2, 5.2, 18.7)
    ctx.line_to(8.5, 15.4)
    ctx.line_to(11.1, 20.4)
    ctx.curve_to(11.4, 21.0, 12.1, 21.2, 12.7, 20.9)
    ctx.line_to(13.8, 20.3)
    ctx.curve_to(14.4, 20.0, 14.6, 19.3, 14.3, 18.7)
    ctx.line_to(11.8, 13.9)
    ctx.line_to(16.2, 13.6)
    ctx.curve_to(16.9, 13.5, 17.2, 12.7, 16.7, 12.2)
    ctx.line_to(5.0, 2.0)
    ctx.curve_to(4.5, 1.6, 4.0, 1.8, 4.0, 2.2)
    ctx.close_path()
    stroke_and_fill(ctx, FILL, MINT, 1.35)
    ctx.restore()


def draw_default(ctx):
    draw_pointer_shape(ctx)


def draw_pointer(ctx):
    """Minimal Bibata-style pointing hand (hotspot at fingertip 8.5, 2.5)."""
    ctx.new_path()
    # Index finger tip at (8.5, 2.5)
    ctx.move_to(7.2, 10.5)
    ctx.line_to(7.2, 3.6)
    ctx.curve_to(7.2, 2.2, 9.8, 2.2, 9.8, 3.6)
    ctx.line_to(9.8, 8.8)
    # Middle finger
    ctx.curve_to(9.8, 7.6, 12.4, 7.6, 12.4, 8.9)
    ctx.line_to(12.4, 9.6)
    # Ring finger
    ctx.curve_to(12.4, 8.4, 15.0, 8.4, 15.0, 9.7)
    ctx.line_to(15.0, 10.5)
    # Pinky
    ctx.curve_to(15.0, 9.4, 17.4, 9.5, 17.4, 10.8)
    ctx.line_to(17.4, 14.6)
    # Palm curve
    ctx.curve_to(17.4, 18.2, 15.2, 20.5, 11.8, 20.5)
    ctx.curve_to(8.8, 20.5, 7.2, 18.8, 5.4, 15.4)
    # Thumb
    ctx.line_to(3.8, 12.8)
    ctx.curve_to(3.1, 11.7, 4.3, 10.4, 5.4, 11.2)
    ctx.line_to(7.2, 12.5)
    ctx.close_path()
    stroke_and_fill(ctx, FILL, MINT, 1.3)

    # Subtle emerald active dot at index knuckle
    ctx.new_path()
    ctx.arc(8.5, 4.0, 0.9, 0, 2 * math.pi)
    ctx.set_source_rgb(*EMERALD)
    ctx.fill()


def draw_text(ctx):
    """Sleek minimal I-beam (hotspot 12, 12)."""
    # Dark outer halo for light-bg legibility + crisp mint inner
    ctx.new_path()
    ctx.move_to(8.8, 4.0)
    ctx.line_to(15.2, 4.0)
    ctx.move_to(12.0, 4.0)
    ctx.line_to(12.0, 20.0)
    ctx.move_to(8.8, 20.0)
    ctx.line_to(15.2, 20.0)
    ctx.set_source_rgb(*FILL)
    ctx.set_line_width(3.4)
    ctx.stroke_preserve()
    ctx.set_source_rgb(*MINT)
    ctx.set_line_width(1.35)
    ctx.stroke()

    # Subtle emerald center tick
    ctx.new_path()
    ctx.move_to(10.6, 12.0)
    ctx.line_to(13.4, 12.0)
    ctx.set_source_rgb(*EMERALD)
    ctx.set_line_width(1.1)
    ctx.stroke()


def draw_crosshair(ctx):
    """Precision crosshair (hotspot 12, 12)."""
    for lw, col in ((3.2, FILL), (1.3, MINT)):
        ctx.new_path()
        ctx.move_to(12.0, 3.5)
        ctx.line_to(12.0, 9.5)
        ctx.move_to(12.0, 14.5)
        ctx.line_to(12.0, 20.5)
        ctx.move_to(3.5, 12.0)
        ctx.line_to(9.5, 12.0)
        ctx.move_to(14.5, 12.0)
        ctx.line_to(20.5, 12.0)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(lw)
        ctx.stroke()
    ctx.new_path()
    ctx.arc(12.0, 12.0, 1.35, 0, 2 * math.pi)
    ctx.set_source_rgb(*EMERALD)
    ctx.fill()


def draw_double_arrow(ctx, angle_deg):
    """Compact Bibata-style resize double arrow (hotspot 12, 12)."""
    ctx.save()
    ctx.translate(12.0, 12.0)
    ctx.rotate(math.radians(angle_deg))
    ctx.new_path()
    # Top arrowhead -> shaft -> bottom arrowhead
    ctx.move_to(0.0, -8.8)
    ctx.line_to(3.6, -4.6)
    ctx.line_to(1.35, -4.6)
    ctx.line_to(1.35, 4.6)
    ctx.line_to(3.6, 4.6)
    ctx.line_to(0.0, 8.8)
    ctx.line_to(-3.6, 4.6)
    ctx.line_to(-1.35, 4.6)
    ctx.line_to(-1.35, -4.6)
    ctx.line_to(-3.6, -4.6)
    ctx.close_path()
    stroke_and_fill(ctx, FILL, MINT, 1.25)
    ctx.restore()


def draw_move(ctx):
    """4-way move arrows with muted lavender center (hotspot 12, 12)."""
    for angle in (0, 90, 180, 270):
        ctx.save()
        ctx.translate(12.0, 12.0)
        ctx.rotate(math.radians(angle))
        ctx.new_path()
        ctx.move_to(0.0, -9.0)
        ctx.line_to(3.2, -5.2)
        ctx.line_to(1.15, -5.2)
        ctx.line_to(1.15, -2.0)
        ctx.line_to(-1.15, -2.0)
        ctx.line_to(-1.15, -5.2)
        ctx.line_to(-3.2, -5.2)
        ctx.close_path()
        stroke_and_fill(ctx, FILL, MINT, 1.15)
        ctx.restore()
    ctx.new_path()
    ctx.arc(12.0, 12.0, 2.3, 0, 2 * math.pi)
    stroke_and_fill(ctx, FILL, LAVENDER, 1.2)


def draw_grab(ctx, closed=False):
    """Minimal grab / grabbing hand with lavender accent (hotspot 12, 12)."""
    top = 6.8 if closed else 4.8
    ctx.new_path()
    ctx.move_to(6.2, top + 4.5)
    ctx.line_to(6.2, top + 1.4)
    ctx.curve_to(6.2, top, 8.6, top, 8.6, top + 1.4)
    ctx.curve_to(8.6, top - 0.8, 11.4, top - 0.8, 11.4, top + 0.8)
    ctx.curve_to(11.4, top - 0.6, 14.2, top - 0.6, 14.2, top + 1.0)
    ctx.curve_to(14.2, top + 0.2, 16.8, top + 0.4, 16.8, top + 2.0)
    ctx.line_to(16.8, 14.8)
    ctx.curve_to(16.8, 18.2, 14.6, 19.8, 11.5, 19.8)
    ctx.curve_to(8.2, 19.8, 6.2, 17.8, 6.2, 14.6)
    ctx.close_path()
    stroke_and_fill(ctx, FILL, MINT, 1.3)
    # Subtle lavender palm bar
    ctx.new_path()
    ctx.move_to(9.0, 14.6)
    ctx.line_to(14.0, 14.6)
    ctx.set_source_rgb(*LAVENDER)
    ctx.set_line_width(1.3)
    ctx.stroke()


def draw_not_allowed(ctx):
    """Clean forbidden circle with lavender diagonal slash (hotspot 12, 12)."""
    ctx.new_path()
    ctx.arc(12.0, 12.0, 7.6, 0, 2 * math.pi)
    stroke_and_fill(ctx, FILL, MINT, 1.45)
    ctx.new_path()
    ctx.move_to(7.5, 7.5)
    ctx.line_to(16.5, 16.5)
    ctx.set_source_rgb(*LAVENDER)
    ctx.set_line_width(2.0)
    ctx.stroke()


def draw_badge(ctx, cx, cy, r, accent):
    ctx.new_path()
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    stroke_and_fill(ctx, FILL, accent, 1.2)


def draw_help(ctx):
    draw_pointer_shape(ctx, scale=0.84, ox=0.0, oy=0.0)
    draw_badge(ctx, 16.8, 17.2, 4.4, LAVENDER)
    # Minimal '?'
    ctx.new_path()
    ctx.arc(16.8, 16.0, 1.5, math.radians(190), math.radians(30))
    ctx.line_to(16.8, 17.9)
    ctx.set_source_rgb(*LAVENDER)
    ctx.set_line_width(1.25)
    ctx.stroke()
    ctx.new_path()
    ctx.arc(16.8, 19.5, 0.65, 0, 2 * math.pi)
    ctx.fill()


def draw_copy(ctx):
    draw_pointer_shape(ctx, scale=0.84, ox=0.0, oy=0.0)
    draw_badge(ctx, 16.8, 17.2, 4.4, EMERALD)
    ctx.new_path()
    ctx.move_to(16.8, 14.8)
    ctx.line_to(16.8, 19.6)
    ctx.move_to(14.4, 17.2)
    ctx.line_to(19.2, 17.2)
    ctx.set_source_rgb(*EMERALD)
    ctx.set_line_width(1.4)
    ctx.stroke()


def draw_alias(ctx):
    draw_pointer_shape(ctx, scale=0.84, ox=0.0, oy=0.0)
    draw_badge(ctx, 16.8, 17.2, 4.4, EMERALD)
    ctx.new_path()
    ctx.move_to(14.9, 19.1)
    ctx.line_to(18.5, 15.5)
    ctx.move_to(15.7, 15.5)
    ctx.line_to(18.5, 15.5)
    ctx.line_to(18.5, 18.3)
    ctx.set_source_rgb(*EMERALD)
    ctx.set_line_width(1.3)
    ctx.stroke()


def draw_spinner(ctx, cx, cy, r, frame_idx):
    """Smooth minimal dual-arc Aurora spinner (emerald + muted lavender)."""
    # Charcoal backing disc + subtle mint outer ring
    ctx.new_path()
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.set_source_rgb(*FILL)
    ctx.fill_preserve()
    ctx.set_source_rgba(*MINT, 0.35)
    ctx.set_line_width(1.15)
    ctx.stroke()

    theta = (frame_idx / ANIM_FRAMES) * 2 * math.pi
    inner_r = r - 1.5

    # Emerald leading arc (~130 deg)
    ctx.new_path()
    ctx.arc(cx, cy, inner_r, theta, theta + math.radians(130))
    ctx.set_source_rgb(*EMERALD)
    ctx.set_line_width(1.65)
    ctx.stroke()

    # Muted lavender counter-arc (~75 deg, opposite side)
    ctx.new_path()
    ctx.arc(cx, cy, inner_r, theta + math.radians(195), theta + math.radians(270))
    ctx.set_source_rgb(*LAVENDER)
    ctx.set_line_width(1.45)
    ctx.stroke()


def draw_progress_frame(ctx, frame_idx):
    draw_pointer_shape(ctx, scale=0.84, ox=0.0, oy=0.0)
    draw_spinner(ctx, 16.8, 17.2, 4.7, frame_idx)


def draw_wait_frame(ctx, frame_idx):
    draw_spinner(ctx, 12.0, 12.0, 7.8, frame_idx)


def build_cursor(tmp_dir, name, hotspot_24, draw_fn, animated=False):
    cfg_lines = []
    hx24, hy24 = hotspot_24
    frames = range(ANIM_FRAMES) if animated else [0]
    for size in SIZES:
        hx = round(hx24 * size / 24.0)
        hy = round(hy24 * size / 24.0)
        for fi in frames:
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
            ctx = setup_ctx(surf, size)
            if animated:
                draw_fn(ctx, fi)
            else:
                draw_fn(ctx)
            png_path = tmp_dir / f"{name}_{size}_{fi}.png"
            surf.write_to_png(str(png_path))
            if animated:
                cfg_lines.append(f"{size} {hx} {hy} {png_path} {ANIM_DELAY_MS}")
            else:
                cfg_lines.append(f"{size} {hx} {hy} {png_path}")

    cfg_path = tmp_dir / f"{name}.cfg"
    cfg_path.write_text("\n".join(cfg_lines) + "\n")
    out_file = OUT_DIR / name
    subprocess.run(["xcursorgen", str(cfg_path), str(out_file)], check=True)


def render_preview(preview_path):
    """Render a high-res preview sheet on both dark and light backgrounds."""
    items = [
        ("default", lambda c: draw_default(c)),
        ("pointer", lambda c: draw_pointer(c)),
        ("text", lambda c: draw_text(c)),
        ("progress", lambda c: draw_progress_frame(c, 4)),
        ("wait", lambda c: draw_wait_frame(c, 8)),
        ("move", lambda c: draw_move(c)),
        ("ns-resize", lambda c: draw_double_arrow(c, 0)),
        ("ew-resize", lambda c: draw_double_arrow(c, 90)),
        ("not-allowed", lambda c: draw_not_allowed(c)),
        ("help", lambda c: draw_help(c)),
    ]
    cell = 64
    w = cell * len(items)
    h = cell * 2
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(surf)

    # Top row: dark aurora background; Bottom row: light background
    ctx.set_source_rgb(0.043, 0.059, 0.090)
    ctx.rectangle(0, 0, w, cell)
    ctx.fill()
    ctx.set_source_rgb(0.95, 0.96, 0.97)
    ctx.rectangle(0, cell, w, cell)
    ctx.fill()

    for idx, (_, fn) in enumerate(items):
        for row in (0, 1):
            ctx.save()
            ctx.translate(idx * cell + 8, row * cell + 8)
            ctx.scale(48 / 24.0, 48 / 24.0)
            ctx.set_antialias(cairo.ANTIALIAS_BEST)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            fn(ctx)
            ctx.restore()

    surf.write_to_png(str(preview_path))


def main():
    if OUT_DIR.parent.exists():
        shutil.rmtree(OUT_DIR.parent)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # index.theme
    (OUT_DIR.parent / "index.theme").write_text(
        f"[Icon Theme]\nName={THEME_NAME}\nComment=Aurora Borealis Bibata-Modern inspired minimal cursor theme\n"
    )

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        build_cursor(tmp, "default", (4, 2), draw_default)
        build_cursor(tmp, "pointer", (8, 3), draw_pointer)
        build_cursor(tmp, "text", (12, 12), draw_text)
        build_cursor(tmp, "crosshair", (12, 12), draw_crosshair)
        build_cursor(tmp, "move", (12, 12), draw_move)
        build_cursor(tmp, "grab", (12, 12), lambda c: draw_grab(c, False))
        build_cursor(tmp, "grabbing", (12, 12), lambda c: draw_grab(c, True))
        build_cursor(tmp, "ns-resize", (12, 12), lambda c: draw_double_arrow(c, 0))
        build_cursor(tmp, "ew-resize", (12, 12), lambda c: draw_double_arrow(c, 90))
        build_cursor(tmp, "nwse-resize", (12, 12), lambda c: draw_double_arrow(c, -45))
        build_cursor(tmp, "nesw-resize", (12, 12), lambda c: draw_double_arrow(c, 45))
        build_cursor(tmp, "not-allowed", (12, 12), draw_not_allowed)
        build_cursor(tmp, "help", (4, 2), draw_help)
        build_cursor(tmp, "copy", (4, 2), draw_copy)
        build_cursor(tmp, "alias", (4, 2), draw_alias)
        build_cursor(tmp, "progress", (4, 2), draw_progress_frame, animated=True)
        build_cursor(tmp, "wait", (12, 12), draw_wait_frame, animated=True)

    symlinks = {
        "default": [
            "left_ptr", "arrow", "top_left_arrow", "right_ptr",
            "08e8e1c95fe2fc01f976f1e063a24ccd",
        ],
        "pointer": [
            "hand2", "hand1", "pointing_hand", "openhand",
            "9d800788f1b08800ae810202380a0822", "e29285e634086352946a0e7090d73106",
        ],
        "text": ["xterm", "ibeam", "vertical-text"],
        "crosshair": ["cross", "tcross", "plus", "cell"],
        "move": ["fleur", "all-scroll", "size_all", "dnd-move"],
        "grab": ["hand"],
        "grabbing": ["closedhand", "dnd-none"],
        "ns-resize": ["sb_v_double_arrow", "v_double_arrow", "n-resize", "s-resize", "row-resize", "size_ver", "double_arrow"],
        "ew-resize": ["sb_h_double_arrow", "h_double_arrow", "e-resize", "w-resize", "col-resize", "size_hor"],
        "nwse-resize": ["bd_double_arrow", "nw-resize", "se-resize", "size_fdiag", "top_left_corner", "bottom_right_corner"],
        "nesw-resize": ["fd_double_arrow", "ne-resize", "sw-resize", "size_bdiag", "top_right_corner", "bottom_left_corner"],
        "not-allowed": ["crossed_circle", "no-drop", "forbidden", "circle", "dnd-no-drop"],
        "help": ["question_arrow", "whats_this", "left_ptr_help", "d9ce0ab605698f320427677b458ad60b"],
        "copy": ["dnd-copy", "1081e37283d90000800003c07f3ef6bf"],
        "alias": ["dnd-link", "link", "3085a0e285430894940527032f8b26df"],
        "progress": ["left_ptr_watch", "half-busy", "3ecb610c1bf2410f44200f48c40d3599"],
        "wait": ["watch"],
    }

    for target, aliases in symlinks.items():
        for alias in aliases:
            link_path = OUT_DIR / alias
            if not link_path.exists():
                os.symlink(target, link_path)

    preview_path = Path(
        "/tmp/aurora_cursor_preview.png"
    )
    preview_path.parent.mkdir(parents=True, exist_ok=True)
    render_preview(preview_path)
    print(f"Built {THEME_NAME} in {OUT_DIR} ({len(list(OUT_DIR.iterdir()))} cursor entries)")


if __name__ == "__main__":
    main()
