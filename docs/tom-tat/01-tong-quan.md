[← Về mục lục](../../README.md)

# 1. Tổng quan

## Cửa hàng thời trang Peony là ai?

Cửa hàng bán quần áo, có một kho chính và ba kho phụ. Cửa hàng mua hàng từ nhà cung cấp, cất ở các kho rồi bán cho khách qua báo giá và đơn hàng.

## Vấn đề

Mỗi bộ phận tự giữ số liệu riêng. Khi bán hàng, kho và kế toán không nhìn chung một nguồn thì dễ gặp ba lỗi:

- Nhận đơn khi kho không còn hàng.
- Giao hàng rồi mà quên xuất hóa đơn hoặc quên thu tiền.
- Khách trễ hạn nhưng không ai nhắc.

## Cách làm

Dùng **Odoo 18** làm một nơi chung cho năm mảng: bán hàng, mua hàng, kho, chăm sóc khách hàng và kế toán. Mỗi chứng từ nối với chứng từ trước nó, nên từ một hóa đơn tìm ngược được về đơn hàng và phiếu giao.

## Một đơn hàng đi qua những ai?

Lấy đơn `S00056` trong báo cáo làm ví dụ.

| Bước | Ai làm | Việc | Kết quả |
|---:|---|---|---|
| 1 | Nhân viên bán hàng | Báo giá váy 250.000 ₫ và quần 200.000 ₫ | Tổng 495.000 ₫ gồm thuế 45.000 ₫ |
| 2 | Khách hàng | Đồng ý | Báo giá thành đơn bán hàng |
| 3 | Thủ kho | Kiểm tồn, lấy và giao hàng | Tồn giảm |
| 4 | Nhân viên bán hàng | Tạo và gửi hóa đơn | `INV/2025/00023` |
| 5 | Kế toán | Ghi nhận tiền | Hóa đơn đã thanh toán |

Bảng theo thứ tự của quy trình. Trong ảnh minh họa, hóa đơn được tạo trước khi giao, xem [ISS-02](../../issues/van-de-mo.md).

## Trong và ngoài phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| 12 quy trình của 5 mảng | Sản xuất, nhân sự, tiền lương |
| Mô tả trên Odoo 18 | Viết mã hoặc chạy thật tại cửa hàng |

Chi tiết ở [Giới thiệu và phạm vi](../chi-tiet/01-gioi-thieu-va-pham-vi.md).
