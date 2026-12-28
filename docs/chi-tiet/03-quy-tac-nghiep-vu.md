[← Về mục lục](../../README.md)

# 3. Quy tắc nghiệp vụ

Quy tắc là điều luôn phải đúng, dù người dùng thao tác ở màn hình nào. Cột **Nguồn** ghi trang in trên báo cáo hoặc sơ đồ BPMN.

## 3.1 Chung và bán hàng

| Mã | Quy tắc | Áp dụng cho | Nguồn |
|---|---|---|---|
| BR-01 | Báo giá, đơn, phiếu kho, khách hàng có mã duy nhất do hệ thống sinh. Người dùng không tự đặt mã. | Mọi chứng từ | BC tr.31, 33, 44, 74 |
| BR-02 | Báo giá và đơn bán phải có khách hàng. | Bán hàng | BC tr.31, 32 |
| BR-03 | Tiền dòng = số lượng × đơn giá. Thuế lấy theo thiết lập của sản phẩm và sửa được. Tổng = tiền trước thuế + thuế. | Bán hàng, hóa đơn | BC tr.37, 85, 86 |
| BR-04 | Chỉ báo giá đã được khách đồng ý mới chuyển thành đơn bán hàng. Báo giá chưa phải là đơn hàng. | Bán hàng, CRM | BC tr.31, 80 |
| BR-05 | Hóa đơn luôn tạo ở trạng thái nháp, kiểm tra xong mới xác nhận vào sổ. | Hóa đơn | BC tr.38, 90 |
| BR-06 | Hóa đơn bán có ba loại: thường xuyên, trả trước theo phần trăm, trả trước số tiền cố định. | Hóa đơn bán | BC tr.38, 68 |
| BR-07 | Chứng từ đã hủy không giao hàng, không xuất hóa đơn. Báo giá đã hủy khôi phục được về trạng thái ban đầu. | Bán hàng, mua hàng | BC tr.41, 54, 83 |
| BR-08 | Hủy đơn bán thì phiếu giao đang **Sẵn sàng** hoặc **Đang chờ** cũng chuyển sang **Đã hủy**. | Bán hàng, kho | BC tr.41, 42 |

## 3.2 Mua hàng và sản phẩm

| Mã | Quy tắc | Áp dụng cho | Nguồn |
|---|---|---|---|
| BR-09 | Yêu cầu báo giá bắt buộc có: nhà cung cấp, hạn đặt hàng, ngày hàng về dự kiến, kho nhận, sản phẩm, tiền tệ. | Mua hàng | BC tr.44, 45 |
| BR-10 | Chỉ xác nhận đơn mua sau khi nhà cung cấp phản hồi. Không thống nhất được thì hủy. | Mua hàng | BC tr.43 |
| BR-11 | Hủy đơn mua thì trạng thái nhận hàng cũng chuyển sang **Đã hủy**. | Mua hàng, kho | BC tr.55 |
| BR-12 | Mỗi sản phẩm chọn một chính sách xuất hóa đơn: theo số lượng **đặt** hoặc theo số lượng **đã giao**. | Sản phẩm, bán hàng | BC tr.46 |
| BR-13 | Mỗi sản phẩm chọn một chính sách kiểm soát hóa đơn mua: theo số lượng **mua** hoặc theo số lượng **nhận**. | Sản phẩm, mua hàng | BC tr.47 |
| BR-14 | Chỉ sản phẩm loại **lưu kho** mới được theo dõi số tồn. Hàng tiêu dùng và dịch vụ thì không. | Sản phẩm, kho | BC tr.46 |

## 3.3 Kho

| Mã | Quy tắc | Áp dụng cho | Nguồn |
|---|---|---|---|
| BR-15 | Hàng nhập phải kiểm cả số lượng và chất lượng trước khi ký xác nhận. | Nhập kho | BC tr.57 |
| BR-16 | Tồn kho tăng theo số **thực nhận**, không theo số đặt. | Nhập kho | BC tr.52, 58 |
| BR-17 | Hàng không đạt thì gửi yêu cầu đổi trả cho nhà cung cấp, không đưa vào tồn. | Nhập kho | BPMN mua hàng, nhập kho |
| BR-18 | Phiếu nhập và phiếu xuất phải có đủ chữ ký các bên và bản scan đính kèm. | Nhập, xuất kho | BC tr.57, 62, 63 |
| BR-19 | Không xuất quá số đang có. Muốn xuất một phần thì quản lý phải duyệt. | Xuất kho | BPMN xuất kho |
| BR-20 | Hết hàng hoàn toàn thì chuyển sang quy trình nhập kho, đủ hàng mới xuất. | Xuất kho | BPMN xuất kho |
| BR-21 | Chỉ kiểm kho sau khi quản lý duyệt yêu cầu. | Kiểm kho | BC tr.70 |
| BR-22 | Chênh lệch = số đã đếm − số hiện có trên hệ thống. | Kiểm kho | BC tr.71, 72 |
| BR-23 | Có chênh lệch thì phải tìm nguyên nhân trước khi duyệt. | Kiểm kho | BC tr.70 |
| BR-24 | Chỉ sửa tồn khi quản lý đã duyệt **và** bộ phận yêu cầu đã xác nhận. | Kiểm kho | BC tr.70, BPMN kiểm kho |
| BR-25 | Kết quả không được duyệt thì kiểm lại, không sửa tồn. | Kiểm kho | BC tr.70 |
| BR-26 | Chỉ điều chuyển khi kho xuất còn hàng. Hết hàng thì hủy điều chuyển. | Điều chuyển | BC tr.73 |
| BR-27 | Kho nhận phải kiểm hàng. Đạt thì xác nhận, không đạt thì trả về kho xuất. | Điều chuyển | BC tr.74 |

## 3.4 Chăm sóc khách hàng

| Mã | Quy tắc | Áp dụng cho | Nguồn |
|---|---|---|---|
| BR-28 | Cơ hội chỉ được tính là thành công khi khách đã thanh toán. | CRM | BC tr.83 |
| BR-29 | Khách chưa mua hoặc từ chối vẫn được giữ lại để tiếp tục chăm sóc. | CRM | BC tr.77 |

## 3.5 Kế toán

| Mã | Quy tắc | Áp dụng cho | Nguồn |
|---|---|---|---|
| BR-30 | Mỗi hóa đơn gắn với đúng một khách hàng hoặc một nhà cung cấp. | Hóa đơn | BC tr.85, 100 |
| BR-31 | Ngày đến hạn tính từ ngày hóa đơn theo điều khoản thanh toán. Không chọn điều khoản thì phải trả ngay. | Hóa đơn | BC tr.86, 87 |
| BR-32 | Khách chuyển khoản thì ghi vào sổ **Ngân hàng**, trả tiền mặt thì ghi vào sổ **Tiền mặt**. | Thanh toán | BC tr.92 |
| BR-33 | Số tiền thanh toán mặc định bằng số còn phải trả, sửa được khi chỉ trả một phần. | Thanh toán | BC tr.87 |
| BR-34 | Nhắc nợ ba mốc: trễ **1 ngày** gửi email lần 1, trễ **15 ngày** gửi email lần 2, trễ hơn **30 ngày** thì gọi điện. | Công nợ trễ hạn | BC tr.94, 96, BPMN trễ hạn |
| BR-35 | Khách trả xong thì gửi hóa đơn xác nhận và dừng nhắc nợ. | Công nợ | BC tr.85, 94, 95 |
| BR-36 | Chỉ trả tiền nhà cung cấp sau khi đối chiếu đơn mua, hàng nhận và hóa đơn. | Công nợ NCC | BC tr.44, 99 |
| BR-37 | Hóa đơn hoàn tiền phải liên kết hóa đơn gốc và có lý do. | Hoàn tiền | BC tr.109, 111, 115 |
| BR-38 | Chỉ hoàn tiền khi thuộc các trường hợp ở [bảng dưới](#trường-hợp-được-hoàn-tiền). | Hoàn tiền | BC tr.109, 111, 117 |
| BR-39 | Yêu cầu hoàn không hợp lệ hoặc nhà cung cấp không đồng ý thì kết thúc, không ghi sổ. | Hoàn tiền | BC tr.109, 115 |
| BR-40 | Hóa đơn nhập sai thì đưa về nháp để sửa, không sửa trực tiếp trên hóa đơn đã vào sổ. | Hóa đơn | BC tr.93 |
| BR-41 | Cuối mỗi kỳ, kế toán cập nhật và tổng kết toàn bộ công nợ. | Công nợ | BC tr.85, 99, 109, 115 |

### Trường hợp được hoàn tiền

| Hoàn cho khách | Nhà cung cấp hoàn cho cửa hàng |
|---|---|
| Khách trả hàng vì hư hỏng hoặc không đúng yêu cầu | Hàng hỏng, lỗi hoặc không đạt tiêu chuẩn |
| Hóa đơn sai giá trị, thuế hoặc chiết khấu | Giao sai số lượng hoặc giao nhầm hàng |
| Giao dịch bị hủy một phần hoặc toàn bộ | Đơn không còn cần do đổi kế hoạch hoặc đặt nhầm |
| Khuyến mãi hoặc giảm giá sau khi đã xuất hóa đơn | Nhà cung cấp giảm giá sau khi xuất hóa đơn |
| | Hai bên đồng ý đổi giá trị hoặc số lượng |

### Ví dụ mốc nhắc nợ

Hóa đơn đến hạn ngày **01/06**, khách chưa trả:

| Ngày | Số ngày trễ | Việc kế toán làm |
|---|---:|---|
| 02/06 | 1 | Gửi email nhắc lần 1 |
| 16/06 | 15 | Gửi email nhắc lần 2 |
| 02/07 | 31 | Gọi điện |

Bảng này tính theo phần chữ của báo cáo. Sơ đồ BPMN lại đếm 15 ngày kể từ email trước, nên mốc lệch một ngày. Cách tính cuối cùng chờ chốt ở [ISS-05](../../issues/van-de-mo.md).
