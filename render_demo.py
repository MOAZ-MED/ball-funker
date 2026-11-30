#!/usr/bin/env python3
"""Render a simple funk groove demo (drums + bass + chord stabs) to WAV.

Usage: python render_demo.py --bpm 108 --key E --mode minor --bars 8 --out demo.wav
Needs only numpy (stdlib wave for output).
This is a groove sketch to hear the feel, not a produced song.
"""
import argparse
import wave

import numpy as np

SR = 44100
NOTE_IDX = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6,
            "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def midi_to_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(n, attack=0.002, decay=0.15):
    t = np.arange(n) / SR
    return np.minimum(t / attack, 1) * np.exp(-t / decay)


def kick(n=SR // 4):
    t = np.arange(n) / SR
    f = 120 * np.exp(-t * 25) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12)


def snare(n=SR // 6, level=1.0):
    t = np.arange(n) / SR
    noise = np.random.uniform(-1, 1, n) * np.exp(-t * 28)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return (0.8 * noise + 0.4 * tone) * level


def hat(n=SR // 20, level=0.3):
    t = np.arange(n) / SR
    return np.random.uniform(-1, 1, n) * np.exp(-t * 120) * level


def bass(freq, n):
    t = np.arange(n) / SR
    w = np.sign(np.sin(2 * np.pi * freq * t)) * 0.4 + np.sin(2 * np.pi * freq * t) * 0.6
    return w * env(n, 0.003, 0.12)


def stab(freqs, n):
    t = np.arange(n) / SR
    s = sum(np.sign(np.sin(2 * np.pi * f * t)) * 0.2 + np.sin(2 * np.pi * f * t) * 0.3
            for f in freqs)
    return s * env(n, 0.002, 0.06) / max(len(freqs), 1)


def place(buf, sig, start):
    end = min(start + len(sig), len(buf))
    if start < len(buf):
        buf[start:end] += sig[: end - start]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--bpm", type=float, default=105)
    p.add_argument("--key", default="E")
    p.add_argument("--mode", default="minor", choices=["minor", "major"])
    p.add_argument("--bars", type=int, default=8)
    p.add_argument("--swing", type=float, default=0.0, help="0 straight, 0.2 light swing")
    p.add_argument("--out", default="demo.wav")
    a = p.parse_args()

    root = NOTE_IDX[a.key.upper()] + 36  # bass register
    third = 3 if a.mode == "minor" else 4
    step = 60 / a.bpm / 4  # 16th note seconds
    step_n = int(step * SR)
    bar_steps = 16
    total = int((a.bars * bar_steps + 4) * step_n)
    drums = np.zeros(total)
    bs = np.zeros(total)
    ch = np.zeros(total)

    kick_pat = {0, 6, 10, 11}          # 16th positions in the bar
    snare_pat = {4, 12}
    ghost_pat = {7, 9, 15}
    bass_pat = [(0, 0, 3), (3, 0, 2), (6, 12, 2), (10, 0, 2), (11, 7, 2), (14, 5, 1)]
    stab_pat = {2, 5, 8, 13}

    progression = [0, 0, 5, 0] if a.mode == "minor" else [0, 0, 5, 7]  # semitone offsets per bar group

    for bar in range(a.bars):
        shift = progression[(bar // 2) % len(progression)]
        for s in range(bar_steps):
            off = (s % 2) * a.swing * step_n
            pos = int((bar * bar_steps + s) * step_n + off)
            if s in kick_pat:
                place(drums, kick() * 0.9, pos)
            if s in snare_pat:
                place(drums, snare(), pos)
            if s in ghost_pat:
                place(drums, snare(level=0.18), pos)
            place(drums, hat(level=0.5 if s % 4 == 0 else 0.25), pos)
            for st, semis, ln in bass_pat:
                if st == s:
                    f = midi_to_hz(root + shift + semis)
                    place(bs, bass(f, int(ln * step_n)) * 0.7, pos)
            if s in stab_pat:
                base = root + 24 + shift
                notes = [base, base + third, base + 7, base + 10]
                place(ch, stab([midi_to_hz(m) for m in notes], int(1.5 * step_n)) * 0.5, pos)

    mix = drums * 0.8 + bs + ch * 0.7
    mix = mix / max(np.abs(mix).max(), 1e-6) * 0.9
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"Wrote {a.out}: {a.bpm} BPM, {a.key} {a.mode}, {a.bars} bars, {len(pcm)/SR:.1f}s")


if __name__ == "__main__":
    main()
