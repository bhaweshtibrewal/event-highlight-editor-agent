import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "event-highlight-editor-agent" / "scripts" / "render_plan.py"
sys.path.insert(0, str(SCRIPT.parent))
import render_plan as P  # noqa: E402

HEAD = "file,in,seconds,kind,people,consent,focus,sound\n"


def run(plan, *args, files=("a.mp4", "b, 'x'.mp4", "t.png"), raw=None, bpm="100"):
    """Empty files stand in for clips, so this needs no ffmpeg. Returns (result, render.sh or None)."""
    with tempfile.TemporaryDirectory() as tmp:
        t = pathlib.Path(tmp)
        for f in (*files, "m.m4a"):
            (t / f).write_bytes(b"")
        (t / "plan.csv").write_bytes(raw if raw is not None else plan.encode("utf-8"))
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), "plan.csv", "--bpm", bpm, "--music", "m.m4a", "--out", "r", *args],
                           capture_output=True, text=True, timeout=60, cwd=tmp)
        assert "Traceback" not in r.stderr, r.stderr
        made = t / "r" / "render.sh"
        if made.exists():
            assert subprocess.run(["sh", "-n", str(made)], timeout=60).returncode == 0
        return r, made.read_text(encoding="utf-8") if made.exists() else None


def test_bad_plans_stop_and_write_nothing():
    for plan, word in (("", "missing column"), (HEAD, "no rows"), ("file,seconds,kind\na.mp4,3,shot\n", "missing column: in"),
                       (HEAD + "a.mp4,soon,3,shot,,,,\n", "line 2"), (HEAD + "a.mp4,0,\"1,234.50\",shot,,,,\n", "line 2"),
                       (HEAD + "a.mp4,0,nan,shot,,,,\n", "line 2"), (HEAD + "a.mp4,0,0,shot,,,,\n", "more than 0"),
                       (HEAD + "gone.mp4,0,3,shot,,,,\n", "not found"), (HEAD + "a.mp4,0,3,shot,,,7,\n", "focus"),
                       (HEAD + "a.mp4,2027-05-20,3,shot,,,,\n", "line 2"), (HEAD + "a.mp4,0,3,close,Theo,,,\n", "consent")):
        r, made = run(plan)
        assert r.returncode == 2 and word in r.stderr and made is None, (plan, r.stderr)
    assert run("", raw=b"\xff\xfe\x00")[0].returncode == 2
    assert run(HEAD + "a.mp4,0,3,shot,,,,\n", "--layouts", "square")[0].returncode == 2


def test_one_row_and_a_quoted_name():
    r, made = run(HEAD + "\"b, 'x'.mp4\",1:02.5,3,shot,,,,\n")
    assert r.returncode == 0 and "-ss 62.5" in made and "-frames:v 90" in made


def test_frames_do_not_drift_from_the_beat():
    rows = [{"want": 0.9, "kind": "shot"} for _ in range(200)]
    kept, _ = P.on_the_beat(rows, 128, 30)
    beats = sum(k["beats"] for k in kept)
    assert sum(k["frames"] for k in kept) == round(beats * 60 / 128 * 30)
    assert abs(kept[-1]["first"] / 30 - (beats - kept[-1]["beats"]) * 60 / 128) <= 1 / 60 + 1e-9


def test_close_up_without_yes_is_dropped_and_said():
    r, made = run(HEAD + "a.mp4,0,3,shot,,,,\na.mp4,9,3,close,,,,\na.mp4,20,3,close,Theo,no,,\n")
    assert r.returncode == 1 and r.stdout.count("dropped line") == 2 and made.count("-ss 20 ") == 0


def test_same_moment_twice_is_named():
    r, _ = run(HEAD + "a.mp4,10,4,shot,,,,\nt.png,,2,title,,,,\na.mp4,13,3,shot,,,,\n")
    assert r.returncode == 1 and "line 4: the same moment of a.mp4 is already used on line 2" in r.stdout


def test_an_existing_folder_is_never_touched():
    with tempfile.TemporaryDirectory() as tmp:
        t = pathlib.Path(tmp)
        (t / "r").mkdir()
        (t / "r" / "keep.txt").write_text("mine", encoding="utf-8")
        (t / "m.m4a").write_bytes(b"")
        (t / "p.csv").write_text(HEAD + "m.m4a,0,3,shot,,,,\n", encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), "p.csv", "--bpm", "100", "--music", "m.m4a", "--out", "r"],
                           capture_output=True, text=True, cwd=tmp, timeout=60)
        assert r.returncode == 2 and [p.name for p in (t / "r").iterdir()] == ["keep.txt"]


def test_the_example_plan_is_sixty_seconds():
    plan = (ROOT / "examples" / "plan-60s.csv").read_text(encoding="utf-8")
    files = ("stage.mp4", "phone-door.mp4", "phone-tables.mp4", "title.png", "group-photo.jpg", "end-card.png")
    r, _ = run(plan, files=files)
    assert r.returncode == 1 and "14 cuts, 100 beats, 60.00 s" in r.stdout and "dropped line 11" in r.stdout
