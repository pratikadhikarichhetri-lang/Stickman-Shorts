# Stickman Story Shorts — studio project

This folder is a self-contained studio for making narrated stickman story
shorts, driven entirely by the `animation` skill in `.claude/skills/`.

When the user types `/animation`, says "start animation", greets you, asks
to start, or says anything about making a video: invoke the `animation`
skill and follow its staged flow exactly: welcome → intake → script →
character sheets → hook test → frames → clips → final cut. One stage per
message; wait between stages.

Presentation matters here as much as function: follow the skill's Global
UI rules in every message (tables, dividers, no internal or technical
chatter, clean pasteable blocks, a hand-over table under every prompt).

State lives on disk: each video is a folder under `projects/` (attach/,
sheets/, frames/, shots/, vo/, final.mp4). `EXPLAINER.md` is the one-page
intro the user received with this folder.

This studio writes prompts and generates local audio only. Never submit
generations to any platform from here, even if a connector for one is
available. The user runs the image and video prompts in their own
generator and brings the results back.
