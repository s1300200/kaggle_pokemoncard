# Pokémon TCG Rule-Based Agent

Pokémon TCG AI Battle向けのルールベース対戦エージェントです。フーディンを中心としたデッキを使い、盤面・手札・山札の残り枚数から行動を選びます。

学習済みモデルは使わず、各選択肢に点数を付けて判断します。戦略コード、自己対戦、対戦ログのHTML表示、提出ZIPの生成を含みます。

## 戦略

- ケーシィからフーディンへの進化と、ノコッチ・ノココッチによるドローを優先します。
- フーディンが攻撃できる場面では手札の温存を考慮します。山札が少ないときはドローやサーチの評価を下げます。
- 相手のエネルギーや残りHPに応じて、改造ハンマー・ボスの指令・ユンゲラーへの交代などを選びます。
- 直近のきぜつを記憶し、回収札やキチキギスexの優先順位に反映します。

デッキ構成は既存の[上位参加者のリプレイ調査](docs/research/top_ranker_decks_2026-07-10.md)を参考にしています。調査表の順位・スコアは参照先の参加者の記録です。このエージェント自身の順位や勝率を示すものではありません。

## 最初に試す

Python 3.10以上を使います。戦略のテスト、デッキの検証、HTML生成には外部Pythonパッケージは不要です。

```bash
git clone https://github.com/s1300200/kaggle_pokemoncard.git
cd kaggle_pokemoncard
python -m unittest discover -s tests -v
python -c "from agent.main import read_deck_csv; print(len(read_deck_csv()))"
```

テストにはSDKを使わない合成盤面と、分割前のコードから記録した期待値を使っています。49種類の選択場面に対する294ケースを含みます。ネイティブエンジンでの対戦やKaggleでの提出受理は別途確認が必要です。

## 構成

| パス | 内容 |
|---|---|
| `agent/main.py` | `agent(obs_dict)` の入口と60枚のデッキの読み込み |
| `agent/deck.csv` | 1行に1枚のカードIDを記したデッキ |
| `agent/strategy/constants.py` | カードID、SDKの列挙値、固定の優先順位 |
| `agent/strategy/state.py` | 盤面・手札・選択肢の読み取り |
| `agent/strategy/tactics.py` | 戦略条件、状況に応じた優先順位、きぜつの記憶 |
| `agent/strategy/scoring.py` | メインフェーズの行動の採点 |
| `agent/strategy/selection.py` | カード・対象・数値・Yes/Noの選択 |
| `agent/strategy/policy.py` | 選択場面に応じた処理の振り分け |
| `tools/` | 提出ZIPの生成、自己対戦、HTML表示 |
| `tests/` | 戦略の回帰テストと入出力のテスト |
| `docs/` | 設計、調査メモ、公開前の確認事項 |

## SDKの準備

自己対戦と提出ZIPの生成には、コンペから取得した `cg/` パッケージと対応するネイティブライブラリが必要です。SDKはリポジトリに同梱しません。利用条件を確認したうえで、`cg/` の親ディレクトリを `--sdk` に指定してください。

例えば `vendor/sdk/cg/api.py` のように配置した場合は `--sdk vendor/sdk` を指定します。`vendor/` はGitの対象外です。

必要なPythonファイルは `__init__.py`、`api.py`、`game.py`、`sim.py`、`utils.py` です。

| 実行環境 | SDKの `cg/` に必要なライブラリ |
|---|---|
| Linux x86_64 | `libcg.so` |
| Linux ARM64 | `libcg-arm64.so` |
| macOS | アーキテクチャに対応した `libcg.dylib` |
| Windows | `cg.dll` |

SDKのAPIやカードIDが更新された場合は、戦略コードとの互換性を確認してください。元の実装は初回コミット時のSDKを前提としています。

## 自己対戦とHTML表示

実行環境に対応するSDKを用意してから実行します。

```bash
python tools/self_play.py --sdk vendor/sdk --max-steps 2000 --out reports/selfplay_latest.json
python tools/render_selfplay_html.py reports/selfplay_latest.json --out reports/selfplay_latest.html
```

生成されたHTMLをブラウザで開くと、各手の選択肢と盤面を確認できます。カード名のデータがない場合はカードIDを表示します。手元の参照データを使う場合は、次の引数を追加します。

```bash
python tools/render_selfplay_html.py reports/selfplay_latest.json \
  --card-data data/JP_Card_Data.csv \
  --card-impl data/CardImpl.h
```

DockerでLinux版SDKを使う場合は、次のコマンドを実行します。既定はLinux x86_64です。

```bash
bash tools/run_selfplay_docker.sh vendor/sdk
# Linux ARM64版SDKを使う場合
DOCKER_PLATFORM=linux/arm64 bash tools/run_selfplay_docker.sh vendor/sdk
```

手数上限に達した対戦は未終了として記録されます。自己対戦の結果だけでは他のエージェントに対する強さを評価できません。

## 提出ZIPの生成

```bash
python tools/build_submission.py --sdk vendor/sdk --out dist/submission.zip
```

ZIP直下に `main.py`、`deck.csv`、`strategy/`、`cg/` を配置します。既定ではLinux x86_64用の `libcg.so` を含めます。ARM64版が必要な場合は `--target linux-arm64` を指定します。

必要なファイルだけを選んで格納するため、キャッシュやSDKディレクトリ内の認証ファイルは入りません。同じ入力からは同じZIPを生成します。ビルドはネイティブライブラリの動作や提出先の受理を検証するものではありません。

## 開発・公開について

戦略やデッキの編集先は `agent/` に統一しています。以前の `submissions/` と `pokemon-tcg-ai-battle/sample_submission/` のコピーは履歴に残し、今後の提出物は毎回生成します。

[設計と検証](docs/architecture.md)、[戦略の保留案](docs/strategy_notes.md)、[公開前の確認事項](docs/publication.md)を参照してください。
