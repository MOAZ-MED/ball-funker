# BALL FUNKER 🎸

**Developed by MOAZBALL** | تطوير MOAZBALL

سكيل (Claude Skill) بياخد أغنية فانك، يحللها، ويألف أغنية **جديدة بالكامل** بنفس الروح والتعديلات اللي المستخدم يطلبها.

A Claude Skill that analyzes a funk song and creates a NEW original song in the same style, with your own twists.

## What you get
1. Funk analysis (tempo, groove, drums, bass, guitar/keys, harmony, structure)
2. A new song: concept, structure, original lyrics, chord and groove chart
3. A ready-to-paste **Suno / Udio prompt** (style + lyrics)
4. Optional **demo WAV** of the groove (drums + bass + chord stabs)

## Install
Copy this folder into your skills directory (for Claude Code: `~/.claude/skills/ball-funker/`), or upload the folder as a skill in Claude.

```bash
pip install -r requirements.txt   # only needed for audio analysis
```

## Usage
Send Claude an audio file (mp3/wav/m4a/flac), lyrics, or a description, plus your changes:

> "Analyze this song and make a new one about coffee in the morning, Arabic lyrics, modern nu-funk, female vocal."

Manual scripts:

```bash
python analyze_audio.py song.mp3
python render_demo.py --bpm 108 --key E --mode minor --bars 8 --out demo.wav
```

## Repo files
```
SKILL.md              # skill instructions
README.md
LICENSE
requirements.txt
.gitignore
analyze_audio.py      # tempo, key, swing, energy
render_demo.py        # groove demo WAV (numpy only)
funk-elements.md      # funk vocabulary
example-output.md     # example run
demo-groove.wav       # sample groove (E minor, 108 BPM)
```

## Notes
- The new song is **inspired by the style only**. It never copies the original lyrics or melody.
- Audio generators (Suno/Udio) are separate services: paste the generated prompt there to get a full produced song. The demo WAV is just a groove sketch.
- Tempo and key from analysis are estimates (tempo can come out half/double).

## Credits
Developed by MOAZBALL.

## License
MIT (c) MOAZBALL
