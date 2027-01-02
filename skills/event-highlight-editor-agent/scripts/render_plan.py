#!/usr/bin/env python3
"""Turn a highlight plan into a render script: ffmpeg cuts every clip on the beat and makes a wide and a tall film.

Usage: render_plan.py plan.csv --bpm 100 --music track.m4a --out render [--layouts wide,tall] [--fps 30]
                      [--music-in 0] [--root FOLDER] [--title-max 5] [--min 55 --max 65]

plan.csv columns
  file     video or picture, from --root (default: the folder of the plan). A title card is a picture you made
  in       where the moment starts in that file: 95.5, 1:35.5 or 0:01:35 (leave empty for a picture)
  seconds  how long you want it. It becomes whole beats
  kind     title, shot, close, crowd or end
  people, consent   who is in a close-up (a;b) and yes or no. A close-up of somebody without a yes is dropped
  focus    optional, 0 to 1: where the person stands from left to right. The tall film is cut around it
  sound    optional, yes: keep the sound of this clip, the music goes down under it

It writes render/render.sh, render/cuts.csv and render/join-*.txt and starts nothing. Read render.sh, then run it with:
sh render/render.sh. You need ffmpeg (https://ffmpeg.org). It is never installed for you. If ffprobe is there, lengths and shapes
of your files are read first. An existing output folder is never touched.
Exit 0 when the script was written, 1 when something was dropped or needs a look, 2 when the plan cannot be used.
"""
import argparse
import csv
import json
import pathlib
import shlex
import shutil
import subprocess
import sys

PICTURES = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
SIZE = {"wide": (1920, 1080), "tall": (1080, 1920)}
KINDS = {"title", "shot", "close", "crowd", "end"}
LOUD = "loudnorm=I=-14:TP=-1.5:LRA=11"


class BadPlan(Exception):
    pass


def seconds_of(text, what, line):
    parts = text.strip().split(":")
    try:
        values = [float(p) for p in parts]
        if len(values) > 3 or any(v < 0 or v != v or v == float("inf") for v in values) or any(v >= 60 for v in values[1:]):
            raise ValueError
    except ValueError:
        raise BadPlan(f"line {line}: {what} must be seconds or m:ss, for example 95.5 or 1:35.5") from None
    total = 0.0
    for v in values:
        total = total * 60 + v
    return total


def read_plan(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            names = {(n or "").strip().lower(): n for n in reader.fieldnames or []}
            missing = [n for n in ("file", "in", "seconds", "kind") if n not in names]
            if missing:
                raise BadPlan("missing column: " + ", ".join(missing))
            rows = []
            for line, raw in enumerate(reader, 2):
                r = {k: (raw[n] or "").strip() for k, n in names.items()}
                if not any(r.values()):
                    continue
                r["line"], r["kind"] = line, (r["kind"] or "shot").lower()
                if not r["file"]:
                    raise BadPlan(f"line {line}: no file. A title card needs a picture too")
                if r["kind"] not in KINDS:
                    raise BadPlan(f"line {line}: kind must be one of " + ", ".join(sorted(KINDS)))
                r["still"] = pathlib.PurePath(r["file"]).suffix.lower() in PICTURES
                r["want"] = seconds_of(r["seconds"], "seconds", line)
                if not r["want"]:
                    raise BadPlan(f"line {line}: seconds must be more than 0")
                r["at"] = 0.0 if r["still"] else seconds_of(r["in"] or "0", "in", line)
                r["focus_at"] = None
                if r.get("focus"):
                    r["focus_at"] = seconds_of(r["focus"], "focus", line)
                    if r["focus_at"] > 1:
                        raise BadPlan(f"line {line}: focus is a share from 0 (left) to 1 (right)")
                rows.append(r)
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        raise BadPlan(f"cannot read the plan: {getattr(e, 'strerror', None) or 'not a plain UTF-8 CSV'}") from None
    if not rows:
        raise BadPlan("the plan has no rows")
    return rows


def on_the_beat(rows, bpm, fps, title_max=5.0):
    """Give each kept row whole beats and exact frames. Frames come from the running total, so rounding never adds up."""
    beat, kept, dropped, beats = 60.0 / bpm, [], [], 0
    for r in rows:
        if r["kind"] == "close" and r.get("consent", "").lower() != "yes":
            dropped.append(r)
            continue
        n = max(1, round(r["want"] / beat))
        if r["kind"] == "title":
            n = min(n, max(1, int(title_max / beat)))
        first, last = round(beats * beat * fps), round((beats + n) * beat * fps)
        beats += n
        kept.append({**r, "beats": n, "first": first, "frames": last - first, "length": (last - first) / fps})
    return kept, dropped


def probe(path):
    """(seconds or None, width, height) as ffprobe sees it, or None when it cannot tell."""
    try:
        run = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                              "format=duration:stream=codec_type,width,height:stream_side_data=rotation", "-of", "json", str(path)],
                             capture_output=True, text=True, timeout=60)
        data = json.loads(run.stdout or "{}")
        video = [s for s in data.get("streams", []) if s.get("codec_type") == "video"]
        w, h = (int(video[0]["width"]), int(video[0]["height"])) if video else (0, 0)
        turn = [abs(int(d.get("rotation", 0))) for d in (video[0].get("side_data_list", []) if video else [])]
        if any(t in (90, 270) for t in turn):
            w, h = h, w
        length = data.get("format", {}).get("duration")
        return (float(length) if length else None), w, h, any(s.get("codec_type") == "audio" for s in data.get("streams", []))
    except (OSError, ValueError, KeyError, subprocess.SubprocessError):
        return None


def look(rows, use_probe):
    """What the eye misses: a clip that ends too early, one moment used twice, a missing file, no sound where sound is wanted."""
    notes, seen = [], []
    for r in rows:
        if not r["path"].is_file():
            raise BadPlan(f"line {r['line']}: file not found: {r['file']}")
        info = probe(r["path"]) if use_probe else None
        r["upright"] = bool(info and info[2] > info[1])
        if info and not r["still"] and info[0] is not None and r["at"] + r["length"] > info[0] + 0.02:
            notes.append(f"line {r['line']}: {r['file']} is {info[0]:.1f} s long, this cut needs it until {r['at'] + r['length']:.1f} s")
            r["short"] = True
        if info and r.get("sound", "").lower() == "yes" and not info[3]:
            notes.append(f"line {r['line']}: {r['file']} has no sound, so its sound cannot be kept")
            r["sound"] = ""
        for other in seen:
            if other["path"] == r["path"] and (r["still"] or (r["at"] < other["at"] + other["length"] and other["at"] < r["at"] + r["length"])):
                notes.append(f"line {r['line']}: the same moment of {r['file']} is already used on line {other['line']}")
                break
        seen.append(r)
    return notes


def picture_filter(r, layout, fps):
    w, h = SIZE[layout]
    if (layout == "wide") == r["upright"]:            # the shape does not fit: whole picture on a soft copy of itself
        if layout == "tall" and r["focus_at"] is not None:
            f = r["focus_at"]
            core = f"scale=-2:{h},crop={w}:{h}:'min(max(iw*{f:g}-{w // 2},0),iw-{w})':0"
        else:
            core = (f"split[a][b];[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=30:2,"
                    f"eq=brightness=-0.15[c];[b]scale={w}:{h}:force_original_aspect_ratio=decrease[d];[c][d]overlay=(W-w)/2:(H-h)/2")
    else:
        core = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
    return core + f",fps={fps},setsar=1,format=yuv420p"


def script(rows, layouts, music, music_in, fps):
    q = shlex.quote
    total = sum(r["frames"] for r in rows)
    length = total / fps
    base = "ffmpeg -hide_banner -loglevel error -nostdin -n"
    out = ["#!/bin/sh", "# Made by render_plan.py. It writes only next to itself and overwrites nothing.", "set -eu",
           'cd "$(dirname "$0")"', 'command -v ffmpeg >/dev/null || { echo "ffmpeg is not installed: https://ffmpeg.org"; exit 1; }',
           "mkdir parts", ""]
    talk = any(r.get("sound", "").lower() == "yes" for r in rows)
    for n, r in enumerate(rows, 1):
        src = q(str(r["path"]))
        feed = f"-loop 1 -framerate {fps} -i {src}" if r["still"] else f"-ss {r['at']:g} -i {src}"
        out.append(f"echo {q(str(n) + '/' + str(len(rows)) + ' ' + r['file'])}")
        for lay in layouts:
            out.append(f"{base} {feed} -an -sn -dn -filter_complex {q('[0:v]' + picture_filter(r, lay, fps) + '[v]')} -map '[v]' "
                       f"-frames:v {r['frames']} -c:v libx264 -preset fast -crf 14 -video_track_timescale 90000 parts/{lay}-{n:03d}.mp4")
        if talk:
            wav = f"-t {r['length']:.6f} -ar 48000 -ac 2 -c:a pcm_s16le parts/sound-{n:03d}.wav"
            if r.get("sound", "").lower() == "yes":
                out.append(f"{base} -ss {r['at']:g} -i {src} -vn -af 'afade=t=in:d=0.05,apad' {wav}")
            else:
                out.append(f"{base} -f lavfi -i anullsrc=r=48000:cl=stereo {wav}")
    fade = max(0.0, length - 1.5)
    cut = f"-ss {music_in:g} -t {length:.6f} -i {q(str(music))}"
    out += ["", "echo music: measure, then one fixed gain",
            f"M=$(ffmpeg -hide_banner -nostdin {cut} -af {LOUD}:print_format=json -f null - 2>&1)",
            "# ffmpeg also prints the tags of the music file, so only plain numbers after the last { count.",
            "M=$(printf '%s\\n' \"$M\" | awk '/[{]/{s=\"\"} {s=s $0 \"\\n\"} END{printf \"%s\", s}')",
            "get() {",
            "  V=$(printf '%s\\n' \"$M\" | sed -n \"s/.*\\\"$1\\\" : \\\"\\(.*\\)\\\".*/\\1/p\")",
            "  case $V in ''|*[!0-9.-]*) echo \"the loudness of the music could not be measured. Is it silent?\" >&2; exit 1;; esac",
            "  printf '%s' \"$V\"",
            "}",
            "I=$(get input_i); TP=$(get input_tp); LRA=$(get input_lra); THRESH=$(get input_thresh)",
            f"{base} {cut} -vn -af \"{LOUD}:linear=true:measured_I=$I:measured_TP=$TP:"
            f"measured_LRA=$LRA:measured_thresh=$THRESH,aresample=48000,apad,"
            f"afade=t=out:st={fade:.3f}:d=1.5\" -t {length:.6f} -ac 2 -c:a pcm_s16le parts/music.wav"]
    if talk:
        out += [f"{base} -f concat -i join-sound.txt -c copy parts/talk.wav",
                f"{base} -i parts/music.wav -i parts/talk.wav -filter_complex "
                "'[1:a]asplit[k][t];[0:a][k]sidechaincompress=threshold=0.02:ratio=10:attack=80:release=500[m];"
                "[m][t]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=false[a]' -map '[a]' -c:a pcm_s16le parts/mix.wav"]
    track = "parts/mix.wav" if talk else "parts/music.wav"
    middle = "+".join(f"eq(n\\,{r['first'] + r['frames'] // 2})" for r in rows)
    grid = f"4x{-(-len(rows) // 4)}"
    for lay in layouts:
        small = "scale=480:-2" if lay == "wide" else "scale=270:-2"
        out += ["", f"echo {lay} film",
                f"{base} -f concat -i join-{lay}.txt -i {track} -map 0:v -map 1:a -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p "
                f"-c:a aac -b:a 192k -movflags +faststart -t {length:.6f} {lay}.mp4",
                f"{base} -i {lay}.mp4 -vf {q(f'select={middle},{small},tile={grid}')} -frames:v 1 -update 1 {lay}-sheet.png",
                f"if command -v ffprobe >/dev/null; then N=$(ffprobe -v error -count_packets -select_streams v:0 -show_entries "
                f"stream=nb_read_packets -of csv=p=0 {lay}.mp4 | tr -dc 0-9); "
                f"[ \"$N\" = {total} ] && echo '{lay}.mp4: {total} frames, {length:.2f} s, as planned' || "
                f"{{ echo \"{lay}.mp4 has $N frames, the plan has {total}: a source file may be damaged\"; exit 1; }}; fi"]
    out += ["", "echo 'Look at the sheets first: one picture for each cut. The parts folder can go when you are happy.'"]
    return "\n".join(out) + "\n", length


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--bpm", type=float, required=True)
    ap.add_argument("--music", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--layouts", default="wide,tall")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--music-in", default="0")
    ap.add_argument("--root")
    ap.add_argument("--title-max", type=float, default=5.0, help="longest title card in seconds (default 5)")
    ap.add_argument("--min", type=float, help="shortest film you want in seconds: a shorter one is named")
    ap.add_argument("--max", type=float, help="longest film you want in seconds: a longer one is named")
    a = ap.parse_args(argv)
    try:
        if not 30 <= a.bpm <= 300 or not 10 <= a.fps <= 120:
            raise BadPlan("--bpm must be 30 to 300 and --fps 10 to 120")
        layouts = [x.strip() for x in a.layouts.split(",") if x.strip()]
        if not layouts or any(x not in SIZE for x in layouts):
            raise BadPlan("--layouts takes wide, tall or both: wide,tall")
        out, music = pathlib.Path(a.out), pathlib.Path(a.music).resolve()
        if out.exists():
            raise BadPlan(f"{a.out} exists already. Give a new folder name")
        if not music.is_file():
            raise BadPlan(f"music not found: {a.music}")
        if a.title_max <= 0:
            raise BadPlan("--title-max must be more than 0")
        rows, dropped = on_the_beat(read_plan(a.plan), a.bpm, a.fps, a.title_max)
        if not rows:
            raise BadPlan("nothing is left after the consent check")
        root = pathlib.Path(a.root) if a.root else pathlib.Path(a.plan).parent
        for r in rows:
            r["path"] = (root / r["file"]).resolve()
        has_probe = shutil.which("ffprobe") is not None
        notes = look(rows, has_probe)
        music_in = seconds_of(a.music_in, "--music-in", 0)
        text, length = script(rows, layouts, music, music_in, a.fps)
        info = probe(music) if has_probe else None
        if info and info[0] is not None and music_in + length > info[0] + 0.02:
            notes.append(f"the music ends after {info[0] - music_in:.1f} s, the film is {length:.1f} s: the end is silent")
        if a.min is not None and length < a.min - 0.005:
            notes.append(f"the film is {length:.2f} s, short by {a.min - length:.2f} s of --min {a.min:g}")
        if a.max is not None and length > a.max + 0.005:
            notes.append(f"the film is {length:.2f} s, long by {length - a.max:.2f} s over --max {a.max:g}")
        for r in dropped:
            print(f"dropped line {r['line']}: close-up in {r['file']} without a recorded yes")
        for n in notes:
            print("look at " + n)
        if any(r.get("short") for r in rows):
            raise BadPlan("fix the cuts that run past the end of their file. Nothing was written")
        out.mkdir(parents=True)
        (out / "render.sh").write_text(text, encoding="utf-8")
        names = list(layouts) + (["sound"] if "parts/talk.wav" in text else [])
        for name in names:
            ext = "wav" if name == "sound" else "mp4"
            (out / f"join-{name}.txt").write_text("".join(f"file 'parts/{name}-{n:03d}.{ext}'\n" for n in range(1, len(rows) + 1)),
                                                  encoding="utf-8")
        with open(out / "cuts.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["cut", "starts_at", "seconds", "beats", "frames", "kind", "file", "in"])
            for n, r in enumerate(rows, 1):
                w.writerow([n, f"{r['first'] / a.fps:.2f}", f"{r['length']:.2f}", r["beats"], r["frames"], r["kind"], r["file"], f"{r['at']:g}"])
    except (BadPlan, OSError) as e:
        print(f"render_plan: {e}", file=sys.stderr)
        return 2
    print(f"{len(rows)} cuts, {sum(r['beats'] for r in rows)} beats, {length:.2f} s at {a.bpm:g} bpm. Layouts: {', '.join(layouts)}."
          + ("" if has_probe else " ffprobe is not installed, so file lengths and shapes were not checked:"
                                  " a tall phone clip would be cropped as if it were wide. ffprobe comes with ffmpeg."))
    print(f"Wrote {out / 'render.sh'}. Read it, then run: sh {shlex.quote(str(out / 'render.sh'))}")
    return 1 if dropped or notes else 0


if __name__ == "__main__":
    sys.exit(main())
