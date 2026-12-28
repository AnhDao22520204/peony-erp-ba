[← Về kiểm thử](../README.md)

# UAT · Thủ kho và quản lý kho

- **Người chạy:** Thủ kho, Quản lý kho
- **Dữ liệu:** xem [Dữ liệu chuẩn bị](../README.md#dữ-liệu-chuẩn-bị)

| Mã | Kịch bản | Yêu cầu | Kết quả |
|---|---|---|---|
| TC-REC-01 | Nhập đủ hàng | FR-REC-01, FR-REC-03, FR-REC-04, FR-REC-05 | Chưa chạy |
| TC-REC-02 | Nhập thiếu | FR-REC-02 | Chưa chạy |
| TC-REC-03 | Hàng không đạt | FR-REC-07, FR-REC-03 | Chưa chạy |
| TC-REC-04 | In và đính kèm hồ sơ | FR-REC-06 | Chưa chạy |
| TC-OUT-01 | Phiếu xuất đủ hàng | FR-OUT-01, FR-OUT-02, FR-OUT-03, FR-OUT-06 | Chưa chạy |
| TC-OUT-02 | Xuất một phần có duyệt | FR-OUT-04 | Chưa chạy |
| TC-OUT-03 | Quản lý từ chối xuất một phần | FR-OUT-04 | Chưa chạy |
| TC-OUT-04 | Hết hàng | FR-OUT-05 | Chưa chạy |
| TC-OUT-05 | Phiếu xuất sai và hồ sơ ký | FR-OUT-01, FR-OUT-07 | Chưa chạy |
| TC-CNT-01 | Kiểm kho không lệch | FR-CNT-01, FR-CNT-02, FR-CNT-03, FR-CNT-05 | Chưa chạy |
| TC-CNT-02 | Kiểm kho có lệch | FR-CNT-03, FR-CNT-04, FR-CNT-05, FR-CNT-06 | Chưa chạy |
| TC-CNT-03 | Yêu cầu hoặc kết quả không được duyệt | FR-CNT-01, FR-CNT-05 | Chưa chạy |
| TC-TRF-01 | Chuyển hàng giữa hai kho | FR-TRF-01, FR-TRF-02, FR-TRF-03, FR-TRF-04, FR-TRF-05 | Chưa chạy |
| TC-TRF-02 | Kho xuất hết hàng | FR-TRF-02 | Chưa chạy |
| TC-TRF-03 | Hàng chuyển không đạt | FR-TRF-06 | Chưa chạy |

## TC-REC-01 · Nhập đủ hàng

- **Kiểm tra:** FR-REC-01, FR-REC-03, FR-REC-04, FR-REC-05
- **Chuẩn bị:** Đơn mua 5 C đã xác nhận, C tồn 0

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Nhận sản phẩm** | Phiếu **Sẵn sàng**, chứng từ gốc là mã đơn mua | |
| 2 | Nhập số lô `LO-TEST-01` | Lô được lưu trên dòng hàng | |
| 3 | Bấm **Xác nhận** | Phiếu **Hoàn tất**, tồn C là 5 | |

## TC-REC-02 · Nhập thiếu

- **Kiểm tra:** FR-REC-02
- **Chuẩn bị:** Đơn mua 5 C, hàng về 3

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Sửa số lượng thành 3 rồi xác nhận | Tồn C tăng 3, không phải 5 | |
| 2 | Chọn nhận phần còn lại sau | Có phiếu mới với nhu cầu 2 | |

## TC-REC-03 · Hàng không đạt

- **Kiểm tra:** FR-REC-07, FR-REC-03
- **Chuẩn bị:** Đơn mua 5 C, 1 cái lỗi

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Ghi nhận 4 đạt, trả 1 | Tồn C tăng đúng 4 | |
| 2 | Xem chứng từ trả | Có lý do và liên kết phiếu nhập | |

## TC-REC-04 · In và đính kèm hồ sơ

- **Kiểm tra:** FR-REC-06
- **Chuẩn bị:** Phiếu nhập đã hoàn tất

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | In phiếu | Có chỗ ký cho thủ kho, mua hàng, người giao | |
| 2 | Đính kèm bản scan | Mở lại phiếu vẫn thấy tệp | |

## TC-OUT-01 · Phiếu xuất đủ hàng

- **Kiểm tra:** FR-OUT-01, FR-OUT-02, FR-OUT-03, FR-OUT-06
- **Chuẩn bị:** Đơn bán 1 A, tồn 10

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Mở phiếu giao | Đúng khách, sản phẩm, số lượng. Dòng báo đủ hàng | |
| 2 | Nhập số lô, bấm **Xác nhận** | Phiếu **Hoàn tất**, tồn A còn 9 | |

## TC-OUT-02 · Xuất một phần có duyệt

- **Kiểm tra:** FR-OUT-04
- **Chuẩn bị:** Đơn bán 5 B, tồn 2

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Mở phiếu giao | Báo chỉ có 2 trên 5 | |
| 2 | Quản lý duyệt xuất một phần | Xuất 2, tồn B là 0, phần chờ còn 3 | |

## TC-OUT-03 · Quản lý từ chối xuất một phần

- **Kiểm tra:** FR-OUT-04
- **Chuẩn bị:** Đơn bán 5 B, tồn 2

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Quản lý từ chối | Không xuất, tồn B vẫn là 2, phiếu vẫn chờ | |

## TC-OUT-04 · Hết hàng

- **Kiểm tra:** FR-OUT-05
- **Chuẩn bị:** Đơn bán 1 C, tồn 0

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm xác nhận phiếu giao | Không xuất được, tồn không xuống −1 | |
| 2 | Nhập kho 1 C rồi kiểm tra lại | Phiếu chuyển sang sẵn sàng và xuất được | |

## TC-OUT-05 · Phiếu xuất sai và hồ sơ ký

- **Kiểm tra:** FR-OUT-01, FR-OUT-07
- **Chuẩn bị:** Đơn bán ghi sai số lượng

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Báo lại bộ phận bán hàng, sửa đơn | Phiếu giao cập nhật theo đơn | |
| 2 | In, ký và đính kèm bản scan | Tệp mở lại được từ phiếu | |

## TC-CNT-01 · Kiểm kho không lệch

- **Kiểm tra:** FR-CNT-01, FR-CNT-02, FR-CNT-03, FR-CNT-05
- **Chuẩn bị:** A tồn 10

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Gửi yêu cầu kiểm, quản lý duyệt | Thủ kho tạo được phiếu | |
| 2 | Nhập đã đếm 10 | Chênh lệch 0, sang bước duyệt luôn | |

## TC-CNT-02 · Kiểm kho có lệch

- **Kiểm tra:** FR-CNT-03, FR-CNT-04, FR-CNT-05, FR-CNT-06
- **Chuẩn bị:** A tồn 10, thực tế 8

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Nhập đã đếm 8 | Chênh lệch **−2**, màu đỏ | |
| 2 | Trình duyệt khi chưa ghi nguyên nhân | Không cho trình *(theo ISS-06)* | |
| 3 | Ghi nguyên nhân, đủ hai bên duyệt, bấm **Áp dụng** | Tồn A là 8, lịch sử có người và thời điểm | |

## TC-CNT-03 · Yêu cầu hoặc kết quả không được duyệt

- **Kiểm tra:** FR-CNT-01, FR-CNT-05
- **Chuẩn bị:** A tồn 10

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Quản lý không duyệt yêu cầu | Kết thúc, tồn vẫn 10 | |
| 2 | Ở phiếu khác, quản lý không duyệt kết quả | Thủ kho phải đếm lại, tồn vẫn 10 | |

## TC-TRF-01 · Chuyển hàng giữa hai kho

- **Kiểm tra:** FR-TRF-01, FR-TRF-02, FR-TRF-03, FR-TRF-04, FR-TRF-05
- **Chuẩn bị:** A: Chính 10, Phụ 1 là 0

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Quản lý Phụ 1 gửi yêu cầu 4 A | Quản lý kho Chính nhận được danh sách | |
| 2 | Kho Chính kiểm tồn và tạo lệnh chuyển 4 A | Lệnh có mã, trạng thái theo từng bước | |
| 3 | Phụ 1 kiểm hàng, bấm **Xác nhận** | Chính còn 6, Phụ 1 có 4, tổng vẫn là 10 | |

## TC-TRF-02 · Kho xuất hết hàng

- **Kiểm tra:** FR-TRF-02
- **Chuẩn bị:** C tồn 0 ở mọi kho

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Phụ 1 yêu cầu 1 C | Kho Chính hủy và báo lại, tồn không đổi | |

## TC-TRF-03 · Hàng chuyển không đạt

- **Kiểm tra:** FR-TRF-06
- **Chuẩn bị:** Đã chuyển 4 A sang Phụ 1

| Bước | Thao tác | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|
| 1 | Bấm **Trả hàng** cho cả 4 | Có phiếu ngược. Chính về 10, Phụ 1 về 0 | |
