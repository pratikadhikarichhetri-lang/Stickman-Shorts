"""Make the narration locally and free with edge-tts (Microsoft Edge neural voices).

usage:
  python voice.py lines.json out_dir --voice en-US-AndrewNeural [--rate +5%] [--only 1,4]
  python voice.py --sample "The hook line." out_dir --voices en-US-AndrewNeural,en-US-AvaNeural [--rate +5%]

lines.json is a JSON list of narration lines, in order. Each line becomes its own
file: out_dir/vo_01.mp3, vo_02.mp3, ...  --only re-voices just those line numbers.
--sample voices one line in several voices: out_dir/sample_<Name>.mp3.
Needs an internet connection. Install: pip3 install edge-tts
"""
import argparse
import asyncio
import json
import os
import sys

try:
    import edge_tts
except ImportError:
    sys.exit("edge-tts not found. Run: pip3 install edge-tts")


async def say(text, voice, rate, path):
    last = None
    for _ in range(3):
        try:
            await edge_tts.Communicate(text, voice, rate=rate).save(path)
            if os.path.getsize(path) > 1000:
                return
            last = "empty audio"
        except Exception as e:  # network hiccup: retry
            last = repr(e)
        await asyncio.sleep(1.5)
    sys.exit(f"voice failed for {os.path.basename(path)}: {last}")


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lines", nargs="?")
    ap.add_argument("out_dir")
    ap.add_argument("--voice")
    ap.add_argument("--voices")
    ap.add_argument("--sample")
    ap.add_argument("--rate", default="+5%")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    made = []
    if a.sample:
        for v in a.voices.split(","):
            name = v.split("-")[-1].replace("MultilingualNeural", "").replace("Neural", "")
            path = os.path.join(a.out_dir, f"sample_{name}.mp3")
            await say(a.sample, v.strip(), a.rate, path)
            made.append(path)
    else:
        lines = json.load(open(a.lines, encoding="utf-8"))
        only = {int(x) for x in a.only.split(",") if x.strip()}
        for i, text in enumerate(lines, 1):
            if only and i not in only:
                continue
            path = os.path.join(a.out_dir, f"vo_{i:02d}.mp3")
            await say(text, a.voice, a.rate, path)
            made.append(path)
    print(json.dumps({"made": made}))


asyncio.run(main())
