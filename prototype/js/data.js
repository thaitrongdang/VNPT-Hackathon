// Realistic Vietnamese E-HSMT & Sovereign Capability Vault Dataset (Compliant with Decree 13/2023/ND-CP)
export const ACTIVE_TENDER = {
  id: 'IB2500489210-00',
  name: 'Cung cấp, triển khai Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai phục vụ Chuyển đổi số Sở KH&CN Tỉnh Đồng Nai (2025–2026)',
  investor: 'Sở Khoa học và Công nghệ Tỉnh Đồng Nai',
  budgetVnd: '48.500.000.000 VNĐ',
  method: 'Đấu thầu rộng rãi qua mạng · 1 giai đoạn 2 túi hồ sơ',
  deadline: '09:00 ngày 08/01/2027',
  clarificationDeadline: '05/01/2027 (còn 3 ngày làm việc theo NĐ 24/2024)',
  sourcePages: 186,
  scannedAppendices: 42,
  goNoGoScore: 86,
  recommendedDecision: 'GO — NÊN THAM GIA (Có 2 điều khoản cần gửi làm rõ E-HSMT)',
  fitBreakdown: [
    { label: 'Tư cách hợp lệ & Pháp lý', score: 100, note: 'Đạt tuyệt đối theo Điều 5 Luật Đấu thầu 22/2023' },
    { label: 'Năng lực Tài chính (3 năm)', score: 95, note: 'Doanh thu TB 142 tỷ > yêu cầu 72,75 tỷ (BCTC kiểm toán)' },
    { label: 'Hợp đồng tương tự (≥ 24,25 tỷ)', score: 90, note: 'Khớp 2 hợp đồng triển khai Cloud/Data năm 2023–2024' },
    { label: 'Nhân sự chủ chốt (8 vị trí)', score: 78, note: '7/8 sẵn sàng; phát hiện 1 vị trí trùng lịch cần hoán đổi' },
    { label: 'Yêu cầu Kỹ thuật CNTT & ATTT Cấp 3', score: 82, note: '21/22 hạng mục đạt; 1 hạng mục HSM cần đính datasheet' }
  ]
};

export const ROLES = {
  executive: {
    id: 'executive',
    label: 'Giám đốc Kinh doanh (Executive)',
    smartUxNote: 'SmartUX đã tinh gọn giao diện: ưu tiên điểm Go/No-Go, Survival Score, biên lợi nhuận và Audio Briefing 90 giây.',
    primaryAction: 'Phê duyệt chủ trương Go/No-Go'
  },
  bid_manager: {
    id: 'bid_manager',
    label: 'Bid Manager / Solutions Architect',
    smartUxNote: 'SmartUX đã mở rộng chế độ kỹ thuật: ưu tiên Compliance Matrix, Citation-Locked Drafting và Voice War-Room.',
    primaryAction: 'Rà soát Ma trận Kỹ thuật & Minh chứng'
  },
  legal: {
    id: 'legal',
    label: 'Pháp chế & Kiểm toán Thầu',
    smartUxNote: 'SmartUX đã ưu tiên chế độ Pháp chế: nổi bật Trap Radar (Luật 22/2023 & NĐ 24/2024), eKYC nhân sự và Audit Log.',
    primaryAction: 'Duyệt Công văn Làm rõ E-HSMT'
  }
};

export const REQUIREMENTS = [
  {
    id: 'PL-01',
    category: 'Pháp lý & Bảo lãnh',
    tier: 'pass_fail',
    title: 'Bảo đảm dự thầu: 727.500.000 VNĐ (1,5%), hiệu lực ≥ 150 ngày kể từ ngày đóng thầu',
    sourceLoc: 'E-HSMT Chương II · BDL Mục 18.2 (Trang 24)',
    ocrConfidence: '99.4%',
    isTrap: false,
    status: 'missing',
    vaultMatch: 'Dự thảo Thư bảo lãnh Vietcombank đang ghi hiệu lực 138 ngày (thiếu 12 ngày).',
    citation: 'Vault:BL-Draft-2026#p.1',
    legalRef: 'Điều 14 Luật Đấu thầu 22/2023/QH15 — Thiếu ngày hiệu lực dẫn đến loại trực tiếp.'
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
    citation: 'Luật 22/2023 · Khoản 3 Điều 44 & Phụ lục 09 NĐ 24/2024',
    legalRef: 'Khoản 3 Điều 44 Luật Đấu thầu 22/2023/QH15 nghiêm cấm nêu yêu cầu cụ thể về nhãn hiệu, xuất xứ gây hạn chế cạnh tranh.'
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
    vaultMatch: 'Kỹ sư Nguyễn M. H. đáp ứng chuyên môn nhưng TRÙNG LỊCH huy động 100% tại gói IB2500411802 đến 06/2027.',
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
    vaultMatch: 'Đáp ứng 100%: HĐ số 14/2024/HĐKT (31,4 tỷ — đã nghiệm thu 11/2024) và HĐ số 08/2023/HĐKT (27,8 tỷ — đã nghiệm thu 09/2023).',
    citation: 'Vault:HD-2024-14#p.22',
    legalRef: 'Deterministic Rule Engine đã kiểm tra khung 36 tháng & hóa đơn/biên bản nghiệm thu hợp lệ.'
  },
  {
    id: 'NS-06',
    category: 'Nhân sự Chủ chốt (Bẫy)',
    tier: 'trap',
    title: 'Yêu cầu 03 kỹ sư thường trú tại hiện trường có chứng chỉ đặc thù của hãng X cấp trong vòng 6 tháng gần nhất',
    sourceLoc: 'E-HSMT Chương III · Ghi chú bảng nhân sự (Trang 51)',
    ocrConfidence: '98.1%',
    isTrap: true,
    status: 'trap',
    vaultMatch: 'Rủi ro hạn chế cạnh tranh: Thời hạn cấp chứng chỉ 6 tháng quá hẹp và mang tính đặc thù hãng.',
    citation: 'NĐ 24/2024 · Phụ lục 09 (Hành vi hạn chế cạnh tranh)',
    legalRef: 'Đề nghị chủ đầu tư làm rõ cơ sở kỹ thuật và chấp nhận chứng chỉ còn hiệu lực của các hãng tương đương.'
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
  summary: 'Ban Giám đốc thống nhất GO gói thầu 48,5 tỷ với biên lợi nhuận mục tiêu ≥ 14%. SA xác nhận dùng kiến trúc Hybrid VNPT Cloud + AWS Private VPC. Pháp chế chịu trách nhiệm gửi công văn làm rõ 2 điều khoản bẫy KT-07 & NS-06 trước 17:00 ngày 27/12.',
  actionItems: [
    { id: 'ACT-1', owner: 'Pháp chế', due: '27/12/2026', text: 'Gửi Công văn làm rõ điều khoản Forti-NP7X (KT-07) & chứng chỉ 6 tháng (NS-06) trên e-GP.' },
    { id: 'ACT-2', owner: 'Tài chính', due: '28/12/2026', text: 'Điều chỉnh Thư bảo lãnh Vietcombank từ 138 ngày lên 155 ngày để dư biên an toàn 5 ngày.' },
    { id: 'ACT-3', owner: 'Solutions Architect', due: '28/12/2026', text: 'Bổ sung datasheet HSM FIPS 140-2 Level 3 vào Vault để mở khóa mục KT-14.' }
  ]
};

export const AUDIT_RED_FLAGS = [
  {
    id: 'RED-01',
    agentId: 'legal',
    agentName: 'Agent 1 · Pháp lý & Bảo lãnh',
    engine: 'Deterministic Date/Value Rule Engine',
    severity: 'LOẠI TRỰC TIẾP',
    title: 'Thư bảo lãnh dự thầu thiếu 12 ngày hiệu lực (138 ngày < 150 ngày)',
    detail: 'Ngày đóng thầu 08/01/2027 + 150 ngày yêu cầu hiệu lực đến ít nhất 07/06/2027. Dự thảo bảo lãnh hiện tại hết hạn ngày 26/05/2027.',
    fixLabel: 'Cập nhật dự thảo bảo lãnh lên 155 ngày (đến 12/06/2027)',
    scoreDelta: 12,
    resolved: false
  },
  {
    id: 'RED-02',
    agentId: 'hr',
    agentName: 'Agent 2 · Năng lực & Xung đột Nhân sự',
    engine: 'Cross-Bid Graph + VNPT eKYC',
    severity: 'LOẠI TRỰC TIẾP',
    title: 'Xung đột lịch huy động Kiến trúc sư trưởng (Nguyễn M. H.)',
    detail: 'Nhân sự CCCD 079092***418 (xác thực VNPT eKYC hợp lệ, ẩn danh NĐ 13/2023) đang cam kết 100% thời gian tại gói IB2500411802 đến 06/2027. Đề xuất thay bằng Trần Q. T. (AWS SAP + ATTT, sẵn sàng 100%).',
    fixLabel: 'Hoán đổi sang Kỹ sư Trần Q. T. (đã xác thực eKYC)',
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
    role: 'Kiến trúc sư trưởng Cloud/Data',
    certs: 'AWS Solutions Architect Pro · ISO 27001 LA · 9 năm KN',
    ekycStatus: 'Đã xác thực VNPT eKYC (99,8%)',
    allocation: 'Bận 100% — Gói IB2500411802 (đến 06/2027)',
    available: false
  },
  {
    name: 'Trần Q. T.',
    maskedId: '001090***825',
    fullId: '001090032825',
    role: 'Kiến trúc sư trưởng Cloud/Data (Dự phòng)',
    certs: 'AWS Solutions Architect Pro · VNPT Cloud Pro · ATTT · 8 năm KN',
    ekycStatus: 'Đã xác thực VNPT eKYC (99,6%)',
    allocation: 'Sẵn sàng 100% (Chưa ràng buộc gói khác)',
    available: true
  },
  {
    name: 'Lê Thị P. A.',
    maskedId: '079194***209',
    fullId: '079194019209',
    role: 'Chuyên gia An toàn thông tin Cấp độ 3',
    certs: 'CISSP · CEH · Chứng chỉ hành nghề ATTT · 7 năm KN',
    ekycStatus: 'Đã xác thực VNPT eKYC (99,9%)',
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

Căn cứ Luật Đấu thầu số 22/2023/QH15 và Nghị định số 24/2024/NĐ-CP ngày 27/02/2024 của Chính phủ;
Căn cứ Hồ sơ mời thầu (E-HSMT) gói thầu "Cung cấp, triển khai Nền tảng Dữ liệu Tập trung & Hạ tầng Đám mây Lai phục vụ Chuyển đổi số Sở KH&CN Tỉnh Đồng Nai" (Mã TBMT: IB2500489210-00);

Nhằm đảm bảo cạnh tranh công bằng, minh bạch và lập E-HSDT đáp ứng tốt nhất yêu cầu của Chủ đầu tư, Nhà thầu kính đề nghị Bên mời thầu xem xét làm rõ 02 nội dung sau:

1. Về thông số thiết bị tường lửa lõi tại Phụ lục 03 (Trang 142 E-HSMT):
   - E-HSMT nêu yêu cầu "chip ASIC chuyên dụng dòng Forti-NP7X" và xuất xứ G7.
   - Căn cứ Khoản 3 Điều 44 Luật Đấu thầu số 22/2023/QH15 và Phụ lục 09 Nghị định 24/2024/NĐ-CP về các nội dung gây hạn chế cạnh tranh, kính đề nghị Bên mời thầu xác nhận việc chấp nhận các thiết bị tường lửa đáp ứng đầy đủ thông số thông lượng (Throughput ≥ 40 Gbps), tính năng bảo mật và tiêu chuẩn tương đương mà không bị giới hạn bởi tên kiến trúc chip riêng của một hãng.

2. Về thời hạn chứng chỉ nhân sự tại Chương III (Trang 51 E-HSMT):
   - E-HSMT yêu cầu chứng chỉ của hãng X phải được cấp trong vòng 06 tháng gần nhất.
   - Kính đề nghị Bên mời thầu làm rõ cơ sở kỹ thuật và xác nhận chấp nhận các chứng chỉ chuyên môn tương đương còn nguyên hiệu lực pháp lý của nhà sản xuất/tổ chức cấp chứng chỉ quốc tế.

Trân trọng cảm ơn sự phối hợp của Quý Cơ quan!

                                        ĐẠI DIỆN HỢP PHÁP CỦA NHÀ THẦU
                                        [Chờ Pháp chế rà soát & Ký số trước khi phát hành]`;
