"""Basic project structure smoke tests; run with pytest."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_required_files_exist():
    assert (ROOT / "app.py").exists()
    assert (ROOT / "templates" / "index.html").exists()
    assert (ROOT / "static" / "css" / "style.css").exists()

def test_requirements_include_flask_and_mysql_driver():
    requirements = (ROOT / "requirements.txt").read_text()
    assert "Flask" in requirements
    assert "PyMySQL" in requirements
