from __future__ import annotations

from typing import Any


# Card IDs used by the Alakazam deck shared by Yushin Ito / bono / 213tubo.
BASIC_PSYCHIC = 5
MIST_ENERGY = 11
ENRICHING_ENERGY = 13
SPIKY_ENERGY = 14
TEAM_ROCKETS_ENERGY = 15
PRISM_ENERGY = 16
GROW_GRASS_ENERGY = 18
TELEPATH_PSYCHIC = 19
ROCK_FIGHTING_ENERGY = 20
DUDUNSPARCE = 66
FEZANDIPITI_EX = 140
DUNSPARCE = 305
CRUSTLE = 345
SHAYMIN = 343
TEAM_ROCKETS_ARTICUNO = 414
TEAM_ROCKETS_MEWTWO_EX = 431
ABRA = 741
KADABRA = 742
ALAKAZAM = 743
RARE_CANDY = 1079
ENHANCED_HAMMER = 1081
BUDDY_BUDDY_POFFIN = 1086
NIGHT_STRETCHER = 1097
SACRED_ASH = 1129
POKE_PAD = 1152
BOSSS_ORDERS = 1182
LANAS_AID = 1184
XEROSICS_MACHINATIONS = 1197
HILDA = 1225
DAWN = 1231
NIGHTTIME_MINE = 1266
MEGA_STARMIE_EX = 1031
KADABRA_ATTACK_DAMAGE = 30

CORE_TARGET_PRIORITY = {
    TEAM_ROCKETS_MEWTWO_EX: 620,
    TEAM_ROCKETS_ARTICUNO: 540,
    ALAKAZAM: 500,
    FEZANDIPITI_EX: 450,
    MEGA_STARMIE_EX: 440,
    190: 420,  # Archaludon ex
    648: 420,  # Marnie's Grimmsnarl ex
    756: 420,  # Mega Kangaskhan ex
    381: 400,  # Cynthia's Garchomp ex
}

KNOWN_EX = {FEZANDIPITI_EX, TEAM_ROCKETS_MEWTWO_EX, MEGA_STARMIE_EX, 190, 648, 756, 381}
SPECIAL_ENERGIES = {9, 10, MIST_ENERGY, 12, ENRICHING_ENERGY, SPIKY_ENERGY, 15, 16, 17, GROW_GRASS_ENERGY, TELEPATH_PSYCHIC, ROCK_FIGHTING_ENERGY}
ALAKAZAM_LINE = {ABRA, KADABRA, ALAKAZAM}
ALAKAZAM_ATTACK_ENERGIES = {BASIC_PSYCHIC, TELEPATH_PSYCHIC}
OWN_ENERGIES = {BASIC_PSYCHIC, ENRICHING_ENERGY, TELEPATH_PSYCHIC}
OWN_POKEMON = {DUDUNSPARCE, FEZANDIPITI_EX, DUNSPARCE, SHAYMIN, ABRA, KADABRA, ALAKAZAM}
OWN_EVOLUTION_POKEMON = {DUDUNSPARCE, KADABRA, ALAKAZAM}
POKE_PAD_TARGETS = OWN_POKEMON - {FEZANDIPITI_EX}
POFFIN_TARGETS = {DUNSPARCE, ABRA}
OWN_DECK_CARD_COUNTS = {
    BASIC_PSYCHIC: 2,
    ENRICHING_ENERGY: 1,
    TELEPATH_PSYCHIC: 4,
    DUDUNSPARCE: 2,
    FEZANDIPITI_EX: 1,
    DUNSPARCE: 3,
    SHAYMIN: 1,
    ABRA: 4,
    KADABRA: 4,
    ALAKAZAM: 4,
}
EFFECT_SHIELD_ENERGIES = {MIST_ENERGY}
TEAM_ROCKET_BASIC_POKEMON = {
    24, 399, 400, 407, 408, TEAM_ROCKETS_ARTICUNO, 425, 426, 429,
    TEAM_ROCKETS_MEWTWO_EX, 432, 433, 434, 440, 448, 450, 453, 456,
    459, 461, 463, 464, 468, 470, 473, 873, 881,
}
TEAM_ROCKET_POKEMON = TEAM_ROCKET_BASIC_POKEMON | {
    401, 409, 427, 428, 430, 435, 436, 441, 442, 449, 451, 452,
    454, 455, 457, 458, 460, 462, 469, 471, 474, 475, 874, 882, 891,
}
REGULAR_ATTACK_REQUIREMENTS = {
    ABRA: 1,
    KADABRA: 1,
    DUNSPARCE: 2,
    SHAYMIN: 2,
    DUDUNSPARCE: 3,
    FEZANDIPITI_EX: 3,
}
REGULAR_ATTACK_DAMAGE = {
    ABRA: 10,
    KADABRA: 30,
    DUNSPARCE: 20,
    SHAYMIN: 30,
    DUDUNSPARCE: 90,
    FEZANDIPITI_EX: 100,
}
BENCH_DAMAGE_THREATS = {MEGA_STARMIE_EX}
TERA_POKEMON = {
    30,
    40,
    52,
    83,
    96,
    99,
    108,
    117,
    121,
    130,
    153,
    154,
    161,
    176,
    189,
    193,
    210,
    223,
    229,
    231,
    236,
    239,
    241,
    243,
    244,
    246,
    248,
    249,
    316,
    320,
    957,
    979,
}
_RECENT_KO_TURN_BY_PLAYER: dict[int, int] = {}

ENERGY_DISCARD_PRIORITY = {
    TEAM_ROCKETS_ENERGY: 0,
    MIST_ENERGY: 10,
    PRISM_ENERGY: 20,
    SPIKY_ENERGY: 30,
    GROW_GRASS_ENERGY: 45,
    ROCK_FIGHTING_ENERGY: 50,
    TELEPATH_PSYCHIC: 60,
    ENRICHING_ENERGY: 70,
}

RETREAT_COST = {
    DUNSPARCE: 1,
    ABRA: 1,
    KADABRA: 1,
    ALAKAZAM: 1,
    DUDUNSPARCE: 3,
    SHAYMIN: 1,
    FEZANDIPITI_EX: 1,
}

OPPONENT_RETREAT_COST = {
    DUDUNSPARCE: 3,
    TEAM_ROCKETS_ARTICUNO: 1,
    TEAM_ROCKETS_MEWTWO_EX: 3,
    117: 1,  # Cornerstone Mask Ogerpon ex
    190: 2,  # Archaludon ex
    344: 2,  # Dwebble
    CRUSTLE: 3,
    360: 1,  # Misty's Staryu
    361: 1,  # Misty's Starmie
    379: 1,  # Cynthia's Gible
    380: 1,  # Cynthia's Gabite
    381: 0,  # Cynthia's Garchomp ex
    646: 1,  # Marnie's Impidimp
    647: 1,  # Marnie's Morgrem
    648: 2,  # Marnie's Grimmsnarl ex
    756: 3,  # Mega Kangaskhan ex
    MEGA_STARMIE_EX: 2,
}


# Numeric enum values from cg.api. Keeping them local lets this module be tested
# without importing the native battle library on macOS.
AREA_DECK = 1
AREA_HAND = 2
AREA_DISCARD = 3
AREA_ACTIVE = 4
AREA_BENCH = 5
AREA_PRIZE = 6
AREA_STADIUM = 7
AREA_LOOKING = 12

CTX_MAIN = 0
CTX_SETUP_ACTIVE = 1
CTX_SETUP_BENCH = 2
CTX_SWITCH = 3
CTX_TO_ACTIVE = 4
CTX_TO_BENCH = 5
CTX_TO_FIELD = 6
CTX_TO_HAND = 7
CTX_DISCARD = 8
CTX_TO_DECK = 9
CTX_TO_DECK_BOTTOM = 10
CTX_TO_PRIZE = 11
CTX_NOT_MOVE = 12
CTX_DAMAGE_COUNTER = 13
CTX_DAMAGE_COUNTER_ANY = 14
CTX_DAMAGE = 15
CTX_REMOVE_DAMAGE_COUNTER = 16
CTX_HEAL = 17
CTX_EVOLVES_FROM = 18
CTX_EVOLVES_TO = 19
CTX_EFFECT_TARGET = 25
CTX_DISCARD_ENERGY_CARD = 26
CTX_DISCARD_TOOL_CARD = 27
CTX_DISCARD_CARD_OR_ATTACHED_CARD = 29
CTX_DISCARD_ENERGY = 30
CTX_TO_HAND_ENERGY = 31
CTX_TO_DECK_ENERGY = 32
CTX_ATTACK = 35
CTX_EVOLVE = 37
CTX_DRAW_COUNT = 38
CTX_DAMAGE_COUNTER_COUNT = 39
CTX_REMOVE_DAMAGE_COUNTER_COUNT = 40
CTX_IS_FIRST = 41
CTX_MULLIGAN = 42
CTX_ACTIVATE = 43
CTX_FIRST_EFFECT = 44
CTX_MORE_DEVOLVE = 45
CTX_COIN_HEAD = 46

OPT_NUMBER = 0
OPT_YES = 1
OPT_NO = 2
OPT_CARD = 3
OPT_TOOL_CARD = 4
OPT_ENERGY_CARD = 5
OPT_ENERGY = 6
OPT_PLAY = 7
OPT_ATTACH = 8
OPT_EVOLVE = 9
OPT_ABILITY = 10
OPT_DISCARD = 11
OPT_RETREAT = 12
OPT_ATTACK = 13
OPT_END = 14
OPT_SKILL = 15
OPT_SPECIAL_CONDITION = 16


SETUP_ACTIVE_PRIORITY = {
    DUNSPARCE: 1000,
    ABRA: 800,
    FEZANDIPITI_EX: 450,
    SHAYMIN: 0,
}

SETUP_BENCH_PRIORITY = {
    ABRA: 1000,
    DUNSPARCE: 800,
    SHAYMIN: 0,
    FEZANDIPITI_EX: 0,
}

SEARCH_PRIORITY = {
    ALAKAZAM: 1000,
    KADABRA: 920,
    ABRA: 900,
    RARE_CANDY: 880,
    TELEPATH_PSYCHIC: 820,
    DUDUNSPARCE: 650,
    DUNSPARCE: 620,
    POKE_PAD: 580,
    BUDDY_BUDDY_POFFIN: 570,
    BASIC_PSYCHIC: 520,
    ENRICHING_ENERGY: 510,
    BOSSS_ORDERS: 420,
    XEROSICS_MACHINATIONS: 400,
    NIGHT_STRETCHER: 370,
    ENHANCED_HAMMER: 340,
    SACRED_ASH: 250,
    LANAS_AID: 240,
    NIGHTTIME_MINE: 150,
    SHAYMIN: 120,
    FEZANDIPITI_EX: 110,
}

DISCARD_PRIORITY = {
    ENHANCED_HAMMER: 160,
    LANAS_AID: 180,
    SACRED_ASH: 200,
    SHAYMIN: 220,
    FEZANDIPITI_EX: 230,
    DUNSPARCE: 260,
    DUDUNSPARCE: 300,
    BASIC_PSYCHIC: 330,
    ENRICHING_ENERGY: 340,
    NIGHTTIME_MINE: 350,
    NIGHT_STRETCHER: 360,
    BOSSS_ORDERS: 420,
    XEROSICS_MACHINATIONS: 430,
    BUDDY_BUDDY_POFFIN: 460,
    POKE_PAD: 500,
    TELEPATH_PSYCHIC: 620,
    RARE_CANDY: 700,
    HILDA: 720,
    DAWN: 740,
    ABRA: 820,
    KADABRA: 900,
    ALAKAZAM: 1000,
}


def choose_action(obs: Any) -> list[int]:
    select = getattr(obs, "select", None)
    if select is None:
        return []

    remember_recent_knockouts(obs)

    options = list(getattr(select, "option", []) or [])
    if not options:
        return []

    context = enum_value(getattr(select, "context", None))
    min_count = int(getattr(select, "minCount", 0) or 0)
    max_count = int(getattr(select, "maxCount", len(options)) or 0)
    max_count = min(max_count, len(options))

    if max_count <= 0:
        return []

    if context == CTX_MAIN:
        return [best_index(options, lambda i, o: score_main_option(obs, o))]

    if context == CTX_SETUP_ACTIVE:
        return choose_ranked(obs, SETUP_ACTIVE_PRIORITY, min_count, max_count)

    if context in (CTX_SETUP_BENCH, CTX_TO_BENCH, CTX_TO_FIELD):
        return choose_bench_cards(obs, min_count, max_count)

    if context == CTX_ACTIVATE:
        return choose_activation_response(obs, options)

    if context in (CTX_IS_FIRST, CTX_FIRST_EFFECT, CTX_COIN_HEAD):
        return choose_yes_no(options, prefer_yes=True)

    if context in (CTX_MULLIGAN, CTX_MORE_DEVOLVE):
        return choose_yes_no(options, prefer_yes=False)

    if context in (CTX_TO_HAND, CTX_TO_HAND_ENERGY):
        return choose_ranked(obs, recovery_priorities(obs) if is_recovery_effect(obs) else search_priorities(obs), min_count, max_count)

    if context in (CTX_DISCARD, CTX_TO_DECK, CTX_TO_DECK_BOTTOM, CTX_TO_PRIZE):
        if context in (CTX_TO_DECK, CTX_TO_DECK_BOTTOM) and is_recovery_effect(obs):
            return choose_ranked(obs, recovery_priorities(obs), min_count, max_count)
        return choose_low_value_cards(obs, min_count, max_count)

    if context in (
        CTX_DAMAGE,
        CTX_DAMAGE_COUNTER,
        CTX_DAMAGE_COUNTER_ANY,
        CTX_EFFECT_TARGET,
    ):
        return choose_targets(obs, min_count, max_count)

    if context in (CTX_EVOLVES_FROM, CTX_EVOLVES_TO, CTX_EVOLVE):
        return choose_ranked(obs, SEARCH_PRIORITY, min_count, max_count)

    if context in (CTX_DISCARD_ENERGY_CARD, CTX_DISCARD_TOOL_CARD, CTX_DISCARD_CARD_OR_ATTACHED_CARD, CTX_DISCARD_ENERGY):
        return choose_low_value_cards(obs, min_count, max_count)

    if context == CTX_ATTACK:
        return [best_index(options, lambda i, o: score_attack_option(o))]

    if context in (CTX_DRAW_COUNT, CTX_DAMAGE_COUNTER_COUNT, CTX_REMOVE_DAMAGE_COUNTER_COUNT):
        return choose_number(options, prefer_high=True)

    if context == CTX_SWITCH or context == CTX_TO_ACTIVE:
        return choose_switch_target(obs, min_count, max_count)

    return choose_by_generic_score(obs, min_count, max_count)


def score_main_option(obs: Any, option: Any) -> int:
    option_type = enum_value(getattr(option, "type", None))
    card_id = option_card_id(obs, option)

    if option_type == OPT_PLAY:
        return score_play(obs, card_id)
    if option_type == OPT_ATTACH:
        return score_attach(obs, option, card_id)
    if option_type == OPT_EVOLVE:
        return score_evolve(obs, card_id)
    if option_type == OPT_ABILITY:
        return score_ability_action(obs, option)
    if option_type == OPT_ATTACK:
        return score_attack_action(obs, option)
    if option_type == OPT_RETREAT:
        return score_retreat(obs)
    if option_type == OPT_END:
        return 0
    if option_type == OPT_DISCARD:
        return 100
    return SEARCH_PRIORITY.get(card_id, 10)


def score_play(obs: Any, card_id: int | None) -> int:
    mine = board_mine(obs)
    opponent = player_state(obs, 1 - mine)
    bench_space = available_bench_space(obs, mine)
    supporter_played = bool(getattr(current_state(obs), "supporterPlayed", False))
    preserve_hand = should_preserve_hand_for_alakazam(obs)
    low_deck = own_deck_count(obs)
    safe_floor = deck_safety_floor(obs)
    hand_has_attack_energy = count_hand(obs, BASIC_PSYCHIC) + count_hand(obs, TELEPATH_PSYCHIC) > 0
    line_need = needs_evolution_piece(obs) or needs_alakazam_line_cards(obs)
    energy_shortage = psychic_energy_shortage(obs)

    if card_id == RARE_CANDY:
        if count_in_play(obs, mine, ABRA) and count_hand(obs, ALAKAZAM):
            return 1360 if preserve_hand else 1240
        return 420 if preserve_hand else 980
    if card_id == BUDDY_BUDDY_POFFIN:
        if not has_possible_poffin_target(obs):
            return -140
        if preserve_hand:
            return 360 if needs_poffin_targets(obs) else 300
        if low_deck <= safe_floor:
            return -140
        if bench_space <= 0:
            return 80
        if low_deck <= safe_floor + 2:
            return 320 if needs_poffin_targets(obs) else 80
        if needs_poffin_targets(obs):
            return 1180 if bench_space >= 2 else 940
        return score_compression_play(obs, 680)
    if card_id == POKE_PAD:
        if not has_possible_deck_card(obs, POKE_PAD_TARGETS) or search_failed_recently(obs, POKE_PAD):
            return -140
        if low_deck <= safe_floor:
            return -140
        if preserve_hand:
            return 1180 if line_need else 760
        if low_deck <= safe_floor + 2 and not line_need:
            return 60
        return 1010 if line_need else score_compression_play(obs, 560)
    if card_id == DAWN:
        if supporter_played:
            return -50
        if not has_possible_deck_card(obs, OWN_POKEMON):
            return -140
        if low_deck <= safe_floor:
            return -140
        if preserve_hand and low_deck <= safe_floor + 3:
            return 160
        if preserve_hand:
            return 1320
        if low_deck <= safe_floor + 1 and not line_need:
            return -80
        return 1080 if line_need else 420
    if card_id == HILDA:
        if supporter_played:
            return -50
        if not has_possible_deck_card(obs, OWN_EVOLUTION_POKEMON) or not has_possible_deck_card(obs, OWN_ENERGIES):
            return -140
        if energy_shortage and not hand_has_attack_energy:
            return 1260 if low_deck > safe_floor else 520
        if low_deck <= safe_floor:
            return -140
        if preserve_hand and low_deck <= safe_floor + 3:
            return 160
        if preserve_hand:
            return 1280
        if low_deck <= safe_floor + 1 and not line_need:
            return -80
        return 1040 if line_need else 400
    if card_id == ENHANCED_HAMMER:
        if opponent_active_has_attack_effect_shield(obs):
            return 1660
        if opponent_has_attack_effect_shield(obs):
            return 1480
        if preserve_hand:
            return 320 if opponent_has_special_energy(opponent) else 120
        return 900 if opponent_has_special_energy(opponent) else 230
    if card_id == XEROSICS_MACHINATIONS:
        if supporter_played:
            return -50
        opp_hand = getattr(opponent, "handCount", 0) if opponent else 0
        if opponent_prizes_left(obs) <= 2 and opp_hand >= 3:
            return 980
        return 900 if opp_hand >= 5 and not needs_evolution_piece(obs) else 360
    if card_id == BOSSS_ORDERS:
        if supporter_played:
            return -50
        if opponent and getattr(opponent, "bench", []):
            if has_team_rocket_power_break_boss_target(obs):
                return 1460
            if own_prizes_left(obs) <= 1 and has_kadabra_boss_ko_target(obs):
                return 1260
            if has_boss_trap_target(obs):
                if preserve_hand:
                    return 620
                return 1060 if active_alakazam_can_attack(obs) else 820
            if not active_alakazam_can_attack(obs):
                return 110
            if has_high_value_boss_target(obs):
                return 1220 if preserve_hand else 880
            return 420 if preserve_hand else 700
        return 350
    if card_id == NIGHTTIME_MINE:
        if opponent_stadium_in_play(obs):
            return 620 if preserve_hand else 980
        if opponent_has_tera_pokemon(obs) and not own_stadium_in_play(obs):
            return 580 if preserve_hand else 920
        return -80
    if card_id in (NIGHT_STRETCHER, LANAS_AID, SACRED_ASH):
        recovery_score = score_recovery_card(obs, card_id)
        if own_pokemon_was_knocked_out_recently(obs) and discard_has_alakazam_line(obs):
            recovery_score += 520
        if energy_shortage and board_has_discard(obs, {BASIC_PSYCHIC}):
            recovery_score = max(recovery_score, 1180)
        if card_id == SACRED_ASH and low_deck == 0 and discard_pokemon_count(obs) > 0:
            return 2200
        if preserve_hand:
            if card_id == SACRED_ASH and low_deck <= safe_floor + 2 and discard_pokemon_count(obs) > 0:
                return min(recovery_score, 1600)
            if own_pokemon_was_knocked_out_recently(obs) and discard_has_alakazam_line(obs):
                return min(recovery_score, 760)
            return min(recovery_score, 420 if discard_has_alakazam_line(obs) else 360)
        return recovery_score
    if card_id == FEZANDIPITI_EX:
        if not bench_space:
            return 20
        if team_rocket_lock_present(obs):
            return 1360
        if own_pokemon_was_knocked_out_recently(obs):
            return 1180 if low_deck > safe_floor else 620
        if preserve_hand:
            return 40
        return -80
    if card_id == ABRA:
        if preserve_hand:
            return 220
        return 900 if bench_space and count_in_play(obs, mine, ABRA) < 3 else 210
    if card_id == DUNSPARCE:
        if preserve_hand:
            return 180
        return 620 if bench_space and count_in_play(obs, mine, DUNSPARCE) < 2 else 160
    if card_id == SHAYMIN:
        if not bench_space:
            return 20
        if opponent_has_pokemon(obs, BENCH_DAMAGE_THREATS):
            return 1120
        if own_board_pokemon_count(obs) <= 1:
            return 680
        if preserve_hand:
            return 100
        return 80
    return SEARCH_PRIORITY.get(card_id, 50)


def score_attach(obs: Any, option: Any, card_id: int | None) -> int:
    target = target_pokemon(obs, option)
    target_id = getattr(target, "id", None)
    target_energies = attached_energy_count(target)
    bench_space = available_bench_space(obs, board_mine(obs))

    # Repelling Veil turns Powerful Hand off against Basic Team Rocket
    # Pokémon. Build a conventional-damage out without changing the deck.
    if team_rocket_lock_present(obs) and target_id in (FEZANDIPITI_EX, DUDUNSPARCE):
        required = REGULAR_ATTACK_REQUIREMENTS[target_id]
        if target_energies >= required:
            return -120
        if card_id == ENRICHING_ENERGY and not can_draw_safely(obs, 4):
            return -180
        urgency = 1700 if target_energies == required - 1 else 1440
        if target_id == DUDUNSPARCE:
            urgency -= 180
        return urgency

    # The Alakazam line only needs 1 Psychic-providing Energy per Pokemon.
    # Colorless-only Energy must not block a later Psychic attachment.
    if target_id in ALAKAZAM_LINE:
        if has_attack_energy(target):
            return -120
        if card_id == ENRICHING_ENERGY:
            return -180
        if card_id not in ALAKAZAM_ATTACK_ENERGIES:
            return -80
        if target_id == ALAKAZAM and target == active_pokemon(obs, board_mine(obs)):
            if team_rocket_lock_present(obs) and opponent_active_has_attack_effect_shield(obs):
                return 620
            return 1700

    if card_id == ENRICHING_ENERGY:
        if not can_draw_safely(obs, 4):
            return -180
        if target_id == DUDUNSPARCE:
            return 1320 if target_energies == 0 else 760
        if target_id == DUNSPARCE and target_energies == 0 and count_hand(obs, DUDUNSPARCE):
            return 1120
    if should_preserve_hand_for_alakazam(obs):
        return 260
    if card_id == TELEPATH_PSYCHIC:
        if target_id in (ABRA, KADABRA, ALAKAZAM):
            return 1180 if bench_space else 1050
        return -120
    if card_id == BASIC_PSYCHIC:
        if target_id == ALAKAZAM:
            return 1080
        if target_id in (KADABRA, ABRA):
            return 1040 if target_energies == 0 else 840
        return -100
    if card_id == ENRICHING_ENERGY:
        # Draw before exact search is usually better when the target is not urgent.
        return 940 if target_energies == 0 else 520
    return 500


def score_evolve(obs: Any, card_id: int | None) -> int:
    if card_id == ALAKAZAM:
        return 1500 if should_preserve_hand_for_alakazam(obs) else 1300
    if card_id == KADABRA:
        if should_preserve_hand_for_alakazam(obs):
            return 520
        return 1200
    if card_id == DUDUNSPARCE:
        if should_preserve_hand_for_alakazam(obs):
            return 520
        return 900
    return SEARCH_PRIORITY.get(card_id, 200)


def score_attack_option(option: Any) -> int:
    attack_id = getattr(option, "attackId", None)
    if attack_id is None:
        return 680
    # Alakazam's Hand Power is the deck's primary finisher in local card data.
    if attack_id in (1072, 2072):
        return 1100
    return 700 + int(attack_id or 0) % 100


def score_ability_action(obs: Any, option: Any) -> int:
    ability_user = option_target_card_or_pokemon(obs, option)
    ability_id = getattr(ability_user, "id", None)
    deck_count = own_deck_count(obs)
    if ability_id == DUDUNSPARCE:
        if team_rocket_lock_present(obs) and attached_energy_count(ability_user) > 0:
            return -140
        if deck_count <= 0:
            return -140
        if run_away_draw_supports_kadabra_ko(obs, option):
            return 1480
        if has_run_away_draw_loop(obs):
            return 1460 if should_preserve_hand_for_alakazam(obs) else 1120
        if not can_draw_safely(obs, 3):
            return -100
        if deck_count <= deck_safety_floor(obs) + 3 and not should_preserve_hand_for_alakazam(obs):
            return 160
        if psychic_energy_shortage(obs):
            return 1080
        if needs_alakazam_line_cards(obs):
            return 980
        return 940
    if ability_id == FEZANDIPITI_EX:
        if not can_draw_safely(obs, 3):
            return -100
        if deck_count <= deck_safety_floor(obs) + 3 and not should_preserve_hand_for_alakazam(obs):
            return 160
    if should_preserve_hand_for_alakazam(obs):
        return 1420
    return 760


def score_attack_action(obs: Any, option: Any) -> int:
    active = active_pokemon(obs, board_mine(obs))
    active_id = getattr(active, "id", None)
    if active_id == ALAKAZAM:
        if opponent_active_has_attack_effect_shield(obs):
            return -120
        return 900 + min(12, own_hand_count(obs)) * 70
    if active_id == FEZANDIPITI_EX and team_rocket_lock_present(obs):
        return 1660
    if opponent_active_has_attack_effect_shield(obs) and regular_attacker_is_ready(active):
        return 1280
    if active_id == FEZANDIPITI_EX and getattr(active_pokemon(obs, 1 - board_mine(obs)), "id", None) == CRUSTLE:
        return 40
    if active_id in (KADABRA, DUDUNSPARCE):
        return 760
    return 620


def score_retreat(obs: Any) -> int:
    mine = board_mine(obs)
    active = active_pokemon(obs, mine)
    active_id = getattr(active, "id", None)
    bench = bench_pokemon(obs, mine)

    if active_id == ALAKAZAM and opponent_active_has_attack_effect_shield(obs):
        if any(regular_attacker_is_ready(p) for p in bench):
            return 1250
    if active_id == ALAKAZAM and not has_attack_energy(active):
        if any(getattr(p, "id", None) == ALAKAZAM and has_attack_energy(p) for p in bench):
            return 980
        if any(getattr(p, "id", None) == KADABRA and has_attack_energy(p) for p in bench):
            return 900

    active_is_ready_attacker = active_id in (KADABRA, ALAKAZAM) and has_attack_energy(active)
    if not active_is_ready_attacker:
        if any(getattr(p, "id", None) == ALAKAZAM and has_attack_energy(p) for p in bench):
            return 1200
        if any(getattr(p, "id", None) == KADABRA and has_attack_energy(p) for p in bench):
            return 920

    if not active_is_ready_attacker and energy_attach_available(obs) and hand_has_attack_energy(obs):
        if any(getattr(p, "id", None) == ALAKAZAM for p in bench):
            return 1050
        if any(getattr(p, "id", None) == KADABRA for p in bench):
            return 880

    # On the opening turns, spending Abra's attached Energy to establish a
    # Dunsparce pivot is intentional. Never retreat into another Abra, though.
    if active_id == ABRA and should_use_dunsparce_line_as_early_pivot(obs):
        if any(getattr(p, "id", None) == DUNSPARCE for p in bench):
            return 720

    player = player_state(obs, mine)
    if player is not None and any(
        bool(getattr(player, condition, False))
        for condition in ("poisoned", "burned", "confused")
    ):
        return 600

    return -120


def search_priorities(obs: Any) -> dict[int, int]:
    priorities = dict(SEARCH_PRIORITY)
    mine = board_mine(obs)
    effect_id = card_id(getattr(getattr(obs, "select", None), "effect", None))
    context_card_id = card_id(getattr(getattr(obs, "select", None), "contextCard", None))

    if effect_id == BUDDY_BUDDY_POFFIN or context_card_id == BUDDY_BUDDY_POFFIN:
        abra_score = 1120
        dunsparce_score = 1000
        if count_in_play(obs, mine, ABRA) + count_hand(obs, ABRA) >= 3:
            dunsparce_score += 180
        if count_in_play(obs, mine, DUNSPARCE) + count_hand(obs, DUNSPARCE) == 0:
            dunsparce_score += 80
        return {ABRA: abra_score, DUNSPARCE: dunsparce_score, SHAYMIN: 0, FEZANDIPITI_EX: 0}
    if effect_id == TELEPATH_PSYCHIC or context_card_id == TELEPATH_PSYCHIC:
        return {ABRA: 1000, SHAYMIN: 0}
    if effect_id == POKE_PAD or context_card_id == POKE_PAD:
        priorities.update({ALAKAZAM: 1200, KADABRA: 1080, ABRA: 900, DUDUNSPARCE: 520})
    if effect_id == DAWN or context_card_id == DAWN:
        priorities.update({ABRA: 1120, KADABRA: 1110, ALAKAZAM: 1100})
    if effect_id == HILDA or context_card_id == HILDA:
        priorities.update({ALAKAZAM: 1120, KADABRA: 1080, TELEPATH_PSYCHIC: 1000, BASIC_PSYCHIC: 850, ENRICHING_ENERGY: 700})
        if psychic_energy_shortage(obs):
            priorities.update({TELEPATH_PSYCHIC: 1300, BASIC_PSYCHIC: 1280})

    if team_rocket_lock_present(obs):
        priorities[FEZANDIPITI_EX] = 1520
        priorities[ENHANCED_HAMMER] = 1460

    if count_in_play(obs, mine, ABRA) == 0:
        priorities[ABRA] = priorities.get(ABRA, 0) + 500
    if count_in_play(obs, mine, KADABRA) + count_hand(obs, KADABRA) == 0:
        priorities[KADABRA] = priorities.get(KADABRA, 0) + 300
    if count_in_play(obs, mine, ALAKAZAM) + count_hand(obs, ALAKAZAM) == 0:
        priorities[ALAKAZAM] = priorities.get(ALAKAZAM, 0) + 300
    apply_prize_awareness(obs, priorities)

    return priorities


def bench_setup_priorities(obs: Any) -> dict[int, int]:
    return dict(SETUP_BENCH_PRIORITY)


def choose_bench_cards(obs: Any, min_count: int, max_count: int) -> list[int]:
    select = getattr(obs, "select", None)
    options = list(getattr(select, "option", []) or [])
    priorities = bench_setup_priorities(obs)
    scored = []
    shaymin_options = []
    fezandipiti_options = []
    for index, option in enumerate(options):
        cid = option_card_id(obs, option)
        score = priorities.get(cid, 0)
        if cid == SHAYMIN:
            shaymin_options.append((score, -index, index))
        elif cid == FEZANDIPITI_EX:
            fezandipiti_options.append((score, -index, index))
        elif score > 0:
            scored.append((score, -index, index, cid))
    scored.sort(reverse=True)

    selected = [index for _, _, index, _ in scored[:max_count]]
    if len(selected) < max_count and should_bench_shaymin(obs, selected) and shaymin_options:
        shaymin_options.sort(reverse=True)
        selected.append(shaymin_options[0][2])
    if len(selected) < max_count and should_bench_fezandipiti(obs) and fezandipiti_options:
        fezandipiti_options.sort(reverse=True)
        selected.append(fezandipiti_options[0][2])
    if len(selected) < min_count:
        selected = fill_selection(selected, len(options), min_count)
    return selected[:max_count]


def choose_ranked(obs: Any, priorities: dict[int, int], min_count: int, max_count: int) -> list[int]:
    select = getattr(obs, "select", None)
    options = list(getattr(select, "option", []) or [])
    scored = []
    for index, option in enumerate(options):
        cid = option_card_id(obs, option)
        score = priorities.get(cid, 0)
        if score > 0:
            scored.append((score, -index, index))
    scored.sort(reverse=True)
    selected = [index for _, _, index in scored[:max_count]]
    if len(selected) < min_count:
        selected = fill_selection(selected, len(options), min_count)
    return selected[:max_count]


def choose_low_value_cards(obs: Any, min_count: int, max_count: int) -> list[int]:
    select = getattr(obs, "select", None)
    options = list(getattr(select, "option", []) or [])
    scored = []
    for index, option in enumerate(options):
        value = discard_value(obs, option)
        scored.append((value, index))
    scored.sort()
    count = max(min_count, 0)
    if min_count == 0:
        # Optional cleanup effects should avoid throwing away useful cards.
        count = min(max_count, sum(1 for value, _ in scored if value <= 220))
    count = min(count, max_count)
    return [index for _, index in scored[:count]]


def discard_value(obs: Any, option: Any) -> int:
    context = enum_value(getattr(getattr(obs, "select", None), "context", None))
    if context in (CTX_DISCARD_ENERGY_CARD, CTX_DISCARD_ENERGY, CTX_TO_DECK_ENERGY, CTX_TO_HAND_ENERGY):
        cid = option_energy_card_id(obs, option)
        return ENERGY_DISCARD_PRIORITY.get(cid, 300)
    cid = option_card_id(obs, option)
    if team_rocket_lock_present(obs):
        if cid == FEZANDIPITI_EX:
            return 1200
        if cid == ENHANCED_HAMMER:
            return 1080
        if cid in OWN_ENERGIES and any(
            getattr(pokemon, "id", None) == FEZANDIPITI_EX
            and attached_energy_count(pokemon) < REGULAR_ATTACK_REQUIREMENTS[FEZANDIPITI_EX]
            for pokemon in all_own_pokemon(obs)
        ):
            return 960
    if cid == SACRED_ASH and (
        own_deck_count(obs) <= deck_safety_floor(obs) + 8
        or discard_pokemon_count(obs) >= 3
    ):
        return 960
    return DISCARD_PRIORITY.get(cid, SEARCH_PRIORITY.get(cid, 300))


def choose_targets(obs: Any, min_count: int, max_count: int) -> list[int]:
    select = getattr(obs, "select", None)
    options = list(getattr(select, "option", []) or [])
    scored = []
    for index, option in enumerate(options):
        target = option_target_card_or_pokemon(obs, option)
        player_index = getattr(option, "playerIndex", None)
        hp = getattr(target, "hp", 999)
        target_id = getattr(target, "id", None)
        score = 0
        if player_index == 1 - board_mine(obs):
            score += 1000
            if getattr(active_pokemon(obs, board_mine(obs)), "id", None) == FEZANDIPITI_EX:
                remaining_hp = int(hp or 999)
                target_is_active = enum_value(getattr(option, "area", None)) == AREA_ACTIVE
                expected_damage = 200 if target_is_active and target_id == TEAM_ROCKETS_MEWTWO_EX else 100
                if remaining_hp <= expected_damage:
                    if target_id == TEAM_ROCKETS_ARTICUNO:
                        score += 4400
                    elif target_id == TEAM_ROCKETS_MEWTWO_EX:
                        score += 4200
                    elif target_id in TEAM_ROCKET_POKEMON:
                        score += 3800 if opponent_team_rocket_count(obs) <= 4 else 2700
                    else:
                        score += 2100
                elif target_id == TEAM_ROCKETS_ARTICUNO:
                    score += 1900
                elif target_id in TEAM_ROCKET_POKEMON and remaining_hp <= 120:
                    score += 1300
        if enum_value(getattr(option, "area", None)) == AREA_ACTIVE:
            score += 250
        score += CORE_TARGET_PRIORITY.get(target_id, 0)
        if target_id in KNOWN_EX:
            score += 120
        score += max(0, 300 - int(hp or 999))
        scored.append((score, -index, index))
    scored.sort(reverse=True)
    selected = [index for _, _, index in scored[:max_count]]
    if len(selected) < min_count:
        selected = fill_selection(selected, len(options), min_count)
    return selected[:max_count]


def choose_switch_target(obs: Any, min_count: int, max_count: int) -> list[int]:
    mine = board_mine(obs)
    select = getattr(obs, "select", None)
    options = list(getattr(select, "option", []) or [])
    if any(option_player_index(obs, option) != mine for option in options):
        return choose_boss_target(obs, min_count, max_count)

    scored = []
    has_alakazam = any(getattr(p, "id", None) == ALAKAZAM for p in all_own_pokemon(obs))
    attack_effect_shielded = opponent_active_has_attack_effect_shield(obs)
    active_in_kadabra_range = opponent_active_in_kadabra_range(obs)
    early_pivot = should_use_dunsparce_line_as_early_pivot(obs)
    for index, option in enumerate(options):
        pokemon = option_target_card_or_pokemon(obs, option)
        cid = getattr(pokemon, "id", None)
        score = 80
        if attack_effect_shielded and regular_attacker_is_ready(pokemon):
            score = {
                FEZANDIPITI_EX: 1540,
                DUDUNSPARCE: 1500,
                KADABRA: 1420,
                SHAYMIN: 1260,
                DUNSPARCE: 1200,
                ABRA: 980,
            }.get(cid, 900)
        elif active_in_kadabra_range and cid == KADABRA and has_attack_energy(pokemon):
            score = 1480
        elif attack_effect_shielded and cid == ALAKAZAM:
            score = 260
        elif cid == ALAKAZAM:
            score = 1300 if has_attack_energy(pokemon) else 260
        elif early_pivot and cid == DUDUNSPARCE:
            score = 1180
        elif early_pivot and cid == DUNSPARCE:
            score = 1100 if count_hand(obs, DUDUNSPARCE) else 980
        elif cid == KADABRA:
            score = 760 if has_attack_energy(pokemon) else 520
        elif cid == ABRA:
            score = 500 if has_attack_energy(pokemon) else 420
        elif cid == DUNSPARCE:
            score = 560 if has_attack_energy(pokemon) else 500
        elif cid == DUDUNSPARCE:
            score = 470
        elif cid == SHAYMIN:
            score = 180 if opponent_has_pokemon(obs, BENCH_DAMAGE_THREATS) else 20
        elif cid == FEZANDIPITI_EX:
            score = 60 if opponent_prizes_left(obs) <= 2 else 280
        if not has_alakazam and cid in RETREAT_COST:
            score = max(score, 500 - RETREAT_COST[cid] * 80)
        scored.append((score, -index, index))
    scored.sort(reverse=True)
    selected = [index for _, _, index in scored[:max_count]]
    if len(selected) < min_count:
        selected = fill_selection(selected, len(options), min_count)
    return selected[:max_count]


def choose_boss_target(obs: Any, min_count: int, max_count: int) -> list[int]:
    select = getattr(obs, "select", None)
    options = list(getattr(select, "option", []) or [])
    scored = []
    for index, option in enumerate(options):
        pokemon = option_target_card_or_pokemon(obs, option)
        score = score_boss_target(obs, pokemon)
        scored.append((score, -index, index))
    scored.sort(reverse=True)
    selected = [index for _, _, index in scored[:max_count]]
    if len(selected) < min_count:
        selected = fill_selection(selected, len(options), min_count)
    return selected[:max_count]


def choose_number(options: list[Any], prefer_high: bool) -> list[int]:
    scored = []
    for index, option in enumerate(options):
        number = getattr(option, "number", None)
        scored.append((int(number or 0), index))
    scored.sort(reverse=prefer_high)
    return [scored[0][1]] if scored else []


def choose_yes_no(options: list[Any], prefer_yes: bool) -> list[int]:
    wanted = OPT_YES if prefer_yes else OPT_NO
    fallback = OPT_NO if prefer_yes else OPT_YES
    for index, option in enumerate(options):
        if enum_value(getattr(option, "type", None)) == wanted:
            return [index]
    for index, option in enumerate(options):
        if enum_value(getattr(option, "type", None)) == fallback:
            return [index]
    return [0]


def choose_activation_response(obs: Any, options: list[Any]) -> list[int]:
    context_card_id = card_id(getattr(getattr(obs, "select", None), "contextCard", None))
    if context_card_id == ALAKAZAM and not can_draw_safely(obs, 3):
        return choose_yes_no(options, prefer_yes=False)
    if context_card_id == KADABRA and not can_draw_safely(obs, 2):
        return choose_yes_no(options, prefer_yes=False)
    if context_card_id == DUDUNSPARCE:
        can_loop = has_run_away_draw_loop(obs) and own_deck_count(obs) > 0
        return choose_yes_no(options, prefer_yes=can_loop or can_draw_safely(obs, 3))
    if context_card_id == FEZANDIPITI_EX and not can_draw_safely(obs, 3):
        return choose_yes_no(options, prefer_yes=False)
    return choose_yes_no(options, prefer_yes=True)


def choose_by_generic_score(obs: Any, min_count: int, max_count: int) -> list[int]:
    select = getattr(obs, "select", None)
    options = list(getattr(select, "option", []) or [])
    scored = []
    for index, option in enumerate(options):
        cid = option_card_id(obs, option)
        option_type = enum_value(getattr(option, "type", None))
        score = SEARCH_PRIORITY.get(cid, 100)
        if option_type == OPT_YES:
            score += 20
        if option_type == OPT_NO:
            score -= 20
        scored.append((score, -index, index))
    scored.sort(reverse=True)
    count = max(min_count, 1 if min_count > 0 else 0)
    selected = [index for _, _, index in scored[: min(max_count, count)]]
    if len(selected) < min_count:
        selected = fill_selection(selected, len(options), min_count)
    return selected[:max_count]


def best_index(options: list[Any], score_fn: Any) -> int:
    best = 0
    best_score = -10**9
    for index, option in enumerate(options):
        score = score_fn(index, option)
        if score > best_score:
            best = index
            best_score = score
    return best


def fill_selection(selected: list[int], option_count: int, min_count: int) -> list[int]:
    result = list(dict.fromkeys(selected))
    for index in range(option_count):
        if len(result) >= min_count:
            break
        if index not in result:
            result.append(index)
    return result


def enum_value(value: Any) -> int | None:
    if value is None:
        return None
    return int(value)


def current_state(obs: Any) -> Any:
    return getattr(obs, "current", None)


def board_mine(obs: Any) -> int:
    state = current_state(obs)
    return int(getattr(state, "yourIndex", 0) or 0) if state is not None else 0


def player_state(obs: Any, index: int) -> Any:
    state = current_state(obs)
    players = getattr(state, "players", []) if state is not None else []
    if 0 <= index < len(players):
        return players[index]
    return None


def hand_cards(obs: Any) -> list[Any]:
    player = player_state(obs, board_mine(obs))
    return list(getattr(player, "hand", []) or []) if player is not None else []


def bench_pokemon(obs: Any, player_index: int) -> list[Any]:
    player = player_state(obs, player_index)
    return list(getattr(player, "bench", []) or []) if player is not None else []


def active_pokemon(obs: Any, player_index: int) -> Any:
    player = player_state(obs, player_index)
    active = list(getattr(player, "active", []) or []) if player is not None else []
    return active[0] if active else None


def all_own_pokemon(obs: Any) -> list[Any]:
    mine = board_mine(obs)
    active = active_pokemon(obs, mine)
    pokemons = []
    if active is not None:
        pokemons.append(active)
    pokemons.extend(bench_pokemon(obs, mine))
    return pokemons


def own_board_pokemon_count(obs: Any) -> int:
    return len(all_own_pokemon(obs))


def card_id(card: Any) -> int | None:
    return getattr(card, "id", None) if card is not None else None


def option_card_id(obs: Any, option: Any) -> int | None:
    direct = getattr(option, "cardId", None)
    if direct:
        return direct

    option_type = enum_value(getattr(option, "type", None))
    area = enum_value(getattr(option, "area", None))
    index = getattr(option, "index", None)

    if option_type in (OPT_PLAY, OPT_ATTACH, OPT_EVOLVE) or area == AREA_HAND:
        return card_id(indexed(hand_cards(obs), index))

    select = getattr(obs, "select", None)
    if area == AREA_DECK:
        return card_id(indexed(getattr(select, "deck", []) or [], index))
    if area == AREA_LOOKING:
        return card_id(indexed(getattr(current_state(obs), "looking", []) or [], index))
    if area == AREA_DISCARD:
        player = player_state(obs, option_player_index(obs, option))
        return card_id(indexed(getattr(player, "discard", []) or [], index))
    if area in (AREA_ACTIVE, AREA_BENCH):
        target = option_target_card_or_pokemon(obs, option)
        return card_id(target)

    return None


def option_target_card_or_pokemon(obs: Any, option: Any) -> Any:
    area = enum_value(getattr(option, "area", None))
    player_index = option_player_index(obs, option)
    index = getattr(option, "index", None)
    if area == AREA_ACTIVE:
        return active_pokemon(obs, player_index)
    if area == AREA_BENCH:
        return indexed(bench_pokemon(obs, player_index), index)
    if area == AREA_HAND and player_index == board_mine(obs):
        return indexed(hand_cards(obs), index)
    if area == AREA_DISCARD:
        player = player_state(obs, player_index)
        return indexed(getattr(player, "discard", []) or [], index)
    return None


def target_pokemon(obs: Any, option: Any) -> Any:
    mine = board_mine(obs)
    area = enum_value(getattr(option, "inPlayArea", None))
    index = getattr(option, "inPlayIndex", None)
    if area == AREA_ACTIVE:
        return active_pokemon(obs, mine)
    if area == AREA_BENCH:
        return indexed(bench_pokemon(obs, mine), index)
    return None


def option_energy_card_id(obs: Any, option: Any) -> int | None:
    area = enum_value(getattr(option, "area", None))
    player_index = option_player_index(obs, option)
    index = getattr(option, "index", None)
    energy_index = getattr(option, "energyIndex", None)
    if area == AREA_ACTIVE:
        pokemon = active_pokemon(obs, player_index)
    elif area == AREA_BENCH:
        pokemon = indexed(bench_pokemon(obs, player_index), index)
    else:
        pokemon = None
    return card_id(indexed(list(getattr(pokemon, "energyCards", []) or []), energy_index))


def option_player_index(obs: Any, option: Any) -> int:
    value = getattr(option, "playerIndex", None)
    if value is None:
        return board_mine(obs)
    return int(value)


def indexed(items: list[Any], index: Any) -> Any:
    if index is None:
        return None
    try:
        idx = int(index)
    except (TypeError, ValueError):
        return None
    if 0 <= idx < len(items):
        return items[idx]
    return None


def count_hand(obs: Any, wanted: int) -> int:
    return sum(1 for card in hand_cards(obs) if card_id(card) == wanted)


def count_in_play(obs: Any, player_index: int, wanted: int) -> int:
    return sum(1 for pokemon in [active_pokemon(obs, player_index), *bench_pokemon(obs, player_index)] if getattr(pokemon, "id", None) == wanted)


def count_family_in_play(obs: Any, player_index: int) -> int:
    return sum(1 for pokemon in [active_pokemon(obs, player_index), *bench_pokemon(obs, player_index)] if getattr(pokemon, "id", None) in (ABRA, KADABRA, ALAKAZAM))


def known_owned_card_count(obs: Any, wanted: int) -> int:
    """Count visible copies outside our deck, including attached/evolution cards."""
    mine = board_mine(obs)
    player = player_state(obs, mine)
    if player is None:
        return 0

    count = sum(
        1
        for card in [*(getattr(player, "hand", []) or []), *(getattr(player, "discard", []) or [])]
        if card_id(card) == wanted
    )
    for pokemon in all_own_pokemon(obs):
        if card_id(pokemon) == wanted:
            count += 1
        for attached in [
            *(getattr(pokemon, "preEvolution", []) or []),
            *(getattr(pokemon, "energyCards", []) or []),
            *(getattr(pokemon, "tools", []) or []),
        ]:
            if card_id(attached) == wanted:
                count += 1
    return count


def could_be_in_own_deck(obs: Any, wanted: int) -> bool:
    copies = OWN_DECK_CARD_COUNTS.get(wanted)
    if copies is None:
        return True
    return known_owned_card_count(obs, wanted) < copies


def has_possible_deck_card(obs: Any, wanted_ids: set[int]) -> bool:
    return own_deck_count(obs) > 0 and any(could_be_in_own_deck(obs, wanted) for wanted in wanted_ids)


def has_possible_poffin_target(obs: Any) -> bool:
    return available_bench_space(obs, board_mine(obs)) > 0 and has_possible_deck_card(obs, POFFIN_TARGETS)


def search_failed_recently(obs: Any, search_card_id: int) -> bool:
    mine = board_mine(obs)
    logs = list(getattr(obs, "logs", []) or [])
    played = any(
        enum_value(getattr(log, "type", None)) == 10
        and getattr(log, "playerIndex", None) == mine
        and getattr(log, "cardId", None) == search_card_id
        for log in logs
    )
    shuffled = any(
        enum_value(getattr(log, "type", None)) == 0
        and getattr(log, "playerIndex", None) == mine
        for log in logs
    )
    found_card = any(
        enum_value(getattr(log, "type", None)) == 6
        and getattr(log, "playerIndex", None) == mine
        and enum_value(getattr(log, "fromArea", None)) == AREA_DECK
        for log in logs
    )
    return played and shuffled and not found_card


def available_bench_space(obs: Any, player_index: int) -> int:
    player = player_state(obs, player_index)
    if player is None:
        return 0
    return max(0, int(getattr(player, "benchMax", 5) or 5) - len(getattr(player, "bench", []) or []))


def attached_energy_count(pokemon: Any) -> int:
    energy_cards = getattr(pokemon, "energyCards", None)
    if energy_cards is not None:
        return len(energy_cards or [])
    return len(getattr(pokemon, "energies", []) or [])


def own_hand_count(obs: Any) -> int:
    player = player_state(obs, board_mine(obs))
    if player is None:
        return 0
    hand_count = getattr(player, "handCount", None)
    if hand_count is not None:
        return int(hand_count or 0)
    return len(hand_cards(obs))


def own_deck_count(obs: Any) -> int:
    player = player_state(obs, board_mine(obs))
    if player is None:
        return 60
    return int(getattr(player, "deckCount", 60) or 0)


def own_prizes_left(obs: Any) -> int:
    player = player_state(obs, board_mine(obs))
    if player is None:
        return 6
    return len(getattr(player, "prize", []) or [])


def deck_safety_floor(obs: Any) -> int:
    return own_prizes_left(obs) + 2


def can_draw_safely(obs: Any, draw_count: int) -> bool:
    return own_deck_count(obs) - draw_count >= deck_safety_floor(obs)


def has_attack_energy(pokemon: Any) -> bool:
    return pokemon_has_energy(pokemon, ALAKAZAM_ATTACK_ENERGIES)


def active_alakazam_needs_energy(obs: Any) -> bool:
    active = active_pokemon(obs, board_mine(obs))
    return getattr(active, "id", None) == ALAKAZAM and not has_attack_energy(active)


def psychic_energy_shortage(obs: Any) -> bool:
    if count_hand(obs, BASIC_PSYCHIC) + count_hand(obs, TELEPATH_PSYCHIC) > 0:
        return False
    return any(getattr(pokemon, "id", None) in ALAKAZAM_LINE and not has_attack_energy(pokemon) for pokemon in all_own_pokemon(obs))


def active_alakazam_can_attack(obs: Any) -> bool:
    active = active_pokemon(obs, board_mine(obs))
    if getattr(active, "id", None) != ALAKAZAM or not has_attack_energy(active):
        return False
    select = getattr(obs, "select", None)
    return any(enum_value(getattr(option, "type", None)) == OPT_ATTACK for option in getattr(select, "option", []) or [])


def should_preserve_hand_for_alakazam(obs: Any) -> bool:
    if getattr(active_pokemon(obs, board_mine(obs)), "id", None) != ALAKAZAM:
        return False
    select = getattr(obs, "select", None)
    if enum_value(getattr(select, "context", None)) != CTX_MAIN:
        return False
    return any(enum_value(getattr(option, "type", None)) == OPT_ATTACK for option in getattr(select, "option", []) or [])


def opponent_pokemon_in_play(obs: Any) -> list[Any]:
    opponent_index = 1 - board_mine(obs)
    active = active_pokemon(obs, opponent_index)
    pokemons = [active] if active is not None else []
    pokemons.extend(bench_pokemon(obs, opponent_index))
    return pokemons


def opponent_has_articuno_veil(obs: Any) -> bool:
    return any(getattr(pokemon, "id", None) == TEAM_ROCKETS_ARTICUNO for pokemon in opponent_pokemon_in_play(obs))


def opponent_team_rocket_count(obs: Any) -> int:
    return sum(1 for pokemon in opponent_pokemon_in_play(obs) if getattr(pokemon, "id", None) in TEAM_ROCKET_POKEMON)


def team_rocket_lock_present(obs: Any) -> bool:
    ids = {getattr(pokemon, "id", None) for pokemon in opponent_pokemon_in_play(obs)}
    return TEAM_ROCKETS_ARTICUNO in ids and TEAM_ROCKETS_MEWTWO_EX in ids


def opponent_pokemon_has_attack_effect_shield(obs: Any, pokemon: Any) -> bool:
    if pokemon is None:
        return False
    if pokemon_has_energy(pokemon, EFFECT_SHIELD_ENERGIES):
        return True
    target_id = getattr(pokemon, "id", None)
    return opponent_has_articuno_veil(obs) and target_id in TEAM_ROCKET_BASIC_POKEMON


def opponent_active_has_attack_effect_shield(obs: Any) -> bool:
    active = active_pokemon(obs, 1 - board_mine(obs))
    return opponent_pokemon_has_attack_effect_shield(obs, active)


def opponent_has_attack_effect_shield(obs: Any) -> bool:
    return any(opponent_pokemon_has_attack_effect_shield(obs, pokemon) for pokemon in opponent_pokemon_in_play(obs))


def regular_attacker_is_ready(pokemon: Any) -> bool:
    pokemon_id = getattr(pokemon, "id", None)
    required = REGULAR_ATTACK_REQUIREMENTS.get(pokemon_id)
    return required is not None and attached_energy_count(pokemon) >= required


def active_direct_damage_against_target(obs: Any, target: Any) -> int:
    active = active_pokemon(obs, board_mine(obs))
    active_id = getattr(active, "id", None)
    if active_id == ALAKAZAM:
        if not has_attack_energy(active) or opponent_pokemon_has_attack_effect_shield(obs, target):
            return 0
        return own_hand_count(obs) * 20
    if not regular_attacker_is_ready(active):
        return 0
    damage = REGULAR_ATTACK_DAMAGE.get(active_id, 0)
    if active_id == FEZANDIPITI_EX and getattr(target, "id", None) == TEAM_ROCKETS_MEWTWO_EX:
        return damage * 2
    return damage


def opponent_has_pokemon(obs: Any, ids: set[int]) -> bool:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    return any(getattr(pokemon, "id", None) in ids for pokemon in [*(getattr(opponent, "active", []) or []), *(getattr(opponent, "bench", []) or [])])


def opponent_has_tera_pokemon(obs: Any) -> bool:
    return opponent_has_pokemon(obs, TERA_POKEMON)


def opponent_stadium_in_play(obs: Any) -> bool:
    state = current_state(obs)
    stadium = list(getattr(state, "stadium", []) or []) if state is not None else []
    if not stadium:
        return False
    owner = getattr(stadium[0], "playerIndex", None)
    return owner is not None and int(owner) != board_mine(obs)


def own_stadium_in_play(obs: Any) -> bool:
    state = current_state(obs)
    stadium = list(getattr(state, "stadium", []) or []) if state is not None else []
    if not stadium:
        return False
    owner = getattr(stadium[0], "playerIndex", None)
    return owner is not None and int(owner) == board_mine(obs)


def pokemon_has_energy(pokemon: Any, ids: set[int]) -> bool:
    for card in getattr(pokemon, "energyCards", []) or []:
        if card_id(card) in ids:
            return True
    return False


def need_basic_setup(obs: Any) -> bool:
    mine = board_mine(obs)
    return needs_poffin_targets(obs)


def needs_poffin_targets(obs: Any) -> bool:
    mine = board_mine(obs)
    if available_bench_space(obs, mine) <= 0:
        return False
    abra_total = count_in_play(obs, mine, ABRA) + count_hand(obs, ABRA)
    dunsparce_total = count_in_play(obs, mine, DUNSPARCE) + count_hand(obs, DUNSPARCE)
    needs_abra = abra_total < 3 and could_be_in_own_deck(obs, ABRA)
    needs_dunsparce = dunsparce_total < 2 and could_be_in_own_deck(obs, DUNSPARCE)
    return needs_abra or needs_dunsparce


def needs_evolution_piece(obs: Any) -> bool:
    mine = board_mine(obs)
    if count_family_in_play(obs, mine) == 0:
        return True
    if count_in_play(obs, mine, ALAKAZAM) == 0:
        return True
    return False


def needs_alakazam_line_cards(obs: Any) -> bool:
    mine = board_mine(obs)
    line_in_play = count_family_in_play(obs, mine)
    line_in_hand = count_hand(obs, ABRA) + count_hand(obs, KADABRA) + count_hand(obs, ALAKAZAM)
    ready_alakazam = count_in_play(obs, mine, ALAKAZAM) + count_hand(obs, ALAKAZAM)
    return line_in_play + line_in_hand < 4 or ready_alakazam < 2


def should_bench_shaymin(obs: Any, selected: list[int]) -> bool:
    if opponent_has_pokemon(obs, BENCH_DAMAGE_THREATS):
        return True
    return not selected and own_board_pokemon_count(obs) <= 1


def should_bench_fezandipiti(obs: Any) -> bool:
    return own_pokemon_was_knocked_out_recently(obs)


def remember_recent_knockouts(obs: Any) -> None:
    state = current_state(obs)
    if state is None:
        return
    turn = int(getattr(state, "turn", 0) or 0)
    if turn == 0:
        _RECENT_KO_TURN_BY_PLAYER.clear()
    mine = board_mine(obs)
    remembered_turn = _RECENT_KO_TURN_BY_PLAYER.get(mine)
    if remembered_turn is not None and turn < remembered_turn:
        _RECENT_KO_TURN_BY_PLAYER.pop(mine, None)
    if own_pokemon_knocked_out_in_logs(obs):
        _RECENT_KO_TURN_BY_PLAYER[mine] = turn


def own_pokemon_was_knocked_out_recently(obs: Any) -> bool:
    if own_pokemon_knocked_out_in_logs(obs):
        return True
    state = current_state(obs)
    if state is None:
        return False
    turn = int(getattr(state, "turn", 0) or 0)
    remembered_turn = _RECENT_KO_TURN_BY_PLAYER.get(board_mine(obs))
    if remembered_turn is None:
        return False
    if turn < remembered_turn:
        return False
    return turn - remembered_turn <= 1


def own_pokemon_knocked_out_in_logs(obs: Any) -> bool:
    mine = board_mine(obs)
    for log in getattr(obs, "logs", []) or []:
        if enum_value(getattr(log, "type", None)) != 6:
            continue
        if getattr(log, "playerIndex", None) != mine:
            continue
        if enum_value(getattr(log, "fromArea", None)) in (AREA_ACTIVE, AREA_BENCH) and enum_value(getattr(log, "toArea", None)) == AREA_DISCARD:
            return True
    return False


def has_run_away_draw_loop(obs: Any) -> bool:
    return count_in_play(obs, board_mine(obs), DUDUNSPARCE) >= 2


def score_compression_play(obs: Any, base_score: int) -> int:
    state = current_state(obs)
    turn = int(getattr(state, "turn", 0) or 0) if state is not None else 0
    own_deck = own_deck_count(obs)
    safe_floor = deck_safety_floor(obs)
    if turn <= 3:
        return base_score + 160
    if own_deck <= safe_floor:
        return -80
    if own_deck <= safe_floor + 7:
        return max(80, base_score - 420)
    if own_deck <= safe_floor + 11:
        return base_score - 180
    return base_score


def opponent_prizes_left(obs: Any) -> int:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return 6
    return len(getattr(opponent, "prize", []) or [])


def has_high_value_boss_target(obs: Any) -> bool:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    for pokemon in getattr(opponent, "bench", []) or []:
        target_id = getattr(pokemon, "id", None)
        hp = int(getattr(pokemon, "hp", 999) or 999)
        if target_id in CORE_TARGET_PRIORITY or target_id in KNOWN_EX or hp <= 80:
            return True
    return False


def has_boss_trap_target(obs: Any) -> bool:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    return any(opponent_is_unprepared(pokemon) and opponent_retreat_cost(pokemon) >= 2 for pokemon in getattr(opponent, "bench", []) or [])


def has_kadabra_boss_ko_target(obs: Any) -> bool:
    if own_prizes_left(obs) > 1 or not active_kadabra_can_attack(obs):
        return False
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    return any(int(getattr(pokemon, "hp", 999) or 999) <= KADABRA_ATTACK_DAMAGE for pokemon in getattr(opponent, "bench", []) or [])


def has_team_rocket_power_break_boss_target(obs: Any) -> bool:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    rocket_count = opponent_team_rocket_count(obs)
    for pokemon in getattr(opponent, "bench", []) or []:
        target_id = getattr(pokemon, "id", None)
        damage = active_direct_damage_against_target(obs, pokemon)
        hp = int(getattr(pokemon, "hp", 999) or 999)
        if damage < hp:
            continue
        if target_id in (TEAM_ROCKETS_ARTICUNO, TEAM_ROCKETS_MEWTWO_EX):
            return True
        if rocket_count == 4 and target_id in TEAM_ROCKET_POKEMON:
            return True
    return False


def score_boss_target(obs: Any, pokemon: Any) -> int:
    if pokemon is None:
        return 0
    hp = int(getattr(pokemon, "hp", 999) or 999)
    target_id = getattr(pokemon, "id", None)
    score = 200

    direct_damage = active_direct_damage_against_target(obs, pokemon)
    if direct_damage >= hp:
        if target_id == TEAM_ROCKETS_MEWTWO_EX:
            score += 3600
        elif target_id == TEAM_ROCKETS_ARTICUNO:
            score += 3300
        elif target_id in TEAM_ROCKET_POKEMON and opponent_team_rocket_count(obs) == 4:
            score += 3000
        else:
            score += 1200

    if own_prizes_left(obs) <= 1 and active_kadabra_has_attack_energy(obs) and hp <= KADABRA_ATTACK_DAMAGE:
        score += 2400 + max(0, KADABRA_ATTACK_DAMAGE - hp) * 8

    retreat = opponent_retreat_cost(pokemon)
    if opponent_is_unprepared(pokemon):
        score += 1100 + retreat * 260
    else:
        score += retreat * 80

    score += CORE_TARGET_PRIORITY.get(target_id, 0) // 2
    if target_id in KNOWN_EX:
        score += 120
    score += max(0, 180 - hp)
    return score


def opponent_is_unprepared(pokemon: Any) -> bool:
    return attached_energy_count(pokemon) == 0


def opponent_retreat_cost(pokemon: Any) -> int:
    return OPPONENT_RETREAT_COST.get(getattr(pokemon, "id", None), 1)


def active_kadabra_can_attack(obs: Any) -> bool:
    if not active_kadabra_has_attack_energy(obs):
        return False
    select = getattr(obs, "select", None)
    return any(enum_value(getattr(option, "type", None)) == OPT_ATTACK for option in getattr(select, "option", []) or [])


def active_kadabra_has_attack_energy(obs: Any) -> bool:
    active = active_pokemon(obs, board_mine(obs))
    return getattr(active, "id", None) == KADABRA and has_attack_energy(active)


def opponent_active_in_kadabra_range(obs: Any) -> bool:
    active = active_pokemon(obs, 1 - board_mine(obs))
    hp = int(getattr(active, "hp", 999) or 999)
    return hp < 999 and hp <= KADABRA_ATTACK_DAMAGE


def has_ready_alakazam_line_attacker(obs: Any) -> bool:
    return any(
        getattr(pokemon, "id", None) in (KADABRA, ALAKAZAM) and has_attack_energy(pokemon)
        for pokemon in all_own_pokemon(obs)
    )


def energy_attach_available(obs: Any) -> bool:
    return not bool(getattr(current_state(obs), "energyAttached", False))


def hand_has_attack_energy(obs: Any) -> bool:
    return count_hand(obs, BASIC_PSYCHIC) + count_hand(obs, TELEPATH_PSYCHIC) > 0


def run_away_draw_is_safe(obs: Any) -> bool:
    return (has_run_away_draw_loop(obs) and own_deck_count(obs) > 0) or can_draw_safely(obs, 3)


def run_away_draw_supports_kadabra_ko(obs: Any, option: Any) -> bool:
    if not opponent_active_in_kadabra_range(obs):
        return False
    if not energy_attach_available(obs) or hand_has_attack_energy(obs):
        return False
    if not run_away_draw_is_safe(obs):
        return False

    mine = board_mine(obs)
    active = active_pokemon(obs, mine)
    if getattr(active, "id", None) == KADABRA and not has_attack_energy(active):
        return True

    if enum_value(getattr(option, "area", None)) != AREA_ACTIVE:
        return False
    if option_player_index(obs, option) != mine:
        return False
    return any(getattr(pokemon, "id", None) == KADABRA and not has_attack_energy(pokemon) for pokemon in bench_pokemon(obs, mine))


def should_use_dunsparce_line_as_early_pivot(obs: Any) -> bool:
    state = current_state(obs)
    turn = int(getattr(state, "turn", 0) or 0) if state is not None else 0
    return turn <= 4 and not has_ready_alakazam_line_attacker(obs)


def apply_prize_awareness(obs: Any, priorities: dict[int, int]) -> None:
    select = getattr(obs, "select", None)
    deck = getattr(select, "deck", None)
    if not deck:
        return
    searchable = {card_id(card) for card in deck}
    for important in (ABRA, KADABRA, ALAKAZAM, RARE_CANDY, TELEPATH_PSYCHIC):
        if important not in searchable:
            priorities[important] = priorities.get(important, 0) - 300
    if ALAKAZAM not in searchable and count_in_play(obs, board_mine(obs), ALAKAZAM) == 0:
        priorities[DUDUNSPARCE] = priorities.get(DUDUNSPARCE, 0) + 160


def board_has_discard(obs: Any, ids: set[int]) -> bool:
    player = player_state(obs, board_mine(obs))
    discard = getattr(player, "discard", []) or [] if player is not None else []
    return any(card_id(card) in ids for card in discard)


def discard_has_alakazam_line(obs: Any) -> bool:
    return board_has_discard(obs, ALAKAZAM_LINE)


def discard_pokemon_count(obs: Any) -> int:
    player = player_state(obs, board_mine(obs))
    discard = getattr(player, "discard", []) or [] if player is not None else []
    return sum(1 for card in discard if card_id(card) in OWN_POKEMON)


def is_recovery_effect(obs: Any) -> bool:
    select = getattr(obs, "select", None)
    effect_id = card_id(getattr(select, "effect", None))
    context_card_id = card_id(getattr(select, "contextCard", None))
    return effect_id in (NIGHT_STRETCHER, LANAS_AID, SACRED_ASH) or context_card_id in (NIGHT_STRETCHER, LANAS_AID, SACRED_ASH)


def recovery_priorities(obs: Any) -> dict[int, int]:
    priorities = {
        ALAKAZAM: 1700,
        KADABRA: 1680,
        ABRA: 1660,
        BASIC_PSYCHIC: 980,
        DUDUNSPARCE: 760,
        DUNSPARCE: 700,
        SHAYMIN: 360,
        FEZANDIPITI_EX: 260,
    }
    mine = board_mine(obs)
    if count_in_play(obs, mine, ABRA) + count_hand(obs, ABRA) == 0:
        priorities[ABRA] += 260
    if count_in_play(obs, mine, KADABRA) + count_hand(obs, KADABRA) == 0:
        priorities[KADABRA] += 220
    if count_in_play(obs, mine, ALAKAZAM) + count_hand(obs, ALAKAZAM) == 0:
        priorities[ALAKAZAM] += 200
    if own_pokemon_was_knocked_out_recently(obs):
        for cid in ALAKAZAM_LINE:
            priorities[cid] += 240
    if psychic_energy_shortage(obs):
        priorities[BASIC_PSYCHIC] = 1420
    if team_rocket_lock_present(obs):
        priorities[FEZANDIPITI_EX] = 2200
    return priorities


def score_recovery_card(obs: Any, card_id_value: int) -> int:
    line_in_discard = discard_has_alakazam_line(obs)
    energy_in_discard = board_has_discard(obs, {BASIC_PSYCHIC})
    pokemon_in_discard = discard_pokemon_count(obs)
    if card_id_value == NIGHT_STRETCHER and team_rocket_lock_present(obs) and board_has_discard(obs, {FEZANDIPITI_EX}):
        return 1540
    if card_id_value == SACRED_ASH and pokemon_in_discard:
        low_deck = own_deck_count(obs)
        safe_floor = deck_safety_floor(obs)
        if low_deck == 0:
            return 2200
        if low_deck <= safe_floor + 2:
            return 1600
        if low_deck <= safe_floor + 4:
            return 1250
        if low_deck <= safe_floor + 8:
            return 700
        return 820 if line_in_discard else 260
    if not line_in_discard and not (energy_in_discard and psychic_energy_shortage(obs)):
        return 70
    if card_id_value == NIGHT_STRETCHER:
        return 980 if line_in_discard else 760
    if card_id_value == LANAS_AID:
        return 920 if line_in_discard else 720
    if card_id_value == SACRED_ASH:
        return 70
    return 300


def opponent_has_special_energy(opponent: Any) -> bool:
    if opponent is None:
        return False
    for pokemon in [*(getattr(opponent, "active", []) or []), *(getattr(opponent, "bench", []) or [])]:
        for card in getattr(pokemon, "energyCards", []) or []:
            if card_id(card) in SPECIAL_ENERGIES:
                return True
    return False
