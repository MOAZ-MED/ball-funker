#!/usr/bin/env python3
"""Analyze an audio file for funk-relevant features.

Usage: python analyze_audio.py song.mp3
Needs: librosa, numpy (pip install -r requirements.txt)
Prints a JSON report: tempo, key estimate, beat regularity, rhythm density, energy.
"""
import json
import sys

try:
    import numpy as np
    import librosa
except ImportError:
    print(json.dumps({
        "error": "librosa/numpy not installed",
        "fix": "pip install -r requirements.txt",
        "fallback": "Ask the user for BPM/key or analyze from a description.",
    }))
    sys.exit(1)

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MINOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def estimate_key(y, sr):
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr).mean(axis=1)
    best = (-2, None, None)
    for i in range(12):
        for name, prof in (("major", MAJOR), ("minor", MINOR)):
            c = np.corrcoef(chroma, np.roll(prof, i))[0, 1]
            if c > best[0]:
                best = (c, NOTES[i], name)
    return best[1], best[2], float(best[0])


def main(path):
    y, sr = librosa.load(path, sr=22050, mono=True)
    duration = len(y) / sr
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
    tempo = float(np.atleast_1d(tempo)[0])
    beat_times = librosa.frames_to_time(beats, sr=sr)
    intervals = np.diff(beat_times)
    regularity = float(1 - (intervals.std() / intervals.mean())) if len(intervals) > 2 else None

    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr)
    onsets_per_beat = (len(onsets) / (duration * tempo / 60)) if tempo else None

    # swing estimate: where 8th-note offbeats land between beats (0.5 = straight)
    swing = None
    if len(beat_times) > 4:
        ot = librosa.frames_to_time(onsets, sr=sr)
        ratios = []
        for a, b in zip(beat_times[:-1], beat_times[1:]):
            inside = ot[(ot > a + 0.3 * (b - a)) & (ot < a + 0.7 * (b - a))]
            ratios += [(t - a) / (b - a) for t in inside]
        if ratios:
            swing = float(np.median(ratios))

    rms = librosa.feature.rms(y=y)[0]
    sections = np.array_split(rms, 8)
    energy_curve = [round(float(s.mean()), 4) for s in sections]

    key, mode, conf = estimate_key(y, sr)
    centroid = float(librosa.feature.spectral_centroid(y=y, sr=sr).mean())

    print(json.dumps({
        "file": path,
        "duration_sec": round(duration, 1),
        "tempo_bpm": round(tempo, 1),
        "beat_regularity_0_to_1": None if regularity is None else round(regularity, 3),
        "key_estimate": f"{key} {mode}",
        "key_confidence": round(conf, 3),
        "onsets_per_beat": None if onsets_per_beat is None else round(onsets_per_beat, 2),
        "offbeat_position_0.5_is_straight": None if swing is None else round(swing, 3),
        "energy_curve_8_sections": energy_curve,
        "brightness_hz": round(centroid, 1),
        "notes": "Estimates only. Tempo may be half/double; key is a guess for dense funk harmony.",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyze_audio.py <audio-file>")
        sys.exit(1)
    main(sys.argv[1])
