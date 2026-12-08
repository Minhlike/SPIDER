# Lộ trình Software Later — SPIDER OSINT Workstation (Phase I)

- **Ngày đánh giá:** 2026-12-08
- **Trạng thái:** **CHỈ LẬP ROADMAP — CHƯA CÀI ĐẶT** (tuân thủ nguyên tắc không cài thêm phần mềm/package/Docker ngoài phạm vi setup).
- **Cấu hình máy thực tế đã kiểm kê:**
  - OS: Windows 11 Home (`10.0.26300`)
  - CPU: 12th Gen Intel Core i5-12500H (16 luồng)
  - RAM: **15.71 GB**
  - GPU: **NVIDIA GeForce RTX 3050 Ti Laptop GPU (4 GB VRAM)** + Intel Iris Xe
  - Ổ đĩa trống: `C:` **18.62 GB**, `D:` **60.88 GB** (ưu tiên cài đặt phần mềm nặng sang `D:\`)

---

## 1. Công cụ đã tồn tại trên máy (KHÔNG cài lại)

- **Python `3.12.8` & `uv`** + `runtime/venv` của SPIDER (`httpx`, `dnspython`, `beautifulsoup4`, `lxml`, `ExifRead`, `pillow`, `openpyxl`, `reportlab`, `python-docx`, `playwright==1.58.0` + Chromium local).
- **Node.js & npm** (sẵn sàng chạy MCP Node server trong giai đoạn sau).
- **Git & GitHub CLI (`gh`)**.
- **Ollama** đã tồn tại tại `D:\Ollama\app\ollama.exe` (chưa tải thêm model ở giai đoạn này).

---

## 2. Đánh giá ứng viên cài sau (Software Later)

### P1 — Ưu tiên cao nhất cho thực hành OSINT
1. **ExifTool** (`https://exiftool.org/`): Đọc metadata ảnh/video/PDF ngoại tuyến; nhẹ (< 50 MB RAM), tự động hóa cao qua JSON CLI.
2. **FFmpeg** (`https://ffmpeg.org/`): Trích keyframe chính xác, hash luồng media, trích phổ âm thanh; tự động hóa CLI hoàn toàn.
3. **Google Earth Pro** (`https://www.google.com/earth/versions/#earth-pro`): Historical Imagery nhiều thập kỷ và mô phỏng 3D vượt trội bản web (~250 MB đĩa).
4. **Zotero + Connector** (`https://www.zotero.org/`): Quản lý trích dẫn, bài báo học thuật và lưu bản chụp tham chiếu.
5. **Obsidian** (`https://obsidian.md/`): Quản lý ghi chú điều tra bằng Markdown thuần trong `D:\SPIDER_LOCAL\cases`.
6. **Playwright MCP / Chrome DevTools MCP**: Kết nối AI Agent với profile cô lập `D:\SPIDER_LOCAL\browser\agent`.

### P2 — Bổ sung khi xử lý dữ liệu lớn / scan / GIS
- **MediaInfo**, **ImageMagick**, **Audacity**, **QGIS** (nên đặt trên ổ `D:\`), **OpenRefine**, **Tesseract OCR (`vie` + `eng`) + OCRmyPDF**, **Pandas + JupyterLab** (tạo venv riêng, không trộn vào SPIDER core venv), **Wireshark (`tshark`)** cho lab hợp pháp.

### P3 / DEFER — Chỉ cài khi phát sinh nhu cầu thực tế
- **GIMP**, **Gephi**, **StegSolve/zsteg/Binwalk**, **Whisper (`faster-whisper`)**, **ArchiveBox**, **Autopsy**, **n8n** (tạm hoãn vì SPIDER + MCP + Python workflow đủ đáp ứng và tiết kiệm RAM 16 GB).

### Đánh giá Local AI theo phần cứng thực tế (15.71 GB RAM / 4 GB VRAM)
- **Khả thi:** Mô hình lượng tử hóa nhỏ **3B–7B (`Q4_K_M`)** qua `D:\Ollama\app\ollama.exe` cho phân loại văn bản, tóm tắt cục bộ không đưa dữ liệu ra ngoài.
- **Giới hạn:** 4 GB VRAM không đủ chứa model >= 14B hoàn toàn trên GPU; khi mở Chrome nhiều tab (dù có Memory Saver), chạy model > 8B sẽ tràn sang RAM/swap. Không tải model trong giai đoạn setup.
