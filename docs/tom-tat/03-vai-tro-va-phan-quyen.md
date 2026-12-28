[← Về mục lục](../../README.md)

# 3. Vai trò và phân quyền

## Ai làm gì

| Vai trò | Việc chính | Quy trình |
|---|---|---|
| Nhân viên bán hàng | Báo giá, đơn bán, hóa đơn nháp, xác nhận khách đã trả | 1, 4, 8, 9 |
| Nhân viên mua hàng | Hỏi giá, đơn mua, kiểm hóa đơn nhà cung cấp | 2, 3, 10 |
| Thủ kho | Nhập, xuất, đếm hàng | 3, 4, 5 |
| Quản lý kho xuất, kho nhận | Yêu cầu và duyệt điều chuyển | 6 |
| Quản lý | Duyệt kiểm kho, duyệt xuất một phần | 4, 5 |
| Nhân viên chăm sóc khách hàng | Cơ hội bán hàng, liên hệ, phản hồi | 7 |
| Kế toán | Hóa đơn, thu chi, nhắc nợ, hoàn tiền | 8 → 12 |

## Bảng quyền *(đề xuất BA)*

Báo cáo không có phần phân quyền. Bảng này suy từ người thực hiện trong từng quy trình và **chưa được duyệt**.

**S** là tạo và sửa, **X** là chỉ xem, **D** là duyệt, **–** là không thấy.

| Dữ liệu | Bán hàng | Mua hàng | Thủ kho | Quản lý | Chăm sóc | Kế toán |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Báo giá, đơn bán | S | – | X | X | S | X |
| Yêu cầu báo giá, đơn mua | – | S | X | X | – | X |
| Phiếu nhập, phiếu xuất | X | X | S | D | – | X |
| Phiếu kiểm kho | X | – | S | D | – | X |
| Phiếu điều chuyển | – | – | S | D | – | – |
| Cơ hội bán hàng | X | – | – | X | S | – |
| Hóa đơn khách hàng | S nháp | – | – | X | X | S |
| Hóa đơn nhà cung cấp | – | S nháp | – | X | – | S |
| Thu, chi, hoàn tiền | – | – | – | X | – | S |
| Giá bán, giá vốn | X giá bán | S giá vốn | – | S | X giá bán | X |

**Hai việc không được để một người làm hết:** người đếm hàng không tự duyệt phiếu kiểm, và người lập đơn bán không tự ghi nhận tiền.

Ai xác nhận hóa đơn và ai bấm điều chỉnh tồn còn chờ chốt ở [ISS-03 và ISS-04](../../issues/van-de-mo.md).
