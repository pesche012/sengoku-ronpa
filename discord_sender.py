import os
import time

import requests


WEBHOOK_URL = ""
DEFAULT_DELAY_SECONDS = 10


def get_discord_delay_seconds() -> int:
    raw_value = os.getenv("DISCORD_DELAY_SECONDS", str(DEFAULT_DELAY_SECONDS)).strip()
    try:
        return max(0, int(raw_value))
    except ValueError:
        print(
            f"DISCORD_DELAY_SECONDS の値が不正です: {raw_value!r}。"
            f" {DEFAULT_DELAY_SECONDS} 秒を使います。"
        )
        return DEFAULT_DELAY_SECONDS


def send_to_discord(content: str, username: str = "戦国Bot") -> bool:
    webhook_url = WEBHOOK_URL.strip() or os.getenv("DISCORD_WEBHOOK_URL", "").strip()
    if not webhook_url:
        print("discord_sender.py の WEBHOOK_URL が未設定のため、Discord 送信をスキップします。")
        return False

    delay_seconds = get_discord_delay_seconds()
    if delay_seconds > 0:
        print(f"Discord 通知を {delay_seconds} 秒後に送信します。")
        time.sleep(delay_seconds)

    chunks = split_message(content, max_length=1900)

    for chunk in chunks:
        payload = {
            "username": username,
            "content": chunk,
        }

        try:
            response = requests.post(webhook_url, json=payload, timeout=30)
            response.raise_for_status()
            print(f"Discord送信成功: {len(chunk)} 文字")
        except requests.exceptions.RequestException as exc:
            print(f"Discord送信エラー: {exc}")
            return False

    return True


def split_message(text: str, max_length: int = 1900) -> list[str]:
    if len(text) <= max_length:
        return [text]

    chunks: list[str] = []
    while text:
        if len(text) <= max_length:
            chunks.append(text)
            break

        split_pos = text.rfind("\n", 0, max_length)
        if split_pos == -1:
            split_pos = max_length

        chunks.append(text[:split_pos])
        text = text[split_pos:].lstrip("\n")

    return chunks


def format_debate_result(theme: str, result: str) -> str:
    return f"""## 戦国討論
テーマ: {theme}

{result}
"""
