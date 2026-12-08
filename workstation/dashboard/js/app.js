/* SPIDER OSINT Workstation — Offline Dashboard Controller (No CDN, No Telemetry) */
(function () {
  "use strict";

  const DATA = window.SPIDER_WORKSTATION_DATA || { catalog: { tools: [], updated_at: "UNKNOWN" }, tab_groups: { groups: [] }, extensions: { extensions: [] }, software_roadmap: { categories: [], already_installed_inventory: [] } };
  const ACADEMY = window.SPIDER_ACADEMY_DATA || { curriculum: { modules: [] }, templates: [], skills: [], workflows: [] };
  const TOOLS = DATA.catalog.tools || [];
  const TOOL_MAP = Object.fromEntries(TOOLS.map((t) => [t.id, t]));

  const STORAGE_KEY_PROGRESS = "spider_osint_learning_progress_v1";
  const STORAGE_KEY_THEME = "spider_workstation_theme";

  const CATEGORY_NAMES = {
    VIETNAM_OSINT: "Vietnam OSINT (Ưu tiên cao)",
    ACADEMY: "Academy & Giáo trình",
    AI_RESEARCH: "AI Research & Grounding",
    ADVANCED_SEARCH: "Tìm kiếm nâng cao & Học thuật",
    IMAGE_FORENSICS: "Pháp chứng Hình ảnh",
    VIDEO_AUDIO: "Xác minh Video & Âm thanh",
    GEOINT: "GEOINT & Bản đồ",
    SATELLITE_TIME: "Vệ tinh & Chronolocation",
    WEB_ARCHIVES: "Lưu trữ Web (Archives)",
    PUBLIC_INFO_VERIFICATION: "Kiểm chứng thông tin công khai",
    PASSIVE_CYBER_OSINT: "Passive Cyber OSINT & SPIDER",
    CORPORATE_ECONOMIC: "Doanh nghiệp & Kinh tế",
    TRANSPORT: "Hàng không & Hàng hải",
    DATA_ANALYSIS: "Phân tích dữ liệu",
    EVIDENCE_REPORTING: "Chứng cứ & Báo cáo",
    PRACTICE: "Thực hành (Bellingcat / Lab)",
    UPDATES: "Cập nhật OSINT & AI"
  };

  const GOAL_RECIPES = {
    image_verification: {
      title: "Xác minh hình ảnh (Nguồn gốc, cắt ghép, AI)",
      inputs: "Tệp ảnh hoặc URL ảnh công khai",
      verify: "Đối chiếu ngày xuất hiện sớm nhất trên TinEye, kiểm tra chữ ký C2PA và cảnh quan nền trên bản đồ.",
      steps: [
        { id: "tineye", reason: "Tìm bản xuất hiện sớm nhất để loại trừ ảnh cũ đăng lại." },
        { id: "google_lens", reason: "Nhận diện địa danh, biển hiệu, vật thể trong ảnh." },
        { id: "yandex_images", reason: "Tìm ảnh tương đồng mạnh cho phong cảnh và kiến trúc." },
        { id: "c2pa_verify", reason: "Kiểm tra chứng thực mật mã C2PA xem có gắn nhãn tạo bởi AI hay máy ảnh." },
        { id: "forensically", reason: "Phân tích Clone / ELA cục bộ trên trình duyệt (không upload ảnh)." }
      ]
    },
    video_verification: {
      title: "Xác minh video lan truyền",
      inputs: "URL video hoặc tệp video công khai",
      verify: "Tách ít nhất 3–5 keyframe rõ nét và đối chiếu cùng mốc thời tiết/tin tức sự kiện.",
      steps: [
        { id: "invid_weverify", reason: "Tách keyframe tự động và kiểm tra metadata video." },
        { id: "google_fact_check_explorer", reason: "Kiểm tra xem sự kiện/video đã từng được hãng kiểm chứng nào giải mã chưa." },
        { id: "yandex_images", reason: "Tìm ngược từng keyframe để tìm clip gốc trước khi bị cắt ghép." },
        { id: "archiveweb_page", reason: "Lưu toàn bộ trang chứa video thành gói WACZ chống xóa." }
      ]
    },
    document_verification: {
      title: "Xác minh tài liệu, bài báo khoa học & văn bản",
      inputs: "Số hiệu văn bản, DOI, tiêu đề hoặc PDF công khai",
      verify: "Chỉ tin văn bản khi khớp trên cổng phát hành gốc (vbpl.vn, Crossref, thư viện).",
      steps: [
        { id: "crossref_search", reason: "Xác thực DOI, nhà xuất bản và ngày phát hành chính thức." },
        { id: "openalex", reason: "Kiểm tra chỉ mục trích dẫn và đơn vị công tác của công trình." },
        { id: "vn_vbpl", reason: "Nếu là văn bản quy phạm Việt Nam, kiểm tra hiệu lực trên vbpl.vn." },
        { id: "notebooklm", reason: "Nạp tài liệu công khai để tra cứu chéo có trích dẫn đoạn (phải kiểm toán lại gốc)." }
      ]
    },
    news_verification: {
      title: "Kiểm chứng tin tức & chiến dịch thông tin",
      inputs: "URL bài viết, tên cơ quan phát ngôn hoặc tuyên bố công khai",
      verify: "Áp dụng Lateral Reading và tam giác hóa ít nhất 2 nguồn độc lập không sao chép nhau.",
      steps: [
        { id: "vn_bo_vhttdl", reason: "Kiểm tra cơ quan báo chí hợp pháp nếu là trang tin Việt Nam." },
        { id: "vn_vnnic", reason: "Kiểm tra đăng ký tên miền .vn và ngày cấp phát." },
        { id: "afp_factcheck", reason: "Tra cứu xem sự kiện quốc tế đã có báo cáo kiểm chứng chưa." },
        { id: "vn_chinh_phu", reason: "Đối chiếu thông cáo chính thức của cơ quan nhà nước." },
        { id: "wayback_machine", reason: "Kiểm tra xem bài viết có bị chỉnh sửa âm thầm so với bản lưu cũ." }
      ]
    },
    corporate_research: {
      title: "Nghiên cứu dữ liệu doanh nghiệp & đấu thầu",
      inputs: "Mã số thuế, tên pháp lý doanh nghiệp hoặc mã chứng khoán",
      verify: "Khớp đồng thời tên pháp lý, mã số thuế, tình trạng hoạt động và công bố kiểm toán.",
      steps: [
        { id: "vn_dang_ky_kinh_doanh", reason: "Xác minh pháp nhân, trạng thái hoạt động và đại diện pháp luật." },
        { id: "vn_thue_nnt", reason: "Kiểm tra tình trạng mã số thuế đang hoạt động hay ngừng." },
        { id: "vn_mua_sam_cong", reason: "Tra cứu lịch sử gói thầu trên muasamcong.mof.gov.vn." },
        { id: "vn_hose", reason: "Đọc báo cáo tài chính kiểm toán & cổ đông nếu niêm yết HOSE (hoặc HNX)." },
        { id: "opencorporates", reason: "Mở rộng tra cứu công ty liên kết xuyên biên giới." }
      ]
    },
    vietnam_legal: {
      title: "Tra cứu pháp luật & chính sách Việt Nam",
      inputs: "Số hiệu luật/nghị định/thông tư hoặc từ khóa pháp lý",
      verify: "Đối chiếu tình trạng còn hiệu lực, văn bản sửa đổi bổ sung và bản Công báo gốc.",
      steps: [
        { id: "vn_vbpl", reason: "Tra cứu toàn văn và lược đồ hiệu lực trên CSDL Quốc gia." },
        { id: "vn_cong_bao", reason: "Đối chiếu bản PDF đăng Công báo Chính phủ." },
        { id: "vn_quoc_hoi", reason: "Theo dõi hồ sơ dự thảo luật và nghị quyết kỳ họp." },
        { id: "vn_bo_tu_phap", reason: "Xem hướng dẫn thi hành và văn bản hợp nhất." }
      ]
    },
    landscape_geolocation: {
      title: "Định vị địa lý ảnh phong cảnh (Geolocation)",
      inputs: "Ảnh hoặc video có công trình, đường sá, địa hình, biển báo",
      verify: "Khớp tối thiểu 3 điểm mốc cố định (góc đường, nhà cao tầng, cột điện, đường chân trời).",
      steps: [
        { id: "geohints", reason: "Khoanh vùng quốc gia/khu vực qua biển báo, cột điện, vạch đường." },
        { id: "bellingcat_osm_search", reason: "Tìm tổ hợp đặc trưng không gian trên dữ liệu OpenStreetMap." },
        { id: "google_maps", reason: "Đối chiếu góc phố bằng Street View." },
        { id: "google_earth_web", reason: "Kiểm tra phối cảnh 3D, độ cao và đường chân trời." },
        { id: "mapillary", reason: "Bổ sung ảnh đường phố cộng đồng nơi Google không phủ." }
      ]
    },
    satellite_time: {
      title: "Phân tích vệ tinh & Xác định thời gian (Chronolocation)",
      inputs: "Tọa độ đã định vị + bóng nắng / thời tiết / biến động mặt đất",
      verify: "Khớp góc phương vị mặt trời trên SunCalc/ShadeMap với dữ liệu thời tiết quá khứ.",
      steps: [
        { id: "suncalc", reason: "Tính góc cao và hướng bóng nắng theo giờ/ngày tại tọa độ." },
        { id: "shademap", reason: "Mô phỏng bóng đổ 3D tòa nhà và địa hình." },
        { id: "timeanddate", reason: "Kiểm tra múi giờ DST và lịch sử thời tiết trạm đo." },
        { id: "copernicus_browser", reason: "So sánh ảnh vệ tinh Sentinel-2 trước/sau sự kiện." },
        { id: "nasa_firms", reason: "Kiểm tra điểm dị thường nhiệt nếu liên quan cháy nổ." }
      ]
    },
    archive_recovery: {
      title: "Khôi phục website đã xóa hoặc chỉnh sửa",
      inputs: "URL đầy đủ hoặc tên miền",
      verify: "Không kết luận trang chưa từng tồn tại chỉ vì thiếu bản lưu ở 1 kho duy nhất.",
      steps: [
        { id: "wayback_machine", reason: "Kiểm tra lịch sử snapshot chính trên Internet Archive." },
        { id: "arquivo_pt", reason: "Tìm bổ sung và tìm kiếm toàn văn trong bản lưu." },
        { id: "archive_today", reason: "Kiểm tra bản chụp tĩnh bổ sung (có thể có CAPTCHA)." },
        { id: "common_crawl", reason: "Tra cứu chỉ mục WARC nếu trang từng được thu thập mở." },
        { id: "singlefile_ext", reason: "Lưu ngay bản còn truy cập được xuống máy kèm SHA-256." }
      ]
    },
    cyber_infra: {
      title: "Điều tra hạ tầng Domain / IP / ASN (Thụ động)",
      inputs: "DOMAIN, HOSTNAME, IP_ADDRESS hoặc ASN công khai",
      verify: "Tách biệt sở hữu đăng ký (RDAP), định tuyến BGP, chứng chỉ CT và CDN edge.",
      steps: [
        { id: "spider_native_dns", reason: "Phân giải bản ghi DNS và ghi nhận TTL có chứng cứ trong SPIDER." },
        { id: "spider_native_rdap", reason: "Tra cứu sở hữu mạng/domain chuẩn RDAP." },
        { id: "spider_native_ct", reason: "Thu thập chứng chỉ lịch sử qua Certificate Transparency." },
        { id: "ripestat", reason: "Phân tích lịch sử định tuyến BGP và ASN tại RIPE/APNIC." },
        { id: "urlscan_io", reason: "Xem các lần quét công khai an toàn mà không chạm trực tiếp mục tiêu." }
      ]
    }
  };

  const INVESTIGATION_CHECKLIST = [
    "1. Đã xác định rõ câu hỏi điều tra và phạm vi hợp pháp (Scope & Luật BVDLCN 91/2025/QH15).",
    "2. Đang mở bằng profile Chrome độc lập (D:\\SPIDER_LOCAL\\browser\\human), KHÔNG đăng nhập Google cá nhân.",
    "3. Không nhập PII, dữ liệu nhạy cảm hoặc bí mật vào công cụ cloud/AI bên ngoài.",
    "4. Mọi tuyên bố đều tách rõ OBSERVATION, DERIVED_FACT, HYPOTHESIS và UNKNOWN.",
    "5. Đã kiểm tra nguồn theo phương pháp Lateral Reading và tam giác hóa >= 2 nguồn độc lập.",
    "6. Đã lưu bản gốc (SingleFile / ArchiveWeb.page / SPIDER raw) và ghi SHA-256 vào Evidence Matrix.",
    "7. Đã kiểm toán 100% trích dẫn/URL do AI sinh ra trên tài liệu gốc (Hallucination Audit).",
    "8. Không suy diễn 403/CAPTCHA/timeout thành 'không tồn tại' — giữ nhãn BLOCKED/UNKNOWN."
  ];

  const NAV_ITEMS = [
    { id: "start", label: "Bắt đầu (Start Here)" },
    { id: "catalog", label: "Kho công cụ (188)", badge: String(TOOLS.length) },
    { id: "selector", label: "Tool Selector (Gợi ý)" },
    { id: "vietnam", label: "Dữ liệu Việt Nam", badge: "Ưu tiên" },
    { id: "ai", label: "AI Research" },
    { id: "academy", label: "Học viện 60 giờ", badge: "12 bài" },
    { id: "practice", label: "Bellingcat Practice" },
    { id: "checklist", label: "Checklist điều tra" },
    { id: "skills", label: "AI Skills & Workflows" },
    { id: "templates", label: "Evidence Templates" },
    { id: "extensions", label: "Chrome Extensions", badge: "8" },
    { id: "software", label: "Software Later" },
    { id: "progress", label: "Tiến độ & Sao lưu" }
  ];

  let activeTab = "start";
  let state = loadProgress();

  function loadProgress() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY_PROGRESS);
      if (raw) {
        const parsed = JSON.parse(raw);
        return {
          completed_modules: parsed.completed_modules || {},
          quiz_scores: parsed.quiz_scores || {},
          updated_at: parsed.updated_at || null
        };
      }
    } catch (_) {}
    return { completed_modules: {}, quiz_scores: {}, updated_at: null };
  }

  function saveProgress() {
    state.updated_at = new Date().toISOString();
    try {
      localStorage.setItem(STORAGE_KEY_PROGRESS, JSON.stringify(state));
    } catch (_) {}
    renderProgressTab();
    updateSidebarStats();
  }

  function esc(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function initTheme() {
    const saved = localStorage.getItem(STORAGE_KEY_THEME) || "dark";
    if (saved === "light") document.body.classList.add("light-mode");
    document.getElementById("btn-theme").addEventListener("click", () => {
      document.body.classList.toggle("light-mode");
      const mode = document.body.classList.contains("light-mode") ? "light" : "dark";
      localStorage.setItem(STORAGE_KEY_THEME, mode);
    });
  }

  function renderNav() {
    const ul = document.getElementById("nav-list");
    ul.innerHTML = NAV_ITEMS.map((item) => `
      <li>
        <button class="nav-btn ${item.id === activeTab ? "active" : ""}" data-tab="${item.id}">
          <span>${esc(item.label)}</span>
          ${item.badge ? `<span class="badge">${esc(item.badge)}</span>` : ""}
        </button>
      </li>
    `).join("");
    ul.querySelectorAll("button[data-tab]").forEach((btn) => {
      btn.addEventListener("click", () => switchTab(btn.dataset.tab));
    });
  }

  function switchTab(tabId) {
    activeTab = tabId;
    document.querySelectorAll(".tab-panel").forEach((el) => {
      el.classList.toggle("tab-hidden", el.id !== "tab-" + tabId);
    });
    renderNav();
  }

  function renderStartTab() {
    const groups = (DATA.tab_groups && DATA.tab_groups.groups) || [];
    const vnCount = TOOLS.filter((t) => t.vietnam_priority).length;
    const testedCount = TOOLS.filter((t) => t.integration_status === "TESTED").length;
    const el = document.getElementById("tab-start");
    el.innerHTML = `
      <div class="kpi-row">
        <div class="kpi-card"><div class="kpi-label">Công cụ đã kiểm kê</div><div class="kpi-val">${TOOLS.length}</div></div>
        <div class="kpi-card"><div class="kpi-label">Nguồn Việt Nam ưu tiên</div><div class="kpi-val">${vnCount}</div></div>
        <div class="kpi-card"><div class="kpi-label">SPIDER Tested Adapters</div><div class="kpi-val">${testedCount}</div></div>
        <div class="kpi-card"><div class="kpi-label">Nhóm Tab cốt lõi</div><div class="kpi-val">${groups.length}</div></div>
      </div>

      <div class="info-box">
        <strong>Trạng thái cô lập Chrome Workstation:</strong> Hồ sơ <code>D:\\SPIDER_LOCAL\\browser\\human</code> chạy độc lập hoàn toàn với Chrome cá nhân.
        Không mở đồng thời toàn bộ 188 công cụ; hãy chọn đúng nhóm tab (4–8 tab) hoặc dùng <strong>Tool Selector</strong> theo mục tiêu điều tra.
      </div>

      <h2 style="font-size:15.5px; margin: 14px 0 10px;">13 Nhóm Tab cốt lõi (Mở theo nhu cầu hoặc chuột phải Bookmark Bar → Tab Groups)</h2>
      <div class="grid-cards">
        ${groups.map((g) => `
          <div class="card">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
              <h3>${esc(g.title)}</h3>
              <span class="badge badge-accent">${g.tabs.length} tab</span>
            </div>
            <p>${g.tabs.map((t) => esc(t.title)).join(" • ")}</p>
            <div style="margin-top:auto; display:flex; gap:8px; flex-wrap:wrap;">
              <button class="btn btn-primary open-group-btn" data-gid="${esc(g.id)}">Mở nhóm (${g.tabs.length} tab)</button>
            </div>
          </div>
        `).join("")}
      </div>
    `;
    el.querySelectorAll(".open-group-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const grp = groups.find((x) => x.id === btn.dataset.gid);
        if (!grp) return;
        grp.tabs.forEach((t) => {
          if (t.url && !t.url.startsWith("file:///D:/PhanMem_Tools/SPIDER/workstation/dashboard")) {
            window.open(t.url, "_blank", "noopener,noreferrer");
          }
        });
      });
    });
  }

  function renderToolCard(t) {
    const freeBadge = t.cost === "FREE" ? `<span class="badge badge-ok">FREE</span>` : `<span class="badge badge-warn">${esc(t.cost)}</span>`;
    const loginBadge = t.login_required ? `<span class="badge badge-warn">Login</span>` : `<span class="badge">No Login</span>`;
    const vnBadge = t.vietnam_priority ? `<span class="badge badge-vn">VN</span>` : "";
    const statusBadge = `<span class="badge badge-accent">${esc(t.automation_method)} • ${esc(t.integration_status)}</span>`;
    const verifyBadge = t.verification_status === "VERIFIED"
      ? `<span class="badge badge-ok">Verified</span>`
      : `<span class="badge">${esc(t.verification_status)}</span>`;

    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px;">
          <h3>${esc(t.name)}</h3>
          ${vnBadge}
        </div>
        <div class="badges">
          <span class="badge">${esc(CATEGORY_NAMES[t.category] || t.category)}</span>
          ${freeBadge}${loginBadge}${statusBadge}${verifyBadge}
        </div>
        <p>${esc(t.description_vi || (t.use_cases || []).join("; "))}</p>
        <p style="font-size:11.5px;"><strong>Giới hạn:</strong> ${esc(t.limitations)}</p>
        <p style="font-size:11.5px;"><strong>Upload ngoài:</strong> <code>${esc(t.external_upload)}</code> • <strong>Cấp độ:</strong> ${esc(t.level || "basic")}</p>
        <div style="margin-top:auto; display:flex; gap:8px; flex-wrap:wrap;">
          ${t.url ? `<a class="btn btn-primary" href="${esc(t.url)}" target="_blank" rel="noopener noreferrer">Mở công cụ</a>` : ""}
          ${t.docs_url && t.docs_url !== t.url ? `<a class="btn" href="${esc(t.docs_url)}" target="_blank" rel="noopener noreferrer">Tài liệu</a>` : ""}
        </div>
      </div>
    `;
  }

  function renderCatalogTab() {
    const el = document.getElementById("tab-catalog");
    const catOpts = Object.entries(CATEGORY_NAMES).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("");
    el.innerHTML = `
      <div class="filters-bar">
        <input type="text" id="flt-q" placeholder="Tìm tên, ID, mô tả, capability, URL...">
        <select id="flt-cat"><option value="">Tất cả danh mục (17)</option>${catOpts}</select>
        <select id="flt-cost">
          <option value="">Mọi chi phí</option>
          <option value="FREE">Miễn phí (FREE)</option>
          <option value="FREEMIUM">FREEMIUM</option>
          <option value="API_METERED">API_METERED</option>
        </select>
        <select id="flt-login">
          <option value="">Login: Tất cả</option>
          <option value="false">Không cần Login</option>
          <option value="true">Cần Login</option>
        </select>
        <select id="flt-level">
          <option value="">Mọi cấp độ</option>
          <option value="basic">Cơ bản (basic)</option>
          <option value="intermediate">Trung cấp</option>
          <option value="advanced">Nâng cao</option>
        </select>
        <select id="flt-auto">
          <option value="">Automation Readiness</option>
          <option value="TESTED">TESTED (SPIDER)</option>
          <option value="INTEGRATED">INTEGRATED</option>
          <option value="API">API</option>
          <option value="LOCAL">LOCAL</option>
          <option value="MCP">MCP</option>
          <option value="MANUAL_READY">MANUAL_READY</option>
          <option value="PLANNED">PLANNED</option>
        </select>
      </div>
      <div id="catalog-count" style="font-size:12.5px; color:var(--text-muted); margin-bottom:10px;"></div>
      <div id="catalog-grid" class="grid-cards"></div>
    `;

    const applyFilter = () => {
      const q = document.getElementById("flt-q").value.trim().toLowerCase();
      const cat = document.getElementById("flt-cat").value;
      const cost = document.getElementById("flt-cost").value;
      const login = document.getElementById("flt-login").value;
      const level = document.getElementById("flt-level").value;
      const auto = document.getElementById("flt-auto").value;

      const filtered = TOOLS.filter((t) => {
        if (cat && t.category !== cat) return false;
        if (cost && t.cost !== cost) return false;
        if (login !== "" && String(Boolean(t.login_required)) !== login) return false;
        if (level && (t.level || "basic") !== level) return false;
        if (auto) {
          if (["API", "LOCAL", "MCP"].includes(auto) && t.automation_method !== auto) return false;
          if (["TESTED", "INTEGRATED", "MANUAL_READY", "PLANNED"].includes(auto) && t.integration_status !== auto) return false;
        }
        if (q) {
          const hay = [t.id, t.name, t.description_vi, t.url, (t.capabilities || []).join(" "), (t.use_cases || []).join(" ")].join(" ").toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
      document.getElementById("catalog-count").textContent = `Hiển thị ${filtered.length} / ${TOOLS.length} công cụ`;
      document.getElementById("catalog-grid").innerHTML = filtered.map(renderToolCard).join("");
    };

    ["flt-q", "flt-cat", "flt-cost", "flt-login", "flt-level", "flt-auto"].forEach((id) => {
      document.getElementById(id).addEventListener("input", applyFilter);
      document.getElementById(id).addEventListener("change", applyFilter);
    });
    applyFilter();
  }

  function renderSelectorTab() {
    const el = document.getElementById("tab-selector");
    const opts = Object.entries(GOAL_RECIPES).map(([k, v]) => `<option value="${k}">${esc(v.title)}</option>`).join("");
    el.innerHTML = `
      <div class="card" style="margin-bottom:16px;">
        <h3>Tool Selector — Chọn công cụ theo mục tiêu nghiệp vụ</h3>
        <p>Đề xuất đúng thứ tự sử dụng, lý do chọn, yêu cầu đầu vào, hạn chế và cách kiểm chứng chéo.</p>
        <select id="goal-select">${opts}</select>
      </div>
      <div id="goal-output"></div>
    `;
    const renderGoal = () => {
      const recipe = GOAL_RECIPES[document.getElementById("goal-select").value];
      const out = document.getElementById("goal-output");
      out.innerHTML = `
        <div class="info-box">
          <strong>Đầu vào yêu cầu:</strong> ${esc(recipe.inputs)}<br>
          <strong>Cách kiểm chứng bắt buộc:</strong> ${esc(recipe.verify)}
        </div>
        ${recipe.steps.map((s, idx) => {
          const t = TOOL_MAP[s.id];
          if (!t) return "";
          return `
            <div class="step-item">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
                <strong>Bước ${idx + 1}: ${esc(t.name)}</strong>
                <span class="badge">${esc(t.cost)} • Upload: ${esc(t.external_upload)}</span>
              </div>
              <p style="margin:6px 0;"><strong>Lý do:</strong> ${esc(s.reason)}</p>
              <p style="margin:4px 0; font-size:12px; color:var(--text-muted);"><strong>Hạn chế:</strong> ${esc(t.limitations)}</p>
              ${t.url ? `<a class="btn btn-primary" style="margin-top:6px;" href="${esc(t.url)}" target="_blank" rel="noopener noreferrer">Mở ${esc(t.name)}</a>` : ""}
            </div>
          `;
        }).join("")}
      `;
    };
    document.getElementById("goal-select").addEventListener("change", renderGoal);
    renderGoal();
  }

  function renderVietnamTab() {
    const el = document.getElementById("tab-vietnam");
    const vnTools = TOOLS.filter((t) => t.vietnam_priority || t.category === "VIETNAM_OSINT");
    el.innerHTML = `
      <div class="notice-box">
        <strong>Cập nhật hành chính & Pháp luật Việt Nam (Kiểm tra 2026-12-08):</strong><br>
        • <strong>Đấu thầu quốc gia:</strong> Đã chuyển sang <code>muasamcong.mof.gov.vn</code> (Bộ Tài chính).<br>
        • <strong>Cục Thống kê:</strong> Tên miền hiện hành <code>nso.gov.vn</code>.<br>
        • <strong>Bộ KH&amp;CN / Báo chí:</strong> <code>mst.gov.vn</code> (hợp nhất TT&amp;TT), <code>bvhttdl.gov.vn</code> (quản lý báo chí).<br>
        • <strong>Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (26/06/2025):</strong> Không lập hồ sơ cá nhân, không thu thập dữ liệu rò rỉ.
      </div>
      <div class="grid-cards">${vnTools.map(renderToolCard).join("")}</div>
    `;
  }

  function renderAiTab() {
    const el = document.getElementById("tab-ai");
    const aiTools = TOOLS.filter((t) => t.category === "AI_RESEARCH");
    el.innerHTML = `
      <div class="notice-box">
        <strong>Nguyên tắc Human-in-the-loop &amp; AI Hallucination Audit:</strong>
        Tuyệt đối không dán PII, mật khẩu, hoặc hồ sơ vụ án nội bộ lên AI cloud. Mọi số hiệu văn bản, ngày tháng và URL do AI sinh ra đều phải được mở nguồn gốc để kiểm chứng 100%.
      </div>
      <div class="grid-cards">${aiTools.map(renderToolCard).join("")}</div>
    `;
  }

  function renderAcademyTab() {
    const el = document.getElementById("tab-academy");
    const modules = (ACADEMY.curriculum && ACADEMY.curriculum.modules) || [];
    el.innerHTML = `
      <div class="info-box">
        <strong>Lộ trình 60 giờ OSINT (12 Học phần × 5 giờ)</strong> — Bao phủ đầy đủ 23 chuyên đề cốt lõi tại <code>academy/METHODOLOGY_CORE.md</code>.
        Mỗi học phần có bài thực hành công cụ thực tế và 5 câu hỏi ôn tập.
      </div>
      <div style="display:flex; flex-direction:column; gap:14px;">
        ${modules.map((m) => {
          const done = Boolean(state.completed_modules[m.id]);
          const score = state.quiz_scores[m.id];
          return `
            <div class="card">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
                <h3>${esc(m.id)} — ${esc(m.title)} (${m.hours} giờ)</h3>
                <label style="font-size:12.5px; cursor:pointer; display:flex; align-items:center; gap:6px;">
                  <input type="checkbox" class="mod-done-chk" data-mid="${esc(m.id)}" ${done ? "checked" : ""}> Đã hoàn thành
                  ${score != null ? `<span class="badge badge-ok">Quiz: ${score}/5</span>` : ""}
                </label>
              </div>
              <div class="badges">${(m.topics || []).map((tp) => `<span class="badge">${esc(tp)}</span>`).join("")}</div>
              <p><strong>Thực hành bắt buộc:</strong> ${esc(m.hands_on_lab)}</p>
              <details>
                <summary style="cursor:pointer; color:var(--accent); font-size:12.5px;">Mở 5 câu hỏi ôn tập (${m.id})</summary>
                <div class="quiz-box" data-quiz="${esc(m.id)}">
                  ${(m.questions || []).map((q, qi) => `
                    <div style="margin-bottom:10px;">
                      <div style="font-size:12.5px; font-weight:600;">Câu ${qi + 1}: ${esc(q.q)}</div>
                      ${q.options.map((opt, oi) => `
                        <label class="quiz-opt">
                          <input type="radio" name="${esc(m.id)}_q${qi}" value="${oi}"> ${esc(opt)}
                        </label>
                      `).join("")}
                      <div class="q-feedback" id="fb_${esc(m.id)}_${qi}" style="font-size:11.5px; color:var(--text-muted);"></div>
                    </div>
                  `).join("")}
                  <button class="btn btn-primary grade-quiz-btn" data-mid="${esc(m.id)}">Chấm điểm 5 câu</button>
                </div>
              </details>
            </div>
          `;
        }).join("")}
      </div>
    `;

    el.querySelectorAll(".mod-done-chk").forEach((chk) => {
      chk.addEventListener("change", () => {
        state.completed_modules[chk.dataset.mid] = chk.checked;
        saveProgress();
      });
    });

    el.querySelectorAll(".grade-quiz-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const mid = btn.dataset.mid;
        const mod = modules.find((x) => x.id === mid);
        if (!mod) return;
        let correct = 0;
        mod.questions.forEach((q, qi) => {
          const picked = el.querySelector(`input[name="${mid}_q${qi}"]:checked`);
          const fb = document.getElementById(`fb_${mid}_${qi}`);
          if (picked && Number(picked.value) === q.answer) {
            correct++;
            fb.style.color = "var(--ok)";
            fb.textContent = "Đúng — " + q.explanation;
          } else {
            fb.style.color = "var(--danger)";
            fb.textContent = "Chưa đúng — Đáp án đúng: " + q.options[q.answer] + " (" + q.explanation + ")";
          }
        });
        state.quiz_scores[mid] = correct;
        if (correct >= 4) state.completed_modules[mid] = true;
        saveProgress();
      });
    });
  }

  function renderPracticeTab() {
    const el = document.getElementById("tab-practice");
    const labs = TOOLS.filter((t) => t.category === "PRACTICE" || t.id === "bellingcat_challenge" || t.id === "geohints");
    el.innerHTML = `
      <div class="info-box">
        <strong>Nguyên tắc luyện tập:</strong> Luôn tự phân tích manh mối thô và điền ACH trước khi xem đáp án hoặc hỏi AI.
        Dùng ảnh/tài liệu công khai trong bài lab; ghi lại tọa độ, hướng bóng nắng và link nguồn gốc.
      </div>
      <div class="grid-cards">${labs.map(renderToolCard).join("")}</div>
    `;
  }

  function renderChecklistTab() {
    const el = document.getElementById("tab-checklist");
    el.innerHTML = `
      <div class="notice-box">
        Checklist phiên điều tra tạm thời (không lưu thông tin vụ án vào <code>localStorage</code>).
      </div>
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <h3>Investigation &amp; OPSEC Checklist</h3>
          <button class="btn" id="reset-chk-btn">Đặt lại</button>
        </div>
        ${INVESTIGATION_CHECKLIST.map((line, i) => `
          <label style="display:flex; gap:8px; align-items:flex-start; font-size:13px; padding:6px 0; border-bottom:1px solid var(--border); cursor:pointer;">
            <input type="checkbox" class="inv-chk" data-idx="${i}"> <span>${esc(line)}</span>
          </label>
        `).join("")}
      </div>
    `;
    document.getElementById("reset-chk-btn").addEventListener("click", () => {
      el.querySelectorAll(".inv-chk").forEach((c) => { c.checked = false; });
    });
  }

  function renderSkillsTab() {
    const el = document.getElementById("tab-skills");
    const skills = ACADEMY.skills || [];
    const workflows = ACADEMY.workflows || [];
    el.innerHTML = `
      <div class="info-box">
        Kiến trúc Agentic OSINT sẵn sàng: <strong>${skills.length} Skills</strong> (<code>skills/*/SKILL.md</code>) và <strong>${workflows.length} Workflows</strong> (<code>workflows/*.yaml</code>).
      </div>
      <h2 style="font-size:15px; margin:12px 0 8px;">Agent Skills (${skills.length})</h2>
      <div class="grid-cards" style="margin-bottom:20px;">
        ${skills.map((s) => `
          <div class="card">
            <h3>${esc(s.name)}</h3>
            <p>${esc(s.description)}</p>
            <div class="badges">${(s.tool_ids || []).slice(0, 5).map((id) => `<span class="badge">${esc(id)}</span>`).join("")}</div>
          </div>
        `).join("")}
      </div>
      <h2 style="font-size:15px; margin:12px 0 8px;">Workflow Library (${workflows.length})</h2>
      <div class="grid-cards">
        ${workflows.map((w) => `
          <div class="card">
            <h3>${esc(w.id)}</h3>
            <p>${esc(w.goal || "")}</p>
            <div class="badges">
              <span class="badge badge-accent">Max Retry: ${esc(w.retry_limit)}</span>
              <span class="badge badge-warn">Paid Budget: ${esc(w.paid_budget_default)}</span>
            </div>
            <p style="font-size:11.5px;"><strong>Approval Gate:</strong> ${esc((w.approval_gates || []).join(", ") || "NONE")}</p>
            <p style="font-size:11.5px;"><strong>Stop:</strong> ${esc((w.stop_conditions || []).join("; "))}</p>
          </div>
        `).join("")}
      </div>
    `;
  }

  function renderTemplatesTab() {
    const el = document.getElementById("tab-templates");
    const tpls = ACADEMY.templates || [];
    el.innerHTML = `
      <div class="info-box">Lưu hồ sơ vụ án thực tế tại <code>D:\\SPIDER_LOCAL\\cases\\&lt;CASE_ID&gt;</code> (tuyệt đối không lưu trong repo Git).</div>
      <div style="display:flex; flex-direction:column; gap:14px;">
        ${tpls.map((tpl, idx) => `
          <div class="card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <h3>${esc(tpl.name)}</h3>
              <button class="btn copy-tpl-btn" data-idx="${idx}">Sao chép mẫu</button>
            </div>
            <pre class="pre-box">${esc(tpl.content)}</pre>
          </div>
        `).join("")}
      </div>
    `;
    el.querySelectorAll(".copy-tpl-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const tpl = tpls[Number(btn.dataset.idx)];
        if (tpl && navigator.clipboard) {
          navigator.clipboard.writeText(tpl.content).then(() => { btn.textContent = "Đã sao chép"; setTimeout(() => { btn.textContent = "Sao chép mẫu"; }, 1500); });
        }
      });
    });
  }

  function renderExtensionsTab() {
    const el = document.getElementById("tab-extensions");
    const exts = (DATA.extensions && DATA.extensions.extensions) || [];
    el.innerHTML = `
      <div class="info-box" style="display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap;">
        <div>
          <strong>Bộ tối thiểu 8 Chrome Extensions chính thức:</strong> Cài trực tiếp từ Chrome Web Store trong hồ sơ <code>SPIDER OSINT Workstation</code>.
          Ưu tiên đặt quyền <strong>On Click / Specific Sites</strong> và pin các extension thường dùng lên thanh công cụ.
        </div>
        <button class="btn btn-primary" id="btn-open-all-stores">Mở cả 8 trang Store để cài nhanh</button>
      </div>
      <div class="grid-cards">
        ${exts.map((x) => `
          <div class="card">
            <div style="display:flex; justify-content:space-between; gap:8px;">
              <h3>${esc(x.name)}</h3>
              ${x.pin_to_toolbar ? `<span class="badge badge-ok">Pin</span>` : `<span class="badge">Optional Pin</span>`}
            </div>
            <div class="badges">
              <span class="badge">${esc(x.category)}</span>
              <span class="badge badge-accent">ID: ${esc(x.id)}</span>
            </div>
            <p>${esc(x.purpose_vi)}</p>
            <p style="font-size:11.5px;"><strong>Quyền khuyến nghị:</strong> ${esc(x.recommended_permission)}</p>
            <p style="font-size:11.5px;"><strong>Riêng tư:</strong> ${esc(x.privacy_note_vi)}</p>
            <div style="margin-top:auto;">
              <a class="btn btn-primary" href="${esc(x.store_url)}" target="_blank" rel="noopener noreferrer">Mở Chrome Web Store</a>
            </div>
          </div>
        `).join("")}
      </div>
    `;
    document.getElementById("btn-open-all-stores").addEventListener("click", () => {
      exts.forEach((x) => {
        if (x.store_url) window.open(x.store_url, "_blank", "noopener,noreferrer");
      });
    });
  }

  function renderSoftwareTab() {
    const el = document.getElementById("tab-software");
    const road = DATA.software_roadmap || { already_installed_inventory: [], categories: [] };
    el.innerHTML = `
      <div class="notice-box">
        <strong>Trạng thái Software Later:</strong> Chỉ lập lộ trình — CHƯA cài đặt thêm phần mềm ngoài Chrome extensions trong giai đoạn setup.
      </div>
      <div class="card" style="margin-bottom:14px;">
        <h3>Công cụ đã có sẵn trên máy (Không đề xuất cài lại)</h3>
        <div class="grid-cards">
          ${(road.already_installed_inventory || []).map((i) => `
            <div class="step-item"><strong>${esc(i.name)}</strong><br><span style="font-size:11.5px; color:var(--text-muted);">${esc(i.location)} — ${esc(i.note)}</span></div>
          `).join("")}
        </div>
      </div>
      ${(road.categories || []).map((cat) => `
        <div class="card" style="margin-bottom:14px;">
          <h3>${esc(cat.name)}</h3>
          <div class="grid-cards">
            ${cat.items.map((it) => `
              <div class="step-item">
                <div style="display:flex; justify-content:space-between;"><strong>${esc(it.name)}</strong><span class="badge">${esc(it.priority)} • ${esc(it.cost)}</span></div>
                <p style="margin:4px 0;">${esc(it.purpose)}</p>
                <p style="font-size:11.5px;">Tài nguyên: ${esc(it.ram_disk)} | Tự động hóa: ${esc(it.automation)}</p>
                <a class="btn" style="margin-top:4px;" href="${esc(it.source)}" target="_blank" rel="noopener noreferrer">Nguồn chính thức</a>
              </div>
            `).join("")}
          </div>
        </div>
      `).join("")}
    `;
  }

  function renderProgressTab() {
    const el = document.getElementById("tab-progress");
    const modules = (ACADEMY.curriculum && ACADEMY.curriculum.modules) || [];
    const doneCount = modules.filter((m) => state.completed_modules[m.id]).length;
    const totalHours = modules.reduce((acc, m) => acc + (state.completed_modules[m.id] ? m.hours : 0), 0);

    el.innerHTML = `
      <div class="kpi-row">
        <div class="kpi-card"><div class="kpi-label">Học phần hoàn thành</div><div class="kpi-val">${doneCount} / ${modules.length}</div></div>
        <div class="kpi-card"><div class="kpi-label">Giờ học tích lũy</div><div class="kpi-val">${totalHours} / 60h</div></div>
      </div>
      <div class="notice-box">
        <strong>Bảo mật lưu trữ cục bộ:</strong> Trình duyệt chỉ lưu tiến độ học tập (<code>completed_modules</code>, <code>quiz_scores</code>) trong <code>localStorage</code>.
        Tuyệt đối không nhập hay lưu dữ liệu điều tra nhạy cảm vào bộ nhớ trình duyệt.
      </div>
      <div class="card">
        <h3>Xuất / Nhập Tiến độ Học tập (JSON)</h3>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn btn-primary" id="btn-export-progress">Xuất JSON</button>
          <label class="btn" style="cursor:pointer;">Nhập JSON <input type="file" id="inp-import-progress" accept="application/json" style="display:none;"></label>
          <button class="btn" id="btn-clear-progress">Xóa tiến độ</button>
        </div>
        <pre class="pre-box" id="progress-json-preview">${esc(JSON.stringify(state, null, 2))}</pre>
      </div>
    `;

    document.getElementById("btn-export-progress").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "spider_osint_learning_progress.json";
      a.click();
      URL.revokeObjectURL(url);
    });

    document.getElementById("inp-import-progress").addEventListener("change", (ev) => {
      const file = ev.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          const parsed = JSON.parse(String(reader.result));
          if (typeof parsed !== "object" || parsed === null) return;
          state.completed_modules = parsed.completed_modules || {};
          state.quiz_scores = parsed.quiz_scores || {};
          saveProgress();
          renderAcademyTab();
        } catch (err) {
          alert("File JSON tiến độ không hợp lệ.");
        }
      };
      reader.readAsText(file);
    });

    document.getElementById("btn-clear-progress").addEventListener("click", () => {
      state = { completed_modules: {}, quiz_scores: {}, updated_at: null };
      saveProgress();
      renderAcademyTab();
    });
  }

  function updateSidebarStats() {
    const modules = (ACADEMY.curriculum && ACADEMY.curriculum.modules) || [];
    const done = modules.filter((m) => state.completed_modules[m.id]).length;
    document.getElementById("sidebar-meta").innerHTML = `
      <div><strong>Catalog:</strong> ${TOOLS.length} nguồn</div>
      <div><strong>Cập nhật:</strong> ${esc(DATA.catalog.updated_at)}</div>
      <div><strong>Tiến độ:</strong> ${done}/${modules.length} bài (${done * 5}h)</div>
      <div><strong>Profile:</strong> <code>human</code> (cô lập)</div>
    `;
  }

  function boot() {
    initTheme();
    renderNav();
    renderStartTab();
    renderCatalogTab();
    renderSelectorTab();
    renderVietnamTab();
    renderAiTab();
    renderAcademyTab();
    renderPracticeTab();
    renderChecklistTab();
    renderSkillsTab();
    renderTemplatesTab();
    renderExtensionsTab();
    renderSoftwareTab();
    renderProgressTab();
    updateSidebarStats();
    switchTab("start");
  }

  document.addEventListener("DOMContentLoaded", boot);
})();
