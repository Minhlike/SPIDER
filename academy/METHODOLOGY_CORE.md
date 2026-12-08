# Giáo trình Phương pháp luận OSINT — SPIDER Academy (L2)

> Tài liệu chuẩn hóa 23 chuyên đề tư duy, nghiệp vụ truyền thống, điều tra cùng AI, dữ liệu Việt Nam và bảo toàn chứng cứ. Mỗi chuyên đề gồm: Định nghĩa, Mục đích, Quy trình, Ví dụ, Lỗi thường gặp, Bài thực hành và Nguồn tham khảo.

---

## 1. Intelligence Cycle (Chu trình tình báo)
- **Định nghĩa:** Quy trình khép kín gồm 5–6 bước: Direction (Xác định yêu cầu) → Collection (Thu thập) → Processing (Xử lý) → Analysis (Phân tích) → Dissemination (Báo cáo) → Feedback (Phản hồi).
- **Mục đích:** Tránh thu thập lan man không mục tiêu, đảm bảo mỗi hành động trả lời một câu hỏi điều tra cụ thể.
- **Quy trình:** (1) Chốt câu hỏi nghiên cứu & phạm vi pháp lý; (2) Chọn nguồn hợp pháp; (3) Chuẩn hóa & lưu bằng chứng thô; (4) Đối chiếu chéo; (5) Viết báo cáo có độ tin cậy; (6) Bổ sung khoảng trống (gaps).
- **Ví dụ:** Xác minh một công ty thắng thầu công tại Việt Nam bắt đầu từ câu hỏi tư cách pháp nhân (ĐKKD) → gói thầu (`muasamcong.mof.gov.vn`) → công bố tài chính (`hsx.vn`/`hnx.vn`).
- **Lỗi thường gặp:** Nhảy thẳng vào mở hàng chục công cụ khi chưa chốt câu hỏi và scope.
- **Bài thực hành:** Lập Intelligence Cycle 1 trang cho câu hỏi xác minh tính xác thực một thông cáo báo chí giả mạo.
- **Nguồn:** i-intelligence OSINT Handbook; Exposing the Invisible: The Kit.

## 2. Investigation Planning (Lập kế hoạch điều tra)
- **Định nghĩa:** Bản thiết kế trước khi thu thập gồm mục tiêu, giả thuyết ban đầu, câu hỏi phụ, tiêu chí dừng, ngân sách và ranh giới OPSEC/pháp lý.
- **Mục đích:** Tối ưu thời gian, ngân sách API và giữ kỷ luật chứng cứ.
- **Quy trình:** Điền `academy/templates/scope.md` → `investigation_plan.md` → chọn công cụ tối thiểu theo Tool Selector → chốt điều kiện dừng (`EXHAUSTED` / `PARTIAL`).
- **Ví dụ:** Quy định trước giới hạn tối đa 3 nguồn độc lập và không chạm hệ thống không được cấp phép.
- **Lỗi thường gặp:** Bỏ qua điều kiện dừng khiến cuộc điều tra kéo dài vô tận (rabbit hole).
- **Bài thực hành:** Lập kế hoạch cho bài tập Bellingcat Challenge 01 trước khi mở bất kỳ tab trình duyệt nào.
- **Nguồn:** GIJN Resource Center; SPIDER Master Plan.

## 3. Information Gain (Giá trị thông tin gia tăng)
- **Định nghĩa:** Mức độ giảm độ bất định mà một hành động hoặc nguồn mới mang lại so với tri thức hiện có.
- **Mục đích:** Ưu tiên thao tác tạo bằng chứng mới thay vì lặp lại các nguồn sao chép lẫn nhau (mirror).
- **Quy trình:** Đánh giá tri thức đã có → ước lượng chi phí/rủi ro nguồn tiếp theo → chọn nguồn độc lập nhất với chi phí thấp nhất.
- **Ví dụ:** Hai bài báo chép lại cùng một thông cáo từ TTXVN chỉ tính 1 nguồn gốc, không tăng Information Gain.
- **Lỗi thường gặp:** Đếm số lượng link trùng nội dung làm bằng chứng độc lập.
- **Bài thực hành:** So sánh Information Gain giữa tra cứu Google thông thường và `crt.sh` + `RDAP` khi điều tra domain công khai.
- **Nguồn:** SPIDER Investigation Engine (`useful_evidence_per_request`).

## 4. Critical Thinking (Tư duy phản biện)
- **Định nghĩa:** Đánh giá có hệ thống nguồn gốc, động cơ, bằng chứng và logic suy luận trước khi tin một thông tin.
- **Mục đích:** Ngăn ngừa ngụy biện, tin giả, thao túng hình ảnh và ảo giác AI.
- **Quy trình:** Đặt 5 câu hỏi: Ai tạo? Động cơ gì? Bằng chứng gốc ở đâu? Có thể giải thích khác không? Điều gì sẽ bác bỏ kết luận này?
- **Ví dụ:** Ảnh lũ lụt lan truyền kèm chú thích ngày hôm nay nhưng góc bóng nắng và biển số xe cho thấy ở quốc gia khác.
- **Lỗi thường gặp:** Tin vào ảnh chụp màn hình bài đăng mạng xã hội mà không kiểm tra bài gốc hoặc bản lưu.
- **Bài thực hành:** Chọn 1 tin đồn đã được AFP Fact Check kiểm chứng và tự tìm 3 câu hỏi phản biện trước khi đọc kết luận của AFP.
- **Nguồn:** Verification Handbook (EJC).

## 5. Horizontal / Vertical Digging (Đào ngang & Đào sâu)
- **Định nghĩa:** *Horizontal digging* mở rộng sang các nguồn/thực thể liên quan cùng tầng; *Vertical digging* đi sâu truy ngược nguồn gốc của một manh mối duy nhất.
- **Mục đích:** Cân bằng giữa độ rộng bối cảnh và độ sâu xác thực gốc.
- **Quy trình:** Đào ngang để lập bản đồ nguồn → chọn manh mối giá trị nhất → đào sâu tới văn bản/tài liệu gốc → quay lại đào ngang nếu cần đối chứng.
- **Ví dụ:** Từ tên miền (`example.vn`) đào sâu vào RDAP + bản ghi DNS + chứng chỉ CT, rồi đào ngang sang ASN và các tên miền cùng công bố chính thức bởi tổ chức.
- **Lỗi thường gặp:** Đào ngang vô hạn qua hàng trăm kết quả tìm kiếm không kiểm chứng.
- **Bài thực hành:** Thực hành 2 bước đào sâu và 2 bước đào ngang trên một doanh nghiệp niêm yết tại `hsx.vn`.
- **Nguồn:** Digital Digging (Henk van Ess); Bellingcat Guides.

## 6. Lateral Reading (Đọc ngang kiểm chứng nguồn)
- **Định nghĩa:** Kỹ thuật mở tab mới để kiểm tra uy tín của chính trang web/tác giả đang đọc thay vì chỉ đọc từ trên xuống dưới trên trang đó.
- **Mục đích:** Phát hiện trang giả mạo cơ quan nhà nước, báo chí không phép hoặc nguồn thiên lệch.
- **Quy trình:** Dừng đọc nội dung chi tiết → mở tab mới tra tên tổ chức/tên miền qua VNNIC/WHOIS, Google News, `bvhttdl.gov.vn`/`chinhphu.vn` → đánh giá độ tin cậy trước khi đọc tiếp.
- **Ví dụ:** Trang có giao diện giống cổng dịch vụ công nhưng tên miền `.info`/`.xyz` lạ và không có trong danh mục chính thức.
- **Lỗi thường gặp:** Đánh giá độ tin cậy dựa trên giao diện đẹp hoặc trang "Giới thiệu" tự viết.
- **Bài thực hành:** Kiểm tra 3 website tin tức lạ bằng Lateral Reading trong 3 phút mỗi trang.
- **Nguồn:** Stanford History Education Group; Verification Handbook.

## 7. Source Triangulation (Tam giác hóa nguồn)
- **Định nghĩa:** Xác nhận một sự kiện/dữ kiện bằng tối thiểu 2–3 nguồn **độc lập thực sự** thuộc các phương thức hoặc hệ sinh thái khác nhau.
- **Mục đích:** Loại bỏ sai số của một nguồn đơn lẻ hoặc lỗi cảm biến/crawler.
- **Quy trình:** Tách chuỗi dẫn nguồn (Ai chép của ai?) → chọn nguồn khác loại (vd: ảnh vệ tinh + văn bản công bố + dữ liệu AIS/ADS-B) → ghi nhận cả điểm khớp và điểm mâu thuẫn.
- **Ví dụ:** Xác minh sự cố cháy kho bãi bằng: thông cáo cơ quan PCCC + ảnh vệ tinh NASA FIRMS/Sentinel-2 + video đã định vị vị trí/thời gian.
- **Lỗi thường gặp:** Coi 3 bài báo cùng dẫn lại 1 tweet là "3 nguồn độc lập".
- **Bài thực hành:** Tam giác hóa 1 sự kiện thiên tai/hỏa hoạn công khai bằng 3 loại nguồn khác nhau.
- **Nguồn:** Berkeley Protocol; Bellingcat Resources.

## 8. Analysis of Competing Hypotheses (ACH)
- **Định nghĩa:** Phương pháp ma trận liệt kê tất cả giả thuyết hợp lý (H1, H2, H3...) và đối chiếu từng bằng chứng để **tìm bằng chứng bác bỏ** thay vì chỉ tìm bằng chứng ủng hộ.
- **Mục đích:** Giảm thiên kiến xác nhận trong điều tra phức tạp.
- **Quy trình:** Liệt kê giả thuyết → liệt kê bằng chứng/thiếu hụt → chấm nhất quán (`C`) hoặc mâu thuẫn (`I`) → giả thuyết nào ít bị bác bỏ nhất là mạnh nhất (luôn giữ `UNKNOWN` nếu bằng chứng yếu).
- **Ví dụ:** Ảnh một tàu hàng cập cảng: H1 (đúng ngày X), H2 (chụp năm trước), H3 (cảng khác) → kiểm tra bóng nắng và dữ liệu AIS để loại trừ.
- **Lỗi thường gặp:** Chỉ đưa vào ma trận một giả thuyết duy nhất mình thích.
- **Bài thực hành:** Điền `academy/templates/hypotheses_ach.md` cho 1 bài tập Sofia Santos OSINT Exercises.
- **Nguồn:** Richards J. Heuer Jr., *Psychology of Intelligence Analysis*; Berkeley Protocol.

## 9. Confirmation Bias (Thiên kiến xác nhận)
- **Định nghĩa:** Xu hướng tự nhiên tìm kiếm, diễn giải và ghi nhớ thông tin ủng hộ nhận định có sẵn, bỏ qua bằng chứng trái ngược.
- **Mục đích:** Chủ động dựng rào chắn nhận thức (cognitive forcing) khi phân tích.
- **Quy trình:** Viết trước câu hỏi phản chứng; tách riêng **quan sát thô (OBSERVATION)** khỏi **diễn giải (HYPOTHESIS)**; mời người/tiêu chí độc lập rà soát.
- **Ví dụ:** Thấy 2 tài khoản trùng tên người dùng liền kết luận "chắc chắn cùng 1 người" mà bỏ qua khác biệt múi giờ/ngôn ngữ.
- **Lỗi thường gặp:** Đặt từ khóa tìm kiếm mang tính dẫn dắt kết luận.
- **Bài thực hành:** Rà lại một kết luận cũ của bản thân và tìm ít nhất 2 lý do có thể làm kết luận đó sai.
- **Nguồn:** Bucinca et al. (CHI 2021); SPIDER Master Plan.

## 10. Source Reliability (Đánh giá độ tin cậy nguồn — Admiralty System)
- **Định nghĩa:** Phân loại tách bạch **Độ tin cậy của nguồn (A–F)** và **Độ xác thực của thông tin (1–6)**.
- **Mục đích:** Nguồn uy tín vẫn có thể đưa tin nhầm; nguồn ít tên tuổi đôi khi có ảnh gốc thật nếu được kiểm chứng kỹ.
- **Quy trình:** Đánh giá tiền sử nguồn, khả năng tiếp cận trực tiếp hiện trường, tính minh bạch phương pháp và đối chứng thông tin riêng biệt.
- **Ví dụ:** Văn bản PDF trên `vbpl.vn` là A1 (nguồn gốc chính thức, xác thực); ảnh ẩn danh trên diễn đàn là F3 (chưa rõ nguồn, cần kiểm chứng độc lập).
- **Lỗi thường gặp:** Đánh đồng uy tín của nền tảng mạng xã hội với tính xác thực của bài đăng trên đó.
- **Bài thực hành:** Gán nhãn Admiralty (A1–F6) cho 5 nguồn khác nhau trong cùng một chủ đề nghiên cứu.
- **Nguồn:** NATO AJP-2.1 / Berkeley Protocol.

## 11. Evidence Matrix (Ma trận bằng chứng)
- **Định nghĩa:** Bảng cấu trúc ánh xạ từng phát biểu (`Claim`) tới các bản ghi vật chứng (`Evidence ID`), URL gốc, SHA-256, nguồn độc lập và trạng thái kiểm chứng.
- **Mục đích:** Đảm bảo không có khẳng định nào trong báo cáo đứng "mồ côi" thiếu chứng cứ.
- **Quy trình:** Dùng `academy/templates/evidence_matrix.csv` → gắn mỗi Claim ít nhất 1 bằng chứng trực tiếp → đánh dấu `CONFLICT` nếu có mâu thuẫn chưa giải quyết.
- **Ví dụ:** Bảng liên kết Claim "Doanh nghiệp X thay đổi người đại diện ngày DD/MM/YYYY" tới bản chụp `dangkykinhdoanh.gov.vn` + `hsx.vn`.
- **Lỗi thường gặp:** Lưu link URL mà không lưu timestamp và bản chụp/hash khi trang gốc bị sửa sau đó.
- **Bài thực hành:** Tạo Evidence Matrix 5 dòng từ 1 bài điều tra công khai của Bellingcat.
- **Nguồn:** SPIDER Data Model; Berkeley Protocol.

## 12. Provenance & Chain of Custody (Nguồn gốc & Chuỗi lưu giữ)
- **Định nghĩa:** Ghi chép đầy đủ ai thu thập, từ URL/API nào, lúc nào (UTC), bằng công cụ/phiên bản nào, mã băm SHA-256 gốc và mọi bước biến đổi về sau.
- **Mục đích:** Chứng minh vật chứng không bị chỉnh sửa từ lúc thu thập đến khi xuất báo cáo.
- **Quy trình:** Thu thập bản gốc (SingleFile/ArchiveWeb.page/raw JSON) → tính SHA-256 ngay lập tức → lưu bất biến vào `D:\SPIDER_LOCAL\evidence` → chỉ thao tác phân tích trên bản sao.
- **Ví dụ:** SPIDER lưu `data/runs/<run_id>/<artifact_id>.raw` kèm SHA-256 và không bao giờ ghi đè.
- **Lỗi thường gặp:** Mở ảnh gốc rồi lưu đè lại bằng trình sửa ảnh làm mất EXIF và đổi hash gốc.
- **Bài thực hành:** Lưu 1 trang công khai bằng SingleFile, tính SHA-256 bằng PowerShell `Get-FileHash` và ghi vào Evidence Matrix.
- **Nguồn:** Berkeley Protocol; `docs/PROVENANCE.md`.

## 13. Timeline Reconstruction (Tái dựng dòng thời gian)
- **Định nghĩa:** Sắp xếp mọi sự kiện theo trục thời gian chuẩn hóa (UTC và giờ địa phương), phân biệt thời điểm sự kiện xảy ra (`occurred_at`), thời điểm đăng (`published_at`) và thời điểm thu thập (`observed_at`).
- **Mục đích:** Phát hiện mâu thuẫn nhân-quả và nội dung đăng lại từ quá khứ.
- **Quy trình:** Điền `academy/templates/timeline.csv` → chuẩn hóa múi giờ → đối chiếu mốc thời gian bằng TinEye, Wayback, bóng nắng và metadata.
- **Ví dụ:** Bài đăng xuất hiện lúc 08:00 UTC+7 nhưng thời tiết và lịch bóng nắng trên ảnh khớp 15:00 ngày hôm trước.
- **Lỗi thường gặp:** Trộn lẫn múi giờ máy chủ (UTC) với giờ địa phương Việt Nam (UTC+7).
- **Bài thực hành:** Lập timeline 6 mốc cho một thông báo thu hồi/sửa đổi văn bản bằng Wayback Machine.
- **Nguồn:** Bellingcat Resources; Chronolocation guides.

## 14. Confidence Assessment (Đánh giá mức độ tin cậy)
- **Định nghĩa:** Diễn đạt mức chắc chắn của kết luận theo thang chuẩn có tiêu chí (`STRONG / MODERATE / WEAK / CONFLICTED / INSUFFICIENT` hoặc `HIGH / MODERATE / LOW`), kèm lý do rõ ràng.
- **Mục đích:** Trung thực về khoảng trống dữ liệu, không thổi phồng giả thuyết thành sự thật.
- **Quy trình:** Kiểm tra số nguồn độc lập, độ trực tiếp của bằng chứng, mức độ khớp và các mâu thuẫn chưa giải quyết → viết câu khẳng định tương ứng.
- **Ví dụ:** Không viết "Chắc chắn 100%" mà viết "Mức tin cậy MODERATE dựa trên 2 nguồn độc lập; còn thiếu xác nhận thời điểm gốc".
- **Lỗi thường gặp:** Gán phần trăm tùy ý (vd "92% chắc chắn") không có cơ sở hiệu chuẩn.
- **Bài thực hành:** Chuyển 3 câu kết luận khẳng định quá mức thành 3 câu chuẩn mức tin cậy SPIDER.
- **Nguồn:** ICD 203 Analytic Standards; SPIDER Master Plan §4.4.

## 15. OPSEC, Privacy, Ethics (An toàn tác nghiệp, Riêng tư & Đạo đức)
- **Định nghĩa:** Tập hợp biện pháp bảo vệ người nghiên cứu khỏi rò rỉ dấu vết và bảo vệ người vô tội khỏi xâm phạm đời tư, doxxing hoặc thu thập trái pháp luật.
- **Mục đích:** Tác nghiệp an toàn, tuân thủ pháp luật Việt Nam (Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Luật An ninh mạng) và nguyên tắc đạo đức.
- **Quy trình:** Tách profile Chrome OSINT (`D:\SPIDER_LOCAL\browser\human`) khỏi trình duyệt cá nhân; tắt sync/location/camera/mic; dùng uBlock Origin Lite; không gửi PII lên công cụ công khai (FotoForensics, Wayback Save, ChatGPT).
- **Ví dụ:** Kiểm tra hash file trên VirusTotal thay vì tải tài liệu nội bộ lên công cụ cloud.
- **Lỗi thường gặp:** Đăng nhập tài khoản Google cá nhân trong Chrome điều tra hoặc tải ảnh chứa thông tin nhạy cảm lên web kiểm tra EXIF.
- **Bài thực hành:** Rà soát 8 mục kiểm tra OPSEC trình duyệt trước mỗi phiên điều tra.
- **Nguồn:** Exposing the Invisible; Luật BVDLCN 91/2025/QH15.

## 16. Human-in-the-loop AI (AI dưới sự kiểm soát của con người)
- **Định nghĩa:** Mô hình phối hợp trong đó AI hỗ trợ cấu trúc hóa câu hỏi, dịch thuật, tổng hợp, còn con người nắm quyền phê duyệt scope, xác minh nguồn gốc và quyết định cuối cùng.
- **Mục đích:** Kết hợp tốc độ xử lý của AI với trách nhiệm pháp lý và tư duy phản biện của điều tra viên.
- **Quy trình:** AI đề xuất kế hoạch/từ khóa → con người duyệt gate → công cụ thu thập xác thực → AI tóm tắt có trích dẫn → con người kiểm tra từng trích dẫn trước khi ký báo cáo.
- **Ví dụ:** Dùng NotebookLM tóm tắt văn bản pháp luật nhưng tự mở `vbpl.vn` đối chiếu đúng điều khoản trước khi trích.
- **Lỗi thường gặp:** Giao toàn bộ quyền thu thập và kết luận cho AI mà không kiểm tra đầu vào/đầu ra.
- **Bài thực hành:** Thực hành quy trình Human-in-the-loop để tóm tắt và đối chiếu 1 nghị định trên `vbpl.vn`.
- **Nguồn:** Bucinca et al. (CHI 2021); SPIDER Agent Architecture.

## 17. AI Hallucination Audit (Kiểm toán ảo giác AI)
- **Định nghĩa:** Quy trình kiểm tra từng phát biểu, số hiệu, ngày tháng, URL và trích dẫn do LLM sinh ra đối chiếu với nguồn gốc thực.
- **Mục đích:** Loại bỏ hoàn toàn URL bịa, số văn bản bịa hoặc suy diễn vượt quá chứng cứ trong báo cáo.
- **Quy trình:** Tách từng phát biểu nguyên tử (atomic claim) → mở URL/tài liệu gốc kiểm tra sự tồn tại và ngữ cảnh → gắn trạng thái `VERIFIED` / `HALLUCINATED` / `UNSUPPORTED`.
- **Ví dụ:** LLM trích dẫn "Điều 15 Nghị định X" nhưng văn bản gốc chỉ có 12 điều hoặc quy định nội dung khác.
- **Lỗi thường gặp:** Tin vào văn phong tự tin, mạch lạc của AI khi nó trả lời về văn bản luật hoặc số liệu tài chính.
- **Bài thực hành:** Yêu cầu AI tóm tắt 1 sự kiện phức tạp rồi kiểm toán toàn bộ 100% URL và số liệu nó đưa ra.
- **Nguồn:** OpenAI Search & Citations Docs; Gemini Grounding Docs.

## 18. Google Search Operators (Toán tử tìm kiếm nâng cao)
- **Định nghĩa:** Các cú pháp đặc biệt (`"cụm từ chính xác"`, `site:`, `filetype:`, `intitle:`, `inurl:`, `-loại_trừ`, `before:`, `after:`) thu hẹp tập kết quả trên công cụ tìm kiếm.
- **Mục đích:** Tìm đúng tài liệu PDF công khai, văn bản lưu trữ và thông cáo chính thức nhanh gấp nhiều lần tìm tự nhiên.
- **Quy trình:** Xác định nguồn đích (`site:gov.vn`, `site:hsx.vn`) → định dạng (`filetype:pdf`) → từ khóa chính xác → lọc nhiễu (`-quangcao`) → kiểm tra chéo trên Bing/DuckDuckGo.
- **Ví dụ:** `site:vbpl.vn "bảo vệ dữ liệu cá nhân" filetype:pdf` hoặc `site:muasamcong.mof.gov.vn "tên gói thầu"`.
- **Lỗi thường gặp:** Dùng quá nhiều toán tử cùng lúc khiến máy tìm kiếm bỏ qua hoặc trả 0 kết quả; quên đối chứng trên trang đích.
- **Bài thực hành:** Tìm 3 báo cáo tài chính/công bố thông tin PDF công khai của doanh nghiệp Việt Nam bằng `site:` + `filetype:pdf`.
- **Nguồn:** Google Search Help; Digital Digging.

## 19. Pháp chứng ảnh / video (Image & Video Forensics)
- **Định nghĩa:** Tập hợp kỹ thuật xác minh tính nguyên vẹn, nguồn gốc và bối cảnh của ảnh/video thông qua tìm kiếm ngược, metadata (EXIF/C2PA), tách keyframe và phân tích dấu vết chỉnh sửa.
- **Mục đích:** Phát hiện ảnh/clip cũ đăng lại sai bối cảnh, cắt ghép hoặc sản phẩm tổng hợp AI.
- **Quy trình:** Kiểm tra tìm kiếm ngược đa công cụ (Google Lens, TinEye, Yandex) → tách keyframe nếu là video (InVID-WeVerify) → đọc EXIF/C2PA (`verify.contentauthenticity.org`) → kiểm tra ELA/Clone cục bộ trên `Forensically` nếu nghi ngờ chỉnh sửa.
- **Ví dụ:** Tách 5 keyframe từ một video lan truyền bằng InVID rồi tìm ngược trên Yandex/Google Lens để tìm clip gốc đăng từ 3 năm trước.
- **Lỗi thường gặp:** Kết luận ảnh giả chỉ vì ảnh thiếu EXIF (mọi mạng xã hội đều tự xóa EXIF khi tải lên) hoặc vì màu ELA sáng ở vùng cạnh tương phản cao.
- **Bài thực hành:** Xác minh nguồn gốc 2 ảnh và 1 video trong kho bài tập Bellingcat / Sofia Santos.
- **Nguồn:** InVID-WeVerify; Verification Handbook; C2PA Spec.

## 20. Geolocation & Chronolocation (Định vị không gian & thời gian)
- **Định nghĩa:** *Geolocation* xác định vị trí địa lý nơi ảnh/video được ghi hình; *Chronolocation* xác định khoảng ngày/giờ ghi hình dựa trên manh mối vật lý.
- **Mục đích:** Gắn nội dung đa phương tiện vào tọa độ và mốc thời gian kiểm chứng được.
- **Quy trình:** Liệt kê mọi chi tiết tĩnh (biển hiệu, ngôn ngữ, kiến trúc, cột điện, đường chân trời, hướng đường) → thu hẹp vùng qua GeoHints/OSM/Bellingcat OSM Search → đối chiếu Street View/Google Earth/Copernicus → đo hướng và tỷ lệ bóng nắng qua SunCalc/ShadeMap + thời tiết lịch sử trên Timeanddate.
- **Ví dụ:** Đo bóng cột đèn lệch 45 độ so với hướng Bắc và dài bằng 0.8 chiều cao cột → tra SunCalc để khoanh vùng giờ chụp chính xác trong ngày.
- **Lỗi thường gặp:** Đo bóng trên bề mặt dốc như mặt phẳng ngang hoặc nhầm giờ mùa hè (DST)/múi giờ.
- **Bài thực hành:** Hoàn thành 3 bài tập Geolocation & Chronolocation của Sofia Santos và ghi tọa độ + sai số ước lượng.
- **Nguồn:** Bellingcat Geolocation Guides; GeoHints; SunCalc.

## 21. Historical Research (Nghiên cứu dữ liệu lịch sử & Web Archives)
- **Định nghĩa:** Truy vết sự thay đổi của trang web, hình ảnh vệ tinh, bản đồ và tài liệu qua thời gian bằng các kho lưu trữ độc lập.
- **Mục đích:** Khôi phục nội dung đã bị xóa/chỉnh sửa âm thầm và kiểm chứng trạng thái thực địa quá khứ.
- **Quy trình:** Kiểm tra Wayback Machine → kiểm tra thêm Arquivo.pt / Archive.today / Common Crawl → đối chiếu ảnh vệ tinh lịch sử (Google Earth Pro / Copernicus / Landsat) → lưu bằng chứng hiện tại bằng ArchiveWeb.page/SingleFile.
- **Ví dụ:** So sánh ảnh vệ tinh Sentinel-2 trước và sau thời điểm công bố hoàn thành công trình hạ tầng.
- **Lỗi thường gặp:** Thấy Wayback không có bản chụp rồi kết luận trang web chưa từng tồn tại (`NO_ARCHIVED_OBSERVATION != NEVER_EXISTED`).
- **Bài thực hành:** Tìm sự thay đổi nội dung một trang thông cáo công khai qua 3 mốc năm trên Wayback Machine.
- **Nguồn:** Internet Archive Docs; Webrecorder Docs.

## 22. Vietnam Public Data Research (Nghiên cứu dữ liệu công khai Việt Nam)
- **Định nghĩa:** Khai thác có hệ thống các cổng thông tin nhà nước, cơ quan đăng ký, đấu thầu, chứng khoán, pháp luật và học thuật chính thống tại Việt Nam.
- **Mục đích:** Phục vụ nghiên cứu kinh tế, pháp lý, kiểm chứng tin tức và minh bạch thông tin đúng pháp luật Việt Nam.
- **Quy trình:** Luôn kiểm tra tên miền & cơ quan chủ quản hiện hành (vd: đấu thầu `muasamcong.mof.gov.vn`, thống kê `nso.gov.vn`, KH&CN `mst.gov.vn`, báo chí `bvhttdl.gov.vn`) → đối chiếu chéo pháp nhân (`dangkykinhdoanh.gov.vn` + `tracuunnt.gdt.gov.vn` + `hsx.vn`/`hnx.vn`) → đối chiếu văn bản hiệu lực trên `vbpl.vn` & `congbao.chinhphu.vn`.
- **Ví dụ:** Xác minh một công ty niêm yết thắng gói thầu công bằng cách đối chiếu tên pháp nhân, mã số thuế, thông báo trúng thầu và công bố thông tin trên sàn chứng khoán.
- **Lỗi thường gặp:** Dùng các trang tổng hợp mã số thuế bên thứ ba không rõ nguồn mà không đối chứng cổng chính thức `.gov.vn`; không kiểm tra văn bản sửa đổi/thay thế.
- **Bài thực hành:** Thực hiện 1 hồ sơ xác minh đầy đủ thông tin công khai của 1 doanh nghiệp niêm yết trên HOSE/HNX bằng các cổng Việt Nam chính thống.
- **Nguồn:** `academy/VIETNAM_PUBLIC_DATA_AND_LAW.md`.

## 23. Evidence-based Reporting (Viết báo cáo dựa trên bằng chứng)
- **Định nghĩa:** Trình bày kết quả điều tra rõ ràng, tách bạch sự kiện quan sát (`OBSERVATION`), suy luận dẫn xuất (`DERIVED_FACT`), giả thuyết (`HYPOTHESIS`) và phần chưa rõ (`UNKNOWN`).
- **Mục đích:** Giúp người ra quyết định hiểu chính xác mức độ chắc chắn và có thể kiểm tra lại toàn bộ chuỗi chứng cứ.
- **Quy trình:** Dùng `academy/templates/report_template.md` → tóm tắt điều hành → phạm vi & phương pháp → phát hiện kèm Evidence ID → phân tích mâu thuẫn & giả thuyết loại trừ → khoảng trống & khuyến nghị.
- **Ví dụ:** Báo cáo SPIDER luôn ghi rõ trạng thái `PARTIAL` nếu một nguồn bị CAPTCHA hoặc 403 chặn truy cập, tuyệt đối không biến thành kết luận phủ định.
- **Lỗi thường gặp:** Viết trơn tru như AI nhưng thiếu trích nguồn, thiếu ngày thu thập hoặc che giấu sự bất định.
- **Bài thực hành:** Hoàn thiện 1 báo cáo điều tra mẫu hoàn chỉnh (dùng dữ liệu fixture/công khai) kèm Evidence Matrix và Timeline.
- **Nguồn:** `docs/REPORT_LANGUAGE_VI.md`; Berkeley Protocol.
