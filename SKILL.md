---
name: sls-nps-csat-feedback-loop
description: >-
  Kích hoạt khi: Doanh nghiệp chưa có số liệu định lượng về mức độ hài lòng của khách hàng, chỉ đánh giá cảm tính dựa trên vài lời khen chê rời rạc. Thiết lập hệ thống đo lường trải nghiệm khách hàng toàn diện bằng các chỉ số CSAT, CES và NPS tại các điểm chạm quan trọng, kết hợp quy trình đóng vòng phản hồi (Closed-loop Feedback) để biến góp ý thành hành động cải tiến sản phẩm/dịch vụ. Đầu ra: Bản đồ gắn chỉ số CSAT, CES, NPS tương ứng từng điểm chạm trên hành trình khách hàng.
---

# Triển khai đo lường hài lòng khách hàng NPS/CSAT và cải tiến dịch vụ

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Repository:** `vbc-official/sls-nps-csat-feedback-loop`

## 1. Khi nào kích hoạt
- Doanh nghiệp chưa có số liệu định lượng về mức độ hài lòng của khách hàng, chỉ đánh giá cảm tính dựa trên vài lời khen chê rời rạc.
- Đã từng gửi khảo sát nhưng tỷ lệ phản hồi dưới 5% hoặc thu thập dữ liệu xong để đó mà không có ai xử lý.
- Cần đo lường hiệu quả của từng điểm chạm: sau mua hàng, sau xử lý ticket hỗ trợ, sau Onboarding và định kỳ theo quý.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Chuẩn đo lường trải nghiệm khách hàng quốc tế: CSAT (Customer Satisfaction - hài lòng tức thời), CES (Customer Effort Score - mức độ dễ dàng), NPS (Net Promoter Score - mức độ trung thành & sẵn sàng giới thiệu).
- Quy trình Closed-loop Feedback (Inner Loop - xử lý phản hồi từng khách hàng; Outer Loop - cải tiến hệ thống cho toàn bộ khách hàng).
- Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP (đảm bảo minh bạch mục đích thu thập khảo sát và không ép buộc hoặc làm phiền quá mức).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hành trình khách hàng (Customer Journey)** | Các cột mốc quan trọng: Sau giao hàng/Onboarding, Sau đóng ticket CSKH, Định kỳ 6 tháng/lần. |
| **Kênh gửi khảo sát phù hợp** | Zalo ZNS, Email, In-app popup, Tin nhắn SMS hoặc Link sau cuộc gọi. |
| **Đội ngũ chịu trách nhiệm xử lý** | CSKH/CSM xử lý phản hồi tiêu cực; Product/Vận hành tiếp nhận đề xuất cải tiến. |
| **Mục tiêu điểm chuẩn (Benchmark)** | Mức CSAT và NPS mục tiêu của doanh nghiệp hoặc tham chiếu theo ngành. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Chọn đúng chỉ số cho từng điểm chạm (Touchpoint Mapping)
  - Gắn CSAT (thang 1-5) ngay sau khi đóng ticket hỗ trợ hoặc sau khi giao hàng/hoàn tất Onboarding.
  - Gắn CES (thang 1-5 hoặc 1-7) sau các quy trình tự phục vụ/đổi trả; gửi NPS (thang 0-10) định kỳ 6 tháng/lần để đo lòng trung thành tổng thể.

### Bước 2: Thiết kế bảng hỏi siêu ngắn tối đa 2-3 câu
  - Câu 1: Câu hỏi chấm điểm chuẩn (Ví dụ NPS: 'Mức độ sẵn sàng giới thiệu dịch vụ cho bạn bè/đồng nghiệp?').
  - Câu 2: Câu hỏi mở tùy chọn lý do chấm điểm; tránh gửi bảng khảo sát dài 15-20 câu khiến khách hàng bỏ dở.

### Bước 3: Thiết lập Vòng lặp xử lý cá nhân (Inner Loop) trong 48 giờ
  - Với nhóm Phê bình (Detractors: NPS 0-6 hoặc CSAT 1-2): Hệ thống báo động cho Quản lý/CSM liên hệ xin lỗi và tìm hiểu nguyên nhân trong vòng <= 24-48 giờ.
  - Với nhóm Ủng hộ (Promoters: NPS 9-10 hoặc CSAT 5): Gửi lời cảm ơn và khéo léo mời viết đánh giá công khai hoặc tham gia chương trình giới thiệu bạn bè (Referral).

### Bước 4: Triển khai Vòng lặp cải tiến hệ thống (Outer Loop)
  - Phân loại toàn bộ góp ý theo chủ đề (Sản phẩm, Giá cả, Giao vận, Thái độ phục vụ) hàng tháng.
  - Đưa top 3 vấn đề gây mất điểm nhiều nhất vào cuộc họp liên phòng ban (Sales - CSKH - Sản phẩm) để sửa lỗi tận gốc.

### Bước 5: Thông báo lại cải tiến cho khách hàng (Close the Loop)
  - Khi đã khắc phục xong một vấn đề nhiều khách hàng góp ý, gửi thông báo ngắn cho nhóm khách hàng đã góp ý để họ thấy ý kiến của mình được lắng nghe.
  - Đo lường lại điểm CSAT/NPS sau 30-60 ngày áp dụng cải tiến để xác nhận mức độ hài lòng thực sự tăng lên.

## 5. Công thức & Quy tắc kiểm soát
- Công thức NPS = % Promoters (điểm 9-10) - % Detractors (điểm 0-6). Thang điểm từ -100 đến +100 (nhóm Passive 7-8 không tính vào hiệu số nhưng tính vào mẫu số).
- Công thức CSAT (%) = (Số phản hồi đánh giá 4 và 5 trên thang 5 / Tổng số phản hồi) x 100%.
- Quy tắc Tần suất (Survey Fatigue): Không gửi quá 1 khảo sát NPS trong vòng 90 ngày cho cùng một khách hàng để tránh gây phiền hà.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Thu thập điểm CSAT/NPS về chỉ để làm đẹp báo cáo cuối năm hoặc trừ lương nhân viên mà không liên hệ xử lý cho các khách hàng chấm điểm thấp.
- [!] Nhân viên Sales/CSKH nài nỉ khách hàng 'Cho em xin 10 điểm nhé' làm sai lệch hoàn toàn dữ liệu đo lường thực tế.
- [!] Thiết kế khảo sát quá dài hoặc bắt buộc đăng nhập nhiều bước khiến tỷ lệ phản hồi cực thấp.

### Checklist đầu ra bắt buộc
- [ ] Bản đồ gắn chỉ số CSAT, CES, NPS tương ứng từng điểm chạm trên hành trình khách hàng.
- [ ] Bộ mẫu câu hỏi khảo sát ngắn (2-3 câu) cho Email, Zalo ZNS và In-app.
- [ ] Quy trình xử lý Inner Loop (48h với Detractors, kích hoạt Referral với Promoters).
- [ ] Mẫu Báo cáo phân tích xu hướng NPS/CSAT và Kế hoạch cải tiến Outer Loop hàng tháng.
