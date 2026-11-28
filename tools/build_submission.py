"""Build a reproducible submission ZIP from the agent and a local competition SDK."""

from __future__ import annotations

import argparse
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agent.main import read_deck_csv

LIBRARIES = {"linux-x86_64": "libcg.so", "linux-arm64": "libcg-arm64.so"}
SDK_MODULES = ("__init__.py", "api.py", "game.py", "sim.py", "utils.py")


def build_submission(sdk: Path, output: Path, target: str = "linux-x86_64") -> Path:
    """Package only runtime files; fail before writing if an input is missing."""
    read_deck_csv()
    sdk = Path(sdk).resolve()
    output = Path(output).resolve()
    library = LIBRARIES[target]
    files = {"main.py": ROOT / "agent/main.py", "deck.csv": ROOT / "agent/deck.csv"}
    files.update({f"strategy/{path.name}": path for path in (ROOT / "agent/strategy").glob("*.py")})
    files.update({f"cg/{name}": sdk / "cg" / name for name in (*SDK_MODULES, library)})
    missing = [str(path) for path in files.values() if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing submission inputs:\n" + "\n".join(missing))
    if output in (path.resolve() for path in files.values()):
        raise ValueError("Output must not overwrite a source or SDK file")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=output.parent, suffix=".zip", delete=False) as temp:
        temporary = Path(temp.name)
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, path in sorted(files.items()):
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, path.read_bytes())
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sdk", type=Path, required=True, help="Directory containing the competition cg/ package"
    )
    parser.add_argument("--out", type=Path, default=ROOT / "dist/submission.zip")
    parser.add_argument("--target", choices=LIBRARIES, default="linux-x86_64")
    args = parser.parse_args()
    print(build_submission(args.sdk, args.out, args.target))


if __name__ == "__main__":
    main()
