[← Về kiểm thử](../README.md)

# UAT · Nhân viên chăm sóc khách hàng

- **Người chạy:** Nhân viên chăm sóc khách hàng
- **Dữ liệu:** xem [Dữ liệu chuẩn bị](../README.md#dữ-liệu-chuẩn-bị)

| Mã | Kịch bản | Yêu cầu | Kết quả |
|---|---|---|---|
| TC-CRM-01 | Từ cơ hội đến thành công | FR-CRM-01, FR-CRM-02, FR-CRM-04, FR-CRM-05 | Chưa chạy |
| TC-CRM-02 | Khách chưa quan tâm | FR-CRM-03 | Chưa chạy |
| TC-CRM-03 | Đánh dấu mất | FR-CRM-05 | Chưa chạy |
| TC-CRM-04 | Phản hồi sau bán | FR-CRM-06 | Chưa chạy |

## TC-CRM-01 · Từ cơ hội đến thành công

- **Kiểm tra:** FR-CRM-01, FR-CRM-02, FR-CRM-04, FR-CRM-05
- **Chuẩn bị:** –

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo cơ hội cho `KH-TEST-01`, doanh thu dự kiến 400.000 ₫ | Thẻ nằm ở cột đầu, tổng cột tăng 400.000 ₫ | |
| 2 | Chuyển sang **Tư vấn**, rồi **Đủ điều kiện** | Thẻ đổi cột, tổng hai cột cập nhật | |
| 3 | Bấm **Báo giá mới** | Báo giá có sẵn khách hàng | |
| 4 | Xác nhận đơn, xuất hóa đơn và thu tiền | Đánh dấu được cơ hội thành công | |

## TC-CRM-02 · Khách chưa quan tâm

- **Kiểm tra:** FR-CRM-03
- **Chuẩn bị:** Có một cơ hội ở Tư vấn

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Ghi kết quả liên hệ là chưa quan tâm | Cơ hội vẫn còn, có lịch sử liên hệ | |
| 2 | Lên lịch gửi sản phẩm mới | Có việc nhắc cho nhân viên phụ trách | |

## TC-CRM-03 · Đánh dấu mất

- **Kiểm tra:** FR-CRM-05
- **Chuẩn bị:** Có một cơ hội đang mở

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Mất**, chọn lý do | Cơ hội rời khỏi bảng đang mở, lý do được lưu | |

## TC-CRM-04 · Phản hồi sau bán

- **Kiểm tra:** FR-CRM-06
- **Chuẩn bị:** Khách đã nhận hàng

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Ghi phản hồi tiêu cực và đề xuất xử lý | Nội dung lưu trên hồ sơ, tìm lại được | |
