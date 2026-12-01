# Tony AI Profile (Private)

Kho lưu trữ cá nhân dùng để backup và đồng bộ **2 chiều** hồ sơ ngữ cảnh giữa **Google Gemini** và **Antigravity** (cũng như giữa MacBook Pro M5 và Mac Mini).

## Cấu trúc file

- `tony-profile.md` — Global rule gọn nhẹ (`trigger: always_on`) dùng cho Antigravity trên mọi cuộc hội thoại và dự án.
- `tony_gemini_profile.md` — Bản tổng hợp chi tiết hồ sơ cá nhân, việc học UIT, các dự án code và định hướng sự nghiệp.
- `antigravity-log.md` — Nhật ký tóm tắt hằng ngày các công việc đã làm trên Antigravity để Google Gemini đọc lại.
- `collect_antigravity_activity.py` — Script đọc các cuộc hội thoại Antigravity trong 24h gần nhất cho routine đồng bộ hằng ngày.

## Dùng trên Google Gemini (đọc lịch sử từ Antigravity)

1. Mở [Google Gemini](https://gemini.google.com) (tài khoản đã bật **GitHub Connector**).
2. Bấm `+` → chọn **GitHub** → đính kèm repo `lamthanhtn/tony-ai-profile` và hỏi Gemini đọc `tony-profile.md` + `antigravity-log.md`.
3. Ngoài ra, routine 16:00 hằng ngày còn gửi 3–5 dòng tóm tắt vào đoạn chat ghim [**`Antigravity Daily Log`**](https://gemini.google.com/app/cb1ce2b3dacb8127) trên Gemini để Bộ nhớ (Memory) tự cập nhật.

## Đồng bộ nhanh sang máy khác (ví dụ Mac Mini)

```bash
git pull
mkdir -p ~/.gemini/config/rules
cp tony-profile.md ~/.gemini/config/rules/tony-profile.md
```
