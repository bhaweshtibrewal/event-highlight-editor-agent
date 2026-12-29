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
