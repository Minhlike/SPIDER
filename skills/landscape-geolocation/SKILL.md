---
name: landscape-geolocation
description: "Định vị địa lý ảnh/video phong cảnh bằng manh mối thực địa, truy vấn không gian OSM và đối chiếu 3D."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["geohints", "bellingcat_osm_search", "overpass_turbo", "google_maps", "google_earth_web", "mapillary"]
---

# landscape-geolocation

## Trigger
Khi cần xác định tọa độ địa lý nơi ghi hình một ảnh/video công khai.

## Inputs / Outputs
Input: Ảnh/Video phong cảnh công khai | Output: Tọa độ (lat, lon), bán kính sai số, >= 3 điểm mốc khớp

## Procedure
1. Liệt kê mọi chi tiết tĩnh (biển báo, cột điện, kiến trúc, hướng đường, đường chân trời).
2. Khoanh vùng quốc gia/khu vực qua GeoHints và truy vấn tổ hợp đặc trưng bằng Bellingcat OSM Search / Overpass.
3. Xác nhận tối thiểu 3 điểm mốc cố định trên Google Maps Street View / Google Earth / Mapillary.

## Tool IDs
- `geohints`
- `bellingcat_osm_search`
- `overpass_turbo`
- `google_maps`
- `google_earth_web`
- `mapillary`

## Policy & Safety
Chỉ dùng cho sự kiện công khai và ảnh hợp pháp; không định vị đời tư cá nhân.

## Limitations
Dữ liệu Street View có thể cũ hơn ảnh mục tiêu nhiều năm.

## Validation & Fallback
- **Validation:** Ghi rõ 3 điểm mốc đối chiếu trực quan và ngày chụp ảnh tham chiếu.
- **Fallback:** Nếu chỉ khoanh vùng được thành phố -> ghi rõ cấp độ tin cậy khu vực, không bịa tọa độ chính xác.
