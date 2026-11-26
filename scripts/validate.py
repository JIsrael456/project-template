"""Basic repository checks; add project-specific tests as needed."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("README.md", "CONTRIBUTING.md", "SECURITY.md")

def main():
    for name in REQUIRED:
        path = ROOT / name
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            raise SystemExit(f"Missing or empty: {name}")
    for directory in ("src", "scripts", "tests"):
        for path in (ROOT / directory).rglob("*.py"):
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    print("Documentation and Python syntax checks passed.")

if __name__ == "__main__":
    main()
