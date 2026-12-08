# Antigravity Activity Log (Tony)

Nhật ký tóm tắt hằng ngày các công việc, tiến độ code và học tập Tony đã làm trên **Antigravity** để đồng bộ ngược sang **Google Gemini** (qua GitHub Connector hoặc chat ghim `Antigravity Daily Log`).

---

## 2026-12-01
- **Nạp & tổng hợp hồ sơ từ Google Gemini:** Đã đọc toàn bộ Saved Info, Bộ nhớ, 3 Gems, 42 Skills, 2 Notebooks, danh sách 334 cuộc trò chuyện và 23 đoạn chat trọng tâm (10 dự án code, lộ trình học UIT CITD, công việc Arena Multimedia & VDIT Solutions UK, định hướng PM/PO/DM).
- **Thiết lập Global Rule trên Antigravity:** Tạo `~/.gemini/config/rules/tony-profile.md` (`trigger: always_on`) để mọi phiên làm việc sau tự động nhớ hồ sơ cá nhân, MSSV/lớp UIT và danh sách dự án.
- **Tạo Private Repo backup trên GitHub:** Khởi tạo và push lên `https://github.com/lamthanhtn/tony-ai-profile.git` (gồm `tony-profile.md`, `tony_gemini_profile.md`, `antigravity-log.md`, và script `collect_antigravity_activity.py`).
- **Thiết lập đồng bộ 2 chiều tự động (`Daily Gemini Profile Sync` — 16:00 hằng ngày giờ VN):**
  - Chiều Gemini → Antigravity: Cập nhật thông tin mới từ Google Gemini vào global rule & GitHub.
  - Chiều Antigravity → Gemini & Google Docs: Tự tổng hợp hoạt động 24h qua vào `antigravity-log.md` trên GitHub, cập nhật Google Doc [**Tony AI Profile & Antigravity Log**](https://docs.google.com/document/d/1z8_rdrftYaUWkoR5YP2yRDVmPNE7bsjarmR7R0zGA30/edit) (để Gemini đọc trực tiếp qua `@Google Docs` / `@Google Drive`), và gửi tóm tắt mở đầu bằng câu lệnh ghi nhớ vào chat ghim `Antigravity Daily Log` trên Google Gemini.

## 2026-12-07
- **Mở rộng bộ công cụ & Skill trên Antigravity:** Cài đặt và kích hoạt 4 nhóm skill/plugin mới gồm **ComputerUse** (tự động hóa giao diện desktop), **ChatCut & ChatCut Desktop** (chỉnh sửa video, motion graphics, tạo tài nguyên media), **FireCrawl** (thu thập & trích xuất dữ liệu web) và **Composio** (kết nối ứng dụng bên ngoài).
- **Cài đặt ChatCut Desktop cục bộ:** Hoàn tất cài đặt ứng dụng **ChatCut Desktop** trên máy và kết nối MCP server (`chatcut-desktop-mcp_chatcut_desktop`) để dựng video và motion graphics trực tiếp từ Antigravity.
- **Chuẩn bị quy trình sáng tạo nội dung:** Chuẩn bị prompt mẫu tiếng Việt để kiểm tra kết nối ChatCut Desktop và triển khai 3 mảng chính (chỉnh sửa video, motion graphics, tạo tài nguyên hình ảnh/video/voiceover).

## 2026-12-08
- **Phát triển App Chi tiêu bản Android (`chitieu-mobile`):** Mở rộng dự án Chi tiêu (`lamthanhtn/chitieu`) sang nền tảng Android, hoàn tất thiết lập Android SDK trực tiếp trên Mac.
- **Build thành công Release APK trên Mac:** Đóng gói thành công `app-release.apk` (36 MB, tích hợp sẵn Hermes JS bundle, bật tối ưu R8, hỗ trợ cả `arm64-v8a` và `armeabi-v7a`) sẵn sàng cài đặt thử nghiệm trên thiết bị Android.
- **Tinh gọn công cụ trên Antigravity (gỡ ChatCut):** Quyết định gỡ bỏ hoàn toàn **ChatCut Desktop** khỏi macOS (`/Applications/ChatCut.app` và các thư mục Application Support/Caches/Preferences liên quan) cùng plugin/skill ChatCut khỏi Antigravity (giữ lại ComputerUse, FireCrawl và Composio).
