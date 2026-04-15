# 戦国討論Bot 🏯

ローカルLLMを使って、戦国武将たちがテーマについて討論するCrewAIアプリケーション。
※Claudeで写経のために作りました。

**徳川家康**（肯定派）→ **豊臣秀吉**（反対派）→ **織田信長**（第三の視点）→ **総括役**がまとめる、という流れで自動的にディベートが進行し、結果をDiscordに投稿できます。

## 仕組み

```
テーマ入力
  │
  ├─ 徳川家康（肯定側の意見）
  │
  ├─ 豊臣秀吉（反対側の意見 ← 家康の主張を踏まえて反論）
  │
  ├─ 織田信長（第三の視点 ← 両者の主張を踏まえて発言）
  │
  └─ 総括役（3者の意見を比較・最終結論）
         │
         └─ Discord Webhook で投稿
```

各エージェントは[CrewAI](https://github.com/crewai-io/crewai)のAgent/Taskとして定義されており、Sequential（逐次）プロセスで実行されます。

## 必要なもの

- Python 3.11+
- [Ollama](https://ollama.com/) などのローカルLLMサーバー（OpenAI互換APIを提供するもの）
- Discord Webhook URL（Discord投稿を使う場合）

## セットアップ

### 1. リポジトリをクローン

```bash
git clone https://github.com/<your-username>/sengoku-debate.git
cd sengoku-debate
```

### 2. 依存パッケージのインストール

```bash
pip install crewai requests
```

### 3. 環境変数の設定

| 環境変数 | 説明 | デフォルト値 |
|---|---|---|
| `SENGOKU_BASE_URL` | LLMサーバーのURL | 未設定（起動時に入力を求められる） |
| `SENGOKU_MODEL` | 使用するモデル名 | `ollama/Bonsai-8B.gguf` |
| `SENGOKU_API_KEY` | APIキー（ローカルなら不要） | `sk-dummy-key` |
| `DISCORD_WEBHOOK_URL` | Discord Webhook URL | 未設定（スキップされる） |
| `DISCORD_DELAY_SECONDS` | Discord送信前の待機秒数 | `10` |

`.env`ファイルや`export`で設定できます。

```bash
export SENGOKU_BASE_URL="http://127.0.0.1:11434/v1"
export SENGOKU_MODEL="ollama/gemma3:4b"
export DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/xxxx/yyyy"
```

### 4. Discord Webhook（任意）

Discord投稿を使いたい場合は、環境変数`DISCORD_WEBHOOK_URL`を設定してください。未設定の場合、Discord送信は自動的にスキップされます。

## 使い方

```bash
python main.py
```

討論テーマは`main.py`内の`theme`変数で変更できます。

```python
theme = "AIは人間の仕事を奪うのか"
```

## ファイル構成

```
.
├── main.py              # エントリーポイント・Crew実行
├── agents.py            # エージェント（武将）の定義
├── tasks.py             # タスク（討論の流れ）の定義
├── discord_sender.py    # Discord Webhook送信
└── README.md
```

## カスタマイズ

- **武将の追加**: `agents.py`に新しいAgentを追加し、`tasks.py`でTaskとcontextを設定
- **テーマの変更**: `main.py`の`theme`変数を編集
- **モデルの変更**: 環境変数`SENGOKU_MODEL`で指定（例: `ollama/llama3.1:8b`）
- **出力先の変更**: `discord_sender.py`を改造して、Slack等への投稿も可能

## 動作環境の例

- Linux + AMD GPU（ROCm）+ Ollama
- macOS + Apple Silicon + Ollama

## ライセンス

MIT
