"""Score legal main-phase actions for the Alakazam deck."""

from __future__ import annotations

from typing import Any

from .constants import (
    ABRA,
    ALAKAZAM,
    ALAKAZAM_ATTACK_ENERGIES,
    ALAKAZAM_LINE,
    BASIC_PSYCHIC,
    BENCH_DAMAGE_THREATS,
    BOSSS_ORDERS,
    BUDDY_BUDDY_POFFIN,
    CRUSTLE,
    DAWN,
    DUDUNSPARCE,
    DUNSPARCE,
    ENHANCED_HAMMER,
    ENRICHING_ENERGY,
    FEZANDIPITI_EX,
    HILDA,
    KADABRA,
    LANAS_AID,
    NIGHT_STRETCHER,
    NIGHTTIME_MINE,
    OPT_ABILITY,
    OPT_ATTACH,
    OPT_ATTACK,
    OPT_DISCARD,
    OPT_END,
    OPT_EVOLVE,
    OPT_PLAY,
    OPT_RETREAT,
    POKE_PAD,
    RARE_CANDY,
    SACRED_ASH,
    SEARCH_PRIORITY,
    SHAYMIN,
    TELEPATH_PSYCHIC,
    XEROSICS_MACHINATIONS,
)
from .state import (
    active_pokemon,
    attached_energy_count,
    available_bench_space,
    bench_pokemon,
    board_mine,
    count_hand,
    count_in_play,
    current_state,
    deck_safety_floor,
    enum_value,
    opponent_prizes_left,
    option_card_id,
    option_target_card_or_pokemon,
    own_board_pokemon_count,
    own_deck_count,
    own_hand_count,
    own_prizes_left,
    player_state,
    target_pokemon,
)
from .tactics import (
    active_alakazam_can_attack,
    board_has_discard,
    can_draw_safely,
    discard_has_alakazam_line,
    has_attack_energy,
    has_boss_trap_target,
    has_high_value_boss_target,
    has_kadabra_boss_ko_target,
    has_run_away_draw_loop,
    needs_alakazam_line_cards,
    needs_evolution_piece,
    needs_poffin_targets,
    opponent_active_has_attack_effect_shield,
    opponent_has_attack_effect_shield,
    opponent_has_pokemon,
    opponent_has_special_energy,
    opponent_has_tera_pokemon,
    opponent_stadium_in_play,
    own_pokemon_was_knocked_out_recently,
    own_stadium_in_play,
    psychic_energy_shortage,
    run_away_draw_supports_kadabra_ko,
    score_compression_play,
    score_recovery_card,
    should_attach_enriching_to_alakazam_line,
    should_preserve_hand_for_alakazam,
)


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
            if own_prizes_left(obs) <= 1 and has_kadabra_boss_ko_target(obs):
                return 1260
            if has_boss_trap_target(obs):
                return 1060 if not preserve_hand else 620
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
        if preserve_hand:
            if own_pokemon_was_knocked_out_recently(obs) and discard_has_alakazam_line(obs):
                return min(recovery_score, 760)
            return min(recovery_score, 420 if discard_has_alakazam_line(obs) else 360)
        return recovery_score
    if card_id == FEZANDIPITI_EX:
        if not bench_space:
            return 20
        if own_pokemon_was_knocked_out_recently(obs):
            return 1180 if low_deck > safe_floor else 620
        if preserve_hand:
            return 120
        return 70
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

    # The Alakazam line only needs 1 Psychic-providing Energy per Pokemon.
    # Extra Energy is wasted, and Colorless-only Energy does not enable Powerful Hand.
    if target_id in ALAKAZAM_LINE:
        if target_energies >= 1:
            return -120
        if card_id == ENRICHING_ENERGY:
            return 1180 if should_attach_enriching_to_alakazam_line(obs, option) else -180
        if card_id not in ALAKAZAM_ATTACK_ENERGIES:
            return -80
        if target_id == ALAKAZAM and target == active_pokemon(obs, board_mine(obs)):
            return 1700

    if card_id == ENRICHING_ENERGY:
        if target_id == DUDUNSPARCE:
            if own_deck_count(obs) <= 4:
                return -120
            return 1320 if target_energies == 0 else 760
        if target_id == DUNSPARCE and target_energies == 0 and count_hand(obs, DUDUNSPARCE):
            return 1120 if can_draw_safely(obs, 4) else 180
        if not can_draw_safely(obs, 4):
            return -120
    if should_preserve_hand_for_alakazam(obs):
        return 260
    if card_id == TELEPATH_PSYCHIC:
        if target_id in (ABRA, KADABRA, ALAKAZAM):
            return 1180 if bench_space else 1050
        return 420
    if card_id == BASIC_PSYCHIC:
        if target_id == ALAKAZAM:
            return 1080
        if target_id in (KADABRA, ABRA):
            return 1040 if target_energies == 0 else 840
        return 380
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
    if (
        active_id == FEZANDIPITI_EX
        and getattr(active_pokemon(obs, 1 - board_mine(obs)), "id", None) == CRUSTLE
    ):
        return 40
    if active_id in (KADABRA, DUDUNSPARCE):
        return 760
    return 620


def score_retreat(obs: Any) -> int:
    mine = board_mine(obs)
    active = active_pokemon(obs, mine)
    if getattr(active, "id", None) == ALAKAZAM and opponent_active_has_attack_effect_shield(obs):
        if any(
            getattr(p, "id", None) == KADABRA and has_attack_energy(p)
            for p in bench_pokemon(obs, mine)
        ):
            return 1250
    if getattr(active, "id", None) == ALAKAZAM and not has_attack_energy(active):
        if any(
            getattr(p, "id", None) == ALAKAZAM and has_attack_energy(p)
            for p in bench_pokemon(obs, mine)
        ):
            return 980
        return 120
    if getattr(active, "id", None) in (DUNSPARCE, SHAYMIN, FEZANDIPITI_EX):
        if any(
            getattr(p, "id", None) == ALAKAZAM and has_attack_energy(p)
            for p in bench_pokemon(obs, mine)
        ):
            return 940
        if any(getattr(p, "id", None) == ALAKAZAM for p in bench_pokemon(obs, mine)):
            return 820
        if any(getattr(p, "id", None) == KADABRA for p in bench_pokemon(obs, mine)):
            return 500
    return 90
