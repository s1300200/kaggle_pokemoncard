# Pokemon TCG Rule-Based Agent

Rule-based submission files for the Pokemon TCG AI battle project.

## Important Files

- `submissions/pokemon_tcg_rule_based_v1/rules.py`: primary strategy logic. This file must always be included.
- `submissions/pokemon_tcg_rule_based_v1/deck.csv`: deck list used by the submission.
- `submissions/pokemon_tcg_rule_based_v1.zip`: packaged submission artifact.
- `tools/`: local utilities for self-play and report rendering.
- `reports/*.md`, `reports/*.html`, `reports/*.csv`: lightweight notes and generated summaries.

## Ignored Locally

Large generated JSON reports, replay logs, downloaded leaderboard data, card PDFs, and engine/reference datasets are intentionally ignored by `.gitignore`.
