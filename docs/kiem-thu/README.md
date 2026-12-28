[← Về mục lục](../../README.md)

# Kiểm thử chấp nhận (UAT)

Bộ kịch bản để người dùng thật chạy thử trước khi đưa vào sử dụng. Mỗi vai trò một file.

> **Trạng thái: chưa chạy.** Đồ án chưa thử nghiệm trong môi trường thực tế (báo cáo tr.120), nên mọi kịch bản đều để trống cột kết quả. Không coi các kịch bản này là đã đạt.

| Vai trò | File | Kịch bản |
|---|---|---|
| Nhân viên bán hàng | [UAT_BAN_HANG.md](uat/UAT_BAN_HANG.md) | TC-SAL |
| Nhân viên mua hàng | [UAT_MUA_HANG.md](uat/UAT_MUA_HANG.md) | TC-PUR |
| Thủ kho và quản lý kho | [UAT_KHO.md](uat/UAT_KHO.md) | TC-REC, TC-OUT, TC-CNT, TC-TRF |
| Nhân viên chăm sóc khách hàng | [UAT_CHAM_SOC_KHACH_HANG.md](uat/UAT_CHAM_SOC_KHACH_HANG.md) | TC-CRM |
| Kế toán | [UAT_KE_TOAN.md](uat/UAT_KE_TOAN.md) | TC-AR, TC-OD, TC-AP, TC-CRF, TC-SRF |

## Dữ liệu chuẩn bị

Dùng một cơ sở dữ liệu thử, không dùng dữ liệu thật của khách.

| Dữ liệu | Giá trị |
|---|---|
| Khách hàng thử | `KH-TEST-01`, có email thử, điều khoản trả ngay. `KH-TEST-02`, điều khoản 30 ngày |
| Nhà cung cấp thử | `NCC-TEST-01`, có email thử, điều khoản 15 ngày |
| Sản phẩm A | Giá bán 250.000 ₫, giá mua 100.000 ₫, thuế 10%, tồn 10 ở kho Chính |
| Sản phẩm B | Giá bán 200.000 ₫, giá mua 190.000 ₫, thuế 10%, tồn 2 ở kho Chính |
| Sản phẩm C | Giá bán 170.000 ₫, giá mua 250.000 ₫, thuế 10%, tồn 0 |
| Kho | Chính và Phụ 1 |
| Tài khoản | Mỗi vai trò một tài khoản riêng |

Hai sản phẩm A và B có cùng giá với đơn `S00056` trong báo cáo, nên kết quả tính tiền so được với ảnh gốc. Trước mỗi kịch bản, đưa tồn về đúng bảng trên.

## Cách ghi kết quả

- **Đạt**: mọi bước đúng kết quả mong đợi.
- **Không đạt**: ghi bước sai, ảnh chụp và kết quả thực tế.
- **Chặn**: chưa chạy được vì thiếu dữ liệu hoặc đang chờ chốt.

## Điều kiện nghiệm thu *(đề xuất BA)*

- Mọi kịch bản phủ yêu cầu Must đều Đạt.
- Không còn lỗi làm sai tiền, sai tồn hoặc sai công nợ.
- Các điểm [ISS-01](../../issues/van-de-mo.md) đến ISS-05 đã được chốt.
