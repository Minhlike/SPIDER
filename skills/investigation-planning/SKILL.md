---
name: investigation-planning
description: "Lập kế hoạch điều tra OSINT theo Intelligence Cycle, chốt scope, giả thuyết ACH, ngân sách và điều kiện dừng."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["exposing_invisible_kit", "berkeley_protocol", "spider_workstation_dashboard"]
---

# investigation-planning

## Trigger
Khi bắt đầu một vụ án hoặc câu hỏi nghiên cứu mới.

## Inputs / Outputs
Input: Câu hỏi người dùng, mục tiêu sơ bộ | Output: scope.md, investigation_plan.md, hypotheses_ach.md

## Procedure
1. Kiểm tra phạm vi hợp pháp (Luật BVDLCN 91/2025/QH15 & workstation_policy.yaml).
2. Tách câu hỏi trung tâm thành câu hỏi phụ có thể kiểm chứng.
3. Chốt danh sách công cụ tối thiểu, ngân sách = 0, và stop conditions.

## Tool IDs
- `exposing_invisible_kit`
- `berkeley_protocol`
- `spider_workstation_dashboard`

## Policy & Safety
Chỉ lập kế hoạch; không chạy công cụ thu thập trước khi người dùng duyệt scope.

## Limitations
Không tự sinh giả thuyết ngoài dữ liệu công khai.

## Validation & Fallback
- **Validation:** Kiểm tra đủ 3 tệp scope/plan/ACH từ academy/templates/.
- **Fallback:** Nếu thiếu scope hợp pháp -> dừng và gắn nhãn BLOCKED_NEEDS_SCOPE.
