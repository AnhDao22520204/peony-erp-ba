[← Về mục lục](../../README.md)

# Hướng dẫn dùng Odoo theo từng việc

Mỗi mục là một việc trọn vẹn, kèm ảnh chụp trong đồ án. Ảnh lấy từ dữ liệu thử nên số liệu chỉ để minh họa. Ảnh ở phân hệ kế toán dùng bộ dữ liệu mẫu khác với phần bán hàng và kho.

| Bạn là | Xem mục |
|---|---|
| Nhân viên bán hàng | [1](#1-bán-một-đơn-hàng), [2](#2-hủy-báo-giá-hoặc-đơn-bán) |
| Nhân viên mua hàng | [3](#3-mua-hàng), [4](#4-hủy-đơn-mua) |
| Thủ kho, quản lý kho | [5](#5-nhập-kho), [6](#6-kiểm-kho), [7](#7-chuyển-hàng-giữa-các-kho) |
| Nhân viên chăm sóc khách hàng | [8](#8-tạo-cơ-hội-bán-hàng) |
| Kế toán | [9](#9-hoàn-tiền) |

## 1. Bán một đơn hàng

Quy trình: [1. Bán hàng](../../diagrams/bpmn/README.md#q1).

1. Vào **Bán hàng > Đơn hàng > Báo giá**, bấm **Mới**. Chọn khách hàng và thêm sản phẩm.
2. Bấm **Gửi qua email**, kiểm tra nội dung rồi bấm **Gửi**. Thanh trạng thái chuyển sang **Báo giá đã gửi**.

   ![Báo giá đã gửi](../../assets/odoo/ban-bao-gia-da-gui.png)

3. Khi khách đồng ý, bấm **Xác nhận**. Báo giá thành **Đơn bán hàng**.

   ![Đơn bán hàng](../../assets/odoo/ban-don-ban-hang.png)

4. Bấm **Giao hàng** để thủ kho xuất hàng.
5. Bấm **Tạo hóa đơn**, chọn loại hóa đơn, rồi bấm **Tạo bản nháp**.

   ![Chọn loại hóa đơn](../../assets/odoo/ban-chon-loai-hoa-don.png)

6. Kiểm tra khách hàng, sản phẩm, thuế và tổng trên hóa đơn nháp.

   ![Hóa đơn nháp](../../assets/odoo/ban-hoa-don-nhap.png)

7. Bấm **Xác nhận**. Hóa đơn có số và chuyển sang **Đã vào sổ**.

   ![Hóa đơn đã vào sổ](../../assets/odoo/ban-hoa-don-vao-so.png)

8. Khi nhận được tiền, bấm **Thanh toán**, chọn sổ nhật ký và số tiền.

   ![Ghi nhận thanh toán](../../assets/odoo/ban-ghi-nhan-thanh-toan.png)

9. Hóa đơn hiện nhãn đã thanh toán.

   ![Hóa đơn đã thanh toán](../../assets/odoo/ban-hoa-don-da-thanh-toan.png)

**Kiểm tra lại:** số tiền còn phải trả bằng 0 ₫.

## 2. Hủy báo giá hoặc đơn bán

Chỉ hủy khi chưa giao hàng. Đơn đã có hóa đơn thì hỏi kế toán trước, xem [ISS-01](../../issues/van-de-mo.md).

1. Mở báo giá hoặc đơn bán.
2. Bấm **Hủy** và xác nhận.

   ![Đơn đã hủy](../../assets/odoo/ban-don-da-huy.png)

3. Muốn dùng lại thì bấm **Đặt cho báo giá**.

**Kiểm tra lại:** phiếu giao của đơn cũng ở trạng thái **Đã hủy**.

## 3. Mua hàng

Quy trình: [2. Mua hàng](../../diagrams/bpmn/README.md#q2).

1. Vào **Mua hàng > Đơn hàng**, bấm **Mới**. Chọn nhà cung cấp, hạn đặt, ngày hàng về, kho nhận và sản phẩm.

   ![Yêu cầu báo giá](../../assets/odoo/mua-yeu-cau-bao-gia.png)

2. Bấm **Gửi qua email** để hỏi giá.
3. Khi nhà cung cấp đồng ý, bấm **Xác nhận đơn hàng**.

   ![Đơn mua hàng](../../assets/odoo/mua-don-mua-hang.png)

**Kiểm tra lại:** đơn có nút **Nhận sản phẩm**.

## 4. Hủy đơn mua

Chỉ hủy khi chưa nhận hàng.

1. Mở đơn mua và bấm **Hủy**.

   ![Đơn mua đã hủy](../../assets/odoo/mua-don-da-huy.png)

2. Muốn dùng lại thì bấm **Đặt làm nháp**.

**Kiểm tra lại:** trạng thái nhận hàng cũng là **Đã hủy**.

## 5. Nhập kho

Quy trình: [3. Nhập kho](../../diagrams/bpmn/README.md#q3).

1. Mở đơn mua, bấm **Nhận sản phẩm**.

   ![Phiếu nhập sẵn sàng](../../assets/odoo/nhap-phieu-san-sang.png)

2. Đếm hàng và xem chất lượng. Sửa cột **Số lượng** theo số thực nhận, không theo số đặt.
3. Bấm **Xác nhận**.

   ![Phiếu nhập hoàn tất](../../assets/odoo/nhap-phieu-hoan-tat.png)

4. Bấm **In**, lấy đủ chữ ký, scan rồi đính kèm vào phiếu.

**Kiểm tra lại:** phiếu **Hoàn tất** và tồn tăng đúng số thực nhận.

## 6. Kiểm kho

Quy trình: [5. Kiểm kho](../../diagrams/bpmn/README.md#q5). Phải có quản lý duyệt yêu cầu trước.

1. Vào **Tồn kho > Hoạt động > Hàng tồn kho vật lý**.

   ![Menu kiểm kho](../../assets/odoo/kiem-menu.png)

2. Nhập số vào cột **Số lượng đã đếm**. Hệ thống tự tính **Chênh lệch**.

   ![Điều chỉnh tồn](../../assets/odoo/kiem-dieu-chinh-ton.png)

3. Nếu có lệch, tìm và ghi nguyên nhân, rồi trình quản lý duyệt.
4. Khi đã duyệt, bấm **Áp dụng** ở từng dòng.

**Kiểm tra lại:** số hiện có bằng số đã đếm. Bấm **Lịch sử** thấy lần điều chỉnh.

## 7. Chuyển hàng giữa các kho

Quy trình: [6. Điều chuyển kho](../../diagrams/bpmn/README.md#q6).

1. Vào **Tồn kho > Hoạt động > Nội bộ**.

   ![Menu chuyển nội bộ](../../assets/odoo/chuyen-menu.png)

2. Xem các lệnh chuyển đang có.

   ![Danh sách lệnh chuyển](../../assets/odoo/chuyen-danh-sach.png)

3. Bấm **Mới**, chọn vị trí **Từ**, vị trí **Đến** và sản phẩm.

   ![Phiếu chuyển mới](../../assets/odoo/chuyen-phieu-moi.png)

4. Kho nhận kiểm hàng rồi bấm **Xác nhận**. Hàng không đạt thì bấm **Trả hàng**.

**Kiểm tra lại:** kho xuất giảm và kho nhận tăng cùng một số.

## 8. Tạo cơ hội bán hàng

Quy trình: [7. Chăm sóc khách hàng](../../diagrams/bpmn/README.md#q7).

1. Vào **CRM**, bấm **Mới**. Nhập liên hệ, tên cơ hội và doanh thu dự kiến.

   ![Tạo cơ hội](../../assets/odoo/crm-tao-co-hoi.png)

2. Kéo thẻ sang cột tiếp theo sau mỗi lần liên hệ.
3. Khi khách muốn mua, mở thẻ và bấm **Báo giá mới**.

**Kiểm tra lại:** khách đã trả tiền thì mới đánh dấu thành công.

## 9. Hoàn tiền

Quy trình: [11](../../diagrams/bpmn/README.md#q11) và [12](../../diagrams/bpmn/README.md#q12).

1. Hoàn cho khách: mở hóa đơn khách đã vào sổ, bấm **Credit Note**, nhập lý do, bấm **Reverse**.

   ![Hoàn tiền khách hàng](../../assets/odoo/hoan-khach-hang.png)

2. Nhà cung cấp hoàn cho cửa hàng: mở hóa đơn mua và làm tương tự.

   ![Hoàn tiền nhà cung cấp](../../assets/odoo/hoan-nha-cung-cap.png)

3. Chỉ hoàn một phần thì bỏ các dòng không hoàn trước khi bấm **Confirm**.

**Kiểm tra lại:** hóa đơn hoàn tiền có dòng `Reversal of` kèm số hóa đơn gốc.

## Danh mục dùng chung

![Danh sách sản phẩm](../../assets/odoo/san-pham.png)

![Danh sách kho hàng](../../assets/odoo/kho-hang.png)
