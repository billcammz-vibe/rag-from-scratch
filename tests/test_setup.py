"""Stage 0 smoke tests: is the environment wired up the way later stages assume?"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_python_version():
    assert sys.version_info >= (3, 11)


def test_running_inside_virtualenv():
    # Guards against accidentally installing into the system Python.
    assert sys.prefix != sys.base_prefix


def test_package_is_importable():
    import rag

    assert Path(rag.__file__).is_relative_to(ROOT / "src")


def test_secrets_are_ignored_by_git():
    assert ".env" in (ROOT / ".gitignore").read_text().splitlines()
