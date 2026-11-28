"""Dispatch each selection context to its rule-based policy."""

from __future__ import annotations

from typing import Any

from .constants import (
    CTX_ACTIVATE,
    CTX_ATTACK,
    CTX_COIN_HEAD,
    CTX_DAMAGE,
    CTX_DAMAGE_COUNTER,
    CTX_DAMAGE_COUNTER_ANY,
    CTX_DAMAGE_COUNTER_COUNT,
    CTX_DISCARD,
    CTX_DISCARD_CARD_OR_ATTACHED_CARD,
    CTX_DISCARD_ENERGY,
    CTX_DISCARD_ENERGY_CARD,
    CTX_DISCARD_TOOL_CARD,
    CTX_DRAW_COUNT,
    CTX_EFFECT_TARGET,
    CTX_EVOLVE,
    CTX_EVOLVES_FROM,
    CTX_EVOLVES_TO,
    CTX_FIRST_EFFECT,
    CTX_IS_FIRST,
    CTX_MAIN,
    CTX_MORE_DEVOLVE,
    CTX_MULLIGAN,
    CTX_REMOVE_DAMAGE_COUNTER_COUNT,
    CTX_SETUP_ACTIVE,
    CTX_SETUP_BENCH,
    CTX_SWITCH,
    CTX_TO_ACTIVE,
    CTX_TO_BENCH,
    CTX_TO_DECK,
    CTX_TO_DECK_BOTTOM,
    CTX_TO_FIELD,
    CTX_TO_HAND,
    CTX_TO_HAND_ENERGY,
    CTX_TO_PRIZE,
    SEARCH_PRIORITY,
    SETUP_ACTIVE_PRIORITY,
)
from .scoring import (
    score_attack_option,
    score_main_option,
)
from .selection import (
    best_index,
    choose_activation_response,
    choose_bench_cards,
    choose_by_generic_score,
    choose_low_value_cards,
    choose_number,
    choose_ranked,
    choose_switch_target,
    choose_targets,
    choose_yes_no,
    search_priorities,
)
from .state import (
    enum_value,
)
from .tactics import (
    is_recovery_effect,
    recovery_priorities,
    remember_recent_knockouts,
)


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
        return choose_ranked(
            obs,
            recovery_priorities(obs) if is_recovery_effect(obs) else search_priorities(obs),
            min_count,
            max_count,
        )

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

    if context in (
        CTX_DISCARD_ENERGY_CARD,
        CTX_DISCARD_TOOL_CARD,
        CTX_DISCARD_CARD_OR_ATTACHED_CARD,
        CTX_DISCARD_ENERGY,
    ):
        return choose_low_value_cards(obs, min_count, max_count)

    if context == CTX_ATTACK:
        return [best_index(options, lambda i, o: score_attack_option(o))]

    if context in (CTX_DRAW_COUNT, CTX_DAMAGE_COUNTER_COUNT, CTX_REMOVE_DAMAGE_COUNTER_COUNT):
        return choose_number(options, prefer_high=True)

    if context == CTX_SWITCH or context == CTX_TO_ACTIVE:
        return choose_switch_target(obs, min_count, max_count)

    return choose_by_generic_score(obs, min_count, max_count)
