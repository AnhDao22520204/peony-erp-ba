[← Về kiểm thử](../README.md)

# UAT · Nhân viên mua hàng

- **Người chạy:** Nhân viên mua hàng
- **Dữ liệu:** xem [Dữ liệu chuẩn bị](../README.md#dữ-liệu-chuẩn-bị)

| Mã | Kịch bản | Yêu cầu | Kết quả |
|---|---|---|---|
| TC-PUR-01 | Hỏi giá và đặt hàng | FR-PUR-01, FR-PUR-02, FR-PUR-03 | Chưa chạy |
| TC-PUR-02 | Thiếu thông tin bắt buộc | FR-PUR-01 | Chưa chạy |
| TC-PUR-03 | Hủy yêu cầu báo giá | FR-PUR-04 | Chưa chạy |
| TC-PUR-04 | Hủy đơn mua | FR-PUR-05 | Chưa chạy |
| TC-PUR-05 | Theo dõi đơn trễ | FR-PUR-06 | Chưa chạy |
| TC-PUR-06 | Hóa đơn nhiều hơn số nhận | FR-PUR-07 | Chưa chạy |
| TC-PUR-07 | Nhà cung cấp và sản phẩm có biến thể | FR-PUR-08, FR-PUR-09 | Chưa chạy |

## TC-PUR-01 · Hỏi giá và đặt hàng

- **Kiểm tra:** FR-PUR-01, FR-PUR-02, FR-PUR-03
- **Chuẩn bị:** –

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo yêu cầu báo giá cho `NCC-TEST-01` gồm 1 A, 1 B, 1 C | Trước thuế 540.000 ₫, thuế 54.000 ₫, tổng **594.000 ₫** | |
| 2 | Bấm **Gửi qua email** | Email có PDF. Trạng thái **YCBG đã gửi** | |
| 3 | Bấm **Xác nhận đơn hàng** | Trạng thái **Đơn mua hàng**, có nút **Nhận sản phẩm** | |

## TC-PUR-02 · Thiếu thông tin bắt buộc

- **Kiểm tra:** FR-PUR-01
- **Chuẩn bị:** –

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo yêu cầu báo giá không có nhà cung cấp, bấm xác nhận | Không xác nhận được, báo trường còn thiếu | |

## TC-PUR-03 · Hủy yêu cầu báo giá

- **Kiểm tra:** FR-PUR-04
- **Chuẩn bị:** Có một yêu cầu báo giá

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Hủy** | Trạng thái **Đã hủy** | |
| 2 | Bấm **Đặt làm nháp** | Quay về YCBG | |

## TC-PUR-04 · Hủy đơn mua

- **Kiểm tra:** FR-PUR-05
- **Chuẩn bị:** Đơn mua chưa nhận hàng

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Hủy** | Đơn **Đã hủy** | |
| 2 | Mở phiếu nhập | Phiếu cũng **Đã hủy** | |

## TC-PUR-05 · Theo dõi đơn trễ

- **Kiểm tra:** FR-PUR-06
- **Chuẩn bị:** Một yêu cầu báo giá có hạn đặt là hôm qua

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Mở danh sách | Yêu cầu nằm trong nhóm **Trễ**, ngày hiện màu đỏ | |

## TC-PUR-06 · Hóa đơn nhiều hơn số nhận

- **Kiểm tra:** FR-PUR-07
- **Chuẩn bị:** Đặt 5, thực nhận 3, sản phẩm kiểm soát theo số nhận

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo hóa đơn mua từ đơn | Số lượng đề xuất là 3 | |
| 2 | Sửa thành 5 | Có cảnh báo lệch với số thực nhận *(đề xuất BA)* | |

## TC-PUR-07 · Nhà cung cấp và sản phẩm có biến thể

- **Kiểm tra:** FR-PUR-08, FR-PUR-09
- **Chuẩn bị:** –

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo nhà cung cấp loại công ty | Lưu được, chọn được ở đơn mua | |
| 2 | Tạo sản phẩm có màu Trắng, Đen và cỡ S, M | Có 4 biến thể, mỗi biến thể có tồn riêng | |
