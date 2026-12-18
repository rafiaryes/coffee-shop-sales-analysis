from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_readme_template_placeholders() -> None:
    content = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for required in [
        "Coffee Shop Sales Analysis",
        "Maven Analytics",
        "Google Sheets",
        "pandas",
        "[Fill after completing analysis]",
    ]:
        assert required in content
