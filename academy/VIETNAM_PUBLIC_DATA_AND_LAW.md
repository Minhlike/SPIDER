# Dữ liệu công khai & Pháp luật Việt Nam cho OSINT Workstation

- **Ngày kiểm tra từ nguồn chính thức:** `2026-12-08`
- **Phạm vi:** Hướng dẫn tra cứu nguồn dữ liệu công khai hợp pháp tại Việt Nam và ranh giới tuân thủ pháp luật hiện hành. Tài liệu này phục vụ nghiên cứu, không thay thế tư vấn pháp lý chính thức.

---

## 1. Khung pháp lý Việt Nam cần tuân thủ

1. **Luật Bảo vệ dữ liệu cá nhân (Luật số 91/2025/QH15, thông qua ngày 26/06/2025)** *(tham chiếu đối chiếu văn bản quy phạm trên `vbpl.vn`)*:
   - Phân biệt rõ **dữ liệu cá nhân cơ bản** và **dữ liệu cá nhân nhạy cảm**.
   - Nghiêm cấm thu thập, xử lý, mua bán hoặc chia sẻ trái phép dữ liệu cá nhân.
   - **Áp dụng vào SPIDER Workstation:** Không lập hồ sơ cá nhân, không theo dõi người thật, không thu thập dữ liệu rò rỉ/breach, không gửi PII lên công cụ AI/cloud ngoài.
2. **Luật An ninh mạng** *(tra cứu văn bản hiệu lực tại `vbpl.vn`)*:
   - Nghiêm cấm hành vi xâm nhập trái phép, vượt tường bảo mật, quét tấn công hệ thống không được cấp phép hoặc phát tán thông tin sai sự thật gây thiệt hại.
   - **Áp dụng vào SPIDER Workstation:** Chỉ sử dụng passive OSINT và chỉ chạy kiểm tra trực tiếp trên hệ thống của mình hoặc có ủy quyền bằng văn bản.
3. **Luật Tiếp cận thông tin** *(tra cứu tại `vbpl.vn`)*:
   - Xác lập quyền tiếp cận thông tin công khai do cơ quan nhà nước nắm giữ theo quy định, phân biệt rõ thông tin được công khai rộng rãi với thông tin thuộc phạm vi bí mật nhà nước hoặc hạn chế tiếp cận.
4. **Luật Sở hữu trí tuệ**:
   - Không tải sách lậu, không sao chép toàn bộ cơ sở dữ liệu hoặc kho tài liệu có bản quyền; tôn trọng điều khoản dịch vụ (ToS) và bản quyền xuất bản.

---

## 2. Bản đồ cổng dữ liệu công khai Việt Nam (đã đối chiếu 2025–2026)

| Lĩnh vực | Cơ quan / Cổng thông tin | Tên miền hiện hành | Ghi chú thay đổi hành chính & truy cập |
|---|---|---|---|
| **Đăng ký doanh nghiệp** | Cổng TTQG về đăng ký doanh nghiệp (Cục QL ĐKKD — Bộ Tài chính) | `https://dangkykinhdoanh.gov.vn/` | Giữ nguyên tên miền; nộp hồ sơ dùng VNeID, tra cứu công khai có CAPTCHA. |
| **Đấu thầu công** | Hệ thống mạng đấu thầu quốc gia (Bộ Tài chính) | `https://muasamcong.mof.gov.vn/` | **Đã chuyển** từ `muasamcong.mpi.gov.vn` cũ sang tên miền `mof.gov.vn` sau khi chuyển quản lý về Bộ Tài chính. |
| **Thống kê quốc gia** | Cục Thống kê (NSO — Bộ Tài chính) | `https://www.nso.gov.vn/` | Tên miền chính thức hiện hành (`nso.gov.vn`) thay thế cổng Tổng cục Thống kê trước đây. |
| **Chứng khoán & Công ty đại chúng** | HOSE / HNX / Ủy ban Chứng khoán Nhà nước | `https://www.hsx.vn/`, `https://www.hnx.vn/`, `https://ssc.gov.vn/` | Công bố thông tin kiểm toán, cổ đông lớn, quyết định xử phạt. |
| **Pháp luật & Công báo** | CSDL Quốc gia về VBPL / Công báo Chính phủ | `https://vbpl.vn/`, `https://congbao.chinhphu.vn/` | Nguồn gốc kiểm tra hiệu lực luật, nghị định, thông tư. |
| **Bộ ngành điều chỉnh tên miền** | Bộ Tài chính / Bộ KH&CN (hợp nhất TT&TT) / Bộ VH-TT&DL (quản lý báo chí) | `https://www.mof.gov.vn/`, `https://mst.gov.vn/`, `https://bvhttdl.gov.vn/` | `mic.gov.vn` cũ không còn phân giải độc lập sau sắp xếp bộ máy; đối chiếu qua `chinhphu.vn` & `dichvucong.gov.vn`. |
| **Tên miền & IP Việt Nam** | Trung tâm Internet Việt Nam (VNNIC) | `https://vnnic.vn/`, `https://whois.vnnic.vn/` | Tra cứu tên miền `.vn` và ASN/IP phân bổ tại Việt Nam. |
| **Học thuật & Thư viện** | Thư viện Quốc gia / Vietnam Journals OnLine | `https://nlv.gov.vn/`, `https://vjol.info.vn/` | Tài liệu thư mục quốc gia và tạp chí khoa học Việt Nam. |
| **Thuế, Hải quan, Ngân hàng** | Cục Thuế / Hải quan / NHNN | `https://tracuunnt.gdt.gov.vn/tcnnt/mstdn.jsp`, `https://www.customs.gov.vn/`, `https://www.sbv.gov.vn/` | Tra cứu tình trạng MST, xuất nhập khẩu và tổ chức tín dụng cấp phép. |
| **Thương mại điện tử & Tin giả** | Cục TMĐT / VAFC | `https://online.gov.vn/`, `https://tingia.gov.vn/` | Kiểm tra website đã đăng ký Bộ Công Thương và bác bỏ tin giả. |

> **Lưu ý kiểm chứng:** Luôn lưu URL sạch, ngày truy cập (`observed_at`), ngày ban hành văn bản (`published_at`), và bản chụp SingleFile/PDF kèm SHA-256 khi trích dẫn dữ liệu nhà nước Việt Nam.
