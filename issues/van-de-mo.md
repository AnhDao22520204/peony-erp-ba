[← Về mục lục](../README.md)

# Điểm cần chốt

Đây là những chỗ báo cáo chưa nói, hoặc nói hai cách khác nhau. Mỗi điểm có đề xuất của BA để người phụ trách chọn. Khi chốt, ghi quyết định vào bảng và sửa chương liên quan.

**Trạng thái:** cả 15 điểm đang **Mở**, chưa có quyết định nào.

| Mã | Vấn đề | Ảnh hưởng tới | Đề xuất hiện tại | Người chốt | Trạng thái |
|---|---|---|---|---|---|
| ISS-01 | Hủy đơn bán đã có hóa đơn thì xử lý hóa đơn thế nào? | FR-SAL-11, UC-02, UC-13 | Chặn hủy cho tới khi hóa đơn được hoàn hoặc hủy | Kế toán | Mở |
| ISS-02 | Xuất hóa đơn trước hay sau khi giao hàng? | FR-SAL-07, BR-12 | Hàng lưu kho: hóa đơn theo số đã giao. Đơn trả trước: dùng hóa đơn trả trước | Kế toán, Bán hàng | Mở |
| ISS-03 | Ai tạo hóa đơn bán và ai ghi nhận thanh toán? | FR-SAL-07, 09, FR-AR-01, 04 | Bán hàng tạo nháp. Kế toán xác nhận và ghi nhận tiền | Kế toán | Mở |
| ISS-04 | Ai được bấm điều chỉnh tồn sau khi duyệt? | FR-CNT-06, BR-24 | Thủ kho bấm sau khi đủ hai bên duyệt | Quản lý | Mở |
| ISS-05 | Mốc nhắc nợ tính từ ngày nào, và sau khi gọi điện thì làm gì? | FR-OD-02 → 04, BR-34 | Tính từ ngày đến hạn: 1, 15 và 31 ngày. Trễ quá 45 ngày thì chuyển quản lý và ngừng bán chịu | Kế toán, Quản lý | Mở |
| ISS-06 | Tìm ra nguyên nhân chênh lệch tồn rồi thì đi đâu? | FR-CNT-04, BR-23 | Ghi nguyên nhân rồi sang bước quản lý duyệt | Quản lý | Mở |
| ISS-07 | Các giai đoạn CRM gồm những gì, theo thứ tự nào? | FR-CRM-02, 05 | Mới, Tư vấn, Đủ điều kiện, Đã báo giá, Thành công. Mất là trạng thái riêng | Chăm sóc khách hàng | Mở |
| ISS-08 | Khách trả hàng sau khi nhận thì hàng về kho thế nào? | UC-13, FR-CRF-02 | Tạo phiếu trả từ phiếu giao, kiểm hàng rồi mới hoàn tiền | Kho, Kế toán | Mở |
| ISS-09 | Xử lý sản phẩm giá 1 ₫ và tồn âm ra sao? | FR-PUR-09, FR-OUT-03, BR-19 | Bắt buộc nhập giá trước khi cho bán. Chặn xuất khi tồn không đủ | Kho, Bán hàng | Mở |
| ISS-10 | Đồng bộ Facebook, TikTok có làm trong giai đoạn này không? | Phạm vi | Đưa sang giai đoạn sau | Quản lý | Mở |
| ISS-11 | Email và điện thoại khách có bắt buộc không? | FR-SAL-03, 12, FR-OD-04 | Bắt buộc có ít nhất một, và bắt buộc email khi bán chịu | Bán hàng, Kế toán | Mở |
| ISS-12 | Khuyến mãi được tính và ghi trên báo giá thế nào? | FR-SAL-01 | Giai đoạn này chỉ nhập chiết khấu theo dòng | Bán hàng | Mở |
| ISS-13 | Dữ liệu nào là dữ liệu đúng để đưa vào hệ thống? | Dữ liệu ban đầu | Lấy số ở phần nội dung, rồi đếm lại trên Odoo trước khi dùng thật | Quản lý | Mở |
| ISS-14 | Mã kho và tên kho nào là chính thức? | FR-TRF, dữ liệu kho | Đặt tên theo khu vực và dùng một bộ mã `WH01` → `WH04` | Kho | Mở |
| ISS-15 | Ai scan và đính kèm hồ sơ nhập kho? | FR-REC-06, BR-18 | Thủ kho, vì đang giữ phiếu đã ký | Kho, Mua hàng | Mở |

## Giải thích thêm

### ISS-01 · Hủy đơn đã có hóa đơn

Trong ảnh minh họa, đơn `S00056` đã có hóa đơn nhưng vẫn bấm **Hủy** được. Nếu làm vậy ngoài đời, sổ sách còn một hóa đơn 495.000 ₫ cho đơn không còn tồn tại.

### ISS-02 · Hóa đơn trước hay sau khi giao

Bảng bước ghi giao hàng (bước 8) rồi mới gửi hóa đơn (bước 9). Trong ảnh minh họa thì đơn `S00056` có **Đã giao 0** và **Đã xuất hóa đơn 1**, tức là hóa đơn đi trước.

### ISS-03 · Ai làm hóa đơn

| Phần báo cáo | Người tạo hóa đơn | Người ghi nhận tiền |
|---|---|---|
| Bán hàng (tr.31, 38) | Nhân viên bán hàng | Bảng ghi kế toán, phần minh họa ghi nhân viên bán hàng |
| Xuất kho (tr.63) | Thủ kho | – |
| Công nợ khách hàng (tr.84–85) | Kế toán | Bán hàng xác nhận, kế toán ghi nhận |

### ISS-04 · Ai điều chỉnh tồn

Bảng bước giao việc điều chỉnh cho **bộ phận yêu cầu**. Bộ phận này có thể là bán hàng, nên không phù hợp để sửa số tồn.

### ISS-05 · Mốc nhắc nợ

Phần chữ ghi trễ 15 ngày và hơn 30 ngày. Sơ đồ thì chờ 15 ngày sau mỗi email, tính ra ngày trễ thứ 16 và 31. Cả hai đều không nói gọi điện xong mà khách vẫn chưa trả thì làm gì.

### ISS-07 · Giai đoạn CRM

- Phần chữ: Mới, Consulting (Tư vấn), Qualified (Đủ điều kiện), Đã thanh toán.
- Ảnh màn hình: Tư vấn, Báo giá, Tiềm năng, Đạt, Đạt một nửa chỉ tiêu.

### ISS-09 · Giá 1 ₫ và tồn âm

Ảnh danh sách sản phẩm có *Quần tây ống rộng lưng cao (S, Đen)* giá **1 ₫** và tồn **−1**. Có vẻ một biến thể đã bị tạo thành sản phẩm riêng và bán khi chưa có hàng.

### ISS-13 · Số liệu ban đầu

| Dữ liệu | Danh mục hình | Phần nội dung |
|---|---:|---:|
| Sản phẩm | 427 | 48 |
| Khách hàng | 840 | 1.003 |
| Nhà cung cấp | 1.042 | 100 |

Tài liệu này dùng số ở phần nội dung vì có ảnh màn hình đi kèm. Ảnh minh họa phân hệ kế toán lại dùng dữ liệu mẫu tháng 12/2024 với mặt hàng không phải thời trang, nên không dùng làm số liệu của Peony.

### ISS-14 · Mã kho

Danh sách kho ghi `WH01` → `WH04` và tên Chính, Phụ 1, Phụ 3, Phụ 4 (không có Phụ 2). Các phiếu lại dùng vị trí `336/Tồn kho`, và phiếu nhập `WH02/IN/…` có vị trí đích là `336/Tồn kho`.

### ISS-15 · Ai scan hồ sơ nhập kho

Bảng bước của báo cáo giao việc này cho thủ kho, còn sơ đồ gốc đặt ở làn nhân viên mua hàng. Sơ đồ vẽ lại giữ làn của sơ đồ gốc cho tới khi chốt.
