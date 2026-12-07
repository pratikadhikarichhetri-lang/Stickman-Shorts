# 🎬 Stickman Story Shorts — make a story short with Claude

**What this is.** A studio in a folder. You bring an idea; Claude turns it
into a finished narrated stickman short: white-ball-head characters, one
shot per line, voice-over, sound effects and captions.

**How it works**

| Step | What happens | Who does it |
|---|---|---|
| 1 | You give an idea or a script. Claude splits it into lines and sharpens the hook. | Claude |
| 2 | **Characters.** Claude writes one image prompt per character; you generate it and pick your favourite. | You |
| 3 | **Hook test.** You make the first shot together, start to finish, to approve the look and the voice. | Both |
| 4 | **Frames.** Claude writes one image prompt per line; you generate the start frames. | You |
| 5 | **Clips.** Claude writes one video prompt per frame; you animate each one with sound effects. | You |
| 6 | **Voice-over.** Claude makes the narration on your machine, free. You just pick the voice. | Claude |
| 7 | **Final cut.** Claude checks every clip and cuts the short with voice and captions. | Claude |

**How much you generate**

| Length | Images | Clips |
|---|---|---|
| 15 s | about 7 | about 5 |
| 30 s | about 12 | about 10 |
| 60 s | about 20 | about 18 |

**What you need**
- Claude Code, with this folder opened as a project
- Any AI image generator that takes reference images, and any video
  generator that animates a start frame with sound
- Two small free tools (ffmpeg, edge-tts). Claude checks and offers to
  install them for you

**To start:** open this folder in Claude Code and type **`/animation`**.
Claude guides every step.

Music is not included. Lay any track under the finished short in your
editor if you want one.

Every video you make is kept in `projects/<name>/`: prompts, frames,
clips and the finished `final.mp4`.
