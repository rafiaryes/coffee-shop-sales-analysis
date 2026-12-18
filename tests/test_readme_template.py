from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_readme_completed_portfolio_sections() -> None:
    content = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for required in [
        "Coffee Shop Sales Analysis",
        "Maven Analytics",
        "Google Sheets",
        "pandas",
        "Summary Metrics",
        "Key Insights",
        "Business Recommendations",
    ]:
        assert required in content
    assert "[Fill after completing analysis]" not in content
