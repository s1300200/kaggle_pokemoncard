from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import render_selfplay_html as render


def player() -> dict:
    return {
        "active": [],
        "bench": [],
        "benchMax": 5,
        "deckCount": 60,
        "discard": [],
        "prize": [],
        "handCount": 0,
        "hand": [],
        "poisoned": False,
        "burned": False,
        "asleep": False,
        "paralyzed": False,
        "confused": False,
    }


def observation(context: int = 0) -> dict:
    return {
        "current": {
            "turn": 1,
            "turnActionCount": 1,
            "yourIndex": 0,
            "firstPlayer": 0,
            "supporterPlayed": False,
            "stadiumPlayed": False,
            "energyAttached": False,
            "retreated": False,
            "result": -1,
            "stadium": [],
            "looking": None,
            "players": [player(), player()],
        },
        "select": {
            "type": 0,
            "context": context,
            "minCount": 1,
            "maxCount": 1,
            "remainDamageCounter": 0,
            "remainEnergyCost": 0,
            "option": [{"type": 14}, {"type": 12}],
            "deck": None,
            "contextCard": None,
            "effect": None,
        },
        "logs": [],
    }


class OfficialReplayCompatibilityTests(unittest.TestCase):
    def test_skips_deck_submission_and_uses_next_step_action(self) -> None:
        empty_initial = {"current": None, "select": None, "logs": []}
        payload = {
            "schema_version": 1,
            "steps": [
                [
                    {"status": "ACTIVE", "action": [], "observation": empty_initial},
                    {"status": "INACTIVE", "action": [], "observation": empty_initial},
                ],
                [
                    {"status": "ACTIVE", "action": [99], "observation": observation()},
                    {"status": "INACTIVE", "action": [], "observation": observation()},
                ],
                [
                    {"status": "ACTIVE", "action": [1], "observation": observation()},
                    {"status": "INACTIVE", "action": [], "observation": observation()},
                ],
            ],
        }
        compact = render.compact_payload(payload, {}, {})
        self.assertEqual(len(compact["steps"]), 2)
        self.assertEqual(compact["steps"][0]["action"], [1])
        self.assertTrue(compact["steps"][0]["select"]["options"][1]["selected"])


if __name__ == "__main__":
    unittest.main()
