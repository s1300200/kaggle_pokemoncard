from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "submissions" / "pokemon_tcg_rule_based_v1"))

import rules


def obj(**values: Any) -> SimpleNamespace:
    return SimpleNamespace(**values)


def card(card_id: int) -> SimpleNamespace:
    return obj(id=card_id, serial=card_id, playerIndex=0)


def pokemon(
    card_id: int,
    energies: list[int] | None = None,
    pre_evolution: list[int] | None = None,
    hp: int = 140,
) -> SimpleNamespace:
    return obj(
        id=card_id,
        serial=card_id,
        playerIndex=0,
        hp=hp,
        maxHp=hp,
        appearThisTurn=False,
        energies=[],
        energyCards=[card(energy) for energy in energies or []],
        tools=[],
        preEvolution=[card(pre) for pre in pre_evolution or []],
    )


def observation(
    *,
    active: SimpleNamespace,
    bench: list[SimpleNamespace] | None = None,
    hand: list[SimpleNamespace] | None = None,
    discard: list[SimpleNamespace] | None = None,
    options: list[SimpleNamespace] | None = None,
    context: int = rules.CTX_MAIN,
    turn: int = 1,
    deck_count: int = 30,
    prizes: int = 6,
    energy_attached: bool = False,
    logs: list[SimpleNamespace] | None = None,
    opponent_active: SimpleNamespace | None = None,
    opponent_bench: list[SimpleNamespace] | None = None,
) -> SimpleNamespace:
    mine = obj(
        active=[active],
        bench=bench or [],
        benchMax=5,
        deckCount=deck_count,
        discard=discard or [],
        hand=hand or [],
        handCount=len(hand or []),
        prize=[None] * prizes,
        poisoned=False,
        burned=False,
        asleep=False,
        paralyzed=False,
        confused=False,
    )
    opponent = obj(
        active=[opponent_active or pokemon(rules.ABRA)],
        bench=opponent_bench or [],
        benchMax=5,
        deckCount=30,
        discard=[],
        hand=None,
        handCount=5,
        prize=[None] * 6,
        poisoned=False,
        burned=False,
        asleep=False,
        paralyzed=False,
        confused=False,
    )
    state = obj(
        turn=turn,
        turnActionCount=1,
        yourIndex=0,
        firstPlayer=0,
        supporterPlayed=False,
        stadiumPlayed=False,
        energyAttached=energy_attached,
        retreated=False,
        result=-1,
        stadium=[],
        looking=None,
        players=[mine, opponent],
    )
    select = obj(
        type=0,
        context=context,
        minCount=1,
        maxCount=1,
        remainDamageCounter=0,
        remainEnergyCost=0,
        option=options or [],
        deck=None,
        contextCard=None,
        effect=None,
    )
    return obj(current=state, select=select, logs=logs or [])


def play_option(hand_index: int) -> SimpleNamespace:
    return obj(type=rules.OPT_PLAY, index=hand_index)


def attach_option(hand_index: int, area: int, index: int = 0) -> SimpleNamespace:
    return obj(
        type=rules.OPT_ATTACH,
        area=rules.AREA_HAND,
        index=hand_index,
        inPlayArea=area,
        inPlayIndex=index,
    )


class RulesRegressionTests(unittest.TestCase):
    def test_does_not_retreat_abra_into_another_abra(self) -> None:
        options = [obj(type=rules.OPT_RETREAT), obj(type=rules.OPT_END)]
        obs = observation(
            active=pokemon(rules.ABRA, [rules.TELEPATH_PSYCHIC]),
            bench=[pokemon(rules.ABRA)],
            options=options,
        )
        self.assertEqual(rules.choose_action(obs), [1])

    def test_keeps_intentional_early_abra_to_dunsparce_pivot(self) -> None:
        options = [obj(type=rules.OPT_RETREAT), obj(type=rules.OPT_END)]
        obs = observation(
            active=pokemon(rules.ABRA, [rules.TELEPATH_PSYCHIC]),
            bench=[pokemon(rules.DUNSPARCE)],
            options=options,
            turn=1,
        )
        self.assertEqual(rules.choose_action(obs), [0])

    def test_does_not_retreat_dunsparce_into_shaymin(self) -> None:
        options = [obj(type=rules.OPT_RETREAT), obj(type=rules.OPT_END)]
        obs = observation(
            active=pokemon(rules.DUNSPARCE, [rules.TELEPATH_PSYCHIC]),
            bench=[pokemon(rules.SHAYMIN)],
            options=options,
        )
        self.assertEqual(rules.choose_action(obs), [1])

    def test_ready_kadabra_does_not_retreat_into_ready_kadabra(self) -> None:
        options = [
            obj(type=rules.OPT_RETREAT),
            obj(type=rules.OPT_ATTACK, attackId=999),
            obj(type=rules.OPT_END),
        ]
        obs = observation(
            active=pokemon(rules.KADABRA, [rules.BASIC_PSYCHIC]),
            bench=[pokemon(rules.KADABRA, [rules.TELEPATH_PSYCHIC])],
            options=options,
        )
        self.assertEqual(rules.choose_action(obs), [1])

    def test_enriching_energy_never_draws_below_safety_floor(self) -> None:
        hand = [card(rules.ENRICHING_ENERGY), card(rules.DUDUNSPARCE)]
        option = attach_option(0, rules.AREA_BENCH)
        obs = observation(
            active=pokemon(rules.ALAKAZAM),
            bench=[pokemon(rules.DUNSPARCE)],
            hand=hand,
            options=[option, obj(type=rules.OPT_END)],
            deck_count=4,
            prizes=3,
        )
        self.assertLess(rules.score_attach(obs, option, rules.ENRICHING_ENERGY), 0)
        self.assertEqual(rules.choose_action(obs), [1])

    def test_enriching_energy_is_good_on_safe_dunsparce(self) -> None:
        hand = [card(rules.ENRICHING_ENERGY), card(rules.DUDUNSPARCE)]
        option = attach_option(0, rules.AREA_BENCH)
        obs = observation(
            active=pokemon(rules.ALAKAZAM),
            bench=[pokemon(rules.DUNSPARCE)],
            hand=hand,
            options=[option],
            deck_count=20,
        )
        self.assertGreater(rules.score_attach(obs, option, rules.ENRICHING_ENERGY), 1000)

    def test_psychic_energy_can_follow_colorless_energy_on_alakazam(self) -> None:
        hand = [card(rules.BASIC_PSYCHIC)]
        option = attach_option(0, rules.AREA_ACTIVE)
        obs = observation(
            active=pokemon(rules.ALAKAZAM, [rules.ENRICHING_ENERGY]),
            hand=hand,
            options=[option],
        )
        self.assertGreater(rules.score_attach(obs, option, rules.BASIC_PSYCHIC), 1000)

    def test_does_not_spend_telepath_energy_on_dunsparce(self) -> None:
        hand = [card(rules.TELEPATH_PSYCHIC)]
        option = attach_option(0, rules.AREA_ACTIVE)
        obs = observation(
            active=pokemon(rules.DUNSPARCE),
            hand=hand,
            options=[option, obj(type=rules.OPT_END)],
        )
        self.assertLess(rules.score_attach(obs, option, rules.TELEPATH_PSYCHIC), 0)

    def test_does_not_play_poffin_when_all_targets_are_accounted_for(self) -> None:
        hand = [card(rules.BUDDY_BUDDY_POFFIN)]
        discard = [*[card(rules.ABRA) for _ in range(4)], *[card(rules.DUNSPARCE) for _ in range(3)]]
        option = play_option(0)
        obs = observation(
            active=pokemon(rules.SHAYMIN),
            hand=hand,
            discard=discard,
            options=[option, obj(type=rules.OPT_END)],
        )
        self.assertEqual(rules.score_play(obs, rules.BUDDY_BUDDY_POFFIN), -140)

    def test_does_not_play_hilda_when_all_energy_is_accounted_for(self) -> None:
        hand = [card(rules.HILDA)]
        discard = [
            *[card(rules.BASIC_PSYCHIC) for _ in range(2)],
            card(rules.ENRICHING_ENERGY),
            *[card(rules.TELEPATH_PSYCHIC) for _ in range(4)],
        ]
        obs = observation(
            active=pokemon(rules.DUNSPARCE),
            hand=hand,
            discard=discard,
            options=[play_option(0), obj(type=rules.OPT_END)],
        )
        self.assertEqual(rules.score_play(obs, rules.HILDA), -140)

    def test_does_not_repeat_a_failed_poke_pad(self) -> None:
        hand = [card(rules.POKE_PAD)]
        logs = [
            obj(type=10, playerIndex=0, cardId=rules.POKE_PAD),
            obj(type=0, playerIndex=0),
        ]
        obs = observation(
            active=pokemon(rules.DUNSPARCE),
            hand=hand,
            options=[play_option(0), obj(type=rules.OPT_END)],
            logs=logs,
        )
        self.assertEqual(rules.score_play(obs, rules.POKE_PAD), -140)

    def test_preserves_sacred_ash_when_deck_is_getting_low(self) -> None:
        hand = [card(rules.SACRED_ASH)]
        option = obj(type=rules.OPT_CARD, area=rules.AREA_HAND, index=0, playerIndex=0)
        obs = observation(
            active=pokemon(rules.ALAKAZAM),
            hand=hand,
            discard=[card(rules.DUNSPARCE)],
            options=[option],
            context=rules.CTX_DISCARD,
            deck_count=13,
            prizes=3,
        )
        self.assertGreaterEqual(rules.discard_value(obs, option), 900)

    def test_uses_sacred_ash_instead_of_accepting_deck_out(self) -> None:
        hand = [card(rules.SACRED_ASH)]
        obs = observation(
            active=pokemon(rules.DUNSPARCE),
            hand=hand,
            discard=[card(rules.DUNSPARCE)],
            options=[play_option(0), obj(type=rules.OPT_END)],
            deck_count=0,
            prizes=3,
        )
        self.assertEqual(rules.choose_action(obs), [0])

    def test_boss_traps_dudunsparce_instead_of_abra(self) -> None:
        obs = observation(active=pokemon(rules.DUDUNSPARCE))
        self.assertGreater(
            rules.score_boss_target(obs, pokemon(rules.DUDUNSPARCE)),
            rules.score_boss_target(obs, pokemon(rules.ABRA)),
        )

    def test_does_not_bench_fezandipiti_before_a_knockout(self) -> None:
        hand = [card(rules.FEZANDIPITI_EX)]
        obs = observation(
            active=pokemon(rules.DUNSPARCE),
            hand=hand,
            options=[play_option(0), obj(type=rules.OPT_END)],
        )
        self.assertLess(rules.score_play(obs, rules.FEZANDIPITI_EX), 0)

    def test_articuno_veil_blocks_powerful_hand_against_team_rocket_mewtwo(self) -> None:
        options = [obj(type=rules.OPT_ATTACK, attackId=1072), obj(type=rules.OPT_END)]
        obs = observation(
            active=pokemon(rules.ALAKAZAM, [rules.BASIC_PSYCHIC]),
            options=options,
            opponent_active=pokemon(rules.TEAM_ROCKETS_MEWTWO_EX, hp=280),
            opponent_bench=[pokemon(rules.TEAM_ROCKETS_ARTICUNO, hp=120)],
        )
        self.assertTrue(rules.opponent_active_has_attack_effect_shield(obs))
        self.assertEqual(rules.choose_action(obs), [1])

    def test_articuno_veil_does_not_protect_evolved_team_rocket_pokemon(self) -> None:
        obs = observation(
            active=pokemon(rules.ALAKAZAM, [rules.BASIC_PSYCHIC]),
            opponent_active=pokemon(430, hp=130),
            opponent_bench=[pokemon(rules.TEAM_ROCKETS_ARTICUNO, hp=120)],
        )
        self.assertFalse(rules.opponent_active_has_attack_effect_shield(obs))

    def test_benches_fezandipiti_as_the_existing_deck_out_to_rocket_lock(self) -> None:
        hand = [card(rules.FEZANDIPITI_EX)]
        obs = observation(
            active=pokemon(rules.ALAKAZAM),
            hand=hand,
            options=[play_option(0), obj(type=rules.OPT_END)],
            opponent_active=pokemon(rules.TEAM_ROCKETS_MEWTWO_EX, hp=280),
            opponent_bench=[pokemon(rules.TEAM_ROCKETS_ARTICUNO, hp=120)],
        )
        self.assertGreater(rules.score_play(obs, rules.FEZANDIPITI_EX), 1300)

    def test_charges_fezandipiti_as_a_conventional_damage_out(self) -> None:
        hand = [card(rules.BASIC_PSYCHIC)]
        option = attach_option(0, rules.AREA_BENCH)
        obs = observation(
            active=pokemon(rules.ALAKAZAM, [rules.TELEPATH_PSYCHIC]),
            bench=[pokemon(rules.FEZANDIPITI_EX, [rules.ENRICHING_ENERGY, rules.TELEPATH_PSYCHIC])],
            hand=hand,
            options=[option, obj(type=rules.OPT_END)],
            opponent_active=pokemon(rules.TEAM_ROCKETS_MEWTWO_EX, hp=280),
            opponent_bench=[pokemon(rules.TEAM_ROCKETS_ARTICUNO, hp=120)],
        )
        self.assertGreaterEqual(rules.score_attach(obs, option, rules.BASIC_PSYCHIC), 1700)

    def test_enhanced_hammer_prioritizes_team_rocket_energy(self) -> None:
        opponent = pokemon(
            rules.TEAM_ROCKETS_MEWTWO_EX,
            [rules.PRISM_ENERGY, rules.TEAM_ROCKETS_ENERGY],
            hp=280,
        )
        options = [
            obj(type=rules.OPT_ENERGY, area=rules.AREA_ACTIVE, index=0, playerIndex=1, energyIndex=0),
            obj(type=rules.OPT_ENERGY, area=rules.AREA_ACTIVE, index=0, playerIndex=1, energyIndex=1),
        ]
        obs = observation(
            active=pokemon(rules.ALAKAZAM),
            options=options,
            context=rules.CTX_DISCARD_ENERGY,
            opponent_active=opponent,
        )
        self.assertEqual(rules.choose_action(obs), [1])

    def test_cruel_arrow_breaks_mewtwo_power_saver_support_first(self) -> None:
        options = [
            obj(type=rules.OPT_CARD, area=rules.AREA_ACTIVE, index=0, playerIndex=1),
            obj(type=rules.OPT_CARD, area=rules.AREA_BENCH, index=0, playerIndex=1),
            obj(type=rules.OPT_CARD, area=rules.AREA_BENCH, index=1, playerIndex=1),
            obj(type=rules.OPT_CARD, area=rules.AREA_BENCH, index=2, playerIndex=1),
        ]
        obs = observation(
            active=pokemon(
                rules.FEZANDIPITI_EX,
                [rules.BASIC_PSYCHIC, rules.TELEPATH_PSYCHIC, rules.ENRICHING_ENERGY],
                hp=210,
            ),
            options=options,
            context=rules.CTX_DAMAGE,
            opponent_active=pokemon(rules.TEAM_ROCKETS_MEWTWO_EX, hp=280),
            opponent_bench=[
                pokemon(rules.TEAM_ROCKETS_ARTICUNO, hp=120),
                pokemon(433, hp=30),
                pokemon(448, hp=70),
            ],
        )
        self.assertEqual(rules.opponent_team_rocket_count(obs), 4)
        self.assertEqual(rules.choose_action(obs), [2])

    def test_boss_breaks_power_saver_by_koing_the_fourth_rocket(self) -> None:
        hand = [card(rules.BOSSS_ORDERS)]
        obs = observation(
            active=pokemon(rules.KADABRA, [rules.BASIC_PSYCHIC], hp=80),
            hand=hand,
            options=[play_option(0), obj(type=rules.OPT_ATTACK, attackId=1071)],
            opponent_active=pokemon(rules.TEAM_ROCKETS_MEWTWO_EX, hp=280),
            opponent_bench=[
                pokemon(rules.TEAM_ROCKETS_ARTICUNO, hp=120),
                pokemon(433, hp=30),
                pokemon(448, hp=70),
            ],
        )
        self.assertTrue(rules.has_team_rocket_power_break_boss_target(obs))
        self.assertGreater(rules.score_play(obs, rules.BOSSS_ORDERS), 1400)
        self.assertGreater(
            rules.score_boss_target(obs, obs.current.players[1].bench[1]),
            rules.score_boss_target(obs, obs.current.players[1].bench[0]),
        )


if __name__ == "__main__":
    unittest.main()
