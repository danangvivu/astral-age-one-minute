#!/usr/bin/env python3
"""Synthesize the original ambient soundtrack for ASTRAL AGE.

Everything here is composed from scratch in this file: no samples, no
borrowed music. A slow 80s New Age synth pad (detuned sine partials over a
four-chord loop) plus a quiet pentatonic plucked arpeggio and a few high
star-chimes, rendered to a 48 kHz stereo WAV with numpy.

Chord loop (15 s each, matching the four video scenes):
    Am9 -> Fmaj7 -> Cmaj7 -> Gadd9
"""
import math

import numpy as np

SR = 48000
DURATION = 61.0
OUT = "audio.wav"

# (name, [frequencies in Hz]) -- one chord per 15 s scene.
CHORDS = [
    ("Am9",   [110.00, 164.81, 196.00, 246.94, 293.66]),
    ("Fmaj7", [ 87.31, 130.81, 174.61, 220.00, 261.63]),
    ("Cmaj7", [130.81, 164.81, 196.00, 246.94, 293.66]),
    ("Gadd9", [ 98.00, 146.83, 196.00, 220.00, 293.66]),
]
CHORD_LEN = 15.0
# A-minor pentatonic ladder for the plucked arpeggio and the chimes.
PENTA = [440.00, 523.25, 587.33, 659.25, 783.99, 880.00]


def envelope(n, attack_s, release_s):
    """Linear attack, linear release, 1.0 in between."""
    t = np.arange(n) / SR
    env = np.ones(n)
    a = int(attack_s * SR)
    r = int(release_s * SR)
    if a > 0:
        env[:a] = np.linspace(0.0, 1.0, a)
    if r > 0:
        env[-r:] = np.linspace(1.0, 0.0, r)
    return env


def pad_voice(freq, start, length, level):
    """One detuned pad voice: fundamental + soft harmonics, slow swell."""
    n = int(length * SR)
    t = np.arange(n) / SR
    # Two slightly detuned copies give the chorus width of an 80s pad.
    sig = np.zeros(n)
    for detune, gain in ((0.0, 1.0), (0.06, 0.55), (-0.05, 0.55)):
        f = freq * (2.0 ** (detune / 1200.0))
        sig += gain * np.sin(2 * math.pi * f * t)
        sig += 0.30 * gain * np.sin(2 * math.pi * 2 * f * t)
        sig += 0.10 * gain * np.sin(2 * math.pi * 3 * f * t)
    # Slow breathing tremolo, one cycle every ~7 s.
    sig *= 0.85 + 0.15 * np.sin(2 * math.pi * t / 7.0 + freq)
    sig *= envelope(n, 2.5, 3.0)
    out = np.zeros(int(DURATION * SR))
    s = int(start * SR)
    n = min(n, len(out) - s)
    out[s:s + n] += level * sig[:n]
    return out


def pluck(freq, start, length, level):
    """One plucked note: sine + octave, exponential decay."""
    n = int(length * SR)
    t = np.arange(n) / SR
    decay = np.exp(-3.0 * t / max(length, 0.1))
    sig = np.sin(2 * math.pi * freq * t) + 0.35 * np.sin(2 * math.pi * 2 * freq * t)
    sig *= decay
    out = np.zeros(int(DURATION * SR))
    s = int(start * SR)
    if s + n <= len(out):
        out[s:s + n] += level * sig
    return out


def main():
    total = int(DURATION * SR)
    mix = np.zeros(total)

    # --- Pad: one chord per scene, overlapping into the next. ---
    for i, (_name, freqs) in enumerate(CHORDS):
        start = i * CHORD_LEN
        for f in freqs:
            mix += pad_voice(f, start, CHORD_LEN + 3.0, 0.055)

    # --- Arpeggio: eighth notes at 96 BPM (0.625 s), quiet, wandering
    # up and down the pentatonic ladder, one note per step. ---
    rng = np.random.default_rng(421337)
    step = 0.625
    idx = 2
    t = 1.0
    while t < DURATION - 1.0:
        idx += int(rng.integers(-2, 3))
        idx = max(0, min(len(PENTA) - 1, idx))
        mix += pluck(PENTA[idx], t, 1.4, 0.10)
        t += step

    # --- Star chimes: a high note every ~3.7 s, long shimmer. ---
    t = 4.0
    k = 0
    while t < DURATION - 2.0:
        note = PENTA[(k * 3 + 1) % len(PENTA)] * 2.0
        mix += pluck(note, t, 2.5, 0.05)
        t += 3.7
        k += 1

    # --- Air: very quiet lowpassed noise, the tape hiss of the stars. ---
    noise = rng.standard_normal(total)
    alpha = 0.02
    air = np.zeros(total)
    for i in range(1, total):
        air[i] = air[i - 1] + alpha * (noise[i] - air[i - 1])
    air *= 0.6 / (np.max(np.abs(air)) + 1e-9)
    mix += 0.03 * air

    # --- Master: fade in/out, peak-normalize, stereo (right delayed
    # 8 ms for a gentle width, the way a chorus pedal would). ---
    mix *= envelope(total, 1.0, 3.0)
    mix /= np.max(np.abs(mix)) + 1e-9
    mix *= 0.85
    delay = int(0.008 * SR)
    right = np.concatenate([np.zeros(delay), mix[:-delay]])
    stereo = np.stack([mix, right], axis=1)
    pcm = (np.clip(stereo, -1.0, 1.0) * 32767).astype(np.int16)

    import wave

    with wave.open(OUT, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"wrote {OUT}: {DURATION:.0f}s stereo 48kHz, peak {np.max(np.abs(mix)):.2f}")


if __name__ == "__main__":
    main()
