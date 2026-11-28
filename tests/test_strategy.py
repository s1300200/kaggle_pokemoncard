from __future__ import annotations

import json
import unittest
from pathlib import Path

from scenarios import namespace, scenarios

from agent.strategy import choose_action, reset_memory
from agent.strategy import constants as c
from agent.strategy.tactics import own_pokemon_was_knocked_out_recently


class StrategyTests(unittest.TestCase):
    def setUp(self):
        reset_memory()

    def test_original_decisions_and_selection_contract(self):
        # Golden actions captured from rules.py at commit 9dc96c0, before splitting.
        expected = json.loads(Path(__file__).with_name("expected_actions.json").read_text())
        cases = list(scenarios())
        self.assertEqual(len(cases), len(expected))
        for index, (raw, action) in enumerate(zip(cases, expected)):
            with self.subTest(case=index, context=raw["select"]["context"]):
                reset_memory()
                result = choose_action(namespace(raw))
                self.assertEqual(result, action)
                self.assertEqual(len(result), len(set(result)))
                self.assertGreaterEqual(len(result), raw["select"]["minCount"])
                self.assertLessEqual(len(result), raw["select"]["maxCount"])
                self.assertTrue(all(0 <= i < len(raw["select"]["option"]) for i in result))

    def test_empty_and_zero_capacity_selection(self):
        for raw in (
            {},
            {"select": None},
            {"select": {"option": []}},
            {"select": {"option": [{"type": c.OPT_END}], "maxCount": 0}},
        ):
            self.assertEqual(choose_action(namespace(raw)), [])

    def test_setup_prefers_dunsparce_to_abra(self):
        obs = namespace(
            {
                "select": {
                    "context": c.CTX_SETUP_ACTIVE,
                    "minCount": 1,
                    "maxCount": 1,
                    "option": [{"cardId": c.ABRA}, {"cardId": c.DUNSPARCE}],
                }
            }
        )
        self.assertEqual(choose_action(obs), [1])

    def test_optional_discard_keeps_valuable_cards(self):
        obs = namespace(
            {
                "select": {
                    "context": c.CTX_DISCARD,
                    "minCount": 0,
                    "maxCount": 2,
                    "option": [{"cardId": c.ALAKAZAM}, {"cardId": c.KADABRA}],
                }
            }
        )
        self.assertEqual(choose_action(obs), [])

    def test_knockout_memory_expires_and_resets_between_games(self):
        obs = namespace(
            {
                "current": {"yourIndex": 0, "turn": 5},
                "select": {"option": []},
                "logs": [
                    {
                        "type": 6,
                        "playerIndex": 0,
                        "fromArea": c.AREA_ACTIVE,
                        "toArea": c.AREA_DISCARD,
                    }
                ],
            }
        )
        choose_action(obs)
        obs.logs = []
        obs.current.turn = 6
        self.assertTrue(own_pokemon_was_knocked_out_recently(obs))
        obs.current.turn = 7
        self.assertFalse(own_pokemon_was_knocked_out_recently(obs))
        obs.current.turn = 6
        reset_memory()
        self.assertFalse(own_pokemon_was_knocked_out_recently(obs))


if __name__ == "__main__":
    unittest.main()
