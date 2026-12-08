---
name: tool-selection
description: "Chọn công cụ đúng thứ tự ưu tiên từ config/tool_registry.json dựa trên mục tiêu, chi phí và mức độ riêng tư."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["spider_workstation_dashboard", "bellingcat_toolkit", "spider_native_dns"]
---

# tool-selection

## Trigger
Khi cần chọn chuỗi công cụ cho một loại đầu vào hoặc mục tiêu nghiệp vụ.

## Inputs / Outputs
Input: Mục tiêu nghiệp vụ, loại đầu vào | Output: Danh sách tool_id theo thứ tự kèm fallback

## Procedure
1. Đọc config/tool_registry.json (Single Source of Truth).
2. Ưu tiên: Official API -> Local Script -> Trusted MCP -> Agent Browser -> Human Fallback.
3. Kiểm tra external_upload và approval_required trước khi đề xuất.

## Tool IDs
- `spider_workstation_dashboard`
- `bellingcat_toolkit`
- `spider_native_dns`

## Policy & Safety
Deny-by-default cho mọi công cụ lập hồ sơ cá nhân.

## Limitations
Không nạp toàn bộ 188 công cụ vào context LLM; lọc theo category/input_type.

## Validation & Fallback
- **Validation:** Đảm bảo mọi tool_id trả về đều tồn tại trong tool_registry.json.
- **Fallback:** Sử dụng fallback_ids khi công cụ chính gặp 403/CAPTCHA/timeout.
