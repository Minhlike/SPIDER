---
name: corporate-research
description: "Nghiên cứu pháp nhân, công bố tài chính, thương mại quốc tế và quan hệ sở hữu công khai."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["vn_dang_ky_kinh_doanh", "vn_hose", "vn_hnx", "opencorporates", "open_ownership", "sec_edgar", "gleif_lei", "world_bank_data"]
---

# corporate-research

## Trigger
Khi thẩm định doanh nghiệp trong nước hoặc xuyên biên giới từ hồ sơ công khai.

## Inputs / Outputs
Input: Tên pháp nhân, MST, LEI, CIK, Ticker | Output: Hồ sơ pháp nhân, hồ sơ tài chính và điểm chưa xác minh

## Procedure
1. Disambiguate pháp nhân bằng mã đăng ký/MST/LEI và quốc gia đăng ký (jurisdiction).
2. Thu thập công bố chính thức (HOSE/HNX/SEC EDGAR) và sở hữu công khai (Open Ownership).
3. Tách biệt dữ liệu xác thực chính thức với chỉ mục thứ cấp.

## Tool IDs
- `vn_dang_ky_kinh_doanh`
- `vn_hose`
- `vn_hnx`
- `opencorporates`
- `open_ownership`
- `sec_edgar`
- `gleif_lei`
- `world_bank_data`

## Policy & Safety
Trùng tên công ty hoặc tên người đại diện không đồng nghĩa cùng một thực thể nếu thiếu mã định danh.

## Limitations
Một số registry nước ngoài yêu cầu tài khoản đăng nhập.

## Validation & Fallback
- **Validation:** Mọi quan hệ sở hữu phải gắn nguồn hồ sơ công bố cụ thể.
- **Fallback:** Gắn nhãn PARTIAL nếu thiếu dữ liệu chủ sở hữu hưởng lợi công khai.
