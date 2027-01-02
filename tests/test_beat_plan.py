import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "event-highlight-editor-agent" / "scripts"))
import beat_plan as B  # noqa: E402


def test_segments_are_whole_beats():
    out, _, total = B.snap([{"clip": "a", "seconds": "2.2", "kind": "shot"}], 100)
    assert out[0]["beats"] == 4 and abs(out[0]["seconds"] - 2.4) < 1e-9 and abs(total - 2.4) < 1e-9


def test_title_card_is_capped():
    out, _, _ = B.snap([{"clip": "t", "seconds": "9", "kind": "title"}], 120, title_max=4)
    assert out[0]["seconds"] <= 4


def test_close_up_without_consent_is_dropped():
    rows = [{"clip": "c1", "seconds": "3", "kind": "close", "people": "Speaker A", "consent": "no"},
            {"clip": "c2", "seconds": "3", "kind": "close", "people": "Speaker B", "consent": "yes"},
            {"clip": "w", "seconds": "3", "kind": "crowd", "people": "", "consent": "n/a"}]
    out, dropped, _ = B.snap(rows, 100)
    assert [o["clip"] for o in out] == ["c2", "w"] and dropped[0][0] == "c1"


def test_starts_accumulate():
    out, _, _ = B.snap([{"clip": "a", "seconds": "1.2"}, {"clip": "b", "seconds": "1.2"}], 100)
    assert out[1]["start"] == out[0]["seconds"]


def test_total_check():
    assert B.check_total(90, 85, 95) == "ok"
    assert B.check_total(80, 85, 95).startswith("short")
    assert B.check_total(99, 85, 95).startswith("long")


def test_close_up_with_no_names_is_dropped_too():
    out, dropped, _ = B.snap([{"clip": "c", "seconds": "3", "kind": "close", "people": "", "consent": ""}], 100)
    assert out == [] and dropped[0][0] == "c"


def _cli(tmp, plan, *args):
    import contextlib
    import io
    import os
    p = pathlib.Path(tmp, "plan.csv")
    p.write_text(plan, encoding="utf-8")
    old, buf = os.getcwd(), io.StringIO()
    os.chdir(tmp)
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            try:
                rc = B.main(["plan.csv", *args])
            except SystemExit as e:
                rc = e.code
    finally:
        os.chdir(old)
    return rc, buf.getvalue()


def test_the_render_plan_schema_keeps_file_and_in():
    import csv
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        rc, _ = _cli(tmp, "file,in,seconds,kind,people,consent,focus,sound\nstage.mp4,4:10,5,shot,,,0.5,\n",
                     "--bpm", "100", "--min", "1", "--max", "100", "--out", "snapped.csv")
        rows = list(csv.DictReader(open(pathlib.Path(tmp, "snapped.csv"), encoding="utf-8")))
    assert rc == 0 and rows[0]["file"] == "stage.mp4" and rows[0]["in"] == "4:10" and rows[0]["seconds"] == "4.8"


def test_bpm_out_of_range_stops_cleanly():
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        rc, text = _cli(tmp, "clip,seconds,kind\na,3,shot\n", "--bpm", "0", "--min", "1", "--max", "9")
    assert rc == 2 and "30 to 300" in text


def test_out_never_writes_over_a_file():
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        rc, text = _cli(tmp, "clip,seconds,kind\na,3,shot\n", "--bpm", "100", "--min", "1", "--max", "9", "--out", "plan.csv")
        kept = pathlib.Path(tmp, "plan.csv").read_text(encoding="utf-8")
    assert rc == 2 and "exists" in text and kept.startswith("clip,seconds")
