import json
from pathlib import Path
import subprocess
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
NB_PATH = REPO_ROOT / "notebooks" / "01_coffee_shop_eda.ipynb"


def test_single_notebook_only_no_answer_key() -> None:
    notebooks = list((REPO_ROOT / "notebooks").glob("*.ipynb"))
    assert notebooks == [NB_PATH]


def test_notebook_has_todos_and_required_sections() -> None:
    nb = json.loads(NB_PATH.read_text(encoding="utf-8"))
    sources = "\n".join("".join(c["source"]) for c in nb["cells"])
    assert "# TODO" in sources
    for keyword in [
        "Load & Inspect",
        "Validation & Cleaning",
        "Feature Engineering",
        "Google Sheets",
        "Visualization",
        "Business Summary",
    ]:
        assert keyword in sources


def test_notebook_setup_resolves_data_from_both_cwds() -> None:
    nb = json.loads(NB_PATH.read_text(encoding="utf-8"))
    setup_code = "".join(nb["cells"][1]["source"])
    for cwd in (REPO_ROOT, REPO_ROOT / "notebooks"):
        proc = subprocess.run(
            [sys.executable, "-c", f"{setup_code}\nassert DATA_PATH.exists(), DATA_PATH"],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, proc.stderr
