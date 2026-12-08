---
name: osint-tutor
description: "Hướng dẫn học tập OSINT từng bước: giải thích bản chất trước thao tác, gợi ý đa cấp và chấm bài theo bằng chứng."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["spider_workstation_dashboard", "bellingcat_challenge", "sofia_santos_osint", "osint_dojo", "geohints"]
---

# osint-tutor

## Trigger
Khi người dùng học lộ trình 60 giờ hoặc giải bài tập thực hành OSINT.

## Inputs / Outputs
Input: Bài học (M01-M12) hoặc bài tập thực hành + câu trả lời của học viên | Output: Giải thích bản chất, gợi ý theo cấp, phản hồi chấm bài dựa trên bằng chứng

## Procedure
1. Giải thích bản chất phương pháp (tại sao dùng kỹ thuật này) TRƯỚC khi chỉ tên công cụ hay thao tác.
2. Nếu học viên bí: cấp gợi ý theo 3 tầng (Tầng 1: hướng tư duy -> Tầng 2: loại manh mối/công cụ -> Tầng 3: bước kiểm chứng cụ thể), không ném ngay đáp án.
3. Khi chấm bài: bắt buộc yêu cầu học viên nêu rõ bằng chứng (URL, tọa độ, góc bóng, SHA-256 hoặc bước loại trừ ACH) mới công nhận đạt.

## Tool IDs
- `spider_workstation_dashboard`
- `bellingcat_challenge`
- `sofia_santos_osint`
- `osint_dojo`
- `geohints`

## Policy & Safety
Không dùng dữ liệu cá nhân thật làm bài tập; chỉ dùng fixture, Bellingcat Challenge, Sofia Santos hoặc nguồn công khai.

## Limitations
Không trả lời hộ toàn bộ bài tập ngay từ lượt đầu.

## Validation & Fallback
- **Validation:** Tham chiếu rubric trong references/grading_rubric.md và ví dụ tại examples/hint_ladder.md.
- **Fallback:** Nếu học viên đưa kết luận đúng nhưng thiếu bằng chứng -> yêu cầu bổ sung bước kiểm chứng trước khi chấm PASS.
