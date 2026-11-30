---
name: ball-funker
description: Use when the user sends a funk song (audio file, or lyrics/description) and wants it analyzed and a NEW original funk song created in the same style with the user's own changes. Outputs a funk analysis, original lyrics and chords, a ready-to-paste Suno/Udio prompt, and optionally a playable demo WAV of the groove.
---

# BALL FUNKER

Developed by MOAZBALL.

Analyze a funk song, then create a NEW original song in the same spirit with the user's requested changes.

## Hard rules

- NEVER copy the original song's lyrics, melody, or distinctive hooks. The new song is inspired by the *style* (groove, tempo, feel, structure), not a rewrite.
- Do not quote the original lyrics in the output, even when analyzing.
- Do not use artist names in the final generator prompt (Suno/Udio often reject them). Describe the sound instead ("tight 16th-note guitar scratch, slap bass, horn stabs").
- Reply in the language the user writes in. Song lyrics may be in the language the user asks for.

## Workflow

### 1. Get the input
- Audio file (mp3/wav/m4a/flac): run `python analyze_audio.py <file>` to get tempo, key estimate, beat grid, energy and rhythm density. If librosa is not installed, say so and fall back to asking the user for tempo/key, or analyze from a description.
- Lyrics or a description only: analyze from that, and mark tempo/key as estimates.

### 2. Analyze (use `funk-elements.md`)
Produce a short analysis:
- **Tempo & feel:** BPM, straight vs swung 16ths, "the one" emphasis
- **Drums:** kick/snare pattern, ghost notes, hi-hat behavior
- **Bass:** slap/finger, rhythmic pattern, register, use of rests
- **Guitar/keys:** scratch rhythm, chord type (7th, 9th, 13th), clav/Rhodes/synth role
- **Horns/extras:** stabs, call-and-response, vocal ad-libs
- **Harmony:** key, usual vamp (often 1-2 chords, e.g. i7 - IV7)
- **Structure:** intro, groove sections, breakdown, bridge, outro
- **What makes it special:** the 2-3 signature traits worth keeping

### 3. Ask / collect the user's twists
Examples: new theme, language, mood, tempo change, instrument swap, gender of vocalist, era (70s / modern nu-funk), length. If the user gave none, pick 2-3 sensible twists and state them.

### 4. Create the new song
Output, in this order:
1. **Song concept** (title, theme, mood)
2. **Structure** with bar counts
3. **Original lyrics** (with section labels)
4. **Chords & groove chart** (progression per section, bass/drum pattern in simple text grid)
5. **Generator prompt** (see below)
6. **Optional demo:** run `python render_demo.py --bpm <n> --key <note> --out demo.wav` to produce a simple playable groove demo (bass + drums + chords) and hand the file to the user.

### Generator prompt format
Keep the style prompt under ~200 characters for Suno, and put lyrics in the lyrics field:

```
Style: funk, 108 BPM, tight 16th-note guitar scratch, slap bass, punchy horn stabs, dry drums, groovy male vocal, call and response
Lyrics: [Intro] ... [Verse] ... [Chorus] ... (original lyrics with [section] tags)
```

Offer 2 variants (e.g. classic 70s vs modern nu-funk) when it helps.

## Output style
Be concise and well organized. Lead with the new song and prompt; keep analysis short unless asked to go deeper.
