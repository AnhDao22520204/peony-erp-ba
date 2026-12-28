[← Về kiểm thử](../README.md)

# UAT · Nhân viên bán hàng

- **Người chạy:** Nhân viên bán hàng
- **Dữ liệu:** xem [Dữ liệu chuẩn bị](../README.md#dữ-liệu-chuẩn-bị)

| Mã | Kịch bản | Yêu cầu | Kết quả |
|---|---|---|---|
| TC-SAL-01 | Bán hàng trọn vẹn từ báo giá đến thanh toán | FR-SAL-01, FR-SAL-02, FR-SAL-03, FR-SAL-06, FR-SAL-07, FR-SAL-08, FR-SAL-09, FR-OUT-03 | Chưa chạy |
| TC-SAL-02 | Khách yêu cầu sửa báo giá | FR-SAL-05 | Chưa chạy |
| TC-SAL-03 | Khách ký báo giá trực tuyến | FR-SAL-04 | Chưa chạy |
| TC-SAL-04 | Hóa đơn trả trước | FR-SAL-07 | Chưa chạy |
| TC-SAL-05 | Hủy và khôi phục báo giá | FR-SAL-10 | Chưa chạy |
| TC-SAL-06 | Hủy đơn bán chưa giao | FR-SAL-11 | Chưa chạy |
| TC-SAL-07 | Hủy đơn đã có hóa đơn | FR-SAL-11 | Chưa chạy |
| TC-SAL-08 | Tạo khách hàng mới | FR-SAL-12, FR-SAL-01 | Chưa chạy |

## TC-SAL-01 · Bán hàng trọn vẹn từ báo giá đến thanh toán

- **Kiểm tra:** FR-SAL-01, FR-SAL-02, FR-SAL-03, FR-SAL-06, FR-SAL-07, FR-SAL-08, FR-SAL-09, FR-OUT-03
- **Chuẩn bị:** Sản phẩm A tồn 10, B tồn 2

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo báo giá mới cho `KH-TEST-01` | Trạng thái **Báo giá**, mã do hệ thống sinh | |
| 2 | Thêm 1 A và 1 B | Trước thuế 450.000 ₫, thuế 45.000 ₫, tổng **495.000 ₫** | |
| 3 | Bấm **Gửi qua email**, rồi **Gửi** | Hộp thư thử nhận email có PDF. Trạng thái **Báo giá đã gửi** | |
| 4 | Bấm **Xác nhận** | Trạng thái **Đơn bán hàng**, có phiếu giao hàng | |
| 5 | Mở phiếu giao và xác nhận | Tồn A còn 9, B còn 1. Cột **Đã giao** là 1 | |
| 6 | Tạo hóa đơn thường xuyên, xác nhận | Hóa đơn có số, trạng thái **Đã vào sổ** | |
| 7 | Bấm **Thanh toán**, giữ nguyên số tiền | Số tiền phải trả 0 ₫, nhãn **Đã thanh toán** | |

## TC-SAL-02 · Khách yêu cầu sửa báo giá

- **Kiểm tra:** FR-SAL-05
- **Chuẩn bị:** Có một báo giá đã gửi gồm 1 A

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Sửa số lượng A thành 2 | Trước thuế 500.000 ₫, tổng 550.000 ₫ | |
| 2 | Gửi lại | Email mới có nội dung đã sửa, mã báo giá không đổi | |

## TC-SAL-03 · Khách ký báo giá trực tuyến

- **Kiểm tra:** FR-SAL-04
- **Chuẩn bị:** Có một báo giá đã gửi

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Mở liên kết trong email bằng cửa sổ ẩn danh | Thấy đúng sản phẩm và tổng tiền | |
| 2 | Ký và đồng ý | Báo giá ghi nhận khách đã đồng ý | |

## TC-SAL-04 · Hóa đơn trả trước

- **Kiểm tra:** FR-SAL-07
- **Chuẩn bị:** Đơn bán tổng 495.000 ₫

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo hóa đơn, chọn trả trước 50% | Hóa đơn nháp có giá trị bằng 50% đơn | |
| 2 | Làm lại trên đơn khác, chọn số cố định 100.000 ₫ | Hóa đơn nháp đúng 100.000 ₫ theo cách tính thuế đã cấu hình | |

## TC-SAL-05 · Hủy và khôi phục báo giá

- **Kiểm tra:** FR-SAL-10
- **Chuẩn bị:** Có một báo giá đã gửi

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Hủy** | Trạng thái **Đã hủy** | |
| 2 | Bấm **Đặt cho báo giá** | Về **Báo giá**, sản phẩm và giá giữ nguyên | |

## TC-SAL-06 · Hủy đơn bán chưa giao

- **Kiểm tra:** FR-SAL-11
- **Chuẩn bị:** Đơn bán đã xác nhận, chưa giao, chưa có hóa đơn

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Hủy** | Đơn **Đã hủy** | |
| 2 | Mở phiếu giao | Phiếu cũng **Đã hủy**, tồn không đổi | |

## TC-SAL-07 · Hủy đơn đã có hóa đơn

- **Kiểm tra:** FR-SAL-11
- **Chuẩn bị:** Đơn bán đã có hóa đơn vào sổ. Kịch bản chờ chốt ISS-01

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Hủy** | Theo đề xuất: hệ thống chặn và báo cần xử lý hóa đơn trước | |

## TC-SAL-08 · Tạo khách hàng mới

- **Kiểm tra:** FR-SAL-12, FR-SAL-01
- **Chuẩn bị:** –

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo khách, bỏ trống tên rồi lưu | Không lưu được, báo thiếu tên | |
| 2 | Nhập tên, chọn loại cá nhân rồi lưu | Lưu được, có mã | |
| 3 | Tạo báo giá không chọn khách rồi lưu | Không lưu được, báo thiếu khách hàng | |
