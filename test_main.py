import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from main import LINE


def test_line_shape():
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 240


def test_mechanism_handles():
    assert "cheese drawer" in LINE and "fingerprint" in LINE and "screwdriver" in LINE
    assert "footprints" not in LINE and "no-go square" not in LINE and "clean patch" not in LINE
    assert "zookeeper" not in LINE and "tongs" not in LINE


def test_entrypoint_output(tmp_path):
    target = Path("/output/entry.txt")
    subprocess.run([sys.executable, "main.py"], check=True, cwd=Path(__file__).parent)
    assert target.read_text(encoding="utf-8") == LINE
    subprocess.run([sys.executable, "main.py"], check=True, cwd=Path(__file__).parent)
    assert target.read_text(encoding="utf-8") == LINE
