[← Về mục lục](../../README.md)

# 7. Báo cáo và thông báo

## 7.1 Báo cáo và số liệu theo dõi

| Mã | Báo cáo | Trả lời câu hỏi | Người dùng | Yêu cầu | Nguồn |
|---|---|---|---|---|---|
| RP-01 | Tình trạng yêu cầu báo giá | Cái nào cần gửi, đang chờ, đang trễ? | Nhân viên mua hàng | FR-PUR-06 | BC tr.51, 59 |
| RP-02 | Tồn theo vị trí và sản phẩm | Còn bao nhiêu, ở đâu? | Thủ kho, bán hàng | FR-OUT-02, FR-CNT-02 | BC tr.72 |
| RP-03 | Lịch sử điều chỉnh tồn | Ai sửa tồn, lúc nào, bao nhiêu? | Quản lý | FR-CNT-06 | BC tr.72 |
| RP-04 | Danh sách lệnh chuyển kho | Hàng nào đang chuyển, tới đâu rồi? | Quản lý kho | FR-TRF-04 | BC tr.75 |
| RP-05 | Doanh thu dự kiến theo giai đoạn | Đang có bao nhiêu cơ hội, trị giá bao nhiêu? | Chăm sóc khách hàng | FR-CRM-02 | BC tr.78, 80 |
| RP-06 | Hóa đơn chưa thu và trễ hạn | Hôm nay phải nhắc ai? | Kế toán | FR-OD-01 | BC tr.95 |
| RP-07 | Hóa đơn nhà cung cấp cần trả | Phải trả ai, bao nhiêu, đã trễ chưa? | Kế toán | FR-AP-04 | BC tr.106, 107 |
| RP-08 | Tổng kết công nợ theo kỳ | Kỳ này còn phải thu, phải trả bao nhiêu? | Kế toán, Quản lý | FR-AR-06, FR-AP-05 | BC tr.85, 99 |

### Cột của RP-08 *(đề xuất BA)*

Báo cáo có bước "tổng kết công nợ theo kỳ" nhưng không nói gồm những số nào. BA đề xuất:

| Cột | Cách tính |
|---|---|
| Đối tác | Khách hàng hoặc nhà cung cấp |
| Nợ đầu kỳ | Số còn nợ tới hết ngày trước kỳ |
| Phát sinh | Tổng hóa đơn vào sổ trong kỳ |
| Hoàn tiền | Tổng hóa đơn hoàn tiền vào sổ trong kỳ |
| Đã thanh toán | Tổng phiếu thu hoặc phiếu chi trong kỳ |
| Nợ cuối kỳ | Nợ đầu kỳ + phát sinh − hoàn tiền − đã thanh toán |

Ví dụ: đầu kỳ 1.000.000, phát sinh 495.000, hoàn 0, đã trả 495.000 thì cuối kỳ còn **1.000.000 ₫**.

## 7.2 Thông báo

| Mã | Khi nào | Gửi cho | Kênh | Nội dung chính | Nguồn |
|---|---|---|---|---|---|
| NT-01 | Gửi báo giá | Khách hàng | Email | Mã, tổng tiền, PDF, liên kết ký | BC tr.35 |
| NT-02 | Gửi yêu cầu báo giá | Nhà cung cấp | Email | Mã yêu cầu, PDF, nút đồng ý hoặc từ chối | BC tr.52 |
| NT-03 | Trước ngày hàng về, nếu bật yêu cầu xác nhận | Nhà cung cấp | Email | Hỏi lại ngày giao chính xác | BC tr.44 |
| NT-04 | Kho thiếu hàng cần bổ sung | Quản lý kho xuất | Email | Danh sách sản phẩm thiếu | BC tr.73 |
| NT-05 | Xuất kho thiếu một phần | Quản lý | *Kênh chưa có, đề xuất thông báo trong Odoo* | Đơn, sản phẩm, số còn thiếu | BPMN xuất kho |
| NT-06 | Gửi hóa đơn | Khách hàng | Email hoặc in | Số hóa đơn, số tiền, PDF | BC tr.91 |
| NT-07 | Hóa đơn trễ 1 ngày | Khách hàng | Email | Nhắc lần 1 | BC tr.95, BPMN trễ hạn |
| NT-08 | Hóa đơn trễ 15 ngày | Khách hàng | Email | Nhắc lần 2 | BC tr.96 |
| NT-09 | Hóa đơn trễ hơn 30 ngày | Khách hàng | Điện thoại | Kế toán gọi trực tiếp | BC tr.96 |
| NT-10 | Khách đã trả đủ | Khách hàng | Email | Hóa đơn xác nhận đã thanh toán | BC tr.85 |
| NT-11 | Hoàn tiền xong | Khách hàng | Email | Hóa đơn hoàn tiền, số tiền | BC tr.114 |
| NT-12 | Yêu cầu hoàn tiền | Nhà cung cấp | *Kênh chưa ghi, đề xuất email* | Hóa đơn gốc, lý do | BC tr.115 |

Trong báo cáo, các email nhắc nợ do kế toán bấm gửi, không tự động.
