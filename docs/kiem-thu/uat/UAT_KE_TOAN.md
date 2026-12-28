[← Về kiểm thử](../README.md)

# UAT · Kế toán

- **Người chạy:** Kế toán
- **Dữ liệu:** xem [Dữ liệu chuẩn bị](../README.md#dữ-liệu-chuẩn-bị)

| Mã | Kịch bản | Yêu cầu | Kết quả |
|---|---|---|---|
| TC-AR-01 | Hóa đơn và thu đủ tiền | FR-AR-01, FR-AR-02, FR-AR-03, FR-AR-04 | Chưa chạy |
| TC-AR-02 | Thu một phần | FR-AR-04 | Chưa chạy |
| TC-AR-03 | Sửa hóa đơn nhập sai | FR-AR-05 | Chưa chạy |
| TC-AR-04 | Tổng kết công nợ theo kỳ | FR-AR-06, FR-AP-05 | Chưa chạy |
| TC-OD-01 | Nhắc nợ theo mốc | FR-OD-01, FR-OD-02, FR-OD-03, FR-OD-04 | Chưa chạy |
| TC-OD-02 | Khách trả sau lần nhắc đầu | FR-OD-05, FR-OD-03 | Chưa chạy |
| TC-AP-01 | Trả tiền nhà cung cấp | FR-AP-01, FR-AP-02, FR-AP-03 | Chưa chạy |
| TC-AP-02 | Lệch số lượng hoặc trùng hóa đơn | FR-AP-01, FR-AP-02 | Chưa chạy |
| TC-AP-03 | Theo dõi công nợ phải trả | FR-AP-04 | Chưa chạy |
| TC-CRF-01 | Hoàn tiền một phần cho khách | FR-CRF-01, FR-CRF-02, FR-CRF-04, FR-CRF-05 | Chưa chạy |
| TC-CRF-02 | Từ chối yêu cầu hoàn tiền | FR-CRF-01 | Chưa chạy |
| TC-CRF-03 | Hoàn và lập hóa đơn thay thế | FR-CRF-03 | Chưa chạy |
| TC-SRF-01 | Nhà cung cấp đồng ý hoàn | FR-SRF-01, FR-SRF-02, FR-SRF-03, FR-SRF-04 | Chưa chạy |
| TC-SRF-02 | Nhà cung cấp không đồng ý | FR-SRF-02 | Chưa chạy |

## TC-AR-01 · Hóa đơn và thu đủ tiền

- **Kiểm tra:** FR-AR-01, FR-AR-02, FR-AR-03, FR-AR-04
- **Chuẩn bị:** `KH-TEST-02`, điều khoản 30 ngày

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Tạo hóa đơn 1 A, ngày 01/06 | Tổng 275.000 ₫, đến hạn 01/07 | |
| 2 | Bấm **Confirm** | Trạng thái **Posted**, tổng nợ bằng tổng có | |
| 3 | Bấm **Print & Send** | Hộp thư thử nhận email có PDF | |
| 4 | Bấm **Pay**, chọn Bank, **Create Payment**, rồi **Validate** | Phiếu thu **Paid**, hóa đơn hết nợ | |

## TC-AR-02 · Thu một phần

- **Kiểm tra:** FR-AR-04
- **Chuẩn bị:** Hóa đơn 275.000 ₫

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Thanh toán 100.000 ₫ | Còn phải trả **175.000 ₫** | |

## TC-AR-03 · Sửa hóa đơn nhập sai

- **Kiểm tra:** FR-AR-05
- **Chuẩn bị:** Hóa đơn đã vào sổ, chưa thu tiền

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Reset to Draft**, sửa số lượng, **Confirm** | Tổng tiền mới đúng, có lịch sử thay đổi | |

## TC-AR-04 · Tổng kết công nợ theo kỳ

- **Kiểm tra:** FR-AR-06, FR-AP-05
- **Chuẩn bị:** Có hóa đơn, phiếu thu và hóa đơn hoàn trong kỳ

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Mở báo cáo phải thu của kỳ | Nợ cuối = nợ đầu + phát sinh − hoàn − đã thu | |
| 2 | Mở báo cáo phải trả của kỳ | Cùng công thức, khớp danh sách hóa đơn mua | |

## TC-OD-01 · Nhắc nợ theo mốc

- **Kiểm tra:** FR-OD-01, FR-OD-02, FR-OD-03, FR-OD-04
- **Chuẩn bị:** Ba hóa đơn trễ 1, 15 và 31 ngày

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Lọc **To Pay** | Thấy đủ ba hóa đơn, ngày đến hạn màu đỏ | |
| 2 | Gửi nhắc cho hóa đơn trễ 1 ngày | Email nhắc lần 1 | |
| 3 | Gửi nhắc cho hóa đơn trễ 15 ngày | Email nhắc lần 2 | |
| 4 | Mở hồ sơ khách của hóa đơn trễ 31 ngày | Có số điện thoại để gọi, ghi được kết quả | |

## TC-OD-02 · Khách trả sau lần nhắc đầu

- **Kiểm tra:** FR-OD-05, FR-OD-03
- **Chuẩn bị:** Hóa đơn đã nhắc lần 1

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Ghi nhận khách trả đủ | Hóa đơn rời danh sách **To Pay** | |
| 2 | Kiểm tra ở mốc 15 ngày | Không có email nhắc lần 2 | |

## TC-AP-01 · Trả tiền nhà cung cấp

- **Kiểm tra:** FR-AP-01, FR-AP-02, FR-AP-03
- **Chuẩn bị:** Đơn mua 594.000 ₫ đã nhận đủ

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Đối chiếu đơn mua, phiếu nhập, hóa đơn | Ba chứng từ cùng số lượng và đơn giá | |
| 2 | Nhập hóa đơn mua, **Confirm** | Vào sổ, đến hạn sau 15 ngày | |
| 3 | Bấm **Pay**, tạo và xác nhận phiếu chi | Phiếu chi **Paid**, công nợ giảm 594.000 ₫ | |

## TC-AP-02 · Lệch số lượng hoặc trùng hóa đơn

- **Kiểm tra:** FR-AP-01, FR-AP-02
- **Chuẩn bị:** Đặt 5, nhận 3, hóa đơn ghi 5

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Đối chiếu | Phát hiện lệch 2, chưa xác nhận hóa đơn | |
| 2 | Nhập lại một số tham chiếu đã có | Có cảnh báo trùng *(đề xuất BA)* | |

## TC-AP-03 · Theo dõi công nợ phải trả

- **Kiểm tra:** FR-AP-04
- **Chuẩn bị:** Có hóa đơn mua chưa trả và trễ hạn

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Mở trang tổng quan | Số hóa đơn và tổng tiền khớp danh sách | |

## TC-CRF-01 · Hoàn tiền một phần cho khách

- **Kiểm tra:** FR-CRF-01, FR-CRF-02, FR-CRF-04, FR-CRF-05
- **Chuẩn bị:** Hóa đơn 1 A và 1 B đã thanh toán, khách trả B vì lỗi

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Credit Note**, nhập lý do, **Reverse** | Hóa đơn hoàn tiền nháp, liên kết hóa đơn gốc | |
| 2 | Bỏ dòng A, chỉ giữ B | Tổng hoàn **220.000 ₫** gồm thuế | |
| 3 | Bấm **Confirm** và ghi nhận trả tiền | Có số `RINV/…`, trạng thái vào sổ | |
| 4 | Bấm **Print & Send** | Khách nhận email có hóa đơn hoàn tiền | |

## TC-CRF-02 · Từ chối yêu cầu hoàn tiền

- **Kiểm tra:** FR-CRF-01
- **Chuẩn bị:** Yêu cầu không thuộc trường hợp được hoàn

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Từ chối yêu cầu | Không có hóa đơn hoàn tiền, công nợ không đổi | |

## TC-CRF-03 · Hoàn và lập hóa đơn thay thế

- **Kiểm tra:** FR-CRF-03
- **Chuẩn bị:** Hóa đơn sai thuế

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Chọn **Reverse and Create Invoice** | Có hóa đơn hoàn tiền và một hóa đơn nháp mới để sửa | |

## TC-SRF-01 · Nhà cung cấp đồng ý hoàn

- **Kiểm tra:** FR-SRF-01, FR-SRF-02, FR-SRF-03, FR-SRF-04
- **Chuẩn bị:** Hóa đơn mua đã trả, có 1 C lỗi

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Gửi yêu cầu hoàn kèm lý do | Lưu được yêu cầu và hóa đơn gốc | |
| 2 | Ghi nhận nhà cung cấp đồng ý, tạo **Credit Note** cho 1 C | Tổng hoàn **275.000 ₫**, có `Reversal of` hóa đơn gốc | |
| 3 | Nhận tiền, bấm **Confirm** | Có số `RBILL/…`, công nợ cập nhật | |

## TC-SRF-02 · Nhà cung cấp không đồng ý

- **Kiểm tra:** FR-SRF-02
- **Chuẩn bị:** Đã gửi yêu cầu hoàn

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Ghi nhận từ chối kèm lý do | Kết thúc, không có hóa đơn hoàn tiền | |
