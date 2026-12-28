[← Về mục lục](../../README.md)

# 4. Dữ liệu chính

| Dữ liệu | Là gì | Ví dụ mã |
|---|---|---|
| Khách hàng, nhà cung cấp | Người mua, người bán cho cửa hàng | – |
| Sản phẩm và biến thể | Một mẫu áo có nhiều màu, cỡ. Mỗi màu và cỡ là một biến thể có tồn riêng | `VAY-001` |
| Báo giá, đơn bán | Cùng một hồ sơ, đổi trạng thái khi khách đồng ý | `S00056` |
| Yêu cầu báo giá, đơn mua | Cùng một hồ sơ, đổi trạng thái khi chốt với nhà cung cấp | `P00027` |
| Phiếu nhập | Hàng vào kho | `WH02/IN/00013` |
| Phiếu chuyển nội bộ | Hàng qua lại giữa các kho | `336/INT/00001` |
| Hóa đơn bán, hóa đơn mua | Số tiền phải thu, phải trả | `INV/…`, `BILL/…` |
| Hóa đơn hoàn tiền | Giảm công nợ của hóa đơn gốc | `RINV/…`, `RBILL/…` |
| Phiếu thu, phiếu chi | Tiền vào, tiền ra | `PAY00037` |
| Cơ hội bán hàng | Một khách có khả năng mua | – |

## Nối với nhau thế nào

- Một **đơn bán** có phiếu giao và hóa đơn của riêng nó.
- Một **đơn mua** có phiếu nhập và hóa đơn mua của riêng nó.
- Một **hóa đơn hoàn tiền** luôn trỏ về hóa đơn gốc.

Danh sách trường đầy đủ ở [Mô hình dữ liệu](../chi-tiet/05-mo-hinh-du-lieu.md).
