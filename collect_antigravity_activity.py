#!/usr/bin/env python3
"""Collect a concise summary of Tony's recent Antigravity conversations.

Uses Antigravity's local ConversationService (ListConversations) to find
interactive conversations updated within the last N hours (default: 24),
excluding the calling conversation and prior daily sync runs.
When local transcript files are readable, also extracts recent user prompts.
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

BRAIN_DIR = Path("/Users/tony/.gemini/antigravity/brain")
USER_REQ_RE = re.compile(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", re.DOTALL)


def extract_user_text(raw: str) -> str:
    match = USER_REQ_RE.search(raw or "")
    text = match.group(1) if match else (raw or "")
    return " ".join(text.strip().split())


def truncate(text: str, limit: int = 280) -> str:
    clean = " ".join((text or "").strip().split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 1].rstrip() + "…"


def parse_rfc3339(ts: str) -> datetime | None:
    if not ts:
        return None
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return None


def list_conversations(page_size: int = 30) -> list[dict]:
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "").strip()
    csrf = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "").strip()
    if not addr or not csrf:
        raise RuntimeError("Missing ANTIGRAVITY_LS_ADDRESS or ANTIGRAVITY_CSRF_TOKEN in environment.")

    url = f"http://{addr}/product.v1.ConversationService/ListConversations"
    payload = json.dumps({"pageSize": page_size, "includeArchived": False}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": csrf,
        },
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data.get("conversations", [])


def read_transcript_highlights(conv_id: str) -> tuple[list[str], str]:
    path = BRAIN_DIR / conv_id / ".system_generated" / "logs" / "transcript.jsonl"
    user_msgs: list[str] = []
    last_reply = ""
    try:
        with path.open("r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if entry.get("type") == "USER_INPUT" and entry.get("source") == "USER_EXPLICIT":
                    msg = extract_user_text(entry.get("content", ""))
                    if msg:
                        user_msgs.append(truncate(msg, 240))
                elif entry.get("type") == "PLANNER_RESPONSE":
                    content = (entry.get("content") or "").strip()
                    if content:
                        last_reply = truncate(content, 400)
    except OSError:
        return [], ""
    return user_msgs[:10], last_reply


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect recent Antigravity user conversations.")
    parser.add_argument("--hours", type=float, default=24.0, help="Lookback window in hours (default: 24)")
    parser.add_argument("--include-current", action="store_true", help="Include the calling conversation")
    args = parser.parse_args()

    try:
        conversations = list_conversations(page_size=30)
    except Exception as exc:
        print(f"ERROR_LIST_CONVERSATIONS: {exc}", file=sys.stderr)
        sys.exit(2)

    cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
    current_conv = "" if args.include_current else os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "").strip()

    recent = []
    for conv in conversations:
        conv_id = conv.get("id", "")
        if not conv_id or (current_conv and conv_id == current_conv):
            continue
        state = conv.get("state") or {}
        annotations = conv.get("annotations") or {}
        metadata = conv.get("metadata") or {}

        update_ts = state.get("updateTime") or metadata.get("createTime") or ""
        dt = parse_rfc3339(update_ts)
        if dt and dt < cutoff:
            continue

        title = (annotations.get("title") or "").strip()
        summary = (state.get("summary") or "").strip()
        display = title or summary or "(Untitled conversation)"

        # Skip prior daily sync automation runs
        if "Daily Gemini Profile Sync" in display or "Perform Tony's daily profile sync" in display:
            continue

        user_msgs, last_reply = read_transcript_highlights(conv_id)
        if user_msgs and "Perform Tony's daily profile sync" in user_msgs[0]:
            continue

        recent.append(
            {
                "id": conv_id,
                "display": display,
                "update_ts": update_ts,
                "user_msgs": user_msgs,
                "last_reply": last_reply,
            }
        )

    if not recent:
        print("NO_RECENT_ACTIVITY")
        return

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    print(f"# Antigravity Recent Activity (last {args.hours:g}h as of {now_utc})\n")
    for idx, item in enumerate(recent, 1):
        print(f"## {idx}. {item['display']} (`{item['id']}`)")
        print(f"- Updated: {item['update_ts']}")
        if item["user_msgs"]:
            print("- User prompts:")
            for m in item["user_msgs"]:
                print(f"  - {m}")
        if item["last_reply"]:
            print(f"- Latest outcome: {item['last_reply']}")
        print()


if __name__ == "__main__":
    main()
