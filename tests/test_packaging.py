from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from agent.main import agent, read_deck_csv
from tools.build_submission import ROOT, SDK_MODULES, build_submission


class PackagingTests(unittest.TestCase):
    def test_deck_from_another_working_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    f"import sys; sys.path.insert(0, {str(ROOT)!r}); "
                    'from agent.main import agent; print(len(agent({"select": None})))',
                ],
                cwd=directory,
                capture_output=True,
                text=True,
                check=True,
            )
        self.assertEqual(result.stdout.strip(), "60")
        self.assertEqual(agent({}), read_deck_csv())

    def test_invalid_decks(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "deck.csv"
            for contents in ["5\n" * 59, "5\n" * 61, "5\n" * 59 + "bad\n", "5\n" * 59 + "0\n"]:
                with self.subTest(contents=contents[-8:]):
                    path.write_text(contents)
                    with self.assertRaises(ValueError):
                        read_deck_csv(path)
            path.write_text("\n".join(["5"] * 60) + "\n\n")
            self.assertEqual(len(read_deck_csv(path)), 60)

    def test_missing_sdk_does_not_create_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "result.zip"
            with self.assertRaises(FileNotFoundError):
                build_submission(Path(directory), output)
            self.assertFalse(output.exists())

    def test_reproducible_archive_and_unpacked_entry_point(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sdk = root / "sdk"
            (sdk / "cg").mkdir(parents=True)
            for name in SDK_MODULES:
                (sdk / "cg" / name).write_text("")
            # Test doubles verify packaging and dispatch, not the native engine.
            (sdk / "cg/api.py").write_text(
                "from types import SimpleNamespace\n"
                "def to_observation_class(obs):\n"
                "    return SimpleNamespace(select=SimpleNamespace(option=[]))\n"
            )
            for name in ["libcg.so", "libcg-arm64.so", "kaggle.json", ".env"]:
                (sdk / "cg" / name).write_text("test-only")
            one = build_submission(sdk, root / "one.zip")
            two = build_submission(sdk, root / "two.zip")
            self.assertEqual(one.read_bytes(), two.read_bytes())
            with zipfile.ZipFile(one) as archive:
                names = set(archive.namelist())
                self.assertTrue(
                    {"main.py", "deck.csv", "strategy/policy.py", "cg/libcg.so"} <= names
                )
                self.assertFalse({"cg/kaggle.json", "cg/.env", "cg/libcg-arm64.so"} & names)
                archive.extractall(root / "unpacked")
            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    "import main; assert len(main.agent({})) == 60; "
                    'assert main.agent({"select": {"option": []}}) == []',
                ],
                cwd=root / "unpacked",
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            arm = build_submission(sdk, root / "arm.zip", "linux-arm64")
            with zipfile.ZipFile(arm) as archive:
                self.assertIn("cg/libcg-arm64.so", archive.namelist())
                self.assertNotIn("cg/libcg.so", archive.namelist())

    def test_archive_cannot_overwrite_sdk_input(self):
        with tempfile.TemporaryDirectory() as directory:
            sdk = Path(directory)
            (sdk / "cg").mkdir()
            for name in (*SDK_MODULES, "libcg.so"):
                (sdk / "cg" / name).write_text("original")
            with self.assertRaises(ValueError):
                build_submission(sdk, sdk / "cg/libcg.so")
            self.assertEqual((sdk / "cg/libcg.so").read_text(), "original")


if __name__ == "__main__":
    unittest.main()
