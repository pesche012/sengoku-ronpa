import os
import sys
import traceback
from pathlib import Path

os.environ.setdefault("OTEL_SDK_DISABLED", "true")
os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from crewai import Crew, Process
from crewai.memory.storage import kickoff_task_outputs_storage
from crewai.utilities import paths as crewai_paths

from agents import DEFAULT_MODEL
from discord_sender import format_debate_result, send_to_discord
from tasks import create_debate_tasks


def configure_crewai_storage() -> Path:
    storage_dir = Path.cwd() / ".crewai"
    storage_dir.mkdir(parents=True, exist_ok=True)

    def _db_storage_path() -> str:
        return str(storage_dir)

    crewai_paths.db_storage_path = _db_storage_path
    kickoff_task_outputs_storage.db_storage_path = _db_storage_path
    return storage_dir


def resolve_base_url() -> str:
    env_value = os.getenv("SENGOKU_BASE_URL", "").strip()
    if env_value:
        return env_value

    print("SENGOKU_BASE_URL が未設定です。")
    entered = input("接続先URLを入力してください 例: http://127.0.0.1:11434/v1\n> ").strip()
    if not entered:
        raise RuntimeError("接続先URLが空のため実行できません。")
    return entered


def resolve_model() -> str:
    env_value = os.getenv("SENGOKU_MODEL", "").strip()
    if env_value:
        return env_value
    return DEFAULT_MODEL


def main() -> None:
    configure_crewai_storage()

    base_url = resolve_base_url()
    model = resolve_model()
    theme = "これから起こる事を予測してください"

    print("\n戦国討論を開始します")
    print(f"テーマ: {theme}")
    print(f"接続先: {base_url}")
    print(f"モデル: {model}\n")

    tasks = create_debate_tasks(theme=theme, base_url=base_url, model=model)

    crew = Crew(
        agents=[task.agent for task in tasks],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff()

    print("\n" + "=" * 50)
    print("討論結果")
    print("=" * 50)
    print(result.raw)

    formatted = format_debate_result(theme, result.raw)
    sent = send_to_discord(formatted)

    if sent:
        print("\nDiscord への送信が完了しました。")
    else:
        print("\nDiscord への送信はスキップ、または失敗しました。")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("\nエラーが発生しました。詳細は以下の traceback を確認してください。\n")
        traceback.print_exc()
        raise
