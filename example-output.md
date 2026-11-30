# Example output

**User:** Analyze this funk track and make a new one about a late-night road trip, modern nu-funk, female vocal.

## Analysis (short)
- 104 BPM, straight 16ths, strong emphasis on the One
- Drums: kick on 1 and the "a" of 2, snare on 2 and 4 with ghost notes
- Bass: slap riff, one bar, lots of rests
- Guitar: muted 16th scratch on a minor 9th chord
- Harmony: one-chord vamp with a IV7 lift in the chorus
- Keep: the bass-led hook, the breakdown with call and response

## New song: "Midnight Mile"
**Structure:** Intro 4 bars > Verse 8 > Chorus 8 > Verse 8 > Chorus 8 > Breakdown 4 > Final chorus 8 > Outro 4

**Lyrics (original)**
```
[Verse 1]
Headlights drawing lines across the dark
Radio low, we're running with no map
...
[Chorus]
One more mile, midnight mile
Keep the groove, keep the smile
...
```

**Chords:** Am9 (verse, 8 bars) | Am9 - D9 (chorus)

**Suno prompt**
```
Style: modern nu-funk, 104 BPM, slap bass, tight 16th guitar scratch, synth stabs, punchy dry drums, smooth female vocal, call and response
```

**Demo:** `python scripts/render_demo.py --bpm 104 --key A --mode minor --out demo.wav`
