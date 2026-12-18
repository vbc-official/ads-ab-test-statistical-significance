---
name: ads-ab-test-statistical-significance
description: >-
  Kích hoạt khi: Media Buyer thường tắt/bật mẫu quảng cáo hoặc trang đích chỉ sau 10-20 lượt click vì thấy chênh lệch vài đơn hàng rồi kết luận vội vàng. Hướng dẫn thiết kế thử nghiệm A/B Testing cho quảng cáo và Landing Page đúng chuẩn thống kê (cô lập 1 biến số, tính cỡ mẫu tối thiểu, kiểm tra p-value < 0.05 / độ tin cậy 95%) để tránh kết luận sai lầm từ nhiễu ngẫu nhiên. Đầu ra: Phiếu thiết kế A/B Test (Giả thuyết, 1 Biến số cô lập, KPI chính, Guardrail Metrics).
---

# Thiết kế A/B Testing quảng cáo đạt ý nghĩa thống kê 95%

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Repository:** `vbc-official/ads-ab-test-statistical-significance`

## 1. Khi nào kích hoạt
- Media Buyer thường tắt/bật mẫu quảng cáo hoặc trang đích chỉ sau 10-20 lượt click vì thấy chênh lệch vài đơn hàng rồi kết luận vội vàng.
- Cần chạy thử nghiệm chính thức (Split Test / A/B Test) giữa 2 cấu trúc chiến dịch, 2 biến thể Creative, hoặc 2 phiên bản Landing Page.
- Ban lãnh đạo yêu cầu bằng chứng định lượng chắc chắn (độ tin cậy 95%) trước khi áp dụng thay đổi toàn diện.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Lý thuyết kiểm định giả thuyết thống kê (Two-Proportion Z-Test / Chi-Square Test) cho tỷ lệ chuyển đổi (CR, CTR).
- Các tham số cốt lõi: Statistical Significance (Alpha = 0.05 -> Confidence Level = 95%), Statistical Power (1 - Beta = 80%), Minimum Detectable Effect (MDE).
- Công cụ Experiments / A/B Test tích hợp sẵn của Meta Ads Manager và Google Ads Experiments.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Giả thuyết thử nghiệm (Hypothesis)** | Biến số duy nhất cần kiểm tra (ví dụ: Đổi nút CTA từ Xanh sang Cam, hoặc Hook A vs Hook B). |
| **Tỷ lệ chuyển đổi nền (Baseline CR/CTR)** | Tỷ lệ chuyển đổi hoặc CTR trung bình hiện tại của phiên bản gốc (Control A). |
| **Mức cải thiện kỳ vọng (MDE)** | Mức tăng tối thiểu mong muốn phát hiện được (ví dụ: tăng tương đối +20% từ CR 2.0% lên 2.4%). |
| **Lưu lượng & Ngân sách khả dụng** | Số lượt click/hiển thị trung bình mỗi ngày và thời gian dự kiến chạy test. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Phát biểu giả thuyết chuẩn và cô lập đúng 1 biến số
  - Viết giả thuyết theo mẫu: 'Nếu thay đổi [Biến X] cho [Đối tượng Y], thì chỉ số [KPI Z] sẽ tăng [MDE%] vì [Lý do hành vi]'.
  - Đảm bảo A và B chỉ khác nhau đúng 1 biến số tại một thời điểm (không đổi cùng lúc cả Creative, Targeting lẫn Landing Page).

### Bước 2: Tính toán cỡ mẫu (Sample Size) và thời gian chạy tối thiểu
  - Tính số lượng mẫu cần thiết cho mỗi nhánh (Control A và Variant B) dựa trên Baseline CR, MDE, Power 80% và Confidence 95%.
  - Quy đổi cỡ mẫu ra số ngày chạy tối thiểu dựa trên lưu lượng ngày (luôn chạy đủ bội số của 7 ngày để loại bỏ sai lệch hành vi đầu tuần vs cuối tuần).

### Bước 3: Thiết lập phân tách lưu lượng công bằng (50/50 Split)
  - Trên Ads: dùng tính năng A/B Test chính thức của Meta/Google để chia đều 50/50 người dùng và tránh trùng lặp hiển thị (không tự tạo 2 Ad Set chạy song song vì dễ tự tranh thầu).
  - Trên Landing Page: dùng công cụ chia traffic 50/50 theo cookie/session nhất quán để 1 người không thấy cả 2 phiên bản.

### Bước 4: Giám sát kỷ luật (Không 'Peeking' dừng test sớm)
  - Tuyệt đối không dừng thử nghiệm giữa chừng chỉ vì thấy nhánh B đang dẫn trước ở ngày thứ 2-3 (hiện tượng Peeking Problem làm tăng tỷ lệ dương tính giả).
  - Chỉ kiểm tra các chỉ số an toàn (Guardrail Metrics: lỗi kỹ thuật, bounce rate tăng đột biến) trong khi chờ đủ cỡ mẫu.

### Bước 5: Kiểm định kết quả (Z-Test) và ra quyết định triển khai
  - Khi đạt đủ cỡ mẫu và thời gian, tính p-value / Confidence Level: chỉ công nhận thắng cuộc khi Confidence >= 95% (p-value <= 0.05).
  - Nếu kết quả không có ý nghĩa thống kê (Inconclusive), giữ nguyên bản gốc hoặc thiết kế biến thể có tác động lớn hơn (Higher MDE) cho vòng test tiếp theo.

## 5. Công thức & Quy tắc kiểm soát
- Công thức ước lượng nhanh cỡ mẫu mỗi nhánh (Power 80%, Significance 95%): n ≈ 16 * p * (1 - p) / (delta^2), với p là Baseline CR và delta là chênh lệch tuyệt đối.
- Ví dụ: Baseline CR = 2% (0.02), muốn phát hiện mức tăng tương đối 25% (lên 2.5%, delta = 0.005) -> n ≈ 16 * 0.02 * 0.98 / (0.005^2) ≈ 12.544 clicks mỗi nhánh.
- Điều kiện kết luận thắng: Đạt đủ cỡ mẫu dự kiến AND Confidence Level >= 95% AND chạy tối thiểu 7 ngày.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Dừng test khi mới có 5-10 chuyển đổi mỗi bên, dẫn đến chọn nhầm phiên bản thua kém do may rủi ngẫu nhiên.
- [!] Thay đổi 3-4 yếu tố cùng lúc (ảnh mới + tiêu đề mới + giá mới) khiến khi thắng hoặc thua đều không biết yếu tố nào tạo ra tác động.
- [!] Chạy 2 Ad Set giống nhau trên Meta để 'test A/B' thay vì dùng công cụ Experiments, làm thuật toán tự dồn tiền lệch ngay từ đầu.

### Checklist đầu ra bắt buộc
- [ ] Phiếu thiết kế A/B Test (Giả thuyết, 1 Biến số cô lập, KPI chính, Guardrail Metrics).
- [ ] Bảng tính Cỡ mẫu (Sample Size) và Số ngày chạy tối thiểu theo ngân sách hiện tại.
- [ ] Hướng dẫn cấu hình chia traffic 50/50 sạch trên Meta/Google/Landing Page.
- [ ] Mẫu báo cáo kết quả kiểm định thống kê (CR nhánh A vs B, Lift %, p-value, Quyết định).
