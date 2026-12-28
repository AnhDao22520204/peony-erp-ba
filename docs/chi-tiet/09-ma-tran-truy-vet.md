[← Về mục lục](../../README.md)

# 9. Ma trận truy vết

Bảng này nối mỗi yêu cầu với ca sử dụng, màn hình, quy tắc và kịch bản kiểm thử. File được dựng tự động bằng `tools/build_ma_tran.py`, đừng sửa tay. Bản Excel để lọc: [BA_Traceability.xlsx](../../artifacts/BA_Traceability.xlsx).

## 9.1 Kiểm tra độ phủ

| Kiểm tra | Kết quả | Còn thiếu |
|---|---:|---|
| Yêu cầu có ca sử dụng | 78/78 | – |
| Yêu cầu có kịch bản kiểm thử | 78/78 | – |
| Yêu cầu Must có kịch bản kiểm thử | 68/68 | – |
| Quy tắc được yêu cầu nhắc tới | 41/41 | – |
| Màn hình được yêu cầu nhắc tới | 22/23 | SCR-23 |

Có kịch bản nghĩa là đã viết cách kiểm, **chưa có nghĩa là đã chạy và đạt**. Xem [trạng thái kiểm thử](../kiem-thu/README.md).

## 9.2 Yêu cầu chức năng

| Yêu cầu | Tên | Ưu tiên | Ca sử dụng | Màn hình | Quy tắc | Kiểm thử |
|---|---|---|---|---|---|---|
| FR-SAL-01 | Tạo báo giá | Must | UC-01 | SCR-01, SCR-02 | BR-01, BR-02 | TC-SAL-01, TC-SAL-08 |
| FR-SAL-02 | Thêm sản phẩm và tính tiền | Must | UC-01 | SCR-02 | BR-03 | TC-SAL-01 |
| FR-SAL-03 | Gửi báo giá qua email | Must | UC-01 | SCR-02, SCR-03 | BR-01 | TC-SAL-01 |
| FR-SAL-04 | Khách xem và ký báo giá trực tuyến | Should | UC-01 | SCR-03 | BR-04 | TC-SAL-03 |
| FR-SAL-05 | Sửa và gửi lại báo giá | Must | UC-01 | SCR-02 | BR-04 | TC-SAL-02 |
| FR-SAL-06 | Xác nhận báo giá thành đơn bán hàng | Must | UC-01 | SCR-02 | BR-04 | TC-SAL-01 |
| FR-SAL-07 | Tạo hóa đơn từ đơn bán hàng | Must | UC-01 | SCR-02, SCR-04 | BR-05, BR-06, BR-12 | TC-SAL-01, TC-SAL-04 |
| FR-SAL-08 | Kiểm tra và xác nhận hóa đơn | Must | UC-01 | SCR-05 | BR-05, BR-30, BR-31 | TC-SAL-01 |
| FR-SAL-09 | Ghi nhận thanh toán của khách | Must | UC-01 | SCR-05, SCR-06 | BR-32, BR-33 | TC-SAL-01 |
| FR-SAL-10 | Hủy và khôi phục báo giá | Must | UC-02 | SCR-02 | BR-07 | TC-SAL-05 |
| FR-SAL-11 | Hủy đơn bán hàng đã xác nhận | Must | UC-02 | SCR-02, SCR-10 | BR-07, BR-08 | TC-SAL-06, TC-SAL-07 |
| FR-SAL-12 | Quản lý hồ sơ khách hàng | Must | UC-01 | SCR-22 | BR-01 | TC-SAL-08 |
| FR-PUR-01 | Tạo yêu cầu báo giá | Must | UC-03 | SCR-07, SCR-08 | BR-01, BR-09 | TC-PUR-01, TC-PUR-02 |
| FR-PUR-02 | Gửi yêu cầu báo giá qua email | Must | UC-03 | SCR-08, SCR-03 | BR-10 | TC-PUR-01 |
| FR-PUR-03 | Xác nhận thành đơn mua hàng | Must | UC-03 | SCR-08 | BR-10 | TC-PUR-01 |
| FR-PUR-04 | Hủy yêu cầu báo giá | Must | UC-04 | SCR-08 | BR-07 | TC-PUR-03 |
| FR-PUR-05 | Hủy đơn mua hàng | Must | UC-04 | SCR-08 | BR-11 | TC-PUR-04 |
| FR-PUR-06 | Theo dõi tình trạng đơn mua | Should | UC-03 | SCR-07 | BR-09 | TC-PUR-05 |
| FR-PUR-07 | Kiểm tra hóa đơn mua hàng | Must | UC-03 | SCR-18 | BR-13, BR-36 | TC-PUR-06 |
| FR-PUR-08 | Quản lý hồ sơ nhà cung cấp | Must | UC-03 | SCR-22 | BR-09 | TC-PUR-07 |
| FR-PUR-09 | Quản lý sản phẩm và biến thể | Must | UC-03 | SCR-21 | BR-12, BR-13, BR-14 | TC-PUR-07 |
| FR-REC-01 | Tạo phiếu nhập từ đơn mua | Must | UC-05 | SCR-08, SCR-09 | BR-01 | TC-REC-01 |
| FR-REC-02 | Ghi số lượng thực nhận | Must | UC-05 | SCR-09 | BR-16 | TC-REC-02 |
| FR-REC-03 | Kiểm tra số lượng và chất lượng | Must | UC-05 | SCR-09 | BR-15 | TC-REC-01, TC-REC-03 |
| FR-REC-04 | Tạo số lô nhập | Should | UC-05 | SCR-09 | BR-15 | TC-REC-01 |
| FR-REC-05 | Xác nhận phiếu nhập và tăng tồn | Must | UC-05 | SCR-09 | BR-16 | TC-REC-01 |
| FR-REC-06 | In, ký và đính kèm hồ sơ nhập | Should | UC-05 | SCR-09 | BR-18 | TC-REC-04 |
| FR-REC-07 | Trả hàng không đạt cho nhà cung cấp | Must | UC-05 | SCR-09 | BR-17 | TC-REC-03 |
| FR-OUT-01 | Tiếp nhận và kiểm tra phiếu xuất | Must | UC-06 | SCR-10 | BR-01 | TC-OUT-01, TC-OUT-05 |
| FR-OUT-02 | Kiểm tra tồn cho từng sản phẩm | Must | UC-06 | SCR-10, SCR-21 | BR-19 | TC-OUT-01 |
| FR-OUT-03 | Xác nhận xuất kho và giảm tồn | Must | UC-06 | SCR-10 | BR-19 | TC-SAL-01, TC-OUT-01 |
| FR-OUT-04 | Xuất một phần khi thiếu hàng | Must | UC-06 | SCR-10 | BR-19 | TC-OUT-02, TC-OUT-03 |
| FR-OUT-05 | Chuyển sang nhập kho khi hết hàng | Should | UC-06 | SCR-10, SCR-08 | BR-20 | TC-OUT-04 |
| FR-OUT-06 | Tạo số lô xuất và hạch toán | Should | UC-06 | SCR-10 | BR-19 | TC-OUT-01 |
| FR-OUT-07 | In, ký và đính kèm hồ sơ xuất | Should | UC-06 | SCR-10 | BR-18 | TC-OUT-05 |
| FR-CNT-01 | Tạo và duyệt yêu cầu kiểm kho | Must | UC-07 | SCR-11 | BR-21 | TC-CNT-01, TC-CNT-03 |
| FR-CNT-02 | Tạo phiếu kiểm theo vị trí và sản phẩm | Must | UC-07 | SCR-11 | BR-21 | TC-CNT-01 |
| FR-CNT-03 | Nhập số đã đếm và tính chênh lệch | Must | UC-07 | SCR-11 | BR-22 | TC-CNT-01, TC-CNT-02 |
| FR-CNT-04 | Điều tra nguyên nhân chênh lệch | Must | UC-07 | SCR-11 | BR-23 | TC-CNT-02 |
| FR-CNT-05 | Duyệt kết quả và ký biên bản | Must | UC-07 | SCR-11 | BR-24, BR-25 | TC-CNT-01, TC-CNT-02, TC-CNT-03 |
| FR-CNT-06 | Áp dụng điều chỉnh tồn | Must | UC-07 | SCR-11 | BR-24 | TC-CNT-02 |
| FR-TRF-01 | Gửi yêu cầu bổ sung hàng | Must | UC-08 | SCR-03 | BR-26 | TC-TRF-01 |
| FR-TRF-02 | Kiểm tra tồn ở kho xuất | Must | UC-08 | SCR-11, SCR-21 | BR-26 | TC-TRF-01, TC-TRF-02 |
| FR-TRF-03 | Tạo lệnh chuyển hàng nội bộ | Must | UC-08 | SCR-12, SCR-13 | BR-01, BR-26 | TC-TRF-01 |
| FR-TRF-04 | Theo dõi trạng thái lệnh chuyển | Must | UC-08 | SCR-12 | BR-26 | TC-TRF-01 |
| FR-TRF-05 | Nhận, kiểm và xác nhận hàng chuyển | Must | UC-08 | SCR-13 | BR-27 | TC-TRF-01 |
| FR-TRF-06 | Trả hàng chuyển không đạt | Must | UC-08 | SCR-13 | BR-27 | TC-TRF-03 |
| FR-CRM-01 | Tạo cơ hội bán hàng | Must | UC-09 | SCR-14 | BR-01 | TC-CRM-01 |
| FR-CRM-02 | Chuyển giai đoạn cơ hội | Must | UC-09 | SCR-14, SCR-15 | BR-28 | TC-CRM-01 |
| FR-CRM-03 | Ghi nhận liên hệ và phản hồi | Must | UC-09 | SCR-15 | BR-29 | TC-CRM-02 |
| FR-CRM-04 | Tạo báo giá từ cơ hội | Must | UC-09 | SCR-15, SCR-02 | BR-04 | TC-CRM-01 |
| FR-CRM-05 | Đánh dấu thành công hoặc thất bại | Must | UC-09 | SCR-15 | BR-28 | TC-CRM-01, TC-CRM-03 |
| FR-CRM-06 | Tiếp nhận phản hồi sau bán | Should | UC-09 | SCR-15 | BR-29 | TC-CRM-04 |
| FR-AR-01 | Lập hóa đơn khách hàng | Must | UC-10 | SCR-16, SCR-05 | BR-03, BR-30, BR-31 | TC-AR-01 |
| FR-AR-02 | Kiểm tra và ghi sổ hóa đơn | Must | UC-10 | SCR-05 | BR-05 | TC-AR-01 |
| FR-AR-03 | In hoặc gửi hóa đơn cho khách | Must | UC-10 | SCR-05, SCR-03 | BR-35 | TC-AR-01 |
| FR-AR-04 | Tạo và xác nhận phiếu thu | Must | UC-10 | SCR-06, SCR-17 | BR-32, BR-33 | TC-AR-01, TC-AR-02 |
| FR-AR-05 | Đưa hóa đơn về nháp để sửa sai | Should | UC-10 | SCR-05 | BR-40 | TC-AR-03 |
| FR-AR-06 | Tổng kết công nợ theo kỳ | Must | UC-10 | SCR-20, SCR-16 | BR-41 | TC-AR-04 |
| FR-OD-01 | Lọc hóa đơn quá hạn | Must | UC-11 | SCR-16 | BR-31 | TC-OD-01 |
| FR-OD-02 | Nhắc nợ lần 1 bằng email | Must | UC-11 | SCR-05, SCR-03 | BR-34 | TC-OD-01 |
| FR-OD-03 | Nhắc nợ lần 2 bằng email | Must | UC-11 | SCR-05, SCR-03 | BR-34 | TC-OD-01, TC-OD-02 |
| FR-OD-04 | Gọi điện nhắc nợ | Must | UC-11 | SCR-22 | BR-34 | TC-OD-01 |
| FR-OD-05 | Kết thúc nhắc nợ khi khách đã trả | Must | UC-11 | SCR-05, SCR-17 | BR-35 | TC-OD-02 |
| FR-AP-01 | Đối chiếu đơn mua và hàng nhận | Must | UC-12 | SCR-18, SCR-09 | BR-36 | TC-AP-01, TC-AP-02 |
| FR-AP-02 | Ghi nhận hóa đơn nhà cung cấp | Must | UC-12 | SCR-18 | BR-30, BR-31 | TC-AP-01, TC-AP-02 |
| FR-AP-03 | Thanh toán cho nhà cung cấp | Must | UC-12 | SCR-06, SCR-17 | BR-32, BR-33, BR-36 | TC-AP-01 |
| FR-AP-04 | Theo dõi công nợ nhà cung cấp | Must | UC-12 | SCR-20, SCR-18 | BR-41 | TC-AP-03 |
| FR-AP-05 | Tổng kết công nợ phải trả theo kỳ | Must | UC-12 | SCR-20 | BR-41 | TC-AR-04 |
| FR-CRF-01 | Xác minh yêu cầu hoàn tiền | Must | UC-13 | SCR-05 | BR-38, BR-39 | TC-CRF-01, TC-CRF-02 |
| FR-CRF-02 | Tạo hóa đơn hoàn tiền | Must | UC-13 | SCR-05, SCR-19 | BR-37 | TC-CRF-01 |
| FR-CRF-03 | Hoàn tiền kèm hóa đơn thay thế | Should | UC-13 | SCR-19 | BR-37 | TC-CRF-03 |
| FR-CRF-04 | Xác nhận và ghi nhận khoản hoàn | Must | UC-13 | SCR-05, SCR-17 | BR-32, BR-37 | TC-CRF-01 |
| FR-CRF-05 | Thông báo đã hoàn tiền | Must | UC-13 | SCR-03 | BR-35 | TC-CRF-01 |
| FR-SRF-01 | Gửi yêu cầu hoàn tiền | Must | UC-14 | SCR-18, SCR-03 | BR-38 | TC-SRF-01 |
| FR-SRF-02 | Ghi nhận phản hồi của nhà cung cấp | Must | UC-14 | SCR-18 | BR-39 | TC-SRF-01, TC-SRF-02 |
| FR-SRF-03 | Tạo hóa đơn hoàn tiền mua hàng | Must | UC-14 | SCR-18, SCR-19 | BR-37 | TC-SRF-01 |
| FR-SRF-04 | Xác nhận tiền hoàn và cập nhật công nợ | Must | UC-14 | SCR-18, SCR-17 | BR-37, BR-41 | TC-SRF-01 |

## 9.3 Quy tắc nghiệp vụ

| Quy tắc | Dùng trong yêu cầu |
|---|---|
| BR-01 | FR-SAL-01, FR-SAL-03, FR-SAL-12, FR-PUR-01, FR-REC-01, FR-OUT-01, FR-TRF-03, FR-CRM-01 |
| BR-02 | FR-SAL-01 |
| BR-03 | FR-SAL-02, FR-AR-01 |
| BR-04 | FR-SAL-04, FR-SAL-05, FR-SAL-06, FR-CRM-04 |
| BR-05 | FR-SAL-07, FR-SAL-08, FR-AR-02 |
| BR-06 | FR-SAL-07 |
| BR-07 | FR-SAL-10, FR-SAL-11, FR-PUR-04 |
| BR-08 | FR-SAL-11 |
| BR-09 | FR-PUR-01, FR-PUR-06, FR-PUR-08 |
| BR-10 | FR-PUR-02, FR-PUR-03 |
| BR-11 | FR-PUR-05 |
| BR-12 | FR-SAL-07, FR-PUR-09 |
| BR-13 | FR-PUR-07, FR-PUR-09 |
| BR-14 | FR-PUR-09 |
| BR-15 | FR-REC-03, FR-REC-04 |
| BR-16 | FR-REC-02, FR-REC-05 |
| BR-17 | FR-REC-07 |
| BR-18 | FR-REC-06, FR-OUT-07 |
| BR-19 | FR-OUT-02, FR-OUT-03, FR-OUT-04, FR-OUT-06 |
| BR-20 | FR-OUT-05 |
| BR-21 | FR-CNT-01, FR-CNT-02 |
| BR-22 | FR-CNT-03 |
| BR-23 | FR-CNT-04 |
| BR-24 | FR-CNT-05, FR-CNT-06 |
| BR-25 | FR-CNT-05 |
| BR-26 | FR-TRF-01, FR-TRF-02, FR-TRF-03, FR-TRF-04 |
| BR-27 | FR-TRF-05, FR-TRF-06 |
| BR-28 | FR-CRM-02, FR-CRM-05 |
| BR-29 | FR-CRM-03, FR-CRM-06 |
| BR-30 | FR-SAL-08, FR-AR-01, FR-AP-02 |
| BR-31 | FR-SAL-08, FR-AR-01, FR-OD-01, FR-AP-02 |
| BR-32 | FR-SAL-09, FR-AR-04, FR-AP-03, FR-CRF-04 |
| BR-33 | FR-SAL-09, FR-AR-04, FR-AP-03 |
| BR-34 | FR-OD-02, FR-OD-03, FR-OD-04 |
| BR-35 | FR-AR-03, FR-OD-05, FR-CRF-05 |
| BR-36 | FR-PUR-07, FR-AP-01, FR-AP-03 |
| BR-37 | FR-CRF-02, FR-CRF-03, FR-CRF-04, FR-SRF-03, FR-SRF-04 |
| BR-38 | FR-CRF-01, FR-SRF-01 |
| BR-39 | FR-CRF-01, FR-SRF-02 |
| BR-40 | FR-AR-05 |
| BR-41 | FR-AR-06, FR-AP-04, FR-AP-05, FR-SRF-04 |
