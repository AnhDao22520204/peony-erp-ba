# Sơ đồ BPMN các quy trình của Cửa hàng thời trang Peony

[← Về trang chính](../../README.md)

File gốc để sửa: [BPMN_Peony.drawio](../BPMN_Peony.drawio), mở bằng [draw.io](https://app.diagrams.net). Mỗi quy trình là một trang trong file. Các hình dưới đây là bản xem nhanh.

Mỗi hàng ngang là việc của một người. Đọc từ trái sang phải, theo mũi tên. **Viền tím nét đứt** là phần BA thêm, báo cáo gốc không có và cần duyệt.

| Quy trình | Ai tham gia |
|---|---|
| [0. Tổng quan](#q0) | Các quy trình nối với nhau thế nào |
| [1. Bán hàng](#q1) | Nhân viên bán hàng, Thủ kho, Kế toán, Khách hàng |
| [2. Mua hàng](#q2) | Nhân viên mua hàng, Thủ kho, Kế toán, Nhà cung cấp |
| [3. Nhập kho](#q3) | Thủ kho, Nhân viên mua hàng, Kế toán, Nhà cung cấp |
| [4. Xuất kho](#q4) | Nhân viên bán hàng, Thủ kho, Quản lý |
| [5. Kiểm kho](#q5) | Bộ phận yêu cầu, Quản lý, Thủ kho |
| [6. Điều chuyển kho](#q6) | Quản lý và nhân viên của kho xuất, kho nhận |
| [7. Chăm sóc khách hàng](#q7) | Nhân viên chăm sóc, Thủ kho, Khách hàng |
| [8. Công nợ khách hàng](#q8) | Nhân viên bán hàng, Kế toán, Khách hàng |
| [9. Công nợ trễ hạn](#q9) | Kế toán, Nhân viên bán hàng, Khách hàng |
| [10. Công nợ nhà cung cấp](#q10) | Kế toán, Nhân viên mua hàng, Nhà cung cấp |
| [11. Hoàn tiền cho khách hàng](#q11) | Kế toán, Thủ kho, Khách hàng |
| [12. Nhận hoàn tiền từ nhà cung cấp](#q12) | Kế toán, Nhà cung cấp |

## Chú giải ký hiệu

![Chú giải ký hiệu](chu-giai.png)

## Khác gì so với sơ đồ trong báo cáo

Sơ đồ gốc được giữ nguyên trong thư mục [goc](goc/). Trên một số hình gốc còn tên pool "Nhà Tạp Hóa" từ mẫu cũ, bản vẽ lại đã thống nhất là **Cửa hàng thời trang Peony**.

| Quy trình | Bản gốc | Đã bổ sung, sửa |
|---|---|---|
| 0. Tổng quan | [Xem](goc/00-tong-quan.png) | Ba nhánh chạy song song rời nhau được nối theo thứ tự thật: bán hàng → xuất kho → công nợ, mua hàng → nhập kho → công nợ. Thêm nhánh hết hàng, điều chuyển kho và hoàn tiền từ nhà cung cấp. |
| 1. Bán hàng | [Xem](goc/01-ban-hang.png) | Thêm bước tạo hóa đơn nháp và kiểm tra trước khi gửi, báo giá hết hạn, khách trả chưa đủ. |
| 2. Mua hàng | [Xem](goc/02-mua-hang.png) | Nối bước gửi yêu cầu với bước nhận phản hồi, và gửi đơn mua với nhập kho (bản gốc bị đứt). Thêm nhánh thương lượng và hóa đơn không khớp. |
| 3. Nhập kho | [Xem](goc/03-nhap-kho.png) | Bỏ phần hỏi giá vì đã có ở quy trình 2. Thêm nhánh nhận thiếu, điểm gom sau khi chạy song song, và kết thúc cho nhánh đổi trả. |
| 4. Xuất kho | [Xem](goc/04-xuat-kho.png) | Gộp hai chuỗi xuất đủ và xuất một phần đang lặp lại. Nối quy trình nhập kho quay về bước kiểm tồn. Sửa nhãn bắt đầu còn sót chữ mẫu. |
| 5. Kiểm kho | [Xem](goc/05-kiem-kho.png) | Nối ô "Tìm nguyên nhân" sang bước duyệt. Chuyển việc điều chỉnh tồn sang thủ kho. |
| 6. Điều chuyển kho | [Xem](goc/06-dieu-chuyen-kho.png) | Thêm bước lập danh sách thiếu, báo lại khi hết hàng, và kho xuất nhận lại hàng không đạt. |
| 7. Chăm sóc khách hàng | [Xem](goc/07-cham-soc-khach-hang.png) | Nối "Giao hàng" với bước nhận phản hồi. Thêm kết quả khi khách không trả tiền. |
| 8. Công nợ khách hàng | [Xem](goc/08-cong-no-khach-hang.png) | Nối hai đoạn rời của bản gốc. Thêm nhánh trả một phần và chuyển sang nợ trễ hạn. |
| 9. Công nợ trễ hạn | [Xem](goc/09-cong-no-tre-han.png) | Mốc nhắc tính theo số ngày trễ. Thêm hướng xử lý khi gọi điện xong khách vẫn chưa trả. |
| 10. Công nợ nhà cung cấp | [Xem](goc/10-cong-no-nha-cung-cap.png) | Thêm nhánh ba chứng từ không khớp, bước chờ đến hạn trả. |
| 11. Hoàn tiền cho khách hàng | [Xem](goc/11-hoan-tien-khach-hang.png) | Thêm nhận lại hàng, từ chối có lý do và lập hóa đơn thay thế. |
| 12. Nhận hoàn tiền từ nhà cung cấp | [Xem](goc/12-hoan-tien-nha-cung-cap.png) | Vẽ đủ việc bên nhà cung cấp. Thêm bước lưu lý do khi bị từ chối. |

<a id="q0"></a>

## 0. Tổng quan

![Tổng quan](00-tong-quan.png)

<a id="q1"></a>

## 1. Bán hàng

Mô tả từng bước: [UC-01](../../docs/chi-tiet/04-ca-su-dung.md#uc-01--bán-hàng-từ-báo-giá-đến-thanh-toán)

![Bán hàng](01-ban-hang.png)

<a id="q2"></a>

## 2. Mua hàng

Mô tả từng bước: [UC-03](../../docs/chi-tiet/04-ca-su-dung.md#uc-03--mua-hàng-từ-hỏi-giá-đến-đặt-hàng)

![Mua hàng](02-mua-hang.png)

<a id="q3"></a>

## 3. Nhập kho

Mô tả từng bước: [UC-05](../../docs/chi-tiet/04-ca-su-dung.md#uc-05--nhập-kho)

![Nhập kho](03-nhap-kho.png)

<a id="q4"></a>

## 4. Xuất kho

Mô tả từng bước: [UC-06](../../docs/chi-tiet/04-ca-su-dung.md#uc-06--xuất-kho)

![Xuất kho](04-xuat-kho.png)

<a id="q5"></a>

## 5. Kiểm kho

Mô tả từng bước: [UC-07](../../docs/chi-tiet/04-ca-su-dung.md#uc-07--kiểm-kho)

![Kiểm kho](05-kiem-kho.png)

<a id="q6"></a>

## 6. Điều chuyển kho

Mô tả từng bước: [UC-08](../../docs/chi-tiet/04-ca-su-dung.md#uc-08--điều-chuyển-kho)

![Điều chuyển kho](06-dieu-chuyen-kho.png)

<a id="q7"></a>

## 7. Chăm sóc khách hàng

Mô tả từng bước: [UC-09](../../docs/chi-tiet/04-ca-su-dung.md#uc-09--chăm-sóc-khách-hàng)

![Chăm sóc khách hàng](07-cham-soc-khach-hang.png)

<a id="q8"></a>

## 8. Công nợ khách hàng

Mô tả từng bước: [UC-10](../../docs/chi-tiet/04-ca-su-dung.md#uc-10--xử-lý-công-nợ-khách-hàng)

![Công nợ khách hàng](08-cong-no-khach-hang.png)

<a id="q9"></a>

## 9. Công nợ trễ hạn

Mô tả từng bước: [UC-11](../../docs/chi-tiet/04-ca-su-dung.md#uc-11--xử-lý-công-nợ-trễ-hạn)

![Công nợ trễ hạn](09-cong-no-tre-han.png)

<a id="q10"></a>

## 10. Công nợ nhà cung cấp

Mô tả từng bước: [UC-12](../../docs/chi-tiet/04-ca-su-dung.md#uc-12--xử-lý-công-nợ-nhà-cung-cấp)

![Công nợ nhà cung cấp](10-cong-no-nha-cung-cap.png)

<a id="q11"></a>

## 11. Hoàn tiền cho khách hàng

Mô tả từng bước: [UC-13](../../docs/chi-tiet/04-ca-su-dung.md#uc-13--hoàn-tiền-cho-khách-hàng)

![Hoàn tiền cho khách hàng](11-hoan-tien-khach-hang.png)

<a id="q12"></a>

## 12. Nhận hoàn tiền từ nhà cung cấp

Mô tả từng bước: [UC-14](../../docs/chi-tiet/04-ca-su-dung.md#uc-14--nhận-hoàn-tiền-từ-nhà-cung-cấp)

![Nhận hoàn tiền từ nhà cung cấp](12-hoan-tien-nha-cung-cap.png)

## Sửa sơ đồ

Nội dung nằm trong [bpmn_noi_dung.py](../../tools/bpmn_noi_dung.py). Sửa xong thì chạy lệnh dưới để dựng lại file draw.io và ảnh.

```
python -X utf8 tools/ve_bpmn.py
```
