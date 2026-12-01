# Tony AI Profile (Private)

Kho lưu trữ cá nhân dùng để backup và đồng bộ hồ sơ ngữ cảnh (từ Google Gemini & Antigravity) giữa các máy của Tony (MacBook Pro M5 & Mac Mini).

## Cấu trúc file

- `tony-profile.md` — Global rule gọn nhẹ (`trigger: always_on`) dùng cho Antigravity trên mọi cuộc hội thoại và dự án.
- `tony_gemini_profile.md` — Bản tổng hợp chi tiết hồ sơ cá nhân, việc học UIT, các dự án code và định hướng sự nghiệp.

## Đồng bộ nhanh sang máy khác (ví dụ Mac Mini)

```bash
git pull
mkdir -p ~/.gemini/config/rules
cp tony-profile.md ~/.gemini/config/rules/tony-profile.md
```
