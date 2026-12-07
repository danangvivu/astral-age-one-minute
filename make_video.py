#!/usr/bin/env python3
"""Build the ASTRAL AGE pilot video (61 s, vertical 1080x1920) from the
four original scene stills in scenes/ plus the synthesized audio.wav.

Each still becomes a 16 s slow Ken Burns shot (zoompan); the four shots are
joined with 1 s crossfades (total 61 s), an opening title and a closing
line are burned in with drawtext, and the whole thing is encoded H.264 +
AAC as video.mp4.

Run from the repository root:  python3 make_video.py
Requires: ffmpeg with libx264 + drawtext, and audio.wav next to this file
(produced by make_audio.py).
"""
import subprocess
import sys

SCENES = [
    # (file, zoom expression, x expression, y expression)
    ("scenes/scene1-dune.webp", "min(1+0.00025*on,1.12)",
     "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),            # slow push in
    ("scenes/scene2-constellation.webp", "max(1.12-0.00025*on,1.0)",
     "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),            # slow pull out
    ("scenes/scene3-crystal.webp", "min(1+0.00025*on,1.12)",
     "(iw-iw/zoom)*on/480", "ih/2-(ih/zoom/2)"),          # push in, drift right
    ("scenes/scene4-finale.webp", "min(1+0.00025*on,1.12)",
     "iw/2-(iw/zoom/2)", "(ih-ih/zoom)*(1-on/480)"),     # push in, drift up
]
FRAMES = 480          # 16 s per shot at 30 fps
FADE = 1              # 1 s crossfade between shots
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def shot_filter(scene_file, zoom, x, y):
    """One 16 s Ken Burns shot, 1080x1920, 30 fps."""
    return (
        f"[{{i}}]scale=1440:2560,"
        f"zoompan=z='{zoom}':x='{x}':y='{y}':d={FRAMES}:s=1080x1920:fps=30,"
        f"setsar=1[shot{{i}}]"
    )


def drawtext(text, font, size, y, t0, t1):
    """Title overlay visible between t0 and t1, fading 1 s in and out."""
    fade_in = f"if(lt(t,{t0 + 1}),(t-{t0}),1)"
    fade_out = f"if(gt(t,{t1 - 1}),{t1}-t,1)"
    return (
        f"drawtext=fontfile={font}:text='{text}':fontsize={size}:"
        f"fontcolor=white:shadowcolor=black@0.6:shadowx=3:shadowy=3:"
        f"x=(w-text_w)/2:y={y}:enable='between(t,{t0},{t1})':"
        f"alpha='min({fade_in},{fade_out})'"
    )


def main():
    inputs = []
    filters = []
    for i, (f, zoom, x, y) in enumerate(SCENES):
        inputs += ["-i", f]
        filters.append(shot_filter(f, zoom, x, y).format(i=i))
    inputs += ["-i", "audio.wav"]

    # Crossfade the four shots: offsets 15, 30, 45 (each join eats 1 s).
    filters.append("[shot0][shot1]xfade=transition=fade:duration=1:offset=15[x1]")
    filters.append("[x1][shot2]xfade=transition=fade:duration=1:offset=30[x2]")
    filters.append("[x2][shot3]xfade=transition=fade:duration=1:offset=45[v0]")

    # Titles: opening over the first shot, closing line over the last.
    titles = ",".join([
        drawtext("ASTRAL AGE", FONT, 110, "h*0.28", 1.5, 7),
        drawtext("a pilot in one minute of star magic", FONT_REG, 42, "h*0.28+140", 1.5, 7),
        drawtext("The stars remember her name.", FONT, 54, "h*0.80", 53, 60.5),
    ])
    filters.append(f"[v0]{titles}[v]")

    cmd = [
        "ffmpeg", "-v", "error", "-y",
        *inputs,
        "-filter_complex", ";".join(filters),
        "-map", "[v]", "-map", "4:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "128k",
        "-t", "61", "-movflags", "+faststart",
        "video.mp4",
    ]
    print("running:", " ".join(cmd[:6]), "... (full filter graph in source)")
    rc = subprocess.run(cmd).returncode
    if rc != 0:
        sys.exit(f"ffmpeg failed with exit code {rc}")
    print("wrote video.mp4")


if __name__ == "__main__":
    main()
