from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agent import main
from agent.strategy import reset_memory


def load_agent_modules(sdk: Path) -> tuple[Any, Any]:
    sys.path.insert(0, str(sdk.resolve()))
    from cg.game import (  # type: ignore
        battle_finish,
        battle_select,
        battle_start,
        visualize_data,
    )

    return main, (battle_start, battle_select, battle_finish, visualize_data)


def read_deck() -> list[int]:
    return main.read_deck_csv()


def current_player(obs: dict[str, Any]) -> int:
    current = obs.get("current") or {}
    return int(current.get("yourIndex", 0) or 0)


def battle_done(obs: dict[str, Any]) -> bool:
    current = obs.get("current") or {}
    return current.get("result", -1) != -1


def normalize_visualize(raw: str) -> Any:
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw


def make_step_entry(
    obs: dict[str, Any], action: list[int], status: str, reward: int | None, visualize: Any
) -> dict[str, Any]:
    return {
        "action": action,
        "info": {},
        "observation": obs,
        "reward": reward,
        "status": status,
        "visualize": [visualize],
    }


def run_self_play(max_steps: int, out_path: Path, sdk: Path) -> dict[str, Any]:
    if max_steps <= 0:
        raise ValueError("max_steps must be positive")
    main, game = load_agent_modules(sdk)
    battle_start, battle_select, battle_finish, visualize_data = game

    deck = read_deck()
    if len(deck) != 60:
        raise ValueError(f"deck must contain 60 cards, got {len(deck)}")

    reset_memory()
    steps: list[list[dict[str, Any]]] = []
    obs, start_data = battle_start(deck, deck)
    if obs is None:
        raise RuntimeError(
            f"battle_start failed: errorPlayer={start_data.errorPlayer}, errorType={start_data.errorType}"
        )

    try:
        for step_index in range(max_steps):
            player = current_player(obs)
            action = main.agent(obs)
            before = obs
            visualize = normalize_visualize(visualize_data())
            next_obs = battle_select(action)

            pair = [
                make_step_entry(
                    before,
                    action if player == 0 else [],
                    "ACTIVE" if player == 0 else "INACTIVE",
                    0,
                    visualize,
                ),
                make_step_entry(
                    before,
                    action if player == 1 else [],
                    "ACTIVE" if player == 1 else "INACTIVE",
                    0,
                    visualize,
                ),
            ]
            steps.append(pair)
            obs = next_obs
            if battle_done(obs):
                break
        else:
            print(f"warning: stopped at max_steps={max_steps}", file=sys.stderr)

        final_result = int((obs.get("current") or {}).get("result", -1))
        rewards = [0, 0]
        statuses = ["DONE", "DONE"] if final_result in (0, 1) else ["ACTIVE", "ACTIVE"]
        if final_result in (0, 1):
            rewards = [1 if i == final_result else -1 for i in range(2)]

        payload = {
            "name": "cabt-selfplay",
            "version": "selfplay-1",
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "info": {
                "EpisodeId": out_path.stem,
                "TeamNames": ["rule_based_A", "rule_based_B"],
                "Agents": [{"Name": "rule_based_A"}, {"Name": "rule_based_B"}],
            },
            "rewards": rewards,
            "statuses": statuses,
            "steps": steps,
            "final_observation": obs,
        }
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return payload
    finally:
        battle_finish()


def main_cli() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--sdk", type=Path, required=True, help="Directory containing the competition cg/ package"
    )
    parser.add_argument("--max-steps", type=int, default=2000)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    if args.out is None:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        args.out = ROOT / "reports" / f"selfplay_{stamp}.json"

    payload = run_self_play(args.max_steps, args.out, args.sdk)
    final = payload["final_observation"].get("current") or {}
    print(f"wrote={args.out}")
    print(f"steps={len(payload['steps'])}")
    print(f"result={final.get('result')}")
    print(f"rewards={payload['rewards']}")


if __name__ == "__main__":
    main_cli()
