---
name: ai-fact-checking
description: "Kiểm toán ảo giác AI (Hallucination Audit) và đối chiếu trích dẫn theo chuẩn Human-in-the-loop."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["notebooklm", "gemini_web", "chatgpt_web", "claude_web", "openai_grounding_docs"]
---

# ai-fact-checking

## Trigger
Khi tổng hợp tài liệu bằng AI hoặc kiểm tra đầu ra của một LLM.

## Inputs / Outputs
Input: Câu trả lời AI + tài liệu nguồn | Output: Bảng kiểm toán từng atomic claim (VERIFIED/HALLUCINATED)

## Procedure
1. Tách câu trả lời AI thành từng phát biểu nguyên tử (số hiệu, ngày, URL, trích dẫn).
2. Mở từng URL và văn bản gốc để kiểm tra sự tồn tại và đúng ngữ cảnh.
3. Loại bỏ hoàn toàn mọi trích dẫn không tìm thấy trong tài liệu gốc.

## Tool IDs
- `notebooklm`
- `gemini_web`
- `chatgpt_web`
- `claude_web`
- `openai_grounding_docs`

## Policy & Safety
Cấm dán PII hoặc hồ sơ điều tra nhạy cảm lên dịch vụ AI ngoài.

## Limitations
AI không bao giờ là nguồn bằng chứng gốc.

## Validation & Fallback
- **Validation:** 100% URL và điều khoản trong đầu ra cuối cùng phải có observation tương ứng.
- **Fallback:** Nếu AI không cung cấp nguồn kiểm chứng được -> gán INSUFFICIENT_EVIDENCE.
