"""Read cards, options, and player state without the native engine."""

from __future__ import annotations

from typing import Any

from .constants import (
    ABRA,
    ALAKAZAM,
    AREA_ACTIVE,
    AREA_BENCH,
    AREA_DECK,
    AREA_DISCARD,
    AREA_HAND,
    AREA_LOOKING,
    KADABRA,
    OPT_ATTACH,
    OPT_EVOLVE,
    OPT_PLAY,
)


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
    return sum(
        1
        for pokemon in [active_pokemon(obs, player_index), *bench_pokemon(obs, player_index)]
        if getattr(pokemon, "id", None) == wanted
    )


def count_family_in_play(obs: Any, player_index: int) -> int:
    return sum(
        1
        for pokemon in [active_pokemon(obs, player_index), *bench_pokemon(obs, player_index)]
        if getattr(pokemon, "id", None) in (ABRA, KADABRA, ALAKAZAM)
    )


def available_bench_space(obs: Any, player_index: int) -> int:
    player = player_state(obs, player_index)
    if player is None:
        return 0
    return max(
        0, int(getattr(player, "benchMax", 5) or 5) - len(getattr(player, "bench", []) or [])
    )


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


def opponent_prizes_left(obs: Any) -> int:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return 6
    return len(getattr(opponent, "prize", []) or [])
