# Tony AI Profile (Private)

Kho lưu trữ cá nhân dùng để backup và đồng bộ **2 chiều** hồ sơ ngữ cảnh giữa **Google Gemini** và **Antigravity** (cũng như giữa MacBook Pro M5 và Mac Mini).

## Cấu trúc file

- `tony-profile.md` — Global rule gọn nhẹ (`trigger: always_on`) dùng cho Antigravity trên mọi cuộc hội thoại và dự án.
- `tony_gemini_profile.md` — Bản tổng hợp chi tiết hồ sơ cá nhân, việc học UIT, các dự án code và định hướng sự nghiệp.
- `antigravity-log.md` — Nhật ký tóm tắt hằng ngày các công việc đã làm trên Antigravity để Google Gemini đọc lại.
- `collect_antigravity_activity.py` — Script đọc các cuộc hội thoại Antigravity trong 24h gần nhất cho routine đồng bộ hằng ngày.

## Dùng trên Google Gemini (đọc lịch sử từ Antigravity)

1. **Tự động hằng ngày (16:00):** Routine tự gửi tóm tắt mở đầu bằng *"Cập nhật và ghi nhớ giúp tôi tiến độ hôm nay (YYYY-MM-DD): ..."* vào đoạn chat ghim [**`Antigravity Daily Log`**](https://gemini.google.com/app/cb1ce2b3dacb8127) để giữ mạch ngữ cảnh và hỗ trợ Bộ nhớ (Memory).
2. **Khi cần Gemini đọc lịch sử đầy đủ:** Kéo thả trực tiếp `tony-profile.md` và `antigravity-log.md` từ máy lên khung chat Gemini (do Gemini Web hiện chưa hỗ trợ đọc trực tiếp private repo GitHub).
3. **Vai trò của repo GitHub này:** Lưu lịch sử version (Git history) và đồng bộ nhanh sang các máy khác như Mac Mini.

## Đồng bộ nhanh sang máy khác (ví dụ Mac Mini)

```bash
git pull
mkdir -p ~/.gemini/config/rules
cp tony-profile.md ~/.gemini/config/rules/tony-profile.md
```
