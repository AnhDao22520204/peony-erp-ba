[← Về mục lục](../../README.md)

# 6. Màn hình

Cửa hàng dùng màn hình có sẵn của Odoo 18, không thiết kế màn hình mới. Chương này ghi màn hình nào phục vụ yêu cầu nào và nút nào làm việc gì. Hướng dẫn bấm từng bước có ảnh ở [Hướng dẫn dùng Odoo](../huong-dan/HUONG_DAN_ODOO.md).

| Mã | Màn hình | Đường vào | Người dùng chính |
|---|---|---|---|
| SCR-01 | Danh sách báo giá và đơn bán | Bán hàng > Đơn hàng | Nhân viên bán hàng |
| SCR-02 | Phiếu báo giá, đơn bán hàng | Mở từ SCR-01 | Nhân viên bán hàng |
| SCR-03 | Cửa sổ soạn email | Nút Gửi qua email, Print & Send | Mọi bộ phận |
| SCR-04 | Hộp chọn loại hóa đơn | Nút Tạo hóa đơn trên SCR-02 | Nhân viên bán hàng |
| SCR-05 | Hóa đơn khách hàng | SCR-02 hoặc SCR-16 | Kế toán |
| SCR-06 | Hộp ghi nhận thanh toán | Nút Thanh toán, Pay | Kế toán |
| SCR-07 | Danh sách yêu cầu báo giá và đơn mua | Mua hàng > Đơn hàng | Nhân viên mua hàng |
| SCR-08 | Phiếu yêu cầu báo giá, đơn mua | Mở từ SCR-07 | Nhân viên mua hàng |
| SCR-09 | Phiếu nhập kho | Nút Nhận sản phẩm; Tồn kho > Hoạt động > Phiếu nhập kho | Thủ kho |
| SCR-10 | Phiếu giao hàng | Nút Giao hàng; Tồn kho > Hoạt động > Giao hàng | Thủ kho |
| SCR-11 | Điều chỉnh tồn kho | Tồn kho > Hoạt động > Hàng tồn kho vật lý | Thủ kho |
| SCR-12 | Danh sách lệnh chuyển nội bộ | Tồn kho > Hoạt động > Nội bộ | Quản lý kho |
| SCR-13 | Phiếu chuyển nội bộ | Mở từ SCR-12 | Nhân viên kho |
| SCR-14 | Bảng chu trình cơ hội | CRM | Nhân viên chăm sóc |
| SCR-15 | Chi tiết cơ hội | Mở từ SCR-14 | Nhân viên chăm sóc |
| SCR-16 | Danh sách hóa đơn khách | Kế toán > Customers > Invoices | Kế toán |
| SCR-17 | Phiếu thu, phiếu chi | Từ hóa đơn sau khi tạo thanh toán | Kế toán |
| SCR-18 | Hóa đơn nhà cung cấp | Kế toán > Vendors > Bills | Kế toán |
| SCR-19 | Hộp tạo hóa đơn hoàn tiền | Nút Credit Note | Kế toán |
| SCR-20 | Tổng quan kế toán | Kế toán > Dashboard | Kế toán |
| SCR-21 | Danh sách và chi tiết sản phẩm | Bán hàng, Mua hàng hoặc Tồn kho > Sản phẩm | Mọi bộ phận |
| SCR-22 | Hồ sơ khách hàng, nhà cung cấp | Mở từ trường đối tác trên chứng từ | Mọi bộ phận |
| SCR-23 | Danh sách kho hàng | Tồn kho > Cấu hình > Kho hàng | Quản lý kho |

## 6.1 Bán hàng

### SCR-02 · Phiếu báo giá, đơn bán hàng

![Báo giá đã gửi](../../assets/odoo/ban-bao-gia-da-gui.png)

| Nút | Hiện khi | Kết quả |
|---|---|---|
| Gửi qua email | Báo giá, Báo giá đã gửi, Đơn bán hàng | Mở SCR-03. Gửi xong báo giá chuyển **Báo giá đã gửi** |
| Xác nhận | Báo giá, Báo giá đã gửi | Chuyển **Đơn bán hàng**, tạo phiếu giao |
| Xem trước | Mọi trạng thái | Xem báo giá như khách thấy |
| Tạo hóa đơn | Đơn bán hàng | Mở SCR-04 |
| Giao hàng | Đơn bán hàng | Mở SCR-10 |
| Hủy | Trước khi hủy | Chuyển **Đã hủy** |
| Đặt cho báo giá | Đã hủy | Quay về **Báo giá** |

### SCR-04 · Hộp chọn loại hóa đơn

![Chọn loại hóa đơn](../../assets/odoo/ban-chon-loai-hoa-don.png)

Ba lựa chọn: **Hóa đơn thường xuyên**, **Khoản trả trước (phần trăm)**, **Khoản trả trước (số tiền cố định)**. Bấm **Tạo bản nháp** để sang SCR-05.

### SCR-05 · Hóa đơn khách hàng

![Hóa đơn đã thanh toán](../../assets/odoo/ban-hoa-don-da-thanh-toan.png)

| Nút | Hiện khi | Kết quả |
|---|---|---|
| Xác nhận | Nháp | Cấp số hóa đơn, chuyển **Đã vào sổ** |
| Gửi, In | Đã vào sổ | Gửi email hoặc in |
| Thanh toán | Đã vào sổ, còn nợ | Mở SCR-06 |
| Giấy báo có (Credit Note) | Đã vào sổ | Mở SCR-19 |
| Đặt lại thành nháp | Đã vào sổ | Quay về **Nháp** để sửa |

## 6.2 Mua hàng

### SCR-08 · Phiếu yêu cầu báo giá, đơn mua

![Yêu cầu báo giá](../../assets/odoo/mua-yeu-cau-bao-gia.png)

| Nút | Hiện khi | Kết quả |
|---|---|---|
| Gửi qua email, In RFQ | YCBG | Gửi hoặc in. Gửi xong chuyển **YCBG đã gửi** |
| Xác nhận đơn hàng | YCBG, YCBG đã gửi | Chuyển **Đơn mua hàng** |
| Nhận sản phẩm | Đơn mua hàng | Mở SCR-09 |
| Tạo hóa đơn | Đơn mua hàng | Mở SCR-18 |
| Hủy | Trước khi hủy | Chuyển **Đã hủy** |
| Đặt làm nháp | Đã hủy | Quay về YCBG |

## 6.3 Kho

### SCR-09 · Phiếu nhập kho

![Phiếu nhập sẵn sàng](../../assets/odoo/nhap-phieu-san-sang.png)

Cột **Nhu cầu** là số đặt, cột **Số lượng** là số thực nhận và sửa được. **Xác nhận** để tăng tồn, **Trả hàng** để trả nhà cung cấp, **In** để in phiếu.

### SCR-11 · Điều chỉnh tồn kho

![Điều chỉnh tồn kho](../../assets/odoo/kiem-dieu-chinh-ton.png)

Mỗi dòng là một sản phẩm tại một vị trí. **Áp dụng** ghi nhận số đã đếm cho một dòng. **Lịch sử** cho xem các lần thay đổi.

> Nút **Áp dụng tất cả** chỉnh mọi dòng một lần. Với quy tắc BR-24, nút này chỉ nên bấm khi cả phiếu đã được duyệt.

### SCR-12 và SCR-13 · Điều chuyển nội bộ

![Danh sách lệnh chuyển](../../assets/odoo/chuyen-danh-sach.png)

![Phiếu chuyển mới](../../assets/odoo/chuyen-phieu-moi.png)

## 6.4 CRM

### SCR-14 · Bảng chu trình

![Tạo nhanh cơ hội](../../assets/odoo/crm-tao-co-hoi.png)

Mỗi cột là một giai đoạn, đầu cột hiện tổng doanh thu dự kiến. Kéo thẻ để chuyển giai đoạn. Tên các cột trong ảnh và trong phần chữ của báo cáo chưa khớp nhau, xem [ISS-07](../../issues/van-de-mo.md).

## 6.5 Kế toán

### SCR-06 · Hộp ghi nhận thanh toán

![Ghi nhận thanh toán](../../assets/odoo/ban-ghi-nhan-thanh-toan.png)

### SCR-19 · Hộp tạo hóa đơn hoàn tiền

![Hoàn tiền](../../assets/odoo/hoan-khach-hang.png)

| Nút | Kết quả |
|---|---|
| Reverse | Tạo hóa đơn hoàn tiền nháp |
| Reverse and Create Invoice | Tạo hóa đơn hoàn tiền và một hóa đơn mới |
| Discard | Đóng, không tạo gì |
