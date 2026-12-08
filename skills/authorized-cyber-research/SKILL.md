---
name: authorized-cyber-research
description: "Nghiên cứu hạ tầng mạng thụ động (DNS, RDAP, CT, BGP, IOC) với SPIDER engine và kiểm soát scope."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["spider_native_dns", "spider_native_rdap", "spider_native_ct", "spider_subfinder", "spider_metabigor", "ripestat", "apnic_whois", "bgp_tools", "virustotal", "urlscan_io"]
---

# authorized-cyber-research

## Trigger
Khi điều tra tên miền, IP, ASN, chứng chỉ TLS hoặc IOC mạng hợp pháp.

## Inputs / Outputs
Input: DOMAIN, HOSTNAME, IP_ADDRESS, IPV6_ADDRESS, ASN | Output: Observation log, đồ thị SPIDER, provenance SHA-256

## Procedure
1. Ưu tiên zero-key native providers của SPIDER (DNS/RDAP/CT) qua passive_standard.
2. Đối chiếu định tuyến BGP/ASN trên RIPEstat, APNIC, BGP.Tools.
3. Tách bạch registration country, BGP origin, CDN edge và physical facility.

## Tool IDs
- `spider_native_dns`
- `spider_native_rdap`
- `spider_native_ct`
- `spider_subfinder`
- `spider_metabigor`
- `ripestat`
- `apnic_whois`
- `bgp_tools`
- `virustotal`
- `urlscan_io`

## Policy & Safety
Deny-by-default cho TARGET_DIRECT/ACTIVE nếu chưa có authorized_scope.

## Limitations
Không suy vị trí vật lý máy chủ chỉ từ IP geo; không tải file nội bộ lên VirusTotal (chỉ tra hash).

## Validation & Fallback
- **Validation:** Kiểm tra tính tái lập đồ thị qua `spider rebuild` và `explain_claim`.
- **Fallback:** Nếu `crt.sh` lỗi 502 -> fallback sang `spider_subfinder` hoặc `ssl_mate_certspotter`.
