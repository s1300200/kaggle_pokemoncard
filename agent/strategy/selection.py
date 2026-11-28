"""Choose cards, targets, and responses within selection limits."""

from __future__ import annotations

from typing import Any

from .constants import (
    ABRA,
    ALAKAZAM,
    AREA_ACTIVE,
    BASIC_PSYCHIC,
    BENCH_DAMAGE_THREATS,
    BUDDY_BUDDY_POFFIN,
    CORE_TARGET_PRIORITY,
    CTX_DISCARD_ENERGY,
    CTX_DISCARD_ENERGY_CARD,
    CTX_TO_DECK_ENERGY,
    CTX_TO_HAND_ENERGY,
    DAWN,
    DISCARD_PRIORITY,
    DUDUNSPARCE,
    DUNSPARCE,
    ENERGY_DISCARD_PRIORITY,
    ENRICHING_ENERGY,
    FEZANDIPITI_EX,
    HILDA,
    KADABRA,
    KNOWN_EX,
    OPT_NO,
    OPT_YES,
    POKE_PAD,
    RETREAT_COST,
    SEARCH_PRIORITY,
    SETUP_BENCH_PRIORITY,
    SHAYMIN,
    TELEPATH_PSYCHIC,
)
from .state import (
    all_own_pokemon,
    board_mine,
    card_id,
    count_hand,
    count_in_play,
    enum_value,
    opponent_prizes_left,
    option_card_id,
    option_energy_card_id,
    option_player_index,
    option_target_card_or_pokemon,
    own_deck_count,
)
from .tactics import (
    apply_prize_awareness,
    can_draw_safely,
    has_attack_energy,
    has_run_away_draw_loop,
    opponent_active_has_attack_effect_shield,
    opponent_active_in_kadabra_range,
    opponent_has_pokemon,
    psychic_energy_shortage,
    score_boss_target,
    should_bench_fezandipiti,
    should_bench_shaymin,
    should_use_dunsparce_line_as_early_pivot,
)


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
        priorities.update(
            {
                ALAKAZAM: 1120,
                KADABRA: 1080,
                TELEPATH_PSYCHIC: 1000,
                BASIC_PSYCHIC: 850,
                ENRICHING_ENERGY: 700,
            }
        )
        if psychic_energy_shortage(obs):
            priorities.update({TELEPATH_PSYCHIC: 1300, BASIC_PSYCHIC: 1280})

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


def choose_ranked(
    obs: Any, priorities: dict[int, int], min_count: int, max_count: int
) -> list[int]:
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
    if context in (
        CTX_DISCARD_ENERGY_CARD,
        CTX_DISCARD_ENERGY,
        CTX_TO_DECK_ENERGY,
        CTX_TO_HAND_ENERGY,
    ):
        cid = option_energy_card_id(obs, option)
        return ENERGY_DISCARD_PRIORITY.get(cid, 300)
    cid = option_card_id(obs, option)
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
        if attack_effect_shielded and cid == KADABRA and has_attack_energy(pokemon):
            score = 1400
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
    best_score = -(10**9)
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
