---
name: investigation-reporting
description: "Biên tập báo cáo điều tra dựa trên chứng cứ, rõ mức tin cậy, mâu thuẫn và khoảng trống dữ liệu."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["spider_evidence_store", "spider_mcp_stdio", "berkeley_protocol", "datawrapper", "zotero_org"]
---

# investigation-reporting

## Trigger
Khi hoàn tất thu thập/kiểm chứng và cần xuất báo cáo chuẩn mực cho người dùng.

## Inputs / Outputs
Input: evidence_matrix.csv, timeline.csv, hypotheses_ach.md | Output: Báo cáo theo report_template.md

## Procedure
1. Tóm tắt phát hiện theo thang tin cậy SPIDER (STRONG/MODERATE/WEAK/CONFLICTED/INSUFFICIENT).
2. Gắn Evidence ID cho mọi Claim; tách OBSERVATION khỏi HYPOTHESIS.
3. Trình bày trung thực mục UNKNOWN / BLOCKED và các giả thuyết đối lập.

## Tool IDs
- `spider_evidence_store`
- `spider_mcp_stdio`
- `berkeley_protocol`
- `datawrapper`
- `zotero_org`

## Policy & Safety
Cần phê duyệt của con người trước khi công bố báo cáo ra ngoài.

## Limitations
Không dùng ngôn ngữ khẳng định tuyệt đối khi bằng chứng mới ở mức ứng viên.

## Validation & Fallback
- **Validation:** Kiểm tra mọi liên kết chéo Claim ID <-> Evidence ID đều tồn tại.
- **Fallback:** Nếu thiếu bằng chứng then chốt -> phát hành báo cáo trạng thái PARTIAL/INSUFFICIENT_EVIDENCE.
