[← Về mục lục](../../README.md)

# 2. Kho và vị trí

| Kho | Vị trí tồn | Địa điểm |
|---|---|---|
| Chính | WH01/Tồn kho | Thủ Đức |
| Phụ 1 | WH02/Tồn kho | Tân Bình |
| Phụ 3 | WH03/Tồn kho | Tân Phú |
| Phụ 4 | WH04/Tồn kho | Đà Nẵng |

**Kho** là một địa điểm. **Vị trí** là chỗ cụ thể bên trong kho. Tồn được đếm theo vị trí, không chỉ theo kho.

## Bốn cách làm tồn thay đổi

| Việc | Tồn thay đổi | Quy trình |
|---|---|---|
| Nhập kho | Tăng theo số **thực nhận** | [3. Nhập kho](../../diagrams/bpmn/README.md#q3) |
| Xuất kho | Giảm theo số đã xuất | [4. Xuất kho](../../diagrams/bpmn/README.md#q4) |
| Kiểm kho | Sửa về số **đã đếm** | [5. Kiểm kho](../../diagrams/bpmn/README.md#q5) |
| Điều chuyển | Kho này giảm, kho kia tăng, tổng không đổi | [6. Điều chuyển](../../diagrams/bpmn/README.md#q6) |

**Ví dụ kiểm kho:** hệ thống ghi còn 4, đếm được 0. Chênh lệch là 0 − 4 = **−4**. Khi đã duyệt và áp dụng, tồn thành 0.

> Danh sách kho không có Phụ 2, và các phiếu dùng mã `336` thay cho `WH01` → `WH04`. Xem [ISS-14](../../issues/van-de-mo.md).
