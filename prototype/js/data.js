// AegisBid OS v3.0 — Prototype Dataset (Simulated Data · Aligned with Law 22/2023, Decree 214/2025, Circular 79/2025/TT-BTC & Decree 13/2023)
export const LEGAL_VERSION_NOTE = 'Luật Đấu thầu 22/2023/QH15 · NĐ 214/2025/NĐ-CP · Thông tư 79/2025/TT-BTC (hiệu lực từ 04/08/2025, thay thế TT 22/2024/TT-BKHĐT)';

export const BATCH_OPPORTUNITIES = [
  {
    id: 'IB2500489210-00',
    name: 'Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai (GĐ 2025–2026)',
    investor: 'Sở Khoa học và Công nghệ Tỉnh Đồng Nai',
    budget: '48,5 Tỷ',
    deadline: '08/01/2027',
    fitScore: 86,
    gapSummary: '1/2 HĐ tương tự hợp lệ trong 36 tháng (cần nạp thêm 1 HĐ ≥ 08/01/2024); 2 tiêu chí cần Pháp chế làm rõ & hoán đổi KTS trưởng.',
    recommendation: 'GO',
    hasDeepProfile: true,
    needsSharedArchitect: true
  },
  {
    id: 'IB2500491044-00',
    name: 'Hệ thống Kho dữ liệu Y tế & Cổng dịch vụ bệnh nhân thông minh',
    investor: 'Sở Y tế TP. Cần Thơ',
    budget: '22,0 Tỷ',
    deadline: '12/01/2027',
    fitScore: 82,
    gapSummary: 'Đáp ứng 90% kỹ thuật Cloud/ISO 27001; không phát hiện dấu hiệu hạn chế cạnh tranh; trùng lịch KTS trưởng với gói 48,5 Tỷ.',
    recommendation: 'GO',
    hasDeepProfile: true,
    needsSharedArchitect: true
  },
  {
    id: 'IB2500487712-00',
    name: 'Nâng cấp Trung tâm Giám sát An toàn không gian mạng (SOC) & SIEM',
    investor: 'ĐHQG TP. Hồ Chí Minh',
    budget: '31,5 Tỷ',
    deadline: '14/01/2027',
    fitScore: 74,
    gapSummary: 'Thiếu 01 HĐ tương tự mảng SOC ≥ 15 tỷ -> Ưu tiên tìm hợp đồng nghiệm thu hợp lệ hoặc liên danh (thuê chuyên gia lẻ không thay thế năng lực hợp đồng doanh nghiệp).',
    recommendation: 'CONDITIONAL',
    hasDeepProfile: false,
    needsSharedArchitect: false
  },
  {
    id: 'IB2500485309-00',
    name: 'Mua sắm thiết bị tường lửa lõi & chuyển mạch trung tâm khu vực',
    investor: 'Ban QLDA CNTT Miền Trung',
    budget: '65,0 Tỷ',
    deadline: '06/01/2027',
    fitScore: 61,
    gapSummary: 'Chờ Pháp chế rà soát 3 tiêu chí có dấu hiệu hạn chế cạnh tranh theo Điều 44 Luật 22/2023 & TT 79/2025/TT-BTC; hạn làm rõ sát.',
    recommendation: 'RISK',
    hasDeepProfile: false,
    needsSharedArchitect: false
  },
  {
    id: 'IB2500483901-00',
    name: 'Thi công cải tạo hạ tầng điện nhẹ & trạm biến áp trụ sở liên cơ quan',
    investor: 'Ban QLDA Đầu tư Xây dựng Tỉnh X',
    budget: '19,4 Tỷ',
    deadline: '10/01/2027',
    fitScore: 38,
    gapSummary: 'Yêu cầu chứng chỉ năng lực xây lắp hạng II ngoài ngành CNTT/SI -> Không đề xuất tham gia (NO-GO).',
    recommendation: 'NO_GO',
    hasDeepProfile: false,
    needsSharedArchitect: false
  }
];

export const TENDER_PROFILES = {
  'IB2500489210-00': {
    id: 'IB2500489210-00',
    shortName: 'Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai — Sở KH&CN Tỉnh Đồng Nai',
    name: 'Cung cấp, triển khai Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai phục vụ Chuyển đổi số Sở KH&CN Tỉnh Đồng Nai (2025–2026)',
    investor: 'Sở Khoa học và Công nghệ Tỉnh Đồng Nai',
    budgetShort: '48,5 Tỷ VNĐ',
    budgetVnd: '48.500.000.000 VNĐ',
    method: 'Đấu thầu rộng rãi qua mạng · 1 giai đoạn 2 túi hồ sơ',
    closingDate: '08/01/2027',
    cutoff36m: '08/01/2024',
    deadline: '09:00 ngày 08/01/2027',
    clarificationDeadline: '05/01/2027 (tối thiểu 3 ngày làm việc theo quy định hiện hành)',
    sourcePages: 186,
    scannedAppendices: 42,
    goNoGoScore: 86,
    audioSummary: 'Gói thầu 48,5 tỷ của Sở KH&CN Đồng Nai đạt điểm phù hợp sơ bộ 86/100 (dữ liệu mô phỏng). Lưu ý: NL-03 mới đạt 1/2 hợp đồng trong khung 36 tháng (từ 08/01/2024), còn 2 tiêu chí cần Pháp chế rà soát làm rõ và 4 điều kiện chặn cần xử lý trước khi xuất hồ sơ.'
  },
  'IB2500491044-00': {
    id: 'IB2500491044-00',
    shortName: 'Hệ thống Kho dữ liệu Y tế & Cổng dịch vụ bệnh nhân — Sở Y tế TP. Cần Thơ',
    name: 'Hệ thống Kho dữ liệu Y tế & Cổng dịch vụ bệnh nhân thông minh Sở Y tế TP. Cần Thơ',
    investor: 'Sở Y tế TP. Cần Thơ',
    budgetShort: '22,0 Tỷ VNĐ',
    budgetVnd: '22.000.000.000 VNĐ',
    method: 'Đấu thầu rộng rãi qua mạng · 1 giai đoạn 2 túi hồ sơ',
    closingDate: '12/01/2027',
    cutoff36m: '12/01/2024',
    deadline: '09:00 ngày 12/01/2027',
    clarificationDeadline: '08/01/2027',
    sourcePages: 142,
    scannedAppendices: 28,
    goNoGoScore: 82,
    audioSummary: 'Gói thầu 22,0 tỷ của Sở Y tế Cần Thơ đạt độ phù hợp 82/100, không ghi nhận dấu hiệu hạn chế cạnh tranh. Tuy nhiên cần phân bổ chuyên gia dự phòng Trần Q. T. (eKYC Verified) nếu Kiến trúc sư trưởng đã gán cho gói 48,5 tỷ.'
  }
};

export const ROLES = {
  executive: {
    id: 'executive',
    label: 'Giám đốc Kinh doanh (Executive)',
    smartUxNote: 'Chế độ mô phỏng SmartUX (Bản SDK thật kết hợp RBAC + hành vi): ưu tiên cơ hội Batch Triage, điều kiện xuất hồ sơ và Audio Brief 90s.',
    primaryAction: 'Xem Bảng Sàng lọc Cơ hội (Batch)',
    primaryTarget: 'go-triage'
  },
  bid_manager: {
    id: 'bid_manager',
    label: 'Bid Manager / Solutions Architect',
    smartUxNote: 'Chế độ mô phỏng SmartUX (Bản SDK thật kết hợp RBAC + hành vi): mở rộng Compliance Matrix, theo dõi Phụ lục sửa đổi & Citation Drafting.',
    primaryAction: 'Rà soát Ma trận & Phụ lục Sửa đổi',
    primaryTarget: 'go-shredder'
  },
  legal: {
    id: 'legal',
    label: 'Pháp chế & Kiểm toán Thầu',
    smartUxNote: 'Chế độ mô phỏng SmartUX (Bản SDK thật kết hợp RBAC + hành vi): ưu tiên rà soát dấu hiệu hạn chế cạnh tranh (Điều 44 Luật 22/2023 & TT 79/2025/TT-BTC) và công văn làm rõ.',
    primaryAction: 'Mở Dự thảo Công văn Làm rõ',
    primaryTarget: 'open-letter'
  }
};

export const ADDENDUM_DIFF = {
  versionFrom: 'E-HSMT v1.0 (22/12/2026)',
  versionTo: 'Phụ lục Sửa đổi số 01 · v1.1 (02/01/2027)',
  totalReqs: 7,
  affectedCount: 2,
  preservedCount: 5,
  changes: [
    {
      reqId: 'KT-11',
      changeType: 'Nâng ngưỡng SLA kỹ thuật',
      before: 'Hạ tầng Cloud cam kết SLA ≥ 99,95%.',
      after: 'Hạ tầng Cloud cam kết SLA ≥ 99,98% (kèm cam kết RPO ≤ 15 phút).',
      evidenceToRecheck: 'Vault:Cat-SovCloud-2025#p.14',
      owner: 'Solutions Architect',
      due: '04/01/2027'
    },
    {
      reqId: 'NL-03',
      changeType: 'Làm rõ mốc tính 36 tháng',
      before: '02 hợp đồng tương tự hoàn thành trong 03 năm gần nhất.',
      after: '02 hợp đồng tương tự nghiệm thu từ 08/01/2024 đến 08/01/2027 (lùi đúng 36 tháng từ ngày đóng thầu).',
      evidenceToRecheck: 'Vault:HD-2023-08 (22/09/2023 -> Ngoài hạn) · Cần nạp HĐ thay thế ≥ 08/01/2024',
      owner: 'Bid Manager',
      due: '04/01/2027'
    }
  ]
};

export const BASE_REQUIREMENTS = [
  {
    id: 'PL-01',
    category: 'Pháp lý, Bảo lãnh & Đồng bộ Webform',
    tier: 'pass_fail',
    title: 'Bảo đảm dự thầu: 727.500.000 VNĐ (1,5%), hiệu lực ≥ 150 ngày kể từ 08/01/2027; số liệu Webform khớp 100% biểu giá PDF',
    sourceLoc: 'E-HSMT Chương II · BDL Mục 18.2 (Trang 24)',
    ocrConfidence: '99.4%',
    isTrap: false,
    linkedFlags: ['RED-01', 'RED-01B'],
    vaultMatchUnresolved: '2 lỗi độc lập: (1) Dự thảo bảo lãnh ghi 138 ngày (thiếu 12 ngày so với 07/06/2027); (2) Webform 48.120.000.000 VNĐ lệch biểu PDF 48.135.000.000 VNĐ (chênh 15.000.000 VNĐ).',
    vaultMatchResolved: 'Đã xác minh đủ cả 2 điều kiện: Dự thảo bảo lãnh 155 ngày (đến 12/06/2027) & Webform khớp 100% PDF ở mức 48.120.000.000 VNĐ.',
    citation: 'Vault:BL-Draft-2026#p.1 · E-HSDT:Price#p.3',
    legalRef: 'Đối chiếu trực tiếp yêu cầu E-HSMT theo Luật 22/2023, NĐ 214/2025/NĐ-CP & Thông tư 79/2025/TT-BTC (mức cam kết Webform áp dụng cho gói bảo đảm < 50 triệu theo điều kiện mẫu; gói 727,5 triệu bắt buộc thư bảo lãnh hợp lệ & đồng nhất thể thức liên danh).'
  },
  {
    id: 'KT-07',
    category: 'Kỹ thuật Hạ tầng (Dấu hiệu hạn chế)',
    tier: 'trap',
    title: 'Thiết bị tường lửa lõi bắt buộc xuất xứ G7, chip ASIC chuyên dụng dòng "Forti-NP7X" hoặc tương đương tuyệt đối',
    sourceLoc: 'Phụ lục scan 03 · Thông số bảo mật (Trang 142 · SmartReader OCR)',
    ocrConfidence: '96.8%',
    isTrap: true,
    linkedFlags: [],
    vaultMatchUnresolved: 'Tiêu chí có dấu hiệu hạn chế cạnh tranh (nêu tên dòng chip riêng "Forti-NP7X"). Mời Pháp chế đối chiếu điều khoản & duyệt dự thảo đề nghị làm rõ.',
    vaultMatchResolved: 'Đã đưa vào dự thảo Công văn làm rõ chờ Pháp chế phê duyệt.',
    citation: 'Luật 22/2023 · Khoản 3 & 4 Điều 44 · Thông tư 79/2025/TT-BTC',
    legalRef: 'Khoản 3 Điều 44 Luật 22/2023/QH15 & hệ thống mẫu E-HSMT theo Thông tư 79/2025/TT-BTC (hiệu lực 04/08/2025) không cho phép nêu yêu cầu nhãn hiệu/xuất xứ gây hạn chế cạnh tranh; mời Pháp chế đối chiếu quy định chuyển tiếp và mẫu áp dụng cho gói thầu.'
  },
  {
    id: 'NS-02',
    category: 'Nhân sự Chủ chốt',
    tier: 'pass_fail',
    title: '01 Kiến trúc sư trưởng Cloud/Data: Đại học CNTT, ≥ 7 năm KN, chứng chỉ AWS SAP / VNPT Cloud Architect & ATTT',
    sourceLoc: 'E-HSMT Chương III · Mục 2.2 Nhân sự (Trang 47)',
    ocrConfidence: '99.1%',
    isTrap: false,
    linkedFlags: ['RED-02'],
    vaultMatchUnresolved: 'Kỹ sư Nguyễn M. H. đáp ứng chuyên môn nhưng TRÙNG LỊCH huy động 100% tại gói IB2500411802 đến 06/2027 ("nhân sự đeo nhiều tròng").',
    vaultMatchResolved: 'Đã hoán đổi sang chuyên gia Trần Q. T. (AWS SAP + VNPT Cloud Pro · VNPT eKYC Verified · lịch trống 100%).',
    citation: 'Vault:HR-Matrix-2026#row.4',
    legalRef: 'Quy định về nhân sự chủ chốt theo NĐ 214/2025/NĐ-CP & TT 79/2025/TT-BTC — cần đảm bảo tính khả thi huy động không chồng lấn dự án đang thực hiện.'
  },
  {
    id: 'KT-11',
    category: 'Kỹ thuật Cloud & ATTT',
    tier: 'scored',
    title: 'Hạ tầng Cloud đáp ứng ISO/IEC 27001, ISO/IEC 27017, An toàn thông tin Cấp độ 3 và SLA ≥ 99,95% (v1.1: 99,98%)',
    sourceLoc: 'E-HSMT Chương V · Yêu cầu kỹ thuật (Trang 98)',
    ocrConfidence: '98.9%',
    isTrap: false,
    linkedFlags: [],
    vaultMatchUnresolved: 'Đáp ứng: Kiến trúc Hybrid VNPT Cloud (ATTT Cấp 3, ISO 27001/27017) + AWS VPC Private. (Lưu ý: kiểm tra lại SLA 99,98% theo Phụ lục sửa đổi v1.1).',
    vaultMatchResolved: 'Đáp ứng 100% theo Phụ lục v1.1.',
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
    linkedFlags: ['RED-03'],
    vaultMatchUnresolved: '[MISSING EVIDENCE] Kho tài liệu hiện chưa có datasheet chứng nhận FIPS 140-2 Level 3 của module HSM đối tác.',
    vaultMatchResolved: 'Đã nạp & xác minh datasheet Thales Luna HSM v7.4 (FIPS 140-2 Level 3, hỗ trợ BYOK).',
    citation: 'Vault:DS-Thales-HSM-v7.4#p.3',
    legalRef: 'Cơ chế Citation Lock khóa cứng không cho LLM tự sinh cam kết khi thiếu datasheet gốc.'
  },
  {
    id: 'NL-03',
    category: 'Năng lực & Kinh nghiệm',
    tier: 'pass_fail',
    title: 'Tối thiểu 02 Hợp đồng tương tự ≥ 24,25 tỷ VNĐ nghiệm thu trong 36 tháng (từ 08/01/2024 đến 08/01/2027)',
    sourceLoc: 'E-HSMT Chương III · Mục 2.1 Kinh nghiệm (Trang 42)',
    ocrConfidence: '99.5%',
    isTrap: false,
    linkedFlags: ['NL03_CONTRACT'],
    vaultMatchUnresolved: '1/2 hợp đồng phù hợp · cần xác minh: HĐ 14/2024 (18/11/2024) Đạt; nhưng HĐ 08/2023 (22/09/2023) NGOÀI KHUNG 36 THÁNG (trước mốc 08/01/2024)!',
    vaultMatchResolved: '2/2 hợp đồng đạt chuẩn 36 tháng (≥ 08/01/2024): HĐ 14/2024 (18/11/2024 · 31,4 tỷ) & HĐ bổ sung 09/2024 (15/05/2024 · 26,5 tỷ).',
    citation: 'Vault:HD-2024-14#p.22',
    legalRef: 'Deterministic Date Engine kiểm soát mốc 36 tháng (08/01/2024–08/01/2027) theo quy định E-HSMT (Test sát biên: 07/01/2024 Loại · 08/01/2024 Đạt · 09/01/2024 Đạt).'
  },
  {
    id: 'NS-06',
    category: 'Nhân sự Chủ chốt (Dấu hiệu hạn chế)',
    tier: 'trap',
    title: 'Yêu cầu 03 kỹ sư thường trú có sổ BHXH tại công ty tối thiểu 12 tháng & chứng chỉ hãng X cấp trong 6 tháng gần nhất',
    sourceLoc: 'E-HSMT Chương III · Ghi chú bảng nhân sự (Trang 51)',
    ocrConfidence: '98.1%',
    isTrap: true,
    linkedFlags: [],
    vaultMatchUnresolved: 'Tiêu chí có dấu hiệu hạn chế cạnh tranh (yêu cầu BHXH 12 tháng sẵn tại công ty & chứng chỉ 06 tháng quá hẹp). Mời Pháp chế đối chiếu & duyệt làm rõ.',
    vaultMatchResolved: 'Đã đưa vào dự thảo Công văn làm rõ chờ Pháp chế phê duyệt.',
    citation: 'Điều 44 Luật 22/2023 · Thông tư 79/2025/TT-BTC',
    legalRef: 'Tiêu chí có dấu hiệu hạn chế cạnh tranh theo Điều 44 Luật 22/2023 & mẫu E-HSMT TT 79/2025/TT-BTC. Mời Pháp chế đối chiếu điều khoản áp dụng và duyệt dự thảo đề nghị làm rõ.'
  }
];

export const WAR_ROOM_TRANSCRIPT = {
  meetingTitle: 'Họp chốt Go/No-Go & Giải pháp Kỹ thuật — Gói IB2500489210-00',
  duration: '14:22 · SmartVoice STT (Mô phỏng)',
  summary: 'Ban Giám đốc thống nhất xem xét gói 48,5 tỷ. SA xác nhận kiến trúc Hybrid VNPT Cloud + AWS Private VPC. Pháp chế rà soát 2 tiêu chí có dấu hiệu hạn chế cạnh tranh (KT-07 & NS-06) theo Điều 44 Luật 22/2023 & TT 79/2025/TT-BTC. Bid Manager bổ sung 1 HĐ thay thế trong khung 36 tháng cho NL-03.',
  actionItems: [
    { id: 'ACT-1', reqId: 'KT-07', owner: 'Pháp chế', due: '27/12/2026', text: 'Rà soát & gửi làm rõ tiêu chí Forti-NP7X (KT-07) & BHXH 12 tháng (NS-06).' },
    { id: 'ACT-2', reqId: 'PL-01', owner: 'Tài chính', due: '28/12/2026', text: 'Gia hạn bảo lãnh lên 155 ngày & đối chiếu lại chênh lệch 15 Tr Webform↔PDF.' },
    { id: 'ACT-3', reqId: 'KT-14', owner: 'Solutions Architect', due: '28/12/2026', text: 'Nạp datasheet HSM FIPS 140-2 Level 3 & kiểm tra SLA 99,98% theo Phụ lục v1.1.' }
  ]
};

export const INITIAL_CONTRACTS = [
  {
    code: '14/2024/HĐKT',
    title: 'Triển khai Nền tảng Dữ liệu & Cloud Tập trung Sở TT&TT Bình Dương',
    value: '31.400.000.000 VNĐ',
    valueBillion: 31.4,
    completedDate: '18/11/2024',
    ocrSource: 'SmartReader OCR · Trang nghiệm thu #22'
  },
  {
    code: '08/2023/HĐKT',
    title: 'Xây dựng Hạ tầng Đám mây Lai & SOC cho Ban QLDA CNTT Miền Nam',
    value: '27.800.000.000 VNĐ',
    valueBillion: 27.8,
    completedDate: '22/09/2023',
    ocrSource: 'SmartReader OCR · Trang nghiệm thu #19'
  },
  {
    code: '03/2021/HĐKT',
    title: 'Nâng cấp Trung tâm Dữ liệu Khu vực Tây Nam Bộ',
    value: '29.100.000.000 VNĐ',
    valueBillion: 29.1,
    completedDate: '12/05/2021',
    ocrSource: 'SmartReader OCR · Trang nghiệm thu #14'
  }
];

export const STANDBY_VALID_CONTRACT = {
  code: '09/2024/HĐKT',
  title: 'Triển khai Hạ tầng Lưu trữ Tập trung & Nền tảng Dữ liệu Số Tỉnh Bà Rịa – Vũng Tàu',
  value: '26.500.000.000 VNĐ',
  valueBillion: 26.5,
  completedDate: '15/05/2024',
  ocrSource: 'SmartReader OCR · Trang nghiệm thu #17 (Đã đối chiếu hóa đơn GTGT)'
};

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
    ekycStatus: 'VNPT eKYC Verified (Chống giả mạo)',
    allocation: 'Sẵn sàng 100% (Chưa ràng buộc gói khác)',
    available: true
  },
  {
    name: 'Lê Thị P. A.',
    maskedId: '079194***209',
    fullId: '079194019209',
    role: 'Chuyên gia ATTT Cấp 3 (Đối tác Liên danh)',
    certs: 'CISSP · CEH · Chứng chỉ hành nghề ATTT · 7 năm KN',
    ekycStatus: 'VNPT eKYC Verified (Chống giả mạo)',
    allocation: 'Sẵn sàng 100%',
    available: true
  }
];

export const CLARIFICATION_LETTER_TEMPLATE = `CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
-----------------------------------
                                        TP. Hồ Chí Minh, ngày 26 tháng 12 năm 2026

Số: 128/2026/CV-ĐLR
V/v: Đề nghị làm rõ Hồ sơ mời thầu (E-HSMT) Gói thầu IB2500489210-00

Kính gửi: Sở Khoa học và Công nghệ Tỉnh Đồng Nai (Bên mời thầu)

Căn cứ Luật Đấu thầu số 22/2023/QH15 (và các văn bản sửa đổi, bổ sung), Nghị định số 214/2025/NĐ-CP và Thông tư số 79/2025/TT-BTC của Bộ Tài chính (hiệu lực từ 04/08/2025, thay thế Thông tư 22/2024/TT-BKHĐT) — [Pháp chế kiểm tra ngày phát hành & quy định chuyển tiếp áp dụng cho gói thầu];
Căn cứ Hồ sơ mời thầu (E-HSMT) gói thầu "Cung cấp, triển khai Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai" (Mã TBMT: IB2500489210-00);

Nhằm đảm bảo cạnh tranh công bằng, minh bạch và lập E-HSDT đáp ứng tốt nhất yêu cầu của Chủ đầu tư, Nhà thầu kính đề nghị Bên mời thầu xem xét làm rõ 02 nội dung sau:

1. Về thông số thiết bị tường lửa lõi tại Phụ lục 03 (Trang 142 E-HSMT — KT-07):
   - E-HSMT nêu yêu cầu "chip ASIC chuyên dụng dòng Forti-NP7X" và xuất xứ G7.
   - Tiêu chí này có dấu hiệu hạn chế cạnh tranh theo Khoản 3 Điều 44 Luật Đấu thầu số 22/2023/QH15 và hướng dẫn mẫu E-HSMT tại Thông tư 79/2025/TT-BTC. Kính đề nghị Bên mời thầu xác nhận việc chấp nhận các thiết bị tường lửa đáp ứng đầy đủ thông số thông lượng (Throughput ≥ 40 Gbps), tính năng bảo mật và tiêu chuẩn tương đương mà không giới hạn theo kiến trúc chip riêng của một hãng.

2. Về điều kiện nhân sự chủ chốt tại Chương III (Trang 51 E-HSMT — NS-06):
   - E-HSMT yêu cầu nhân sự có sổ BHXH tại công ty tối thiểu 12 tháng và chứng chỉ của hãng X cấp trong vòng 06 tháng gần nhất.
   - Kính đề nghị Bên mời thầu làm rõ cơ sở kỹ thuật và xác nhận chấp nhận nhân sự huy động hợp pháp (bao gồm chuyên gia hợp tác/liên danh) và các chứng chỉ chuyên môn tương đương còn nguyên hiệu lực pháp lý.

Trân trọng cảm ơn sự phối hợp của Quý Cơ quan!

                                        ĐẠI DIỆN HỢP PHÁP CỦA NHÀ THẦU
                                        [DỰ THẢO MÔ PHỎNG — Bắt buộc Pháp chế đối chiếu điều khoản & ký số]`;
