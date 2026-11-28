"""Deterministic synthetic observations, independent of competition assets."""

from __future__ import annotations

import random
from types import SimpleNamespace


def namespace(value):
    if isinstance(value, dict):
        return SimpleNamespace(**{key: namespace(item) for key, item in value.items()})
    if isinstance(value, list):
        return [namespace(item) for item in value]
    return value


def scenarios():
    rng = random.Random(741)
    cards = [
        5,
        13,
        19,
        66,
        140,
        305,
        343,
        345,
        741,
        742,
        743,
        1031,
        1079,
        1081,
        1086,
        1097,
        1129,
        1152,
        1182,
        1184,
        1197,
        1225,
        1231,
        1266,
    ]
    pokemon_ids = [66, 140, 305, 343, 345, 741, 742, 743, 1031]

    def pokemon():
        return dict(
            id=rng.choice(pokemon_ids),
            hp=rng.choice([20, 30, 80, 150, 300]),
            energyCards=[dict(id=rng.choice([5, 11, 13, 19])) for _ in range(rng.randrange(3))],
        )

    for context in range(49):
        for variant in range(6):
            players = []
            for _ in range(2):
                hand = [dict(id=rng.choice(cards)) for _ in range(rng.randrange(1, 15))]
                players.append(
                    dict(
                        active=[pokemon()],
                        bench=[pokemon() for _ in range(rng.randrange(6))],
                        hand=hand,
                        handCount=len(hand),
                        deckCount=rng.choice([0, 3, 8, 20, 40]),
                        prize=[None] * rng.randrange(1, 7),
                        benchMax=5,
                        discard=[dict(id=rng.choice(cards)) for _ in range(4)],
                    )
                )
            options = [
                dict(
                    type=rng.randrange(17),
                    cardId=cid,
                    area=rng.choice([1, 2, 3, 4, 5, 12]),
                    index=rng.randrange(4),
                    playerIndex=rng.randrange(2),
                    inPlayArea=rng.choice([4, 5]),
                    inPlayIndex=0,
                    energyIndex=0,
                    number=rng.randrange(1, 5),
                    attackId=rng.choice([1072, 2072, 1010]),
                )
                for cid in rng.sample(cards, 5)
            ]
            single = context in [0, 35, 38, 39, 40, 41, 42, 43, 44, 45, 46]
            yield dict(
                current=dict(
                    yourIndex=variant % 2,
                    turn=variant + 1,
                    firstPlayer=0,
                    players=players,
                    looking=[dict(id=cid) for cid in cards],
                    stadium=[],
                    supporterPlayed=variant % 2 == 0,
                    energyAttached=False,
                ),
                select=dict(
                    context=context,
                    minCount=1 if single else variant % 2,
                    maxCount=1 if single else 3,
                    option=options,
                    deck=[dict(id=cid) for cid in cards],
                    effect=dict(id=rng.choice(cards)),
                    contextCard=dict(id=rng.choice(cards)),
                ),
                logs=[],
            )
