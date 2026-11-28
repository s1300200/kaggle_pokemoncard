"""Board-dependent strategy conditions and knockout memory."""

from __future__ import annotations

from typing import Any

from .constants import (
    ABRA,
    ALAKAZAM,
    ALAKAZAM_ATTACK_ENERGIES,
    ALAKAZAM_LINE,
    AREA_ACTIVE,
    AREA_BENCH,
    AREA_DISCARD,
    BASIC_PSYCHIC,
    BENCH_DAMAGE_THREATS,
    CORE_TARGET_PRIORITY,
    CTX_MAIN,
    DUDUNSPARCE,
    DUNSPARCE,
    EFFECT_SHIELD_ENERGIES,
    ENRICHING_ENERGY,
    FEZANDIPITI_EX,
    KADABRA,
    KADABRA_ATTACK_DAMAGE,
    KNOWN_EX,
    LANAS_AID,
    NIGHT_STRETCHER,
    OPPONENT_RETREAT_COST,
    OPT_ABILITY,
    OPT_ATTACH,
    OPT_ATTACK,
    OPT_EVOLVE,
    RARE_CANDY,
    SACRED_ASH,
    SHAYMIN,
    SPECIAL_ENERGIES,
    TELEPATH_PSYCHIC,
    TERA_POKEMON,
)
from .state import (
    active_pokemon,
    all_own_pokemon,
    attached_energy_count,
    available_bench_space,
    bench_pokemon,
    board_mine,
    card_id,
    count_family_in_play,
    count_hand,
    count_in_play,
    current_state,
    deck_safety_floor,
    enum_value,
    option_card_id,
    option_player_index,
    option_target_card_or_pokemon,
    own_board_pokemon_count,
    own_deck_count,
    own_prizes_left,
    player_state,
    target_pokemon,
)

_RECENT_KO_TURN_BY_PLAYER: dict[int, int] = {}


def reset_memory() -> None:
    """Clear per-game memory before starting another game in the same process."""
    _RECENT_KO_TURN_BY_PLAYER.clear()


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
    return any(
        getattr(pokemon, "id", None) in ALAKAZAM_LINE and not has_attack_energy(pokemon)
        for pokemon in all_own_pokemon(obs)
    )


def active_alakazam_can_attack(obs: Any) -> bool:
    active = active_pokemon(obs, board_mine(obs))
    if getattr(active, "id", None) != ALAKAZAM or not has_attack_energy(active):
        return False
    select = getattr(obs, "select", None)
    return any(
        enum_value(getattr(option, "type", None)) == OPT_ATTACK
        for option in getattr(select, "option", []) or []
    )


def should_preserve_hand_for_alakazam(obs: Any) -> bool:
    if getattr(active_pokemon(obs, board_mine(obs)), "id", None) != ALAKAZAM:
        return False
    select = getattr(obs, "select", None)
    if enum_value(getattr(select, "context", None)) != CTX_MAIN:
        return False
    return any(
        enum_value(getattr(option, "type", None)) == OPT_ATTACK
        for option in getattr(select, "option", []) or []
    )


def opponent_active_has_attack_effect_shield(obs: Any) -> bool:
    active = active_pokemon(obs, 1 - board_mine(obs))
    return pokemon_has_energy(active, EFFECT_SHIELD_ENERGIES)


def opponent_has_attack_effect_shield(obs: Any) -> bool:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    return any(
        pokemon_has_energy(pokemon, EFFECT_SHIELD_ENERGIES)
        for pokemon in [
            *(getattr(opponent, "active", []) or []),
            *(getattr(opponent, "bench", []) or []),
        ]
    )


def opponent_has_pokemon(obs: Any, ids: set[int]) -> bool:
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    return any(
        getattr(pokemon, "id", None) in ids
        for pokemon in [
            *(getattr(opponent, "active", []) or []),
            *(getattr(opponent, "bench", []) or []),
        ]
    )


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
    return needs_poffin_targets(obs)


def needs_poffin_targets(obs: Any) -> bool:
    mine = board_mine(obs)
    if available_bench_space(obs, mine) <= 0:
        return False
    abra_total = count_in_play(obs, mine, ABRA) + count_hand(obs, ABRA)
    dunsparce_total = count_in_play(obs, mine, DUNSPARCE) + count_hand(obs, DUNSPARCE)
    return abra_total < 3 or dunsparce_total < 2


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


def is_own_first_turn(obs: Any) -> bool:
    state = current_state(obs)
    if state is None:
        return False
    turn = int(getattr(state, "turn", 0) or 0)
    first_player_value = getattr(state, "firstPlayer", -1)
    first_player = int(first_player_value) if first_player_value is not None else -1
    mine = board_mine(obs)
    return (turn == 1 and first_player == mine) or (turn == 2 and first_player != mine)


def should_attach_enriching_to_alakazam_line(obs: Any, current_option: Any) -> bool:
    target = target_pokemon(obs, current_option)
    if getattr(target, "id", None) not in ALAKAZAM_LINE:
        return False
    if attached_energy_count(target) > 0:
        return False
    if not is_own_first_turn(obs):
        return False
    if not can_draw_safely(obs, 4):
        return False
    return not has_other_draw_source(obs, current_option)


def has_other_draw_source(obs: Any, current_option: Any) -> bool:
    select = getattr(obs, "select", None)
    for option in getattr(select, "option", []) or []:
        if option is current_option:
            continue
        option_type = enum_value(getattr(option, "type", None))
        if option_type == OPT_ABILITY:
            ability_user = option_target_card_or_pokemon(obs, option)
            ability_id = getattr(ability_user, "id", None)
            if ability_id == DUDUNSPARCE and (
                has_run_away_draw_loop(obs) or can_draw_safely(obs, 3)
            ):
                return True
            if ability_id == FEZANDIPITI_EX and can_draw_safely(obs, 3):
                return True
        if option_type == OPT_EVOLVE:
            evolved_id = option_card_id(obs, option)
            if evolved_id == KADABRA and can_draw_safely(obs, 2):
                return True
            if evolved_id == ALAKAZAM and can_draw_safely(obs, 3):
                return True
        if option_type == OPT_ATTACH and option_card_id(obs, option) == ENRICHING_ENERGY:
            target = target_pokemon(obs, option)
            if (
                getattr(target, "id", None) not in ALAKAZAM_LINE
                and attached_energy_count(target) == 0
                and can_draw_safely(obs, 4)
            ):
                return True
    return False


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
        if (
            enum_value(getattr(log, "fromArea", None)) in (AREA_ACTIVE, AREA_BENCH)
            and enum_value(getattr(log, "toArea", None)) == AREA_DISCARD
        ):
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
    return any(
        opponent_is_unprepared(pokemon) and opponent_retreat_cost(pokemon) >= 2
        for pokemon in getattr(opponent, "bench", []) or []
    )


def has_kadabra_boss_ko_target(obs: Any) -> bool:
    if own_prizes_left(obs) > 1 or not active_kadabra_can_attack(obs):
        return False
    opponent = player_state(obs, 1 - board_mine(obs))
    if opponent is None:
        return False
    return any(
        int(getattr(pokemon, "hp", 999) or 999) <= KADABRA_ATTACK_DAMAGE
        for pokemon in getattr(opponent, "bench", []) or []
    )


def score_boss_target(obs: Any, pokemon: Any) -> int:
    if pokemon is None:
        return 0
    hp = int(getattr(pokemon, "hp", 999) or 999)
    target_id = getattr(pokemon, "id", None)
    score = 200

    if (
        own_prizes_left(obs) <= 1
        and active_kadabra_has_attack_energy(obs)
        and hp <= KADABRA_ATTACK_DAMAGE
    ):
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
    return any(
        enum_value(getattr(option, "type", None)) == OPT_ATTACK
        for option in getattr(select, "option", []) or []
    )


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
    return any(
        getattr(pokemon, "id", None) == KADABRA and not has_attack_energy(pokemon)
        for pokemon in bench_pokemon(obs, mine)
    )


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


def is_recovery_effect(obs: Any) -> bool:
    select = getattr(obs, "select", None)
    effect_id = card_id(getattr(select, "effect", None))
    context_card_id = card_id(getattr(select, "contextCard", None))
    return effect_id in (NIGHT_STRETCHER, LANAS_AID, SACRED_ASH) or context_card_id in (
        NIGHT_STRETCHER,
        LANAS_AID,
        SACRED_ASH,
    )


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
    return priorities


def score_recovery_card(obs: Any, card_id_value: int) -> int:
    line_in_discard = discard_has_alakazam_line(obs)
    energy_in_discard = board_has_discard(obs, {BASIC_PSYCHIC})
    if not line_in_discard and not (energy_in_discard and psychic_energy_shortage(obs)):
        return 70
    if card_id_value == NIGHT_STRETCHER:
        return 980 if line_in_discard else 760
    if card_id_value == LANAS_AID:
        return 920 if line_in_discard else 720
    if card_id_value == SACRED_ASH:
        return 820 if line_in_discard else 260
    return 300


def opponent_has_special_energy(opponent: Any) -> bool:
    if opponent is None:
        return False
    for pokemon in [
        *(getattr(opponent, "active", []) or []),
        *(getattr(opponent, "bench", []) or []),
    ]:
        for card in getattr(pokemon, "energyCards", []) or []:
            if card_id(card) in SPECIAL_ENERGIES:
                return True
    return False
