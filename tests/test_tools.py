from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from tools import render_selfplay_html as renderer
from tools import self_play


class ToolTests(unittest.TestCase):
    def test_render_without_optional_card_data(self):
        payload = {"steps": [], "final_observation": {"current": {"result": -1}}}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.json"
            source.write_text(json.dumps(payload))
            result = subprocess.run(
                [
                    sys.executable,
                    str(renderer.ROOT / "tools/render_selfplay_html.py"),
                    str(source),
                    "--out",
                    str(root / "html/replay.html"),
                    "--compact-json",
                    str(root / "json/replay.json"),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('<html lang="ja">', (root / "html/replay.html").read_text())
            self.assertEqual(
                json.loads((root / "json/replay.json").read_text())["summary"]["stepCount"], 0
            )
        self.assertEqual(renderer.card_name(741, {}), "カードID 741")
        self.assertEqual(renderer.load_cards(), {})
        self.assertEqual(renderer.load_attacks(), {})

    def test_embedded_json_cannot_close_script_tag(self):
        output = renderer.render_html(
            {"summary": {"name": "</script><script>alert(1)</script>"}, "steps": []}
        )
        self.assertNotIn("</script><script>alert(1)</script>", output)
        self.assertIn("<\\/script>", output)

    def test_self_play_releases_engine_on_agent_error(self):
        finish = Mock()
        fake_main = Mock()
        fake_main.agent.side_effect = RuntimeError("agent failed")
        game = (Mock(return_value=({"current": {}}, None)), Mock(), finish, Mock(return_value="{}"))
        with patch.object(self_play, "load_agent_modules", return_value=(fake_main, game)):
            with self.assertRaisesRegex(RuntimeError, "agent failed"):
                self_play.run_self_play(1, Path("unused.json"), Path("unused-sdk"))
        finish.assert_called_once()

    def test_self_play_rejects_nonpositive_steps_before_loading_sdk(self):
        with patch.object(self_play, "load_agent_modules") as load:
            with self.assertRaises(ValueError):
                self_play.run_self_play(0, Path("unused.json"), Path("unused-sdk"))
            load.assert_not_called()


if __name__ == "__main__":
    unittest.main()
