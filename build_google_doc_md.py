#!/usr/bin/env python3
"""Combine tony-profile.md and antigravity-log.md into a clean Google Docs Markdown file."""

from datetime import datetime, timezone, timedelta
from pathlib import Path

REPO_DIR = Path("/Users/tony/.gemini/antigravity/scratch/tony-ai-profile")
PROFILE_PATH = REPO_DIR / "tony-profile.md"
LOG_PATH = REPO_DIR / "antigravity-log.md"
OUT_PATH = REPO_DIR / "tony-google-doc.md"


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5 :].lstrip()
    return text.lstrip()


def main() -> None:
    profile_md = strip_frontmatter(PROFILE_PATH.read_text(encoding="utf-8")).strip()
    log_md = LOG_PATH.read_text(encoding="utf-8").strip()

    # Demote top-level H1 in sub-sections to H2 so the combined doc has one clean H1
    profile_body = profile_md.replace("# Tony's Profile & Preferences", "## 1. Hồ sơ & Ngữ cảnh của Tony", 1)
    log_body = log_md.replace("# Antigravity Activity Log (Tony)", "## 2. Nhật ký Hoạt động Antigravity", 1)
    log_body = log_body.replace("\n## ", "\n### ")

    vn_tz = timezone(timedelta(hours=7))
    now_str = datetime.now(vn_tz).strftime("%Y-%m-%d %H:%M GMT+7")

    combined = (
        "# Tony AI Profile & Antigravity Log\n\n"
        f"*Cập nhật tự động lần cuối: {now_str} — Đồng bộ từ Antigravity & repo Private `lamthanhtn/tony-ai-profile`.*\n\n"
        f"{profile_body}\n\n"
        "---\n\n"
        f"{log_body}\n"
    )
    OUT_PATH.write_text(combined, encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(combined)} bytes)")


if __name__ == "__main__":
    main()
