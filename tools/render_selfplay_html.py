from __future__ import annotations

import argparse
import csv
import html
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CARD_DATA = ROOT / "pokemon-tcg-ai-battle" / "JP_Card_Data.csv"
CARD_IMPL = ROOT / "pokemon-tcg-ai-battle" / "ptcg_engine" / "ptcgProgram 22" / "CardImpl.h"

SELECT_TYPES = [
    "Main",
    "Card",
    "AttachedCard",
    "CardOrAttachedCard",
    "Energy",
    "Skill",
    "Attack",
    "Evolve",
    "Count",
    "YesNo",
    "SpecialCondition",
]

SELECT_CONTEXTS = [
    "Main",
    "SetupActivePokemon",
    "SetupBenchPokemon",
    "Switch",
    "ToActive",
    "ToBench",
    "ToField",
    "ToHand",
    "Discard",
    "ToDeck",
    "ToDeckBottom",
    "ToPrize",
    "NotMove",
    "DamageCounter",
    "DamageCounterAny",
    "Damage",
    "RemoveDamageCounter",
    "Heal",
    "EvolvesFrom",
    "EvolvesTo",
    "Devolve",
    "AttachFrom",
    "AttachTo",
    "DetachFrom",
    "Look",
    "EffectTarget",
    "DiscardEnergyCard",
    "DiscardToolCard",
    "SwitchEnergyCard",
    "DiscardCardOrAttachedCard",
    "DiscardEnergy",
    "ToHandEnergy",
    "ToDeckEnergy",
    "SwitchEnergy",
    "SkillOrder",
    "Attack",
    "DisableAttack",
    "Evolve",
    "DrawCount",
    "DamageCounterCount",
    "RemoveDamageCounterCount",
    "IsFirst",
    "Mulligan",
    "Activate",
    "FirstEffect",
    "MoreDevolve",
    "CoinHead",
    "AffectSpecialCondition",
    "RecoverSpecialCondition",
]

OPTION_TYPES = [
    "Number",
    "Yes",
    "No",
    "Card",
    "ToolCard",
    "EnergyCard",
    "Energy",
    "Play",
    "Attach",
    "Evolve",
    "Ability",
    "Discard",
    "Retreat",
    "Attack",
    "End",
    "Skill",
    "SpecialCondition",
]

LOG_TYPES = [
    "Shuffle",
    "HasBasicPokemon",
    "TurnStart",
    "TurnEnd",
    "Draw",
    "DrawReverse",
    "MoveCard",
    "MoveCardReverse",
    "Switch",
    "Change",
    "Play",
    "Attach",
    "Evolve",
    "Devolve",
    "MoveAttached",
    "Attack",
    "HpChange",
    "Poisoned",
    "Burned",
    "Asleep",
    "Paralyzed",
    "Confused",
    "Coin",
    "Result",
]

AREA_TYPES = [
    "All",
    "Deck",
    "Hand",
    "Trash",
    "Active",
    "Bench",
    "Prize",
    "Stadium",
    "Energy",
    "Tool",
    "PreEvolution",
    "Player",
    "Looking",
    "Playing",
    "DeckBottom",
    "Me",
    "Effected",
    "EffectedPreTarget",
    "SelectedList",
    "TriggerSubject",
    "TriggerObject",
    "Attach",
    "TurnPlay",
    "AttackPreMyTurn",
    "Temporary",
]

AREA_JA = {
    "Deck": "山札",
    "Hand": "手札",
    "Trash": "トラッシュ",
    "Active": "バトル場",
    "Bench": "ベンチ",
    "Prize": "サイド",
    "Stadium": "スタジアム",
    "Energy": "エネルギー",
    "Tool": "どうぐ",
    "PreEvolution": "進化元",
    "Looking": "確認中",
    "Playing": "使用中",
}

OPTION_JA = {
    "Number": "数値",
    "Yes": "はい",
    "No": "いいえ",
    "Card": "カード選択",
    "ToolCard": "どうぐ選択",
    "EnergyCard": "エネルギーカード選択",
    "Energy": "エネルギー選択",
    "Play": "手札から使う",
    "Attach": "エネルギーを付ける",
    "Evolve": "進化する",
    "Ability": "特性を使う",
    "Discard": "場からトラッシュ",
    "Retreat": "にげる",
    "Attack": "ワザ",
    "End": "ターン終了",
    "Skill": "効果処理",
    "SpecialCondition": "特殊状態",
}


def name_at(items: list[str], value: Any) -> str:
    try:
        index = int(value)
    except (TypeError, ValueError):
        return str(value)
    if 0 <= index < len(items):
        return items[index]
    return str(value)


def load_cards() -> dict[int, dict[str, str]]:
    cards: dict[int, dict[str, str]] = {}
    with CARD_DATA.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            card_id = int(row["カード ID"])
            cards.setdefault(
                card_id,
                {
                    "name": row["カード名"],
                    "stage": row["ポケモンの進化の段階/エネルギー・トレーナーズの種類"],
                    "hp": row["HP"],
                    "type": row["タイプ"],
                    "move": row["ワザ名"],
                },
            )
    return cards


def load_attacks() -> dict[int, str]:
    attacks: dict[int, str] = {}
    text = CARD_IMPL.read_text(encoding="utf-8-sig")
    for attack_id, name in re.findall(r"\.attack\((\d+),\s*u8\"([^\"]*)\"", text):
        attacks[int(attack_id)] = name or f"ワザ #{attack_id}"
    return attacks


def card_name(card_id: Any, cards: dict[int, dict[str, str]]) -> str:
    try:
        card_id_int = int(card_id)
    except (TypeError, ValueError):
        return "不明カード"
    return cards.get(card_id_int, {}).get("name") or f"カードID {card_id_int}"


def attack_name(attack_id: Any, attacks: dict[int, str]) -> str:
    try:
        attack_id_int = int(attack_id)
    except (TypeError, ValueError):
        return "不明ワザ"
    return attacks.get(attack_id_int) or f"ワザID {attack_id_int}"


def area_name(area: Any) -> str:
    raw = name_at(AREA_TYPES, area)
    return AREA_JA.get(raw, raw)


def option_type_name(option: dict[str, Any]) -> str:
    return name_at(OPTION_TYPES, option.get("type"))


def get_area_list(current: dict[str, Any], player_index: int, area: Any) -> list[Any] | None:
    players = current.get("players") or []
    if not (0 <= player_index < len(players)):
        return None
    player = players[player_index]
    area_raw = name_at(AREA_TYPES, area)
    key_by_area = {
        "Deck": "deck",
        "Hand": "hand",
        "Trash": "discard",
        "Active": "active",
        "Bench": "bench",
        "Prize": "prize",
        "Stadium": "stadium",
        "Looking": "looking",
    }
    if area_raw == "Stadium":
        value = current.get("stadium")
    elif area_raw == "Looking":
        value = current.get("looking")
    else:
        key = key_by_area.get(area_raw)
        value = player.get(key) if key else None
    return value if isinstance(value, list) else None


def get_card(current: dict[str, Any], player_index: int, area: Any, index: Any) -> dict[str, Any] | None:
    cards = get_area_list(current, player_index, area)
    if cards is None:
        return None
    try:
        idx = int(index)
    except (TypeError, ValueError):
        return None
    if 0 <= idx < len(cards) and isinstance(cards[idx], dict):
        return cards[idx]
    return None


def card_label(card: dict[str, Any] | None, cards: dict[int, dict[str, str]]) -> str:
    if not card:
        return "伏せカード"
    name = card.get("name") or card_name(card.get("id"), cards)
    serial = card.get("serial")
    return f"{name}#{serial}" if serial is not None else name


def summarize_card(card: dict[str, Any] | None, cards: dict[int, dict[str, str]]) -> dict[str, Any]:
    if not card:
        return {"label": "伏せカード", "hidden": True}
    max_hp = card.get("maxHp")
    hp = card.get("hp")
    damage = max_hp - hp if isinstance(max_hp, int) and isinstance(hp, int) else None
    energies = [card_label(e, cards) for e in card.get("energyCards") or [] if isinstance(e, dict)]
    if not energies:
        energies = [card_name(e, cards) for e in card.get("energies") or []]
    return {
        "id": card.get("id"),
        "serial": card.get("serial"),
        "label": card_label(card, cards),
        "hp": hp,
        "maxHp": max_hp,
        "damage": damage,
        "energies": energies,
        "tools": [card_label(t, cards) for t in card.get("tools") or [] if isinstance(t, dict)],
        "preEvolution": [card_label(p, cards) for p in card.get("preEvolution") or [] if isinstance(p, dict)],
    }


def summarize_player(player: dict[str, Any], cards: dict[int, dict[str, str]]) -> dict[str, Any]:
    hand = player.get("hand")
    discard = player.get("discard") or []
    return {
        "active": [summarize_card(c, cards) for c in player.get("active") or []],
        "bench": [summarize_card(c, cards) for c in player.get("bench") or []],
        "handCount": player.get("handCount"),
        "deckCount": player.get("deckCount"),
        "prizeRemaining": len(player.get("prize") or []),
        "discardCount": len(discard),
        "hand": [card_label(c, cards) for c in hand or [] if isinstance(c, dict)] if isinstance(hand, list) else None,
        "discardRecent": [card_label(c, cards) for c in discard[-8:] if isinstance(c, dict)],
        "status": {
            "poisoned": player.get("poisoned"),
            "burned": player.get("burned"),
            "asleep": player.get("asleep"),
            "paralyzed": player.get("paralyzed"),
            "confused": player.get("confused"),
        },
    }


def option_card_label(
    option: dict[str, Any],
    current: dict[str, Any],
    active_player: int,
    cards: dict[int, dict[str, str]],
) -> str:
    player_index = int(option.get("playerIndex", active_player))
    opt_type = option_type_name(option)
    if opt_type == "Play":
        card = get_card(current, active_player, 2, option.get("index"))
        return card_label(card, cards)
    if opt_type in {"Card", "ToolCard", "EnergyCard", "Energy"}:
        card = get_card(current, player_index, option.get("area"), option.get("index"))
        if opt_type in {"EnergyCard", "Energy"} and card:
            energy_cards = card.get("energyCards") or []
            energy_index = option.get("energyIndex")
            if isinstance(energy_index, int) and 0 <= energy_index < len(energy_cards):
                return f"{card_label(energy_cards[energy_index], cards)} / {card_label(card, cards)}"
        return card_label(card, cards)
    if opt_type in {"Attach", "Evolve"}:
        source = get_card(current, active_player, option.get("area"), option.get("index"))
        target = get_card(current, active_player, option.get("inPlayArea"), option.get("inPlayIndex"))
        return f"{card_label(source, cards)} -> {card_label(target, cards)}"
    if opt_type in {"Ability", "Discard"}:
        card = get_card(current, active_player, option.get("area"), option.get("index"))
        return card_label(card, cards)
    return ""


def describe_option(
    option: dict[str, Any],
    current: dict[str, Any],
    active_player: int,
    cards: dict[int, dict[str, str]],
    attacks: dict[int, str],
) -> str:
    opt_type = option_type_name(option)
    prefix = OPTION_JA.get(opt_type, opt_type)
    if opt_type in {"Yes", "No", "End", "Retreat"}:
        return prefix
    if opt_type == "Number":
        return f"{prefix}: {option.get('number')}"
    if opt_type == "Attack":
        return f"{prefix}: {attack_name(option.get('attackId'), attacks)}"
    if opt_type == "Skill":
        return f"{prefix}: {card_name(option.get('cardId'), cards)}"
    detail = option_card_label(option, current, active_player, cards)
    location = ""
    if "area" in option:
        location = f" ({area_name(option.get('area'))} index={option.get('index')})"
    return f"{prefix}: {detail}{location}" if detail else f"{prefix}{location}"


def describe_log(log: dict[str, Any], cards: dict[int, dict[str, str]], attacks: dict[int, str]) -> str:
    log_type = name_at(LOG_TYPES, log.get("type"))
    p = log.get("playerIndex")
    player = f"P{p}" if p is not None else "P?"
    card = card_name(log.get("cardId"), cards)
    if log_type == "Shuffle":
        return f"{player}: 山札を切った"
    if log_type == "HasBasicPokemon":
        return f"{player}: たねポケモン {'あり' if log.get('hasBasicPokemon') else 'なし'}"
    if log_type == "TurnStart":
        return f"{player}: ターン開始"
    if log_type == "TurnEnd":
        return f"{player}: ターン終了"
    if log_type == "Draw":
        return f"{player}: {card} を引いた"
    if log_type == "DrawReverse":
        return f"{player}: カードを引いた"
    if log_type == "MoveCard":
        return f"{player}: {card} {area_name(log.get('fromArea'))} -> {area_name(log.get('toArea'))}"
    if log_type == "MoveCardReverse":
        return f"{player}: 伏せカード {area_name(log.get('fromArea'))} -> {area_name(log.get('toArea'))}"
    if log_type == "Switch":
        return f"{player}: {card_name(log.get('cardIdActive'), cards)} と {card_name(log.get('cardIdBench'), cards)} を入れ替え"
    if log_type == "Change":
        return f"{player}: {card_name(log.get('cardIdBefore'), cards)} から {card_name(log.get('cardIdAfter'), cards)} に変化"
    if log_type == "Play":
        return f"{player}: {card} を使用"
    if log_type == "Attach":
        return f"{player}: {card} を {card_name(log.get('cardIdTarget'), cards)} に付けた"
    if log_type == "Evolve":
        return f"{player}: {card_name(log.get('cardIdTarget'), cards)} を {card} に進化"
    if log_type == "Devolve":
        return f"{player}: {card_name(log.get('cardIdTarget'), cards)} を {card} に退化"
    if log_type == "Attack":
        return f"{player}: {card} の {attack_name(log.get('attackId'), attacks)}"
    if log_type == "HpChange":
        method = "ダメカン" if log.get("putDamageCounter") else "ダメージ/回復"
        return f"{player}: {card} HP変化 {log.get('value')} ({method})"
    if log_type == "Coin":
        return f"{player}: コイン {log.get('headCount', log)}"
    if log_type == "Result":
        return f"結果: {log}"
    return f"{log_type}: {log}"


def selected_option_indexes(action: list[Any]) -> set[int]:
    indexes: set[int] = set()
    for value in action:
        try:
            indexes.add(int(value))
        except (TypeError, ValueError):
            pass
    return indexes


def compact_step(
    index: int,
    entry: dict[str, Any],
    cards: dict[int, dict[str, str]],
    attacks: dict[int, str],
    action_override: list[Any] | None = None,
) -> dict[str, Any]:
    obs = entry["observation"]
    current = obs["current"]
    active_player = int(current.get("yourIndex", 0))
    select = obs.get("select") or {}
    action = action_override if action_override is not None else (entry.get("action") or [])
    selected = selected_option_indexes(action)
    options = []
    for option_index, option in enumerate(select.get("option") or []):
        options.append(
            {
                "index": option_index,
                "selected": option_index in selected,
                "type": option_type_name(option),
                "text": describe_option(option, current, active_player, cards, attacks),
                "raw": option,
            }
        )
    return {
        "index": index,
        "player": active_player,
        "turn": current.get("turn"),
        "turnActionCount": current.get("turnActionCount"),
        "action": action,
        "select": {
            "type": name_at(SELECT_TYPES, select.get("type")),
            "context": name_at(SELECT_CONTEXTS, select.get("context")),
            "minCount": select.get("minCount"),
            "maxCount": select.get("maxCount"),
            "options": options,
        },
        "players": [summarize_player(p, cards) for p in current.get("players") or []],
        "logs": [describe_log(log, cards, attacks) for log in obs.get("logs") or []],
    }


def compact_payload(payload: dict[str, Any], cards: dict[int, dict[str, str]], attacks: dict[int, str]) -> dict[str, Any]:
    steps = []
    last_current: dict[str, Any] = {}
    raw_steps = payload.get("steps") or []
    actions_are_shifted = "schema_version" in payload
    for index, pair in enumerate(raw_steps):
        active = next(
            (
                entry
                for entry in pair
                if entry.get("status") == "ACTIVE"
                and isinstance((entry.get("observation") or {}).get("current"), dict)
            ),
            None,
        )
        if active is not None:
            action_override = None
            if actions_are_shifted and index + 1 < len(raw_steps):
                player_index = int(active["observation"]["current"].get("yourIndex", 0))
                next_pair = raw_steps[index + 1]
                if 0 <= player_index < len(next_pair):
                    action_override = next_pair[player_index].get("action") or []
            steps.append(compact_step(index, active, cards, attacks, action_override))
            last_current = active["observation"]["current"]
    final = payload.get("final_observation") or {}
    final_current = final.get("current") or last_current
    return {
        "summary": {
            "name": payload.get("name"),
            "created_at": payload.get("created_at"),
            "teams": (payload.get("info") or {}).get("TeamNames"),
            "rewards": payload.get("rewards"),
            "statuses": payload.get("statuses"),
            "result": final_current.get("result"),
            "turn": final_current.get("turn"),
            "stepCount": len(steps),
        },
        "steps": steps,
        "finalPlayers": [summarize_player(p, cards) for p in final_current.get("players") or []],
    }


def render_html(data: dict[str, Any]) -> str:
    embedded = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pokemon TCG self-play replay</title>
<style>
:root {{
  color-scheme: light;
  --bg: #f6f7f9;
  --panel: #ffffff;
  --line: #d8dde5;
  --text: #18202c;
  --muted: #657184;
  --accent: #0f766e;
  --accent-soft: #d9f3ef;
  --danger: #b42318;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  line-height: 1.45;
}}
header {{
  padding: 18px 22px;
  background: var(--panel);
  border-bottom: 1px solid var(--line);
  position: sticky;
  top: 0;
  z-index: 5;
}}
h1 {{ font-size: 20px; margin: 0 0 10px; letter-spacing: 0; }}
button {{
  border: 1px solid var(--line);
  background: var(--panel);
  color: var(--text);
  border-radius: 6px;
  padding: 8px 10px;
  cursor: pointer;
}}
button:hover {{ border-color: var(--accent); }}
input[type=range] {{ width: min(620px, 100%); }}
.controls {{ display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }}
.meta {{ display: flex; gap: 14px; flex-wrap: wrap; color: var(--muted); font-size: 13px; }}
main {{ padding: 18px 22px 34px; max-width: 1500px; margin: 0 auto; }}
.topline {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin-bottom: 14px;
}}
.panel {{
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 14px;
}}
.board {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}}
.player.active {{ border-color: var(--accent); box-shadow: inset 0 0 0 2px var(--accent-soft); }}
h2, h3 {{ margin: 0 0 10px; letter-spacing: 0; }}
h2 {{ font-size: 16px; }}
h3 {{ font-size: 14px; color: var(--muted); }}
.stats {{ display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; }}
.pill {{
  border: 1px solid var(--line);
  border-radius: 999px;
  padding: 3px 8px;
  color: var(--muted);
  font-size: 12px;
  white-space: nowrap;
}}
.zones {{ display: grid; grid-template-columns: 1fr; gap: 10px; }}
.slot {{
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 9px;
  background: #fbfcfd;
}}
.pokemon {{ display: grid; gap: 4px; }}
.name {{ font-weight: 650; overflow-wrap: anywhere; }}
.sub {{ color: var(--muted); font-size: 12px; overflow-wrap: anywhere; }}
.bench {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 8px; }}
.handlist, .loglist, .optionlist {{ display: grid; gap: 6px; margin: 0; padding: 0; list-style: none; }}
.handlist li, .loglist li, .optionlist li {{
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 7px 8px;
  background: #fbfcfd;
  overflow-wrap: anywhere;
}}
.optionlist li.selected {{
  border-color: var(--accent);
  background: var(--accent-soft);
  font-weight: 650;
}}
.split {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 14px; }}
.empty {{ color: var(--muted); font-style: italic; }}
.winner {{ color: var(--accent); font-weight: 700; }}
.danger {{ color: var(--danger); }}
@media (max-width: 900px) {{
  .topline, .board, .split {{ grid-template-columns: 1fr; }}
  header {{ position: static; }}
}}
</style>
</head>
<body>
<header>
  <h1>自己対戦リプレイ</h1>
  <div class="controls">
    <button id="prev">前</button>
    <button id="next">次</button>
    <input id="slider" type="range" min="0" max="0" value="0">
    <span id="pos"></span>
  </div>
  <div class="meta" id="summary"></div>
</header>
<main>
  <section class="topline">
    <div class="panel" id="decision"></div>
    <div class="panel" id="logs"></div>
  </section>
  <section class="board" id="board"></section>
  <section class="split">
    <div class="panel" id="hand0"></div>
    <div class="panel" id="hand1"></div>
  </section>
</main>
<script id="replay-data" type="application/json">{embedded}</script>
<script>
const data = JSON.parse(document.getElementById("replay-data").textContent);
const steps = data.steps;
let i = 0;

const el = id => document.getElementById(id);
const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;"}}[c]));

function pill(label, value, extraClass = "") {{
  return `<span class="pill ${{extraClass}}">${{esc(label)}}: ${{esc(value)}}</span>`;
}}

function pokemonHtml(card) {{
  if (!card || card.hidden) return `<div class="pokemon"><div class="name">伏せカード</div></div>`;
  const hp = card.hp == null ? "" : `HP ${{card.hp}}/${{card.maxHp}}`;
  const dmg = card.damage ? ` / ダメカン ${{card.damage}}` : "";
  const energies = card.energies?.length ? `<div class="sub">エネ: ${{card.energies.map(esc).join(", ")}}</div>` : "";
  const tools = card.tools?.length ? `<div class="sub">どうぐ: ${{card.tools.map(esc).join(", ")}}</div>` : "";
  const pre = card.preEvolution?.length ? `<div class="sub">進化元: ${{card.preEvolution.map(esc).join(" > ")}}</div>` : "";
  return `<div class="pokemon"><div class="name">${{esc(card.label)}}</div><div class="sub">${{esc(hp + dmg)}}</div>${{energies}}${{tools}}${{pre}}</div>`;
}}

function playerHtml(player, idx, activePlayer) {{
  const active = player.active?.length ? player.active.map(pokemonHtml).join("") : `<div class="empty">なし</div>`;
  const bench = player.bench?.length ? player.bench.map(c => `<div class="slot">${{pokemonHtml(c)}}</div>`).join("") : `<div class="empty">なし</div>`;
  const deckDanger = player.deckCount <= 3 ? "danger" : "";
  return `<div class="panel player ${{idx === activePlayer ? "active" : ""}}">
    <h2>P${{idx}} ${{idx === activePlayer ? "選択中" : ""}}</h2>
    <div class="stats">
      ${{pill("山札", player.deckCount, deckDanger)}}
      ${{pill("手札", player.handCount)}}
      ${{pill("サイド残り", player.prizeRemaining)}}
      ${{pill("トラッシュ", player.discardCount)}}
    </div>
    <div class="zones">
      <div><h3>バトル場</h3><div class="slot">${{active}}</div></div>
      <div><h3>ベンチ</h3><div class="bench">${{bench}}</div></div>
      <div><h3>最近のトラッシュ</h3><div class="sub">${{player.discardRecent?.length ? player.discardRecent.map(esc).join(", ") : "なし"}}</div></div>
    </div>
  </div>`;
}}

function handHtml(player, idx) {{
  const cards = player.hand;
  const title = `P${{idx}} 手札`;
  if (!cards) return `<h2>${{title}}</h2><p class="empty">この時点の観測では非公開。枚数: ${{esc(player.handCount)}}</p>`;
  const list = cards.length ? cards.map(c => `<li>${{esc(c)}}</li>`).join("") : `<li class="empty">なし</li>`;
  return `<h2>${{title}}</h2><ul class="handlist">${{list}}</ul>`;
}}

function render() {{
  if (!steps.length) return;
  const step = steps[i];
  el("slider").max = steps.length - 1;
  el("slider").value = i;
  el("pos").textContent = `${{i + 1}} / ${{steps.length}}`;
  const s = data.summary;
  const winner = s.result === -1 || s.result == null ? "未決着" : `P${{s.result}} 勝利`;
  el("summary").innerHTML = [
    `生成: ${{esc(s.created_at)}}`,
    `総手数: ${{esc(s.stepCount)}}`,
    `最終ターン: ${{esc(s.turn)}}`,
    `<span class="winner">${{esc(winner)}}</span>`,
    `報酬: ${{esc(JSON.stringify(s.rewards))}}`
  ].join(" / ");

  const opts = step.select.options.length
    ? step.select.options.map(o => `<li class="${{o.selected ? "selected" : ""}}">[${{o.index}}] ${{esc(o.text)}}</li>`).join("")
    : `<li class="empty">選択肢なし</li>`;
  el("decision").innerHTML = `<h2>Step ${{step.index}} / P${{step.player}} / turn ${{step.turn}}</h2>
    <div class="stats">
      ${{pill("select", step.select.type)}}
      ${{pill("context", step.select.context)}}
      ${{pill("action", JSON.stringify(step.action))}}
    </div>
    <ul class="optionlist">${{opts}}</ul>`;

  const logs = step.logs.length ? step.logs.map(l => `<li>${{esc(l)}}</li>`).join("") : `<li class="empty">この選択直前のログなし</li>`;
  el("logs").innerHTML = `<h2>直前ログ</h2><ul class="loglist">${{logs}}</ul>`;
  el("board").innerHTML = step.players.map((p, idx) => playerHtml(p, idx, step.player)).join("");
  el("hand0").innerHTML = handHtml(step.players[0], 0);
  el("hand1").innerHTML = handHtml(step.players[1], 1);
}}

el("prev").addEventListener("click", () => {{ i = Math.max(0, i - 1); render(); }});
el("next").addEventListener("click", () => {{ i = Math.min(steps.length - 1, i + 1); render(); }});
el("slider").addEventListener("input", event => {{ i = Number(event.target.value); render(); }});
document.addEventListener("keydown", event => {{
  if (event.key === "ArrowLeft") {{ i = Math.max(0, i - 1); render(); }}
  if (event.key === "ArrowRight") {{ i = Math.min(steps.length - 1, i + 1); render(); }}
}});
render();
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, nargs="?", default=ROOT / "reports" / "selfplay_latest.json")
    parser.add_argument("--out", type=Path, default=ROOT / "reports" / "selfplay_latest.html")
    parser.add_argument("--compact-json", type=Path, default=ROOT / "reports" / "selfplay_latest_compact.json")
    args = parser.parse_args()

    cards = load_cards()
    attacks = load_attacks()
    payload = json.loads(args.input.read_text())
    compact = compact_payload(payload, cards, attacks)

    args.compact_json.parent.mkdir(parents=True, exist_ok=True)
    args.compact_json.write_text(json.dumps(compact, ensure_ascii=False, indent=2))
    args.out.write_text(render_html(compact))

    print(f"wrote={args.out}")
    print(f"compact_json={args.compact_json}")
    print(f"steps={compact['summary']['stepCount']}")
    print(f"result={compact['summary']['result']}")


if __name__ == "__main__":
    main()
