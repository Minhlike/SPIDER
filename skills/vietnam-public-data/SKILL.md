---
name: vietnam-public-data
description: "Khai thác cổng dữ liệu công khai chính thức của Việt Nam (doanh nghiệp, đấu thầu, pháp luật, thống kê, VNNIC)."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["vn_dang_ky_kinh_doanh", "vn_mua_sam_cong", "vn_cuc_thong_ke", "vn_hose", "vn_hnx", "vn_vbpl", "vn_cong_bao", "vn_vnnic"]
---

# vietnam-public-data

## Trigger
Khi nghiên cứu pháp nhân, đấu thầu công, chứng khoán, pháp luật hoặc tên miền .vn tại Việt Nam.

## Inputs / Outputs
Input: Mã số thuế, tên doanh nghiệp, số hiệu văn bản, domain .vn | Output: Dữ liệu đối chứng từ cổng .gov.vn/.vn

## Procedure
1. Kiểm tra tên miền cơ quan hiện hành (muasamcong.mof.gov.vn, nso.gov.vn, mst.gov.vn, bvhttdl.gov.vn).
2. Đối chiếu pháp nhân qua dangkykinhdoanh.gov.vn + tracuunnt.gdt.gov.vn + HOSE/HNX nếu niêm yết.
3. Kiểm tra hiệu lực văn bản pháp luật trực tiếp trên vbpl.vn và Công báo Chính phủ.

## Tool IDs
- `vn_dang_ky_kinh_doanh`
- `vn_mua_sam_cong`
- `vn_cuc_thong_ke`
- `vn_hose`
- `vn_hnx`
- `vn_vbpl`
- `vn_cong_bao`
- `vn_vnnic`

## Policy & Safety
Tuân thủ Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15; không thu thập dữ liệu cá nhân trái phép.

## Limitations
Một số cổng nhà nước có CAPTCHA bắt buộc hoặc yêu cầu VNeID -> dùng human fallback.

## Validation & Fallback
- **Validation:** Mỗi phát biểu phải trích đúng số hiệu văn bản/MST và ngày truy cập.
- **Fallback:** Ghi HUMAN_REQUIRED nếu cổng chặn CAPTCHA.
