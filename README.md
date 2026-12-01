# Tony AI Profile (Private)

Kho lưu trữ cá nhân dùng để backup và đồng bộ **2 chiều** hồ sơ ngữ cảnh giữa **Google Gemini** và **Antigravity** (cũng như giữa MacBook Pro M5 và Mac Mini).

## Cấu trúc file

- `tony-profile.md` — Global rule gọn nhẹ (`trigger: always_on`) dùng cho Antigravity trên mọi cuộc hội thoại và dự án.
- `tony_gemini_profile.md` — Bản tổng hợp chi tiết hồ sơ cá nhân, việc học UIT, các dự án code và định hướng sự nghiệp.
- `antigravity-log.md` — Nhật ký tóm tắt hằng ngày các công việc đã làm trên Antigravity để Google Gemini đọc lại.
- `collect_antigravity_activity.py` — Script đọc các cuộc hội thoại Antigravity trong 24h gần nhất cho routine đồng bộ hằng ngày.

## Dùng trên Google Gemini (đọc lịch sử từ Antigravity)

1. **Đọc trực tiếp toàn bộ hồ sơ & nhật ký qua Google Docs *(Tiện nhất)*:** Routine 16:00 hằng ngày tự đồng bộ `tony-profile.md` + **14 ngày gần nhất** của `antigravity-log.md` (ghi đè vào đúng 1 File ID duy nhất, không tạo file rác) lên [**Tony AI Profile & Antigravity Log**](https://docs.google.com/document/d/1z8_rdrftYaUWkoR5YP2yRDVmPNE7bsjarmR7R0zGA30/edit). Trên web Gemini chỉ cần gõ:
   > `@Google Drive Đọc tài liệu "Tony AI Profile & Antigravity Log" để nắm bối cảnh và tiến độ hiện tại của tôi.`
2. **Nhắc Bộ nhớ hằng ngày (16:00):** Routine cũng gửi tóm tắt mở đầu bằng *"Cập nhật và ghi nhớ giúp tôi tiến độ hôm nay (YYYY-MM-DD): ..."* vào đoạn chat ghim [**`Antigravity Daily Log`**](https://gemini.google.com/app/cb1ce2b3dacb8127).
3. **Vai trò của repo GitHub này:** Lưu lịch sử version (Git history) và đồng bộ nhanh sang các máy khác như Mac Mini.

## Đồng bộ nhanh sang máy khác (ví dụ Mac Mini)

```bash
git pull
mkdir -p ~/.gemini/config/rules
cp tony-profile.md ~/.gemini/config/rules/tony-profile.md
```
