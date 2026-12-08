---
name: historical-research
description: "Nghiên cứu biến động thực địa và dữ liệu lịch sử qua ảnh vệ tinh đa thời gian và tư liệu lưu trữ."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["copernicus_browser", "sentinel_hub_eo", "usgs_earthexplorer", "nasa_firms", "wayback_machine"]
---

# historical-research

## Trigger
Khi cần kiểm chứng biến động hạ tầng, thiên tai, cháy nổ hoặc trạng thái quá khứ theo thời gian.

## Inputs / Outputs
Input: Khu vực (BBOX/tọa độ) hoặc thực thể + khoảng thời gian | Output: Chuỗi so sánh trước/sau kèm ngày chụp

## Procedure
1. Thu thập ảnh vệ tinh Sentinel-2/Landsat tại ít nhất 2 mốc trước và sau sự kiện.
2. Đối chiếu thêm NASA FIRMS nếu kiểm tra điểm dị thường nhiệt.
3. Ghép nối vào timeline.csv kèm phân biệt mốc sự kiện và mốc ảnh vệ tinh.

## Tool IDs
- `copernicus_browser`
- `sentinel_hub_eo`
- `usgs_earthexplorer`
- `nasa_firms`
- `wayback_machine`

## Policy & Safety
Không suy diễn nguyên nhân chỉ từ 1 điểm nhiệt hoặc mây che phủ.

## Limitations
Sentinel-2 có độ phân giải 10m/pixel, không nhìn rõ vật thể nhỏ.

## Validation & Fallback
- **Validation:** Ghi chính xác ID vệ tinh, ngày chụp UTC và độ che phủ mây.
- **Fallback:** Nếu mây che 100% ở Sentinel-2 -> chuyển sang ảnh radar Sentinel-1 SAR hoặc nguồn mặt đất.
