// Realistic Vietnamese E-HSMT & Sovereign Capability Vault Dataset (Compliant with Law 22/2023, Decree 24/2024, Circular 22/2024 & Decree 13/2023)
export const BATCH_OPPORTUNITIES = [
  {
    id: 'IB2500489210-00',
    name: 'Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai (GĐ 2025–2026)',
    investor: 'Sở Khoa học và Công nghệ Tỉnh Đồng Nai',
    budget: '48,5 Tỷ',
    deadline: '08/01/2027',
    fitScore: 86,
    gapSummary: 'Đủ 2 HĐ tương tự & BCTC; cần làm rõ 2 bẫy Phụ lục 10 TT 22/2024 & đổi 1 KTS trưởng.',
    recommendation: 'GO',
    featured: true
  },
  {
    id: 'IB2500491044-00',
    name: 'Hệ thống Kho dữ liệu Y tế & Cổng dịch vụ bệnh nhân thông minh',
    investor: 'Sở Y tế TP. Cần Thơ',
    budget: '22,0 Tỷ',
    deadline: '12/01/2027',
    fitScore: 82,
    gapSummary: 'Đáp ứng 90% kỹ thuật Cloud/ISO 27001; nhân sự sẵn sàng 100%, 0 dấu hiệu cài cắm.',
    recommendation: 'GO',
    featured: false
  },
  {
    id: 'IB2500487712-00',
    name: 'Nâng cấp Trung tâm Giám sát An toàn không gian mạng (SOC) & SIEM',
    investor: 'ĐHQG TP. Hồ Chí Minh',
    budget: '31,5 Tỷ',
    deadline: '14/01/2027',
    fitScore: 74,
    gapSummary: 'Thiếu 01 HĐ tương tự mảng SOC ≥15 tỷ -> Đề xuất liên danh hoặc bổ sung chuyên gia thuê ngoài.',
    recommendation: 'CONDITIONAL',
    featured: false
  },
  {
    id: 'IB2500485309-00',
    name: 'Mua sắm thiết bị tường lửa lõi & chuyển mạch trung tâm khu vực',
    investor: 'Ban QLDA CNTT Miền Trung',
    budget: '65,0 Tỷ',
    deadline: '06/01/2027',
    fitScore: 61,
    gapSummary: 'Phát hiện 3 tiêu chí cài cắm nhãn hiệu/giấy ủy quyền trái Phụ lục 10 TT 22/2024; thời gian làm rõ gấp.',
    recommendation: 'RISK',
    featured: false
  },
  {
    id: 'IB2500483901-00',
    name: 'Thi công cải tạo hạ tầng điện nhẹ & trạm biến áp trụ sở liên cơ quan',
    investor: 'Ban QLDA Đầu tư Xây dựng Tỉnh X',
    budget: '19,4 Tỷ',
    deadline: '10/01/2027',
    fitScore: 38,
    gapSummary: 'Yêu cầu chứng chỉ năng lực xây lắp hạng II ngoài phạm vi ngành CNTT/SI -> Loại sớm.',
    recommendation: 'NO_GO',
    featured: false
  }
];

export const ACTIVE_TENDER = {
  id: 'IB2500489210-00',
  name: 'Cung cấp, triển khai Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai phục vụ Chuyển đổi số Sở KH&CN Tỉnh Đồng Nai (2025–2026)',
  investor: 'Sở Khoa học và Công nghệ Tỉnh Đồng Nai',
  budgetVnd: '48.500.000.000 VNĐ',
  method: 'Đấu thầu rộng rãi qua mạng · 1 giai đoạn 2 túi hồ sơ',
  deadline: '09:00 ngày 08/01/2027',
  clarificationDeadline: '05/01/2027 (tối thiểu 3 ngày làm việc theo NĐ 24/2024)',
  sourcePages: 186,
  scannedAppendices: 42,
  goNoGoScore: 86,
  recommendedDecision: 'GO — NÊN THAM GIA (Có 2 điều khoản cần gửi làm rõ E-HSMT)',
  fitBreakdown: [
    { label: 'Tư cách hợp lệ & Pháp lý', score: 100, note: 'Đạt tuyệt đối theo Điều 5 Luật Đấu thầu 22/2023/QH15' },
    { label: 'Năng lực Tài chính (3 năm)', score: 95, note: 'Doanh thu TB 142 tỷ > yêu cầu 72,75 tỷ (BCTC kiểm toán)' },
    { label: 'Hợp đồng tương tự (≥ 24,25 tỷ)', score: 90, note: 'Khớp 2 hợp đồng triển khai Cloud/Data năm 2023–2024' },
    { label: 'Nhân sự chủ chốt & Chuyên gia (8 vị trí)', score: 78, note: '7/8 sẵn sàng; 1 vị trí trùng lịch cần hoán đổi sang chuyên gia dự phòng' },
    { label: 'Yêu cầu Kỹ thuật CNTT & ATTT Cấp 3', score: 82, note: '21/22 hạng mục đạt; 1 hạng mục HSM bị Citation Lock chờ datasheet' }
  ]
};

export const ROLES = {
  executive: {
    id: 'executive',
    label: 'Giám đốc Kinh doanh (Executive)',
    smartUxNote: 'Chế độ mô phỏng SmartUX (Bản SDK thật kết hợp RBAC + telemetry hành vi): ưu tiên điểm Go/No-Go, Survival Score và Audio Brief 90s.',
    primaryAction: 'Phê duyệt chủ trương Go/No-Go'
  },
  bid_manager: {
    id: 'bid_manager',
    label: 'Bid Manager / Solutions Architect',
    smartUxNote: 'Chế độ mô phỏng SmartUX (Bản SDK thật kết hợp RBAC + telemetry hành vi): mở rộng Compliance Matrix, Citation-Locked Drafting & War-Room.',
    primaryAction: 'Rà soát Ma trận Kỹ thuật & Minh chứng'
  },
  legal: {
    id: 'legal',
    label: 'Pháp chế & Kiểm toán Thầu',
    smartUxNote: 'Chế độ mô phỏng SmartUX (Bản SDK thật kết hợp RBAC + telemetry hành vi): ưu tiên Trap Radar (Phụ lục 10 TT 22/2024), Webform Audit & eKYC.',
    primaryAction: 'Duyệt Công văn Làm rõ E-HSMT'
  }
};

export const REQUIREMENTS = [
  {
    id: 'PL-01',
    category: 'Pháp lý, Bảo lãnh & Đồng bộ Webform',
    tier: 'pass_fail',
    title: 'Bảo đảm dự thầu: 727.500.000 VNĐ (≥ 20 Tr -> bắt buộc bảo lãnh), hiệu lực ≥ 150 ngày; số liệu Webform khớp 100% PDF',
    sourceLoc: 'E-HSMT Chương II · BDL Mục 18.2 (Trang 24)',
    ocrConfidence: '99.4%',
    isTrap: false,
    status: 'missing',
    vaultMatch: 'Dự thảo Thư bảo lãnh Vietcombank chỉ ghi 138 ngày (thiếu 12 ngày) & biểu giá PDF lệch 15.000.000 VNĐ so với Webform e-GP.',
    citation: 'Vault:BL-Draft-2026#p.1',
    legalRef: 'Điều 14 Luật 22/2023 & NĐ 24/2024: Thiếu ngày bảo lãnh, lệch Webform↔PDF hoặc không đồng nhất thể thức bảo lãnh liên danh dẫn đến loại trực tiếp.'
  },
  {
    id: 'KT-07',
    category: 'Kỹ thuật Hạ tầng (Bẫy)',
    tier: 'trap',
    title: 'Thiết bị tường lửa lõi bắt buộc xuất xứ G7, chip ASIC chuyên dụng dòng "Forti-NP7X" hoặc tương đương tuyệt đối',
    sourceLoc: 'Phụ lục scan 03 · Thông số bảo mật (Trang 142 · SmartReader OCR)',
    ocrConfidence: '96.8%',
    isTrap: true,
    status: 'trap',
    vaultMatch: 'Cảnh báo cài cắm nhãn hiệu đặc thù ("Forti-NP7X"). Đề xuất gửi công văn làm rõ yêu cầu mở tiêu chuẩn hiệu năng tương đương.',
    citation: 'Luật 22/2023 · Khoản 3 & 4 Điều 44 · Phụ lục 10 TT 22/2024/TT-BKHĐT',
    legalRef: 'Khoản 3 Điều 44 Luật 22/2023 & Phụ lục 10 Thông tư 22/2024/TT-BKHĐT nghiêm cấm nêu nhãn hiệu/xuất xứ gây hạn chế cạnh tranh; Khoản 4 Điều 44 tuyên điều khoản này bị coi là vô hiệu.'
  },
  {
    id: 'NS-02',
    category: 'Nhân sự Chủ chốt',
    tier: 'pass_fail',
    title: '01 Kiến trúc sư trưởng Cloud/Data: Đại học CNTT, ≥ 7 năm KN, chứng chỉ AWS SAP / VNPT Cloud Architect & ATTT',
    sourceLoc: 'E-HSMT Chương III · Mục 2.2 Nhân sự (Trang 47)',
    ocrConfidence: '99.1%',
    isTrap: false,
    status: 'conflict',
    vaultMatch: 'Kỹ sư Nguyễn M. H. đáp ứng chuyên môn nhưng TRÙNG LỊCH huy động 100% tại gói IB2500411802 đến 06/2027 ("nhân sự đeo nhiều tròng").',
    citation: 'Vault:HR-Matrix-2026#row.4',
    legalRef: 'Nghị định 24/2024/NĐ-CP — Kê khai nhân sự trùng lịch thực hiện hợp đồng khác dẫn đến không đạt năng lực.'
  },
  {
    id: 'KT-11',
    category: 'Kỹ thuật Cloud & ATTT',
    tier: 'scored',
    title: 'Hạ tầng Cloud đáp ứng ISO/IEC 27001, ISO/IEC 27017, An toàn thông tin Cấp độ 3 và SLA ≥ 99,95%',
    sourceLoc: 'E-HSMT Chương V · Yêu cầu kỹ thuật (Trang 98)',
    ocrConfidence: '98.9%',
    isTrap: false,
    status: 'matched',
    vaultMatch: 'Đáp ứng 100%: Kiến trúc Hybrid trên VNPT Cloud (ATTT Cấp 3, ISO 27001/27017) kết hợp AWS VPC Private.',
    citation: 'Vault:Cat-SovCloud-2025#p.14',
    legalRef: 'Hạng mục chấm điểm kỹ thuật tối đa 15/100 điểm.'
  },
  {
    id: 'KT-14',
    category: 'Kỹ thuật Bảo mật Dữ liệu',
    tier: 'pass_fail',
    title: 'Module mã hóa khóa phần cứng HSM đạt chuẩn FIPS 140-2 Level 3, hỗ trợ quản lý khóa khách hàng (BYOK)',
    sourceLoc: 'Phụ lục scan 04 · Bảng yêu cầu ATTT (Trang 159 · SmartReader OCR)',
    ocrConfidence: '95.2%',
    isTrap: false,
    status: 'missing',
    vaultMatch: '[MISSING EVIDENCE] Kho tài liệu hiện chưa có datasheet chứng nhận FIPS 140-2 Level 3 của module HSM đối tác.',
    citation: null,
    legalRef: 'Cơ chế Citation Lock đã khóa không cho LLM tự sinh cam kết khi thiếu datasheet gốc.'
  },
  {
    id: 'NL-03',
    category: 'Năng lực & Kinh nghiệm',
    tier: 'pass_fail',
    title: 'Tối thiểu 02 Hợp đồng tương tự giá trị ≥ 24,25 tỷ VNĐ hoàn thành trong 03 năm gần nhất kèm Biên bản nghiệm thu',
    sourceLoc: 'E-HSMT Chương III · Mục 2.1 Kinh nghiệm (Trang 42)',
    ocrConfidence: '99.5%',
    isTrap: false,
    status: 'matched',
    vaultMatch: 'Đáp ứng 100%: HĐ số 14/2024/HĐKT (31,4 tỷ — nghiệm thu 11/2024) và HĐ số 08/2023/HĐKT (27,8 tỷ — nghiệm thu 09/2023).',
    citation: 'Vault:HD-2024-14#p.22',
    legalRef: 'Deterministic Rule Engine đã kiểm tra khung 36 tháng & đủ hóa đơn/biên bản nghiệm thu.'
  },
  {
    id: 'NS-06',
    category: 'Nhân sự Chủ chốt (Bẫy)',
    tier: 'trap',
    title: 'Yêu cầu 03 kỹ sư thường trú có sổ BHXH tại công ty tối thiểu 12 tháng & chứng chỉ hãng X cấp trong 6 tháng gần nhất',
    sourceLoc: 'E-HSMT Chương III · Ghi chú bảng nhân sự (Trang 51)',
    ocrConfidence: '98.1%',
    isTrap: true,
    status: 'trap',
    vaultMatch: 'Rủi ro hạn chế cạnh tranh kép: Ép thời gian đóng BHXH sẵn tại công ty và giới hạn chứng chỉ 6 tháng quá hẹp.',
    citation: 'Phụ lục 10 Thông tư 22/2024/TT-BKHĐT (Tiêu chí hạn chế cạnh tranh)',
    legalRef: 'Theo Phụ lục 10 TT 22/2024/TT-BKHĐT & Khoản 4 Điều 44 Luật 22/2023, yêu cầu nhân sự phải đóng BHXH sẵn tại nhà thầu là tiêu chí hạn chế cạnh tranh bị coi là vô hiệu.'
  }
];

export const DRAFT_ITEMS = [
  {
    code: 'KT-11',
    requirement: 'Hạ tầng Cloud đạt chuẩn ISO/IEC 27001, ISO/IEC 27017, ATTT Cấp độ 3 và cam kết SLA ≥ 99,95%.',
    compliance: 'Đáp ứng đầy đủ',
    draftText: 'Nhà thầu triển khai lớp dữ liệu nhạy cảm trên phân vùng VNPT Cloud đạt chứng nhận ISO/IEC 27001, ISO/IEC 27017 và hồ sơ ATTT cấp độ 3; kiến trúc Active-Active đa vùng sẵn sàng đảm bảo SLA 99,97% kèm cơ chế sao lưu tự động RPO ≤ 15 phút.',
    citations: ['Vault:Cat-SovCloud-2025#p.14', 'Vault:Cert-ATTT-L3#p.2'],
    locked: false
  },
  {
    code: 'NL-03',
    requirement: 'Kê khai 02 hợp đồng tương tự ≥ 24,25 tỷ VNĐ hoàn thành trong vòng 3 năm gần nhất.',
    compliance: 'Đáp ứng đầy đủ',
    draftText: '1) Hợp đồng 14/2024/HĐKT với Sở TT&TT Bình Dương (31,4 tỷ VNĐ, nghiệm thu ngày 18/11/2024). 2) Hợp đồng 08/2023/HĐKT với Ban QLDA CNTT Miền Nam (27,8 tỷ VNĐ, nghiệm thu ngày 22/09/2023). Toàn bộ hóa đơn GTGT và biên bản thanh lý đính kèm đồng bộ Webform e-GP.',
    citations: ['Vault:HD-2024-14#p.22', 'Vault:HD-2023-08#p.19'],
    locked: false
  },
  {
    code: 'KT-14',
    requirement: 'Module mã hóa khóa phần cứng HSM đạt chuẩn FIPS 140-2 Level 3, hỗ trợ quản lý khóa khách hàng (BYOK).',
    compliance: 'Đang khóa — Thiếu minh chứng',
    draftText: '[BỊ KHÓA BỞI CITATION LOCK] AegisBid OS từ chối tự sinh cam kết thông số FIPS 140-2 Level 3 do chưa tìm thấy chứng chỉ/datasheet hợp lệ trong Sovereign Vault. Vui lòng tải datasheet nhà cung cấp HSM để mở khóa.',
    citations: [],
    locked: true
  }
];

export const WAR_ROOM_TRANSCRIPT = {
  meetingTitle: 'Họp chốt Go/No-Go & Giải pháp Kỹ thuật — Gói IB2500489210-00',
  duration: '14:22 · SmartVoice STT (Độ chính xác 97,6%)',
  summary: 'Ban Giám đốc thống nhất GO gói thầu 48,5 tỷ với biên lợi nhuận mục tiêu ≥ 14%. SA xác nhận dùng kiến trúc Hybrid VNPT Cloud + AWS Private VPC. Pháp chế gửi công văn làm rõ 2 điều khoản bẫy KT-07 & NS-06 theo Phụ lục 10 TT 22/2024 trước 17:00 ngày 27/12.',
  actionItems: [
    { id: 'ACT-1', owner: 'Pháp chế', due: '27/12/2026', text: 'Gửi Công văn làm rõ điều khoản Forti-NP7X (KT-07) & yêu cầu BHXH 12 tháng (NS-06) theo Phụ lục 10 TT 22/2024.' },
    { id: 'ACT-2', owner: 'Tài chính', due: '28/12/2026', text: 'Gia hạn Thư bảo lãnh Vietcombank lên 155 ngày & khớp lại chênh lệch 15 triệu giữa Webform e-GP và bảng giá PDF.' },
    { id: 'ACT-3', owner: 'Solutions Architect', due: '28/12/2026', text: 'Bổ sung datasheet HSM FIPS 140-2 Level 3 vào Vault để mở khóa mục KT-14.' }
  ]
};

export const AUDIT_RED_FLAGS = [
  {
    id: 'RED-01',
    agentId: 'legal',
    agentName: 'Agent 1 · Pháp lý, Bảo lãnh & Webform↔PDF',
    engine: 'Deterministic Date/Value & Cross-Check Engine',
    severity: 'LOẠI TRỰC TIẾP',
    title: 'Bảo lãnh thiếu 12 ngày hiệu lực (138 < 150) & lệch Webform↔PDF 15 Tr',
    detail: '1) Hạn bảo lãnh 26/05/2027 thiếu 12 ngày so với 07/06/2027 (≥20Tr bắt buộc thư bảo lãnh; nếu liên danh phải đồng nhất thể thức điện tử/giấy theo NĐ 24/2024). 2) Tổng giá biểu PDF lệch 15.000.000 VNĐ so với Webform e-GP.',
    fixLabel: 'Gia hạn bảo lãnh lên 155 ngày & đồng bộ giá Webform↔PDF',
    scoreDelta: 12,
    resolved: false
  },
  {
    id: 'RED-02',
    agentId: 'hr',
    agentName: 'Agent 2 · Năng lực & Xung đột Nhân sự',
    engine: 'Cross-Bid Graph + VNPT eKYC (Chuyên gia/Liên danh)',
    severity: 'LOẠI TRỰC TIẾP',
    title: 'Xung đột lịch huy động Kiến trúc sư trưởng (Nguyễn M. H.)',
    detail: 'Kỹ sư nội bộ Nguyễn M. H. đang cam kết 100% thời gian tại gói IB2500411802 đến 06/2027. Đề xuất thay bằng chuyên gia hợp tác/liên danh Trần Q. T. (CCCD 001090***825 — đã xác thực giấy tờ/chứng chỉ qua VNPT eKYC, ẩn danh NĐ 13/2023, sẵn sàng 100%).',
    fixLabel: 'Hoán đổi sang Chuyên gia Trần Q. T. (eKYC Verified)',
    scoreDelta: 10,
    resolved: false
  },
  {
    id: 'RED-03',
    agentId: 'tech',
    agentName: 'Agent 3 · Kỹ thuật & Citation Lock',
    engine: 'SmartBot RAG + Citation Verifier',
    severity: 'CHẶN XUẤT HỒ SƠ',
    title: 'Mục KT-14 (HSM FIPS 140-2 Level 3) chưa có datasheet gốc',
    detail: 'Hệ thống phát hiện 1/22 hạng mục kỹ thuật chưa có trích dẫn tài liệu nguồn [Source#Page]. Đính kèm datasheet Thales Luna HSM v7.4 (đối tác phân phối đã ký thỏa thuận) để mở khóa.',
    fixLabel: 'Đính kèm Datasheet HSM FIPS 140-2 L3 vào Vault & mở khóa KT-14',
    scoreDelta: 7,
    resolved: false
  }
];

export const VAULT_PERSONNEL = [
  {
    name: 'Nguyễn M. H.',
    maskedId: '079092***418',
    fullId: '079092014418',
    role: 'Kiến trúc sư trưởng (Nhân sự nội bộ)',
    certs: 'AWS Solutions Architect Pro · ISO 27001 LA · 9 năm KN',
    ekycStatus: 'Hồ sơ HR nội bộ (Đã đối chiếu)',
    allocation: 'Bận 100% — Gói IB2500411802 (đến 06/2027)',
    available: false
  },
  {
    name: 'Trần Q. T.',
    maskedId: '001090***825',
    fullId: '001090032825',
    role: 'Kiến trúc sư Cloud (Chuyên gia thuê ngoài / Liên danh)',
    certs: 'AWS Solutions Architect Pro · VNPT Cloud Pro · ATTT · 8 năm KN',
    ekycStatus: 'VNPT eKYC Verified (99,6% · Chống giả mạo)',
    allocation: 'Sẵn sàng 100% (Chưa ràng buộc gói khác)',
    available: true
  },
  {
    name: 'Lê Thị P. A.',
    maskedId: '079194***209',
    fullId: '079194019209',
    role: 'Chuyên gia ATTT Cấp 3 (Đối tác Liên danh)',
    certs: 'CISSP · CEH · Chứng chỉ hành nghề ATTT · 7 năm KN',
    ekycStatus: 'VNPT eKYC Verified (99,9% · Chống giả mạo)',
    allocation: 'Sẵn sàng 100%',
    available: true
  }
];

export const VAULT_CONTRACTS = [
  {
    code: '14/2024/HĐKT',
    title: 'Triển khai Nền tảng Dữ liệu & Cloud Tập trung Sở TT&TT Bình Dương',
    value: '31.400.000.000 VNĐ',
    completedDate: '18/11/2024',
    validity: 'Hợp lệ (Trong khung 3 năm · Đủ nghiệm thu + Hóa đơn)',
    ocrSource: 'SmartReader OCR · 48 trang'
  },
  {
    code: '08/2023/HĐKT',
    title: 'Xây dựng Hạ tầng Đám mây Lai & SOC cho Ban QLDA CNTT Miền Nam',
    value: '27.800.000.000 VNĐ',
    completedDate: '22/09/2023',
    validity: 'Hợp lệ (Trong khung 3 năm · Đủ nghiệm thu + Hóa đơn)',
    ocrSource: 'SmartReader OCR · 36 trang'
  },
  {
    code: '03/2021/HĐKT',
    title: 'Nâng cấp Trung tâm Dữ liệu Khu vực Tây Nam Bộ',
    value: '29.100.000.000 VNĐ',
    completedDate: '12/05/2021',
    validity: 'Quá hạn 3 năm (Rule Engine tự loại khỏi đề xuất)',
    ocrSource: 'SmartReader OCR · 41 trang'
  }
];

export const CLARIFICATION_LETTER_TEMPLATE = `CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
-----------------------------------
                                        TP. Hồ Chí Minh, ngày 26 tháng 12 năm 2026

Số: 128/2026/CV-ĐLR
V/v: Đề nghị làm rõ Hồ sơ mời thầu (E-HSMT) Gói thầu IB2500489210-00

Kính gửi: Sở Khoa học và Công nghệ Tỉnh Đồng Nai (Bên mời thầu)

Căn cứ Luật Đấu thầu số 22/2023/QH15, Nghị định số 24/2024/NĐ-CP ngày 27/02/2024 của Chính phủ và Thông tư số 22/2024/TT-BKHĐT ngày 17/11/2024 của Bộ Kế hoạch và Đầu tư;
Căn cứ Hồ sơ mời thầu (E-HSMT) gói thầu "Cung cấp, triển khai Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai phục vụ Chuyển đổi số Sở KH&CN Tỉnh Đồng Nai" (Mã TBMT: IB2500489210-00);

Nhằm đảm bảo cạnh tranh công bằng, minh bạch và lập E-HSDT đáp ứng tốt nhất yêu cầu của Chủ đầu tư, Nhà thầu kính đề nghị Bên mời thầu xem xét làm rõ 02 nội dung sau:

1. Về thông số thiết bị tường lửa lõi tại Phụ lục 03 (Trang 142 E-HSMT):
   - E-HSMT nêu yêu cầu "chip ASIC chuyên dụng dòng Forti-NP7X" và xuất xứ G7.
   - Căn cứ Khoản 3 & Khoản 4 Điều 44 Luật Đấu thầu số 22/2023/QH15 và Phụ lục 10 Thông tư 22/2024/TT-BKHĐT (danh mục tiêu chí hạn chế cạnh tranh bị coi là vô hiệu), kính đề nghị Bên mời thầu xác nhận việc chấp nhận các thiết bị tường lửa đáp ứng đầy đủ thông số thông lượng (Throughput ≥ 40 Gbps), tính năng bảo mật và tiêu chuẩn tương đương mà không bị giới hạn bởi tên kiến trúc chip riêng của một hãng.

2. Về điều kiện nhân sự chủ chốt tại Chương III (Trang 51 E-HSMT):
   - E-HSMT yêu cầu nhân sự có sổ BHXH tại công ty tối thiểu 12 tháng và chứng chỉ của hãng X cấp trong vòng 06 tháng gần nhất.
   - Căn cứ Phụ lục 10 Thông tư 22/2024/TT-BKHĐT, kính đề nghị Bên mời thầu xác nhận chấp nhận nhân sự huy động hợp pháp (bao gồm chuyên gia hợp tác/liên danh) và các chứng chỉ chuyên môn tương đương còn nguyên hiệu lực pháp lý.

Trân trọng cảm ơn sự phối hợp của Quý Cơ quan!

                                        ĐẠI DIỆN HỢP PHÁP CỦA NHÀ THẦU
                                        [Chờ Pháp chế rà soát & Ký số trước khi phát hành]`;
