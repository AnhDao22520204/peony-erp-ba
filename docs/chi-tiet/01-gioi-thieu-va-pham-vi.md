[← Về mục lục](../../README.md)

# 1. Giới thiệu và phạm vi

## 1.1 Tài liệu này dùng để làm gì

Tài liệu mô tả cách Cửa hàng thời trang Peony bán hàng, mua hàng, quản lý kho, chăm sóc khách và theo dõi công nợ trên **Odoo 18**. Người đọc chính là người triển khai Odoo, người kiểm thử và người duyệt nghiệp vụ của cửa hàng.

Nội dung được viết lại từ báo cáo đồ án môn học IS336.P21 của Nhóm 7 (06/2025). Phần nào báo cáo không có mà BA bổ sung đều được ghi rõ là *đề xuất BA*.

## 1.2 Doanh nghiệp

| Mục | Nội dung |
|---|---|
| Tên | Cửa hàng thời trang Peony |
| Khẩu hiệu | "Mặc đẹp là điều cần làm mỗi ngày" |
| Mặt hàng | Áo thun, sơ mi, quần jeans, chân váy, đầm, áo khoác, mũ và phụ kiện nam nữ |
| Cách kinh doanh | Nhập hàng từ công ty đối tác rồi bán lại, chủ yếu cho khách lẻ (B2C) |
| Địa điểm | TP Thủ Đức, TP Hồ Chí Minh |
| Khách hàng chính | 18–30 tuổi, nữ nhiều hơn, sống ở thành phố lớn, quen mua hàng online |
| Kênh bán | Shopee, TikTok Shop, website, mạng xã hội, truyền miệng |
| Thời gian triển khai Odoo | 05/2025 |

Nguồn: báo cáo tr.10–11.

### Dữ liệu trên hệ thống

| Dữ liệu | Số lượng |
|---|---:|
| Danh mục sản phẩm | 34 |
| Sản phẩm | 48 |
| Khách hàng | 1.003 |
| Nhà cung cấp | 100 |
| Kho hàng | 4 |

Nguồn: báo cáo tr.12–14. Danh mục hình ở đầu báo cáo ghi số khác, xem [ISS-13](../../issues/van-de-mo.md).

## 1.3 Vấn đề trước khi có ERP

| Mảng | Trước khi có ERP | Mong muốn sau khi có ERP |
|---|---|---|
| Phối hợp giữa các bộ phận | Mỗi bộ phận dùng công cụ riêng, trao đổi qua email, giấy tờ | Mọi giao dịch đi trên một hệ thống, bộ phận sau thấy ngay kết quả của bộ phận trước |
| Dữ liệu | Nằm rải rác trong Excel và giấy tờ, dễ trùng và lệch | Một nguồn dữ liệu dùng chung |
| Quy trình | Làm tay, khó biết đang ở bước nào | Mỗi chứng từ có trạng thái rõ ràng |
| Vận hành | Nhiều bước lặp lại, dễ sai | Chứng từ sau lấy dữ liệu từ chứng từ trước |

Nguồn: báo cáo tr.17–18.

## 1.4 Mục tiêu

| Mã | Mục tiêu | Nhóm yêu cầu đáp ứng |
|---|---|---|
| MT-01 | Quản lý bán hàng, mua hàng, kho, khách hàng và kế toán trên một hệ thống | Tất cả |
| MT-02 | Dữ liệu đi liền mạch từ báo giá đến hóa đơn, từ đặt hàng đến trả tiền | FR-SAL, FR-PUR, FR-AR, FR-AP |
| MT-03 | Số tồn trên hệ thống khớp với hàng thực tế ở cả 4 kho | FR-REC, FR-OUT, FR-CNT, FR-TRF |
| MT-04 | Không bỏ sót công nợ phải thu và phải trả | FR-AR, FR-OD, FR-AP |
| MT-05 | Hoàn tiền có căn cứ và lần được về hóa đơn gốc | FR-CRF, FR-SRF |
| MT-06 | Theo dõi khách từ lúc quan tâm đến sau khi mua | FR-CRM |
| MT-07 | Người quản lý có số liệu đúng để quyết định | FR-PUR-06, FR-AR-06, FR-AP-04, FR-AP-05 |

Mục tiêu tổng hợp từ báo cáo tr.15. Báo cáo không đặt chỉ số đo, nên chưa có con số mục tiêu.

## 1.5 Phạm vi

| Dịch vụ | Trong phạm vi |
|---|---|
| Quản lý nghiệp vụ bán hàng | Có |
| Quản lý nghiệp vụ mua hàng | Có |
| Quản lý kế toán và phân tích tài chính | Có |
| Quản lý kho và logistics | Có |
| Theo dõi khách tiềm năng và đóng cơ hội (CRM) | Có |
| Quản lý sản xuất | Không |
| Quản lý và đánh giá nhân viên | Không |
| Kiểm soát thời gian làm việc của nhân viên | Không |

Nguồn: báo cáo tr.14–15.

**Để giai đoạn sau** (báo cáo tr.120–121): chương trình khuyến mãi, báo cáo thuế và báo cáo tài chính theo luật Việt Nam, kết nối mạng xã hội và website bán hàng, kết nối chuỗi cung ứng, ví điện tử MoMo/ZaloPay, ứng dụng di động.

> Báo cáo có nhắc việc đồng bộ Facebook và TikTok trong phần phạm vi nhưng không mô tả quy trình nào. Việc này đang mở ở [ISS-10](../../issues/van-de-mo.md).

## 1.6 Các bên liên quan

| Bên | Việc chính | Quan tâm điều gì |
|---|---|---|
| Khách hàng | Nhận báo giá, mua hàng, thanh toán, phản hồi | Đúng hàng, đúng giá, hoàn tiền nhanh |
| Nhân viên bán hàng | Báo giá, đơn hàng, hóa đơn bán | Ít nhập liệu, biết còn hàng hay không |
| Nhân viên chăm sóc khách hàng | Tìm khách, tư vấn, nhận phản hồi | Không bỏ quên khách |
| Nhân viên mua hàng | Hỏi giá, đặt hàng, kiểm hóa đơn mua | Hàng về đúng hạn |
| Thủ kho và nhân viên kho | Nhập, xuất, kiểm, chuyển hàng | Số tồn khớp thực tế |
| Quản lý, quản lý kho | Duyệt kiểm kho, xuất một phần, điều chuyển | Kiểm soát được ngoại lệ |
| Kế toán | Hóa đơn, thu chi, công nợ, hoàn tiền | Chứng từ khớp nhau |
| Nhà cung cấp | Báo giá, giao hàng, xuất hóa đơn, hoàn tiền | Nhận đơn rõ ràng, được trả đúng hạn |

## 1.7 Từ viết tắt

| Từ | Nghĩa |
|---|---|
| ERP | Hệ thống hoạch định nguồn lực doanh nghiệp |
| CRM | Quản lý quan hệ khách hàng |
| YCBG / RFQ | Yêu cầu báo giá gửi nhà cung cấp |
| NCC | Nhà cung cấp |
| Credit Note | Hóa đơn hoàn tiền |
| BPMN | Ký hiệu vẽ sơ đồ quy trình |
| Must / Should | Bắt buộc có / nên có |
| BC tr.30 | Trang 30 in trên báo cáo đồ án |
