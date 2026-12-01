#!/usr/bin/env python3
"""Combine tony-profile.md and the latest 14 days of antigravity-log.md for Google Docs.

Full historical logs remain intact in antigravity-log.md (backed up on GitHub),
while the Google Doc stays concise and newest-first so Google Gemini reads it
without truncating recent context.
"""

import argparse
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO_DIR = Path("/Users/tony/.gemini/antigravity/scratch/tony-ai-profile")
PROFILE_PATH = REPO_DIR / "tony-profile.md"
LOG_PATH = REPO_DIR / "antigravity-log.md"
OUT_PATH = REPO_DIR / "tony-google-doc.md"

DATE_HEADING_RE = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})\b.*$", re.MULTILINE)


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5 :].lstrip()
    return text.lstrip()


def extract_recent_log_sections(log_md: str, max_days: int) -> tuple[str, int]:
    """Return markdown of the most recent `max_days` dated sections (newest first) and archived count."""
    matches = list(DATE_HEADING_RE.finditer(log_md))
    if not matches:
        body = log_md.replace("# Antigravity Activity Log (Tony)", "", 1).strip()
        return body, 0

    vn_tz = timezone(timedelta(hours=7))
    today = datetime.now(vn_tz).date()
    cutoff_date = today - timedelta(days=max_days)

    entries: list[tuple[str, str]] = []
    for idx, m in enumerate(matches):
        date_str = m.group(1)
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(log_md)
        section = log_md[start:end].strip()
        # Demote ## YYYY-MM-DD -> ### YYYY-MM-DD under section 2
        section = re.sub(r"^##\s+", "### ", section, count=1)
        entries.append((date_str, section))

    recent_entries: list[tuple[str, str]] = []
    archived_count = 0
    for date_str, section in entries:
        try:
            entry_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            recent_entries.append((date_str, section))
            continue
        if entry_date >= cutoff_date:
            recent_entries.append((date_str, section))
        else:
            archived_count += 1

    # Always keep at least the latest 14 entries if dates are older than cutoff, newest first
    recent_entries.sort(key=lambda pair: pair[0], reverse=True)
    recent_entries = recent_entries[:max_days]

    return "\n\n".join(sec for _, sec in recent_entries), archived_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Build concise Google Docs markdown from profile & recent log.")
    parser.add_argument("--days", type=int, default=14, help="Keep only the most recent N days of log (default: 14)")
    args = parser.parse_args()

    profile_md = strip_frontmatter(PROFILE_PATH.read_text(encoding="utf-8")).strip()
    log_md = LOG_PATH.read_text(encoding="utf-8").strip()

    profile_body = profile_md.replace("# Tony's Profile & Preferences", "## 1. Hồ sơ & Ngữ cảnh của Tony", 1)
    recent_log_body, archived_count = extract_recent_log_sections(log_md, args.days)

    vn_tz = timezone(timedelta(hours=7))
    now_str = datetime.now(vn_tz).strftime("%Y-%m-%d %H:%M GMT+7")

    archive_note = (
        f"*Hiển thị nhật ký {args.days} ngày gần nhất (mới nhất ở trên cùng); "
        f"{archived_count} ngày cũ hơn được lưu trữ đầy đủ trong `antigravity-log.md` trên repo Private GitHub.*"
        if archived_count > 0
        else f"*Hiển thị nhật ký {args.days} ngày gần nhất (mới nhất ở trên cùng); lịch sử đầy đủ được lưu trữ trong `antigravity-log.md` trên repo Private GitHub.*"
    )

    combined = (
        "# Tony AI Profile & Antigravity Log\n\n"
        f"*Cập nhật tự động lần cuối: {now_str} — Đồng bộ từ Antigravity & repo Private `lamthanhtn/tony-ai-profile`.*\n\n"
        f"{profile_body}\n\n"
        "---\n\n"
        "## 2. Nhật ký Hoạt động Antigravity (Gần nhất)\n\n"
        f"{archive_note}\n\n"
        f"{recent_log_body}\n"
    )
    OUT_PATH.write_text(combined, encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(combined)} bytes; window={args.days}d, archived={archived_count})")


if __name__ == "__main__":
    main()
