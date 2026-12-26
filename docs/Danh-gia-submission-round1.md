# Đánh giá hồ sơ AegisBid OS vòng 1

**Nhóm Hustler · Track 1 · Chủ đề 06 · 26/12/2026**

Đánh giá cả 5 tệp trong [submission_round1 tại bản 34ecdc7](https://github.com/thaitrongdang/VNPT-Hackathon/tree/34ecdc76820942f60dbdd76d1e93708dead7b6fc/submission_round1). Phần nhận xét về bản trình chiếu mới được ghi riêng. Điểm dưới đây là nhận định độc lập để nhóm tự rà soát trước khi nộp.

## Nhận định nhanh

**78/100.** Câu chuyện đáng nhớ nhất là một gói thầu 48,5 tỷ đồng được chấm phù hợp 86/100 nhưng thư bảo lãnh thiếu 12 ngày. Đội thầu có thể tìm ra yêu cầu gốc, giao người sửa và kiểm tra bản mới. Tình huống này cho thấy rõ ai dùng AegisBid và người đó sẽ làm gì tiếp theo.

Phần yếu nhất là cơ sở của các con số. Nhóm có thể chứng minh bản mẫu chặn xuất báo cáo khi còn lỗi. Nhóm chưa có phép đo thực địa để khẳng định một đội thầu sẽ giảm 60% giờ công hay thu lợi gấp 10,6 đến 18,8 lần phí phần mềm.

### Nếu chỉ còn thời gian sửa ba việc

1. **Khóa kết quả Excel khi dữ liệu chưa đủ.** Hiện chỉ hai ô trên hai hàng khác nhau đã có thể tạo ra một tỷ lệ tiết kiệm. Xem phép thử cụ thể ở mục 04.
2. **Tách kết quả đã kiểm thử khỏi dự phóng trên hai bìa đề xuất.** Ghi rõ 19 bài kiểm thử đánh giá hành vi bản mẫu. Gắn nhãn giả định cho 52 giờ và mục tiêu cho 20,8 giờ. Dùng cùng cách diễn đạt trong cả hai ngôn ngữ.
3. **Chứng minh nhu cầu và khác biệt.** Nếu có hồ sơ cũ được phép dùng, bổ sung một bảng giờ công thực tế đã ẩn danh, tên vai trò người xác nhận và cách tính. Với từng tính năng so sánh, ghi nguồn, ngày kiểm tra và trạng thái đã chạy hay dự kiến. Khi chưa có dữ liệu, giữ nguyên nhãn giả định.

## Chấm thử theo sáu tiêu chí

Trọng số lấy từ [thể lệ VNPT AI Hackathon, Track 1 vòng 1](https://vnptai.io/sovereign-intelligence-now). Cột điểm là đánh giá của người rà soát đối với bộ hồ sơ gốc.

| Tiêu chí | Điểm | Căn cứ và phần nên bổ sung |
|---|---:|---|
| Tính phù hợp | 15/20 | Chọn đúng nhóm nhà thầu công nghệ cần xử lý nhiều gói song song. Riêng phần xác thực vấn đề có trọng số 10 điểm, nên bổ sung nhật ký thời gian hoặc phỏng vấn có thể đối chiếu. |
| Giá trị và tiềm năng ứng dụng | 11/15 | Mô hình giữ nguyên quỹ 2.496 giờ và tách giờ dư. Cần kiểm chứng khả năng tìm thêm gói phù hợp, tỷ lệ trúng và giá trị giờ dư. |
| Đổi mới sáng tạo | 11/15 | Kiểm tra lịch huy động chéo và đối chiếu Webform với PDF là hai ví dụ tốt. Bảng tự chấm đang gộp tính năng dự kiến với tính năng có thể trình diễn. |
| Phương pháp AI | 21/25 | Phân công rõ việc đọc hồ sơ, tìm nguồn và kiểm tra số bằng quy tắc. Cần một ca đọc sai cột có đáp án tham chiếu và cách ghi nhận sai số. |
| Thiết kế và kiến trúc | 13/15 | Có luồng thao tác cụ thể, trạng thái theo gói và phương án tích hợp. Nên vẽ rõ tài liệu nào rời kho để gửi sang dịch vụ AI. |
| Khả thi và quản trị rủi ro | 7/10 | Có kế hoạch kiểm thử và cách xử lý khi dịch vụ gặp lỗi. Cần xác nhận nguồn của 10 hồ sơ, quyền dùng, thời hạn giữ và người chịu trách nhiệm xóa. |
| **Tổng** | **78/100** | Điểm tham khảo, không dự báo kết quả tuyển chọn. |

[Tiêu chí 3.2 của ban tổ chức](https://vnptai.io/sovereign-intelligence-now) đề cập mức khác biệt từ 30% tính năng cốt lõi khi đã có giải pháp tương tự. Với 9 tiêu chí của nhóm, hãy chọn 3 khác biệt cụ thể để đối chiếu trên cùng một tình huống. Ba tiêu chí trên chín tương ứng 33,3% theo cách đếm đơn giản. Ban giám khảo vẫn cần xem căn cứ cho từng tiêu chí.

## 01 và 02. Hai bản đề xuất tiếng Việt và tiếng Anh

Hai bản cùng 14 trang, khớp ở ví dụ Đồng Nai, bảng giờ công và phép thử vòng 2. Nên giữ bảng phân bổ 52 giờ ở trang 4 và hai ảnh trước, sau khi xử lý ở trang 12. Cặp ảnh giải thích rõ nhất vì sao điểm rà soát cao vẫn chưa đủ để xuất báo cáo.

**Ưu tiên sửa trước khi nộp**

1. **Trang 1–2, 10 và 14.** Trang 2 và 10 nói rõ vòng 1 dùng dữ liệu mô phỏng. Trang bìa lại đặt dự phóng lợi ích gấp 10,6–18,8 lần phí cạnh kết quả kiểm thử. Tách thành “Đã kiểm thử trên bản mẫu” và “Dự phóng cần kiểm chứng”. Gọi mức giảm 83,3% là thay đổi điểm rủi ro do nhóm tự chấm. Chỉ giữ cụm “kiểm toán độc lập” nếu có báo cáo đi kèm.
2. **Trang 3–4 và 14.** Nhóm đang gộp nhiều báo vào một dòng tham khảo. Gắn tên bài, ngày và đường dẫn cho tỷ lệ bị loại 20–50% và các số liệu đấu thầu. Ghi rõ 99,99% tính trên gói đủ điều kiện, còn 106.113/124.304 tính trên toàn bộ gói đăng tải, khoảng 85,4%.
3. **Trang 6, 9, 11–13.** Gắn nhãn “nhóm tự đối chiếu” cho bảng cạnh tranh. Thay câu “tiết kiệm 71% công sức” bằng “chỉ cần rà lại 2 trong 7 điều khoản”. Bổ sung bằng chứng cho WCAG 2.1 AA và vị trí lưu dữ liệu của từng phương án triển khai. “Ngày 4” đang bao gồm cả 1 và 2/1, nên gọi là bốn chặng.
4. **Trang 8–12.** Chữ sơ đồ chỉ khoảng 5 pt, bảng khoảng 7,5 pt trong khi cuối trang còn trống. Tăng cỡ chữ, phóng to phần giao diện minh họa. Bản Anh nên có chú thích dịch các nút tiếng Việt quan trọng, chẳng hạn “Xuất báo cáo JSON” (Export JSON report).

## 03. Bản trình chiếu

**Bản gốc.** Trang bìa đặt nhiều chỉ số cạnh nhau trước khi người xem biết đội thầu đang gặp lỗi gì. Trang 7 có tiêu đề xuống dòng đè lên dòng giải thích khi mở bằng PowerPoint. Các ảnh chụp toàn màn hình và biểu đồ dạng ảnh buộc người nghe vừa đọc chữ nhỏ vừa theo dõi người nói. Chưa có ghi chú thuyết trình.

**Bản đã chỉnh.** Giữ 14 trang tỷ lệ 16:9 và nhận diện AegisBid. Bảy ảnh từ bản mẫu tập trung vào thông tin cần đối chiếu. Hai biểu đồ có dữ liệu Excel nhúng, năm bảng sửa trực tiếp được trong PowerPoint. Mỗi trang có ghi chú trình bày và nguồn.

| Trang mới | Câu chuyện cần kể |
|---|---|
| 1–2 | Giới thiệu người dùng và phân bổ giờ công theo năm khâu. Nói rõ đây là ước tính. |
| 3–6 | Theo gói Đồng Nai từ lúc phát hiện thiếu 12 ngày đến lúc xử lý đủ 5 phép kiểm. Phân biệt điểm phù hợp 86/100, điểm rà soát 68% rồi 97% và điều kiện mở báo cáo. |
| 7–9 | Lấy một hợp đồng làm ví dụ. AI tìm giá trị và ngày nghiệm thu, phần mềm kiểm ngưỡng 24,25 tỷ đồng và khoảng 36 tháng. Hai tích hợp chính dự kiến là SmartReader và SmartBot+. |
| 10–12 | Trình bày phạm vi so sánh, cách tiếp cận đội thầu công nghệ và các giả định của mô hình. Để phần thuyết minh chi tiết trong ghi chú. |
| 13–14 | Nêu rõ cần đo gì trên 10 hồ sơ. Quay lại thư bảo lãnh đã được sửa và người có quyền ký nộp. |

**Khi trình bày ngắn**, ưu tiên các trang 1, 3, 5, 6, 7, 12, 13 và 14. Giữ bảng so sánh và hạ tầng để trả lời câu hỏi. Bản PDF xem nhanh không chứa ghi chú của người thuyết trình.

**Khi sửa số trong biểu đồ.** Trên bản sao thử nghiệm, sau khi điều khiển PowerPoint tự động để sửa dữ liệu, có lúc cột vẫn giữ số cũ. Nếu gặp tình trạng này, vào Chart Design → Select Data và chọn lại vùng dữ liệu. Biểu đồ trang 2 dùng cột A làm nhãn, B và D làm số liệu từ hàng 2 đến 6. Trang 11 dùng cột A làm năm và B làm doanh thu từ hàng 2 đến 4. Trong bản bàn giao, các số khớp với tệp 04.

**Lưu ý khi cập nhật repo.** Tệp `scripts/build_pitch_deck.py` vẫn tạo bố cục cũ và ghi thẳng vào tệp 03. Giữ bản PowerPoint đã chỉnh riêng trước khi chạy lại lệnh tạo slide. Dòng mô tả tệp 03 trong README cũng đang nói về bản gốc.

## 04. Mô hình tài chính và kiểm chứng

Cả 186 ô công thức trên 6 trang tính đều có kết quả lưu sẵn, gồm 171 số và 15 thông báo chờ đo hoặc mục tiêu. Không thấy mã lỗi Excel. Tính lại hai kịch bản cho kết quả khớp với `0_Executive_Dashboard!C12:C13`.

**1. Sửa điều kiện công bố kết quả.** `4_AI_Eval_Metrics_KPI!B31:G31` ghi “đủ 10/10” nhưng từng cột chỉ cần một số. Đã thử trên bản sao bằng Microsoft Excel. Khi nhập 100 phút vào C21 và 40 phút vào D22, E21 lẫn E22 đều còn ghi “Chờ đo V2” nhưng E31 đã trả về −60%. Hai lần đo thuộc hai hồ sơ khác nhau. Chỉ tổng hợp khi đủ 10 cặp thời gian dương cùng mã hồ sơ và đủ dữ liệu lỗi, trích dẫn.

**2. Kiểm tra lại độ nhạy.** `2_Customer_ROI_Unit_Econ!C19:D31` cho lợi ích ròng gấp 10,58–18,76 lần phí Pro 72 triệu đồng/năm. Mô hình định giá giờ dư 450.000 đồng/giờ và quy 15% lợi nhuận tăng thêm cho phần mềm. Bảng B62:E64 lại dùng B26 nên sửa C26 hoặc D26 không cập nhật bảng tương ứng. Trên bản sao, hạ C26 từ 15% xuống 5% làm C30 đổi từ 18,76 xuống 7,67 nhưng E63 vẫn là 15,435. Nên liên kết cùng giả định hoặc ghi rõ bảng độ nhạy dùng một kịch bản độc lập. Thêm ca giữ 48 hồ sơ, tỷ lệ trúng 18%, giờ dư không tạo doanh thu. Khi đó đội thầu mất 72 triệu đồng phí.

**3. Ghi đúng phạm vi.** `1_TAM_SAM_SOM!B30:F37` lấy 650 khách đa ngành chia cho 13.590 doanh nghiệp CNTT, ra 4,78%. Cần đồng nhất phân khúc trước khi gọi là thị phần. Chênh lệch 72,2–88,9% ở `3_Competitive_Matrix!E24:H24` có tính năng dự kiến. Mức giảm 83,3% ở `5_Risk_Compliance_Register!I13` dựa trên điểm nhóm tự chấm.

## 05. Kịch bản và video

**Giữ bản dựng 2 phút 18 giây.** Đoạn mở đặt người xem vào tình huống gói thầu 48,5 tỷ đồng. Cảnh khóa trích dẫn ở 00:56–01:13 cho thấy cụ thể vì sao kỹ sư phải xác minh tài liệu trước khi dùng.

- **Sửa trước khi tập thuyết trình.** Kịch bản trong repo chia 150 giây thành 5 nhịp. Bản đã duyệt có 10 cảnh trong 135 giây và 3 giây logo. Cập nhật mốc trong tệp 05 và README. Phần kiểm tra bắt đầu ở 01:26, phần hiệu quả ở 01:55, logo ở 02:15.
- **Làm rõ phương án cho gói an ninh mạng.** Ở 00:25–00:29, lời đọc “Cần liên danh” thu hẹp lựa chọn. Theo `prototype/js/data.js`, đội có thể bổ sung một hợp đồng SOC đã nghiệm thu từ 15 tỷ đồng hoặc xem xét liên danh. Nêu cả hai khi trình bày.
- **Chuẩn bị câu trả lời cho cảnh 01:26–01:41.** Màn hình có 5 phép kiểm tra thuộc 4 mục bắt buộc. PL-01 gộp bảo lãnh và giá. Cần đạt cả 5 để xuất báo cáo JSON. Điểm 97% không quyết định quyền xuất.

## Kiểm tra lại bản mẫu

Tại phiên bản `34ecdc7`, đã chạy hai bộ kiểm thử có trong repo.

- `tests/test_prototype_e2e.py` đạt 19/19. Kết quả bao gồm 32/32 tổ hợp mở hoặc khóa xuất báo cáo, 6 mốc ngày và 3 giá trị sát ngưỡng hợp đồng. Ảnh tải lên tùy ý vẫn phải chờ xác minh. Gói Cần Thơ không nhận trạng thái đã xử lý của Đồng Nai.
- `tests/test_workspace_ui.py` đạt các kiểm tra lọc việc, chuyển gói, phím tắt, soạn thảo và tìm kiếm. Sáu màn hình được kiểm tra ở 9 chiều rộng từ 320 đến 1.440 px.

Các phép thử xác nhận hành vi trên dữ liệu mẫu. Chất lượng nhận dạng tài liệu, chất lượng trích dẫn, thời gian tiết kiệm và tỷ lệ thắng thầu cần đo riêng.

## Ba câu ban giám khảo có thể hỏi

**Vì sao cần AI nếu máy tính đã kiểm tra được số ngày?**

AI giúp tìm đúng yêu cầu và bằng chứng trong hồ sơ dài. Khi đã có hai mốc ngày, chương trình áp dụng một quy tắc có thể kiểm thử. Nếu thiếu nguồn, kỹ sư phải kiểm tra lại trước khi dùng.

**52 giờ xuống 20,8 giờ có phải là kết quả chạy thử?**

Đó là ước tính cho cả quy trình gồm năm khâu. Phép thử ở vòng 2 đo riêng thời gian ra quyết định tham gia trên cùng 10 hồ sơ. Muốn kết luận về tổng giờ công, nhóm còn phải đo các khâu soạn và rà soát cuối.

**Giảm thời gian nhưng không có thêm gói phù hợp thì sao?**

Dùng kịch bản giữ nguyên 48 hồ sơ, không tăng tỷ lệ trúng và không quy đổi giờ dư thành tiền. Trong tình huống đó, lợi ích ròng giảm đúng bằng phí Pro. Thử nghiệm cần ghi nhận doanh nghiệp thực sự dùng thời gian tiết kiệm vào đâu.

## Kiểm tra trước khi gửi

- [ ] Đối chiếu nội dung Việt và Anh, đặc biệt phần giới hạn bản mẫu và các con số dự phóng. [Trang thể lệ vòng 1 của VNPT](https://vnptai.io/sovereign-intelligence-now) yêu cầu tài liệu có tiếng Việt và tiếng Anh, video là tùy chọn. Phần mô tả đầu ra nêu DOCX và slide, còn ảnh cổng nộp cho phép PDF, PPTX và Excel. Giữ cả hai bản ngôn ngữ và kiểm tra danh sách tệp cổng tiếp nhận trước khi xác nhận.
- [ ] Thử nhập hai thời gian lệch hàng trên bản sao Excel. Kết quả tổng hợp phải ở trạng thái chờ. Thử đủ mười cặp, rồi xóa một ô, để bảo đảm công thức trở về trạng thái chờ.
- [ ] Dùng đúng bản video 02:18, mở thử liên kết bằng cửa sổ chưa đăng nhập. Kịch bản Markdown là tài liệu nội bộ. Không gộp bản đánh giá này vào hồ sơ dự thi.
- [ ] Duyệt lại nội dung trên máy trình chiếu. Dùng tệp 03 mới trong nhánh `design/pitch-editorial-v4` và tránh chạy lại trình tạo slide cũ.

Đánh giá này chưa xác minh độc lập các tuyên bố pháp lý, chứng nhận hạ tầng hoặc tính năng trả phí của đối thủ. Nhóm cần giữ lại nguồn đối chiếu cho các nội dung đó.
