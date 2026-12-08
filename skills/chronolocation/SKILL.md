---
name: chronolocation
description: "Xác định khoảng ngày/giờ ghi hình thông qua góc mặt trời, bóng đổ 3D, thời tiết lịch sử và dữ liệu vệ tinh."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["suncalc", "shademap", "shadowmap", "timeanddate", "nasa_worldview"]
---

# chronolocation

## Trigger
Khi đã có tọa độ tương đối và cần xác minh thời điểm chụp ảnh/video.

## Inputs / Outputs
Input: Tọa độ, ảnh có bóng nắng/thời tiết | Output: Khoảng thời gian hợp lệ (UTC & giờ địa phương)

## Procedure
1. Kiểm tra múi giờ và DST trên Timeanddate.
2. Đo góc phương vị và tỷ lệ chiều dài bóng nắng của vật thẳng đứng trên mặt phẳng.
3. Đối chiếu trên SunCalc/ShadeMap và kiểm chứng thời tiết (mây/mưa) cùng ngày qua Timeanddate/NASA Worldview.

## Tool IDs
- `suncalc`
- `shademap`
- `shadowmap`
- `timeanddate`
- `nasa_worldview`

## Policy & Safety
Phải ghi rõ giả định mặt phẳng và sai số đo góc.

## Limitations
Bóng đo trên mặt dốc hoặc vào gần trưa xích đạo có độ bất định cao.

## Validation & Fallback
- **Validation:** Khoảng thời gian kết luận phải nhất quán với cả góc bóng lẫn thời tiết.
- **Fallback:** Thiếu bóng rõ hoặc mây che hoàn toàn -> kết luận mốc tối thiểu/tối đa rộng hơn hoặc UNKNOWN.
