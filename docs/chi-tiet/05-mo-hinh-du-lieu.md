[← Về mục lục](../../README.md)

# 5. Mô hình dữ liệu

Chương này mô tả dữ liệu theo góc nhìn nghiệp vụ: có những loại hồ sơ nào, nối với nhau ra sao và mỗi hồ sơ gồm trường gì. Đây không phải thiết kế bảng cơ sở dữ liệu của Odoo.

## 5.1 Sơ đồ quan hệ

Sơ đồ do BA dựng lại từ các bảng "Thư viện dữ liệu" trong báo cáo.

```mermaid
erDiagram
  KHACH_HANG ||--o{ CO_HOI : "có"
  KHACH_HANG ||--o{ DON_BAN : "đặt"
  CO_HOI ||--o{ DON_BAN : "sinh ra"
  DON_BAN ||--|{ DONG_DON_BAN : "gồm"
  SAN_PHAM ||--o{ BIEN_THE : "có"
  BIEN_THE ||--o{ DONG_DON_BAN : "nằm trong"
  DON_BAN ||--o{ PHIEU_KHO : "tạo phiếu giao"
  DON_BAN ||--o{ HOA_DON : "xuất"
  NHA_CUNG_CAP ||--o{ DON_MUA : "nhận"
  DON_MUA ||--|{ DONG_DON_MUA : "gồm"
  BIEN_THE ||--o{ DONG_DON_MUA : "nằm trong"
  DON_MUA ||--o{ PHIEU_KHO : "tạo phiếu nhập"
  DON_MUA ||--o{ HOA_DON : "nhận"
  KHO ||--|{ VI_TRI : "chia thành"
  VI_TRI ||--o{ TON_KHO : "chứa"
  BIEN_THE ||--o{ TON_KHO : "được đếm"
  PHIEU_KHO }o--|| VI_TRI : "vị trí đích"
  HOA_DON ||--o{ THANH_TOAN : "được trả bằng"
  HOA_DON ||--o{ HOA_DON : "hoàn tiền cho"
```

## 5.2 Quy ước

- **Bắt buộc**: `x` là phải nhập, `tự động` là hệ thống điền, `–` là không bắt buộc, `?` là báo cáo không ghi rõ.
- Mỗi bảng ghi số bảng gốc trong báo cáo để tra lại.

## 5.3 Khách hàng

Nguồn: Bảng 3.2.4, BC tr.33.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Mã khách hàng | Mã phân biệt khách | tự động |
| Loại khách hàng | Cá nhân hoặc công ty | x |
| Tên khách hàng | | x |
| Địa chỉ, trang web, mã số thuế | | – |
| Người đại diện, chức vụ | | – |
| Điện thoại, email | Cần cho gửi báo giá và nhắc nợ | – |
| Nhân viên kinh doanh | Người phụ trách khách này | tự động |
| Điều khoản thanh toán, bảng giá | Áp dụng mặc định cho đơn của khách | – |

> Email và điện thoại không bắt buộc, nhưng quy trình gửi báo giá, gửi hóa đơn và nhắc nợ đều cần. Xem [ISS-11](../../issues/van-de-mo.md).

## 5.4 Nhà cung cấp

Nguồn: Bảng 3.3.4, BC tr.49–50.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Loại nhà cung cấp | Cá nhân hoặc công ty | x |
| Tên công ty | | x |
| Địa chỉ | Địa chỉ, thành phố, tỉnh, mã bưu điện, quốc gia | – |
| Mã số thuế, điện thoại, di động, email, website | | – |
| Thẻ, hình ảnh | | – |
| Nhân viên kinh doanh, bảng giá | Dùng khi bán cho đối tác này | – |
| Vị thế tài chính | Quy định thuế và tài khoản dùng cho đối tác | – |
| Nhắc nhở nhận hàng | Tự gửi email xác nhận trước ngày hàng về | – |
| Điều khoản thanh toán, tiền tệ | Mặc định cho đơn mua | – |
| Tài khoản ngân hàng | Tên ngân hàng, số tài khoản | – |
| Tài khoản phải thu, phải trả | Dùng cho hạch toán | mặc định, sửa được |
| Ghi chú nội bộ, liên hệ khác | | – |

## 5.5 Sản phẩm

Nguồn: Bảng 3.3.3, BC tr.45–49.

| Nhóm | Trường | Ý nghĩa | Bắt buộc |
|---|---|---|---|
| Chung | Tên sản phẩm | | x |
| | Bán được, mua được | Mặc định tích cả hai | mặc định, sửa được |
| | Loại sản phẩm | Tiêu dùng, dịch vụ hoặc lưu kho. Chỉ hàng lưu kho mới theo dõi tồn | x |
| | Chính sách xuất hóa đơn | Theo số đặt hoặc số đã giao | x |
| | Giá bán | Mặc định 1,00 ₫ | mặc định, sửa được |
| | Thuế bán hàng | | mặc định, sửa được |
| | Giá vốn | Dùng tính lợi nhuận | – |
| | Danh mục | Nhóm hàng | x |
| | Mã nội bộ, mã vạch, ghi chú | Ví dụ mã `VAY-001` | – |
| | Đơn vị tính, đơn vị mua | Hai đơn vị phải cùng loại | – |
| Bán hàng | Sản phẩm phụ kiện, thay thế, gợi ý mua thêm | Dùng cho website | – |
| | Mô tả bán hàng, danh mục website, ảnh và video | | – |
| Mua hàng | Bảng giá nhà cung cấp | Tên, giá, số lượng, tiền tệ, thời gian giao | – |
| | Chính sách kiểm soát | Theo số mua hoặc số nhận | x |
| | Mô tả mua hàng | | – |
| | Thuế mua | | mặc định, sửa được |
| Tồn kho | Tuyến | Cách bổ sung hàng: mua, theo yêu cầu… | x |
| | Người phụ trách, khối lượng, thể tích, thời gian giao | | xem ghi chú |
| | Mô tả phiếu nhập, phiếu xuất, phiếu chuyển | | – |
| Biến thể | Thuộc tính và giá trị | Ví dụ màu Trắng, cỡ S | – |
| Kế toán | Tài khoản doanh thu, chi phí, chênh lệch giá | Để trống thì lấy theo danh mục | – |

**Ghi chú:** báo cáo ghi nhóm kho vận là không bắt buộc (mục 6.2) nhưng nhóm logistics có cùng các trường lại là bắt buộc (mục 6.4). Hai trường thời gian sản xuất và ngày chuẩn bị sản xuất không dùng vì sản xuất nằm ngoài phạm vi.

> Giá bán mặc định 1,00 ₫ dễ gây bán nhầm giá. Màn hình thật đã có sản phẩm giá 1 ₫ và tồn −1. Xem [ISS-09](../../issues/van-de-mo.md).

## 5.6 Báo giá và đơn bán hàng

Hai chứng từ dùng chung một bản ghi, khác nhau ở trạng thái. Nguồn: Bảng 3.2.2, 3.2.3, BC tr.31–33.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Mã | Ví dụ `S00056` | tự động |
| Tên | | – |
| Khách hàng | Chọn có sẵn hoặc tạo mới | x |
| Địa chỉ xuất hóa đơn, địa chỉ giao | Lấy từ hồ sơ khách | tự động |
| Bảng giá | Chính sách giá áp dụng | mặc định, sửa được |
| Ngày hết hạn | Hạn hiệu lực của báo giá | – |
| Điều khoản thanh toán | Tạo ở phân hệ kế toán | – |
| Trạng thái | Báo giá, Báo giá đã gửi, Đơn bán hàng, Đã hủy | tự động |

**Dòng sản phẩm**

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Sản phẩm | | x khi có dòng |
| Mô tả | Lấy từ tên và mô tả sản phẩm | – |
| Số lượng | | – |
| Đơn vị tính | Lấy từ sản phẩm | mặc định |
| Đơn giá, thuế | Lấy từ sản phẩm | mặc định, sửa được |
| Đã giao, đã xuất hóa đơn | Chỉ có ở đơn bán hàng | tự động |

## 5.7 Yêu cầu báo giá và đơn mua hàng

Nguồn: Bảng 3.3.2, BC tr.44–45.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Mã | Ví dụ `P00027` | tự động |
| Nhà cung cấp | Chọn có sẵn hoặc tạo mới | x |
| Mã nhà cung cấp | Mã chứng từ bên bán, dùng để khớp khi nhận hàng | – |
| Hạn đặt hàng | Ngày báo giá được chốt thành đơn | x |
| Ngày hàng về dự kiến | | x |
| Yêu cầu xác nhận ngày | Tự gửi email hỏi lại trước ngày hàng về | – |
| Giao hàng đến | Kho nhận | x |
| Sản phẩm | Sản phẩm, số lượng, đơn giá, thuế | x |
| Bên mua | Người chịu trách nhiệm đơn | x |
| Chứng từ gốc, Incoterms, điều khoản thanh toán | | – |
| Tiền tệ | | x |
| Trạng thái | YCBG, YCBG đã gửi, Đơn mua hàng, Đã hủy | tự động |

## 5.8 Kho và vị trí

Nguồn: Bảng 3.4.4, 3.4.5, BC tr.63 và hình 1.4.6, tr.14.

| Kho | Vị trí tồn | Địa điểm |
|---|---|---|
| Chính | WH01/Tồn kho | Thủ Đức |
| Phụ 1 | WH02/Tồn kho | Tân Bình |
| Phụ 3 | WH03/Tồn kho | Tân Phú |
| Phụ 4 | WH04/Tồn kho | Đà Nẵng |

| Hồ sơ | Trường | Bắt buộc |
|---|---|---|
| Kho | Tên kho | x |
| | Vị trí tồn, địa chỉ | – |
| Vị trí | Tên vị trí | x |
| | Loại vị trí, danh mục lưu trữ | – |

Chi tiết và chỗ chưa khớp về tên kho ở [Kho và vị trí](../tom-tat/02-kho-va-vi-tri.md).

## 5.9 Phiếu nhập kho và phiếu giao hàng

Nguồn: Bảng 3.4.2, BC tr.57–58.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Mã phiếu | Ví dụ `WH02/IN/00013` | tự động |
| Nhập từ | Nhà cung cấp hoặc bên giao | ? |
| Loại hoạt động | Nhập, giao hàng, nội bộ | ? |
| Vị trí đích | Nơi cất hàng | ? |
| Ngày theo kế hoạch, hạn chót | | ? |
| Ngày hiệu lực | Lúc xác nhận phiếu | tự động |
| Chứng từ gốc | Mã đơn mua hoặc đơn bán | tự động |
| Dòng hàng | Sản phẩm, nhu cầu, số lượng thực tế | ? |
| Thông tin bổ sung, ghi chú | Đơn vị vận chuyển… | – |
| Trạng thái | Nháp, Sẵn sàng, Hoàn tất, Đã hủy | tự động |

## 5.10 Phiếu điều chuyển nội bộ

Nguồn: Bảng 3.4.11, BC tr.74.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Mã phiếu | Ví dụ `336/INT/00001`, là duy nhất | tự động |
| Từ, Đến | Vị trí nguồn, vị trí đích | ? |
| Liên hệ | Đối tác liên quan | ? |
| Ngày dự kiến | Ngày dự kiến nhận hàng | ? |
| Tài liệu gốc | | ? |
| Kiểu hoạt động | Kho và kiểu hoạt động | ? |
| Sản phẩm, đóng gói, nhu cầu | | ? |
| Trạng thái | Nháp, Đang chờ, Sẵn sàng, Hoàn tất, Đã hủy | tự động |

## 5.11 Kiểm kê và điều chỉnh tồn

Nguồn: Bảng 3.4.6, 3.4.9, BC tr.64, 71.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Địa điểm | Vị trí được kiểm | x |
| Sản phẩm | | x |
| Gói | Kiện hàng nếu có | – |
| Số lượng hiện có | Số trên hệ thống | tự động |
| Số lượng đã đếm | Số thủ kho đếm được | ? |
| Chênh lệch | Đã đếm − hiện có | tự động |
| Ngày dự kiến | | – |
| Người dùng | Người kiểm | – |
| Nguyên nhân chênh lệch | *Đề xuất BA*: quy trình yêu cầu tìm nguyên nhân nhưng chưa có chỗ ghi | x khi có lệch |

> Bảng 3.4.6 trong báo cáo dịch *On hand quantity* thành "chất lượng xách tay" và gắn nhầm mô tả cho vài trường. Bảng trên đã sửa theo nghĩa đúng.

## 5.12 Cơ hội bán hàng

Nguồn: BC tr.78–80.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Tên cơ hội | | ? |
| Liên hệ, email, điện thoại | | ? |
| Doanh thu dự kiến | | ? |
| Mức ưu tiên | 1 đến 3 sao | – |
| Giai đoạn | Cột trên bảng chu trình | tự động |
| Xác suất | Phần trăm khả năng thành công | tự động |
| Nhân viên phụ trách, thẻ, ngày đóng dự kiến | | – |
| Ghi chú nội bộ | | – |
| Lý do mất | *Đề xuất BA* | x khi đánh dấu mất |

## 5.13 Hóa đơn

Dùng chung cho hóa đơn bán, hóa đơn mua và hóa đơn hoàn tiền. Nguồn: Bảng 3.6.2, 3.6.6, 3.6.9, 3.6.12, BC tr.85–87, 100–102, 110–111, 116–117.

| Trường | Ý nghĩa | Bán | Mua | Hoàn |
|---|---|:---:|:---:|:---:|
| Số hóa đơn | `INV`, `BILL`, `RINV`, `RBILL` + năm + số | tự động | tự động | tự động |
| Khách hàng / nhà cung cấp | Đúng một đối tác | x | x | x |
| Địa chỉ giao hàng | Lấy từ khách | x | | x |
| Ngày hóa đơn | Ảnh hưởng kỳ kế toán | x | x | x |
| Ngày hạch toán | Ngày ghi sổ, có thể khác ngày hóa đơn | | x | x |
| Số tham chiếu | Số hóa đơn gốc của nhà cung cấp, dùng để tránh trùng | | – | x |
| Điều khoản thanh toán, ngày đến hạn | Ngày đến hạn tự tính hoặc nhập tay | – | – | – |
| Sổ nhật ký | Nơi ghi nhận giao dịch | x | x | x |
| Tham chiếu thanh toán, ngân hàng nhận | Kiểm tra kỹ khi có nhãn `untrusted` | | – | – |
| Dòng hóa đơn | Sản phẩm, tài khoản, số lượng, đơn giá, thuế | x | x | x |
| Bút toán | Tài khoản, nợ, có | tự động | tự động | tự động |
| Trạng thái | Nháp, Đã vào sổ | tự động | tự động | tự động |

**Riêng hóa đơn hoàn tiền** (Bảng 3.6.10, 3.6.13):

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Lý do | In trên hóa đơn hoàn tiền | x |
| Sổ nhật ký | | x |
| Ngày hiệu lực | Ngày ghi nhận trên sổ | x |
| Hóa đơn gốc | `Reversal of …` | tự động |

## 5.14 Thanh toán

Nguồn: Bảng 3.6.3, 3.6.7, BC tr.87, 102.

| Trường | Ý nghĩa | Bắt buộc |
|---|---|---|
| Mã phiếu | Ví dụ `PAY00037` | tự động |
| Sổ nhật ký | Ngân hàng hoặc Tiền mặt | x |
| Phương thức | Thủ công, chuyển khoản, cổng thanh toán | x |
| Tài khoản nhận | | – |
| Số tiền | Mặc định bằng số còn phải trả | x |
| Ngày thanh toán | Mặc định hôm nay | x |
| Nội dung | Thường là số hóa đơn | – |
| Trạng thái | Nháp, Đang xử lý, Đã trả | tự động |
