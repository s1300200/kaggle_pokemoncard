"""Competition entry point; also importable as agent.main for local tooling."""

from __future__ import annotations

from pathlib import Path

if __package__:
    from .strategy import choose_action, reset_memory
else:
    from strategy import choose_action, reset_memory


def read_deck_csv(path: Path | None = None) -> list[int]:
    """Read exactly 60 positive card IDs, independently of the working directory."""
    deck_path = Path(path) if path is not None else Path(__file__).with_name("deck.csv")
    try:
        deck = [
            int(line.strip())
            for line in deck_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except ValueError as exc:
        raise ValueError(f"{deck_path}: card IDs must be integers") from exc
    if len(deck) != 60 or any(card <= 0 for card in deck):
        raise ValueError(f"{deck_path}: expected 60 positive card IDs, got {len(deck)} cards")
    return deck


def agent(obs_dict: dict) -> list[int]:
    """Return the deck at initialization, otherwise return legal option indexes."""
    if obs_dict.get("select") is None:
        reset_memory()
        return read_deck_csv()

    # The competition SDK loads a native library at import time. Keep deck
    # validation and strategy tests usable without that optional dependency.
    from cg.api import to_observation_class

    return choose_action(to_observation_class(obs_dict))
