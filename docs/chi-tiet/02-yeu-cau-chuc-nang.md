[← Về mục lục](../../README.md)

# 2. Yêu cầu chức năng

Chương này liệt kê **78 yêu cầu chức năng** theo 12 nhóm quy trình. Mỗi yêu cầu có người dùng, màn hình, quy tắc liên quan, nguồn và tiêu chí chấp nhận viết theo dạng "Khi … thì …".

**Cách đọc**

- **Must**: thiếu thì quy trình không chạy được. **Should**: nên có, có thể làm sau.
- Mức ưu tiên do BA đề xuất vì báo cáo gốc không xếp ưu tiên. Hiện có 68 Must và 10 Should.
- **BC tr.30** là trang 30 in trên báo cáo đồ án. **BPMN** là nhánh chỉ có trong sơ đồ, bảng bước không ghi.
- Tiêu chí có chữ *(đề xuất BA)* không có trong báo cáo, cần người phụ trách xác nhận.

## Mục lục nhóm

| Nhóm | Phân hệ Odoo | Số yêu cầu | Ca sử dụng |
|---|---|---:|---|
| [Bán hàng](#21-bán-hàng-fr-sal) | Bán hàng | 12 | UC-01, UC-02 |
| [Mua hàng](#22-mua-hàng-fr-pur) | Mua hàng | 9 | UC-03, UC-04 |
| [Nhập kho](#23-nhập-kho-fr-rec) | Tồn kho | 7 | UC-05 |
| [Xuất kho](#24-xuất-kho-fr-out) | Tồn kho | 7 | UC-06 |
| [Kiểm kho](#25-kiểm-kho-fr-cnt) | Tồn kho | 6 | UC-07 |
| [Điều chuyển kho](#26-điều-chuyển-kho-fr-trf) | Tồn kho | 6 | UC-08 |
| [Chăm sóc khách hàng](#27-chăm-sóc-khách-hàng-fr-crm) | CRM | 6 | UC-09 |
| [Công nợ khách hàng](#28-công-nợ-khách-hàng-fr-ar) | Kế toán | 6 | UC-10 |
| [Công nợ trễ hạn](#29-công-nợ-trễ-hạn-fr-od) | Kế toán | 5 | UC-11 |
| [Công nợ nhà cung cấp](#210-công-nợ-nhà-cung-cấp-fr-ap) | Kế toán | 5 | UC-12 |
| [Hoàn tiền cho khách hàng](#211-hoàn-tiền-cho-khách-hàng-fr-crf) | Kế toán | 5 | UC-13 |
| [Hoàn tiền từ nhà cung cấp](#212-hoàn-tiền-từ-nhà-cung-cấp-fr-srf) | Kế toán | 4 | UC-14 |
| **Tổng** | | **78** | |

## 2.1 Bán hàng (FR-SAL)

> **US-01.** Là **nhân viên bán hàng**, tôi muốn đi từ báo giá đến hóa đơn trên cùng một chứng từ, để không phải nhập lại thông tin và biết ngay đơn đang ở bước nào.

Ca sử dụng: UC-01, UC-02 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN bán hàng](../../diagrams/bpmn/README.md#q1).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-SAL-01 | Tạo báo giá | Nhân viên bán hàng | Must |
| FR-SAL-02 | Thêm sản phẩm và tính tiền | Nhân viên bán hàng | Must |
| FR-SAL-03 | Gửi báo giá qua email | Nhân viên bán hàng | Must |
| FR-SAL-04 | Khách xem và ký báo giá trực tuyến | Khách hàng | Should |
| FR-SAL-05 | Sửa và gửi lại báo giá | Nhân viên bán hàng | Must |
| FR-SAL-06 | Xác nhận báo giá thành đơn bán hàng | Nhân viên bán hàng | Must |
| FR-SAL-07 | Tạo hóa đơn từ đơn bán hàng | Nhân viên bán hàng | Must |
| FR-SAL-08 | Kiểm tra và xác nhận hóa đơn | Nhân viên bán hàng, Kế toán | Must |
| FR-SAL-09 | Ghi nhận thanh toán của khách | Kế toán, Nhân viên bán hàng | Must |
| FR-SAL-10 | Hủy và khôi phục báo giá | Nhân viên bán hàng | Must |
| FR-SAL-11 | Hủy đơn bán hàng đã xác nhận | Nhân viên bán hàng | Must |
| FR-SAL-12 | Quản lý hồ sơ khách hàng | Nhân viên bán hàng | Must |

### FR-SAL-01 · Tạo báo giá (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-01, SCR-02
- **Quy tắc:** BR-01, BR-02
- **Nguồn:** BC tr.30, 31, 34
- **Tiêu chí chấp nhận:**
  - Khi bấm **Mới** ở danh sách báo giá, thì mở một báo giá trống ở trạng thái **Báo giá**.
  - Khi lưu, thì hệ thống tự sinh mã (ví dụ `S00056`), người dùng không tự gõ mã.
  - Khi chưa chọn khách hàng, thì không lưu được báo giá.
  - Khi chọn khách đã có địa chỉ, thì địa chỉ xuất hóa đơn và địa chỉ giao hàng tự điền.

### FR-SAL-02 · Thêm sản phẩm và tính tiền (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-02
- **Quy tắc:** BR-03
- **Nguồn:** BC tr.32, 34
- **Tiêu chí chấp nhận:**
  - Khi chọn một sản phẩm, thì đơn giá, đơn vị tính và thuế lấy từ thông tin sản phẩm.
  - Khi đổi số lượng hoặc đơn giá, thì tiền trước thuế, thuế và tổng được tính lại ngay.
  - Ví dụ: 250.000 + 200.000, thuế 10% thì thuế là 45.000 và tổng là **495.000 ₫**.

### FR-SAL-03 · Gửi báo giá qua email (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-02, SCR-03
- **Quy tắc:** BR-01
- **Nguồn:** BC tr.30, 35
- **Tiêu chí chấp nhận:**
  - Khi bấm **Gửi qua email**, thì mở cửa sổ soạn thư có sẵn người nhận, tiêu đề, nội dung và tệp PDF báo giá.
  - Khi bấm **Gửi**, thì báo giá chuyển sang **Báo giá đã gửi**.
  - Khi khách chưa có email, thì hệ thống báo thiếu email và không đổi trạng thái *(đề xuất BA)*.

### FR-SAL-04 · Khách xem và ký báo giá trực tuyến (Should)

- **Người dùng:** Khách hàng
- **Màn hình:** SCR-03
- **Quy tắc:** BR-04
- **Nguồn:** BC tr.35
- **Tiêu chí chấp nhận:**
  - Khi khách mở đường dẫn trong email, thì xem được đúng nội dung báo giá đã gửi.
  - Khi khách chọn **Xem lại, Ký & Thanh toán báo giá**, thì khách đồng ý được ngay từ email.

### FR-SAL-05 · Sửa và gửi lại báo giá (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-02
- **Quy tắc:** BR-04
- **Nguồn:** BC tr.30, BPMN bán hàng
- **Tiêu chí chấp nhận:**
  - Khi khách yêu cầu chỉnh sửa, thì nhân viên sửa được sản phẩm, số lượng, đơn giá trên chính báo giá đó.
  - Khi sửa xong, thì gửi lại được và vẫn giữ nguyên mã báo giá.

### FR-SAL-06 · Xác nhận báo giá thành đơn bán hàng (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-02
- **Quy tắc:** BR-04
- **Nguồn:** BC tr.31, 36
- **Tiêu chí chấp nhận:**
  - Khi khách đồng ý và nhân viên bấm **Xác nhận**, thì trạng thái chuyển sang **Đơn bán hàng**.
  - Khi đơn được xác nhận, thì hệ thống tạo phiếu giao hàng gắn với đơn.
  - Khách hàng, sản phẩm, số lượng và giá được giữ nguyên, không phải nhập lại.

### FR-SAL-07 · Tạo hóa đơn từ đơn bán hàng (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-02, SCR-04
- **Quy tắc:** BR-05, BR-06, BR-12
- **Nguồn:** BC tr.37, 38
- **Tiêu chí chấp nhận:**
  - Khi bấm **Tạo hóa đơn**, thì chọn được một trong ba loại: thường xuyên, trả trước theo phần trăm, trả trước số tiền cố định.
  - Khi bấm **Tạo bản nháp**, thì hóa đơn ở trạng thái **Nháp** và lấy đúng sản phẩm, giá, thuế của đơn.

### FR-SAL-08 · Kiểm tra và xác nhận hóa đơn (Must)

- **Người dùng:** Nhân viên bán hàng, Kế toán
- **Màn hình:** SCR-05
- **Quy tắc:** BR-05, BR-30, BR-31
- **Nguồn:** BC tr.38, 39
- **Tiêu chí chấp nhận:**
  - Khi bấm **Xác nhận** trên hóa đơn nháp, thì hóa đơn có số (ví dụ `INV/2025/00023`) và chuyển sang **Đã vào sổ**.
  - Khi chưa nhập ngày lập, thì hệ thống lấy ngày hiện tại.

### FR-SAL-09 · Ghi nhận thanh toán của khách (Must)

- **Người dùng:** Kế toán, Nhân viên bán hàng
- **Màn hình:** SCR-05, SCR-06
- **Quy tắc:** BR-32, BR-33
- **Nguồn:** BC tr.31, 38, 39, 40
- **Tiêu chí chấp nhận:**
  - Khi bấm **Thanh toán**, thì cửa sổ hiện sẵn số tiền còn phải trả và nội dung là số hóa đơn.
  - Khi chọn sổ nhật ký và bấm **Tạo thanh toán** đủ số tiền, thì số tiền phải trả về 0 ₫ và hóa đơn gắn nhãn **Đã thanh toán**.

### FR-SAL-10 · Hủy và khôi phục báo giá (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-02
- **Quy tắc:** BR-07
- **Nguồn:** BC tr.40, 41, 83
- **Tiêu chí chấp nhận:**
  - Khi khách không mua và nhân viên bấm **Hủy**, thì báo giá chuyển sang **Đã hủy**.
  - Khi bấm **Đặt cho báo giá** trên báo giá đã hủy, thì quay về **Báo giá** với nội dung cũ.

### FR-SAL-11 · Hủy đơn bán hàng đã xác nhận (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-02, SCR-10
- **Quy tắc:** BR-07, BR-08
- **Nguồn:** BC tr.41, 42
- **Tiêu chí chấp nhận:**
  - Khi hủy đơn chưa giao, thì đơn và phiếu giao liên quan cùng chuyển sang **Đã hủy**.
  - Khi đơn đã có hóa đơn, thì phải cảnh báo và chỉ sang bước hoàn tiền *(đề xuất BA, chờ chốt [ISS-01](../../issues/van-de-mo.md))*.

### FR-SAL-12 · Quản lý hồ sơ khách hàng (Must)

- **Người dùng:** Nhân viên bán hàng
- **Màn hình:** SCR-22
- **Quy tắc:** BR-01
- **Nguồn:** BC tr.33
- **Tiêu chí chấp nhận:**
  - Khi tạo khách mới, thì bắt buộc có tên và loại (cá nhân hoặc công ty).
  - Khi lưu, thì hồ sơ dùng được ngay ở báo giá, cơ hội và hóa đơn.

## 2.2 Mua hàng (FR-PUR)

> **US-02.** Là **nhân viên mua hàng**, tôi muốn hỏi giá, đặt hàng và theo dõi hàng về trên cùng một chứng từ, để không đặt trùng và biết đơn nào đang trễ.

Ca sử dụng: UC-03, UC-04 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN mua hàng](../../diagrams/bpmn/README.md#q2).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-PUR-01 | Tạo yêu cầu báo giá | Nhân viên mua hàng | Must |
| FR-PUR-02 | Gửi yêu cầu báo giá qua email | Nhân viên mua hàng | Must |
| FR-PUR-03 | Xác nhận thành đơn mua hàng | Nhân viên mua hàng | Must |
| FR-PUR-04 | Hủy yêu cầu báo giá | Nhân viên mua hàng | Must |
| FR-PUR-05 | Hủy đơn mua hàng | Nhân viên mua hàng | Must |
| FR-PUR-06 | Theo dõi tình trạng đơn mua | Nhân viên mua hàng | Should |
| FR-PUR-07 | Kiểm tra hóa đơn mua hàng | Nhân viên mua hàng, Kế toán | Must |
| FR-PUR-08 | Quản lý hồ sơ nhà cung cấp | Nhân viên mua hàng | Must |
| FR-PUR-09 | Quản lý sản phẩm và biến thể | Nhân viên mua hàng, Thủ kho | Must |

### FR-PUR-01 · Tạo yêu cầu báo giá (Must)

- **Người dùng:** Nhân viên mua hàng
- **Màn hình:** SCR-07, SCR-08
- **Quy tắc:** BR-01, BR-09
- **Nguồn:** BC tr.43, 44, 50, 51
- **Tiêu chí chấp nhận:**
  - Khi bấm **Mới**, thì mở yêu cầu báo giá ở trạng thái **YCBG**.
  - Khi thiếu nhà cung cấp, sản phẩm, hạn đặt hàng, ngày hàng về dự kiến, kho nhận hoặc tiền tệ, thì không xác nhận được.
  - Khi lưu, thì hệ thống sinh mã (ví dụ `P00027`).

### FR-PUR-02 · Gửi yêu cầu báo giá qua email (Must)

- **Người dùng:** Nhân viên mua hàng
- **Màn hình:** SCR-08, SCR-03
- **Quy tắc:** BR-10
- **Nguồn:** BC tr.43, 51, 52
- **Tiêu chí chấp nhận:**
  - Khi bấm **Gửi qua email**, thì thư có sẵn tệp PDF yêu cầu báo giá.
  - Khi gửi xong, thì trạng thái chuyển sang **YCBG đã gửi**.

### FR-PUR-03 · Xác nhận thành đơn mua hàng (Must)

- **Người dùng:** Nhân viên mua hàng
- **Màn hình:** SCR-08
- **Quy tắc:** BR-10
- **Nguồn:** BC tr.43, 52
- **Tiêu chí chấp nhận:**
  - Khi nhà cung cấp đồng ý và nhân viên bấm **Xác nhận đơn hàng**, thì trạng thái chuyển sang **Đơn mua hàng**.
  - Khi xác nhận xong, thì có nút **Nhận sản phẩm** và phiếu nhập kho gắn với đơn.

### FR-PUR-04 · Hủy yêu cầu báo giá (Must)

- **Người dùng:** Nhân viên mua hàng
- **Màn hình:** SCR-08
- **Quy tắc:** BR-07
- **Nguồn:** BC tr.53, 54
- **Tiêu chí chấp nhận:**
  - Khi không còn nhu cầu và bấm **Hủy**, thì yêu cầu báo giá chuyển sang **Đã hủy**.
  - Khi bấm **Đặt làm nháp**, thì quay về trạng thái ban đầu để dùng lại.

### FR-PUR-05 · Hủy đơn mua hàng (Must)

- **Người dùng:** Nhân viên mua hàng
- **Màn hình:** SCR-08
- **Quy tắc:** BR-11
- **Nguồn:** BC tr.54, 55
- **Tiêu chí chấp nhận:**
  - Khi hủy đơn mua chưa nhận hàng, thì đơn và phiếu nhập cùng chuyển sang **Đã hủy**.
  - Khi đơn đã nhận hàng, thì không cho hủy mà phải trả hàng *(đề xuất BA)*.

### FR-PUR-06 · Theo dõi tình trạng đơn mua (Should)

- **Người dùng:** Nhân viên mua hàng
- **Màn hình:** SCR-07
- **Quy tắc:** BR-09
- **Nguồn:** BC tr.51, 54, 59
- **Tiêu chí chấp nhận:**
  - Khi mở danh sách, thì thấy số yêu cầu **Cần gửi**, **Đang chờ** và **Trễ**.
  - Khi quá hạn đặt hàng, thì dòng đó hiện số ngày trễ bằng chữ đỏ.

### FR-PUR-07 · Kiểm tra hóa đơn mua hàng (Must)

- **Người dùng:** Nhân viên mua hàng, Kế toán
- **Màn hình:** SCR-18
- **Quy tắc:** BR-13, BR-36
- **Nguồn:** BC tr.43, 44, 47
- **Tiêu chí chấp nhận:**
  - Khi thủ kho chuyển hóa đơn, thì nhân viên mua hàng kiểm tra trước, kế toán kiểm tra lại rồi mới thanh toán.
  - Khi số lượng trên hóa đơn lớn hơn số lượng thực nhận, thì hệ thống cảnh báo lệch *(đề xuất BA)*.

### FR-PUR-08 · Quản lý hồ sơ nhà cung cấp (Must)

- **Người dùng:** Nhân viên mua hàng
- **Màn hình:** SCR-22
- **Quy tắc:** BR-09
- **Nguồn:** BC tr.49, 50
- **Tiêu chí chấp nhận:**
  - Khi tạo nhà cung cấp, thì bắt buộc chọn loại (cá nhân hoặc công ty) và nhập tên.
  - Khi khai điều khoản thanh toán và tiền tệ, thì đơn mua mới tự lấy theo.

### FR-PUR-09 · Quản lý sản phẩm và biến thể (Must)

- **Người dùng:** Nhân viên mua hàng, Thủ kho
- **Màn hình:** SCR-21
- **Quy tắc:** BR-12, BR-13, BR-14
- **Nguồn:** BC tr.45, 46, 47, 48, 49
- **Tiêu chí chấp nhận:**
  - Khi tạo sản phẩm, thì bắt buộc có tên, loại, danh mục, chính sách xuất hóa đơn và chính sách kiểm soát.
  - Khi khai thuộc tính màu và cỡ, thì mỗi tổ hợp là một biến thể có tồn riêng (ví dụ *Quần short jean nữ basic 1 (Trắng, S)*).

## 2.3 Nhập kho (FR-REC)

> **US-03.** Là **thủ kho**, tôi muốn nhận hàng theo đúng đơn mua và ghi số thực nhận, để tồn kho khớp với hàng đang nằm trên kệ.

Ca sử dụng: UC-05 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN nhập kho](../../diagrams/bpmn/README.md#q3).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-REC-01 | Tạo phiếu nhập từ đơn mua | Thủ kho | Must |
| FR-REC-02 | Ghi số lượng thực nhận | Thủ kho | Must |
| FR-REC-03 | Kiểm tra số lượng và chất lượng | Thủ kho | Must |
| FR-REC-04 | Tạo số lô nhập | Thủ kho | Should |
| FR-REC-05 | Xác nhận phiếu nhập và tăng tồn | Thủ kho | Must |
| FR-REC-06 | In, ký và đính kèm hồ sơ nhập | Thủ kho, Nhân viên mua hàng, Người giao | Should |
| FR-REC-07 | Trả hàng không đạt cho nhà cung cấp | Thủ kho | Must |

### FR-REC-01 · Tạo phiếu nhập từ đơn mua (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-08, SCR-09
- **Quy tắc:** BR-01
- **Nguồn:** BC tr.60, 61
- **Tiêu chí chấp nhận:**
  - Khi bấm **Nhận sản phẩm** trên đơn mua, thì mở phiếu nhập (ví dụ `WH02/IN/00014`) có chứng từ gốc là mã đơn mua.
  - Sản phẩm và số lượng dự kiến lấy từ đơn mua, không nhập lại.

### FR-REC-02 · Ghi số lượng thực nhận (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-09
- **Quy tắc:** BR-16
- **Nguồn:** BC tr.52, 58
- **Tiêu chí chấp nhận:**
  - Khi số thực nhận khác nhu cầu, thì sửa được ô **Số lượng** trước khi xác nhận.
  - Khi xác nhận với số thực nhận nhỏ hơn nhu cầu, thì hệ thống hỏi có tạo phiếu nhận phần còn lại không *(đề xuất BA)*.

### FR-REC-03 · Kiểm tra số lượng và chất lượng (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-09
- **Quy tắc:** BR-15
- **Nguồn:** BC tr.57
- **Tiêu chí chấp nhận:**
  - Khi hàng về, thì phải kiểm cả số lượng lẫn chất lượng trước khi ký.
  - Khi đạt, thì đi tiếp sang tạo số lô; khi không đạt, thì sang trả hàng.

### FR-REC-04 · Tạo số lô nhập (Should)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-09
- **Quy tắc:** BR-15
- **Nguồn:** BC tr.57
- **Tiêu chí chấp nhận:**
  - Khi hàng đạt, thì tạo được số lô cho từng dòng sản phẩm.
  - Khi tra một số lô, thì thấy phiếu nhập và nhà cung cấp của lô đó *(đề xuất BA)*.

### FR-REC-05 · Xác nhận phiếu nhập và tăng tồn (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-09
- **Quy tắc:** BR-16
- **Nguồn:** BC tr.53, 57, 61
- **Tiêu chí chấp nhận:**
  - Khi bấm **Xác nhận**, thì phiếu chuyển từ **Sẵn sàng** sang **Hoàn tất** và có ngày hiệu lực.
  - Khi phiếu hoàn tất, thì tồn tại kho đích tăng đúng bằng số thực nhận.

### FR-REC-06 · In, ký và đính kèm hồ sơ nhập (Should)

- **Người dùng:** Thủ kho, Nhân viên mua hàng, Người giao
- **Màn hình:** SCR-09
- **Quy tắc:** BR-18
- **Nguồn:** BC tr.57, BPMN nhập kho
- **Tiêu chí chấp nhận:**
  - Khi bấm **In**, thì có phiếu nhập đủ chỗ ký cho thủ kho, người mua và người giao.
  - Khi ký xong, thì đính kèm được bản scan vào phiếu.

### FR-REC-07 · Trả hàng không đạt cho nhà cung cấp (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-09
- **Quy tắc:** BR-17
- **Nguồn:** BPMN mua hàng, BPMN nhập kho
- **Tiêu chí chấp nhận:**
  - Khi hàng không đạt, thì gửi yêu cầu đổi trả cho nhà cung cấp kèm lý do.
  - Khi trả hàng, thì phần không đạt không được tính vào tồn bán được.

## 2.4 Xuất kho (FR-OUT)

> **US-04.** Là **thủ kho**, tôi muốn biết ngay đơn nào đủ hàng để xuất và đơn nào cần quản lý quyết định, để không giao thiếu mà không ai biết.

Ca sử dụng: UC-06 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN xuất kho](../../diagrams/bpmn/README.md#q4).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-OUT-01 | Tiếp nhận và kiểm tra phiếu xuất | Thủ kho | Must |
| FR-OUT-02 | Kiểm tra tồn cho từng sản phẩm | Thủ kho, Quản lý | Must |
| FR-OUT-03 | Xác nhận xuất kho và giảm tồn | Thủ kho | Must |
| FR-OUT-04 | Xuất một phần khi thiếu hàng | Thủ kho, Quản lý | Must |
| FR-OUT-05 | Chuyển sang nhập kho khi hết hàng | Thủ kho, Nhân viên mua hàng | Should |
| FR-OUT-06 | Tạo số lô xuất và hạch toán | Thủ kho | Should |
| FR-OUT-07 | In, ký và đính kèm hồ sơ xuất | Thủ kho, Quản lý, Bộ phận yêu cầu | Should |

### FR-OUT-01 · Tiếp nhận và kiểm tra phiếu xuất (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-10
- **Quy tắc:** BR-01
- **Nguồn:** BC tr.62, BPMN xuất kho
- **Tiêu chí chấp nhận:**
  - Khi đơn bán được xác nhận, thì thủ kho thấy phiếu giao có mã đơn, khách, sản phẩm và số lượng.
  - Khi phiếu không hợp lệ, thì báo lại bộ phận yêu cầu để sửa rồi kiểm tra lại từ đầu.

### FR-OUT-02 · Kiểm tra tồn cho từng sản phẩm (Must)

- **Người dùng:** Thủ kho, Quản lý
- **Màn hình:** SCR-10, SCR-21
- **Quy tắc:** BR-19
- **Nguồn:** BC tr.62
- **Tiêu chí chấp nhận:**
  - Khi mở phiếu, thì mỗi dòng cho biết đủ hàng, thiếu một phần hay hết hàng tại kho xuất.

### FR-OUT-03 · Xác nhận xuất kho và giảm tồn (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-10
- **Quy tắc:** BR-19
- **Nguồn:** BC tr.36, 62
- **Tiêu chí chấp nhận:**
  - Khi đủ hàng và bấm **Xác nhận**, thì phiếu chuyển sang **Hoàn tất**.
  - Khi phiếu hoàn tất, thì tồn giảm đúng số đã xuất và cột **Đã giao** trên đơn bán được cập nhật.

### FR-OUT-04 · Xuất một phần khi thiếu hàng (Must)

- **Người dùng:** Thủ kho, Quản lý
- **Màn hình:** SCR-10
- **Quy tắc:** BR-19
- **Nguồn:** BPMN xuất kho
- **Tiêu chí chấp nhận:**
  - Khi chỉ còn một phần, thì hệ thống báo quản lý và chờ quyết định.
  - Khi quản lý duyệt, thì xuất phần đang có và giữ phần còn thiếu ở trạng thái chờ.
  - Khi quản lý từ chối, thì không xuất và quay lại bước kiểm tra tồn.

### FR-OUT-05 · Chuyển sang nhập kho khi hết hàng (Should)

- **Người dùng:** Thủ kho, Nhân viên mua hàng
- **Màn hình:** SCR-10, SCR-08
- **Quy tắc:** BR-20
- **Nguồn:** BPMN xuất kho
- **Tiêu chí chấp nhận:**
  - Khi hết hẳn hàng, thì phiếu xuất ở trạng thái chờ và chuyển sang quy trình nhập kho.
  - Khi hàng về đủ, thì phiếu quay lại bước kiểm tra tồn.

### FR-OUT-06 · Tạo số lô xuất và hạch toán (Should)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-10
- **Quy tắc:** BR-19
- **Nguồn:** BC tr.62
- **Tiêu chí chấp nhận:**
  - Khi xuất hàng, thì ghi được số lô và thông tin vận chuyển trên phiếu.

### FR-OUT-07 · In, ký và đính kèm hồ sơ xuất (Should)

- **Người dùng:** Thủ kho, Quản lý, Bộ phận yêu cầu
- **Màn hình:** SCR-10
- **Quy tắc:** BR-18
- **Nguồn:** BC tr.62, 63
- **Tiêu chí chấp nhận:**
  - Khi in phiếu xuất, thì có chỗ ký của thủ kho, quản lý và bên nhận.
  - Khi người nhận ký, thì đính kèm được bản scan vào phiếu.

## 2.5 Kiểm kho (FR-CNT)

> **US-05.** Là **quản lý**, tôi muốn mọi chênh lệch đều có nguyên nhân và người duyệt trước khi sửa tồn, để số trên hệ thống đáng tin.

Ca sử dụng: UC-07 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN kiểm kho](../../diagrams/bpmn/README.md#q5).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-CNT-01 | Tạo và duyệt yêu cầu kiểm kho | Bộ phận yêu cầu, Quản lý | Must |
| FR-CNT-02 | Tạo phiếu kiểm theo vị trí và sản phẩm | Thủ kho | Must |
| FR-CNT-03 | Nhập số đã đếm và tính chênh lệch | Thủ kho | Must |
| FR-CNT-04 | Điều tra nguyên nhân chênh lệch | Quản lý, Thủ kho | Must |
| FR-CNT-05 | Duyệt kết quả và ký biên bản | Quản lý, Bộ phận yêu cầu | Must |
| FR-CNT-06 | Áp dụng điều chỉnh tồn | Bộ phận yêu cầu | Must |

### FR-CNT-01 · Tạo và duyệt yêu cầu kiểm kho (Must)

- **Người dùng:** Bộ phận yêu cầu, Quản lý
- **Màn hình:** SCR-11
- **Quy tắc:** BR-21
- **Nguồn:** BC tr.70
- **Tiêu chí chấp nhận:**
  - Khi bộ phận yêu cầu gửi yêu cầu, thì quản lý chọn duyệt hoặc không duyệt.
  - Khi không duyệt, thì quy trình kết thúc và tồn giữ nguyên.

### FR-CNT-02 · Tạo phiếu kiểm theo vị trí và sản phẩm (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-11
- **Quy tắc:** BR-21
- **Nguồn:** BC tr.70, 72
- **Tiêu chí chấp nhận:**
  - Khi mở **Tồn kho > Hoạt động > Hàng tồn kho vật lý**, thì thấy tồn hiện có theo từng vị trí và sản phẩm.
  - Khi bấm **Mới**, thì chọn được địa điểm, sản phẩm và ngày dự kiến.

### FR-CNT-03 · Nhập số đã đếm và tính chênh lệch (Must)

- **Người dùng:** Thủ kho
- **Màn hình:** SCR-11
- **Quy tắc:** BR-22
- **Nguồn:** BC tr.70, 71, 72
- **Tiêu chí chấp nhận:**
  - Khi nhập **Số lượng đã đếm**, thì **Chênh lệch** bằng số đã đếm trừ số hiện có.
  - Ví dụ: hiện có 4, đếm được 0 thì chênh lệch là **−4** và hiện màu đỏ.

### FR-CNT-04 · Điều tra nguyên nhân chênh lệch (Must)

- **Người dùng:** Quản lý, Thủ kho
- **Màn hình:** SCR-11
- **Quy tắc:** BR-23
- **Nguồn:** BC tr.70
- **Tiêu chí chấp nhận:**
  - Khi có chênh lệch, thì phải ghi nguyên nhân trước khi trình duyệt.
  - Khi không có chênh lệch, thì đi thẳng sang bước duyệt.

### FR-CNT-05 · Duyệt kết quả và ký biên bản (Must)

- **Người dùng:** Quản lý, Bộ phận yêu cầu
- **Màn hình:** SCR-11
- **Quy tắc:** BR-24, BR-25
- **Nguồn:** BC tr.70, BPMN kiểm kho
- **Tiêu chí chấp nhận:**
  - Khi quản lý không duyệt, thì thủ kho kiểm lại.
  - Khi quản lý duyệt, thì ký biên bản và gửi bộ phận yêu cầu xác nhận.
  - Khi bộ phận yêu cầu không đồng ý, thì quay lại bước xác định đối tượng kiểm.

### FR-CNT-06 · Áp dụng điều chỉnh tồn (Must)

- **Người dùng:** Bộ phận yêu cầu
- **Màn hình:** SCR-11
- **Quy tắc:** BR-24
- **Nguồn:** BC tr.70, 72
- **Tiêu chí chấp nhận:**
  - Khi bấm **Áp dụng**, thì số hiện có bằng số đã đếm.
  - Khi xem **Lịch sử**, thì thấy ai điều chỉnh, lúc nào, từ bao nhiêu thành bao nhiêu.

## 2.6 Điều chuyển kho (FR-TRF)

> **US-06.** Là **quản lý kho nhận**, tôi muốn xin hàng từ kho khác và theo dõi được hàng đang ở đâu, để kho không bị trống hàng trong khi kho khác còn dư.

Ca sử dụng: UC-08 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN điều chuyển kho](../../diagrams/bpmn/README.md#q6).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-TRF-01 | Gửi yêu cầu bổ sung hàng | Quản lý kho nhận | Must |
| FR-TRF-02 | Kiểm tra tồn ở kho xuất | Quản lý kho xuất | Must |
| FR-TRF-03 | Tạo lệnh chuyển hàng nội bộ | Quản lý kho xuất, Nhân viên kho xuất | Must |
| FR-TRF-04 | Theo dõi trạng thái lệnh chuyển | Quản lý kho nhận, Quản lý kho xuất | Must |
| FR-TRF-05 | Nhận, kiểm và xác nhận hàng chuyển | Nhân viên kho nhận | Must |
| FR-TRF-06 | Trả hàng chuyển không đạt | Nhân viên kho nhận | Must |

### FR-TRF-01 · Gửi yêu cầu bổ sung hàng (Must)

- **Người dùng:** Quản lý kho nhận
- **Màn hình:** SCR-03
- **Quy tắc:** BR-26
- **Nguồn:** BC tr.73
- **Tiêu chí chấp nhận:**
  - Khi kho thiếu hàng, thì gửi được email kèm danh sách sản phẩm còn thiếu tới quản lý kho xuất.

### FR-TRF-02 · Kiểm tra tồn ở kho xuất (Must)

- **Người dùng:** Quản lý kho xuất
- **Màn hình:** SCR-11, SCR-21
- **Quy tắc:** BR-26
- **Nguồn:** BC tr.73
- **Tiêu chí chấp nhận:**
  - Khi nhận yêu cầu, thì chạy kiểm kho tại kho xuất trước khi quyết định.
  - Khi hết hàng, thì hủy điều chuyển và báo lại kho nhận.

### FR-TRF-03 · Tạo lệnh chuyển hàng nội bộ (Must)

- **Người dùng:** Quản lý kho xuất, Nhân viên kho xuất
- **Màn hình:** SCR-12, SCR-13
- **Quy tắc:** BR-01, BR-26
- **Nguồn:** BC tr.73, 74, 75, 76
- **Tiêu chí chấp nhận:**
  - Khi bấm **Mới** ở **Hoạt động > Nội bộ**, thì chọn được vị trí nguồn, vị trí đích, sản phẩm và nhu cầu.
  - Khi vị trí nguồn trùng vị trí đích, thì không xác nhận được *(đề xuất BA)*.
  - Khi lấy hàng xong, thì có phiếu xuất kho trên hệ thống.

### FR-TRF-04 · Theo dõi trạng thái lệnh chuyển (Must)

- **Người dùng:** Quản lý kho nhận, Quản lý kho xuất
- **Màn hình:** SCR-12
- **Quy tắc:** BR-26
- **Nguồn:** BC tr.74, 75, 76
- **Tiêu chí chấp nhận:**
  - Khi mở danh sách, thì mỗi lệnh hiện một trong năm trạng thái: **Nháp**, **Đang chờ**, **Sẵn sàng**, **Hoàn tất**, **Đã hủy**.

### FR-TRF-05 · Nhận, kiểm và xác nhận hàng chuyển (Must)

- **Người dùng:** Nhân viên kho nhận
- **Màn hình:** SCR-13
- **Quy tắc:** BR-27
- **Nguồn:** BC tr.74, BPMN điều chuyển
- **Tiêu chí chấp nhận:**
  - Khi hàng đạt và bấm **Xác nhận**, thì tồn kho nguồn giảm và tồn kho đích tăng cùng một số lượng.
  - Tổng tồn của cửa hàng không đổi.

### FR-TRF-06 · Trả hàng chuyển không đạt (Must)

- **Người dùng:** Nhân viên kho nhận
- **Màn hình:** SCR-13
- **Quy tắc:** BR-27
- **Nguồn:** BC tr.74
- **Tiêu chí chấp nhận:**
  - Khi hàng không đạt, thì bấm **Trả hàng** để tạo phiếu ngược về kho xuất.
  - Khi trả xong, thì tồn hai kho trở về như trước khi chuyển.

## 2.7 Chăm sóc khách hàng (FR-CRM)

> **US-07.** Là **nhân viên chăm sóc khách hàng**, tôi muốn thấy mỗi khách đang ở giai đoạn nào và lần trước đã nói gì, để không bỏ quên khách có khả năng mua.

Ca sử dụng: UC-09 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN chăm sóc khách hàng](../../diagrams/bpmn/README.md#q7).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-CRM-01 | Tạo cơ hội bán hàng | Nhân viên chăm sóc | Must |
| FR-CRM-02 | Chuyển giai đoạn cơ hội | Nhân viên chăm sóc | Must |
| FR-CRM-03 | Ghi nhận liên hệ và phản hồi | Nhân viên chăm sóc | Must |
| FR-CRM-04 | Tạo báo giá từ cơ hội | Nhân viên chăm sóc | Must |
| FR-CRM-05 | Đánh dấu thành công hoặc thất bại | Nhân viên chăm sóc | Must |
| FR-CRM-06 | Tiếp nhận phản hồi sau bán | Nhân viên chăm sóc | Should |

### FR-CRM-01 · Tạo cơ hội bán hàng (Must)

- **Người dùng:** Nhân viên chăm sóc
- **Màn hình:** SCR-14
- **Quy tắc:** BR-01
- **Nguồn:** BC tr.78, 79
- **Tiêu chí chấp nhận:**
  - Khi bấm dấu cộng trên một cột, thì nhập nhanh được liên hệ, tên cơ hội, email, điện thoại, doanh thu dự kiến và mức ưu tiên.
  - Khi bấm **Chỉnh sửa**, thì thêm được nhân viên phụ trách, thẻ, ngày đóng dự kiến và ghi chú nội bộ.

### FR-CRM-02 · Chuyển giai đoạn cơ hội (Must)

- **Người dùng:** Nhân viên chăm sóc
- **Màn hình:** SCR-14, SCR-15
- **Quy tắc:** BR-28
- **Nguồn:** BC tr.79, 80
- **Tiêu chí chấp nhận:**
  - Khi đã có thông tin khách, thì chuyển cơ hội sang giai đoạn **Tư vấn**.
  - Khi đánh giá khách có khả năng mua, thì chuyển sang giai đoạn **Đủ điều kiện (Qualified)**.
  - Mỗi cột hiện tổng doanh thu dự kiến của các cơ hội trong cột.

### FR-CRM-03 · Ghi nhận liên hệ và phản hồi (Must)

- **Người dùng:** Nhân viên chăm sóc
- **Màn hình:** SCR-15
- **Quy tắc:** BR-29
- **Nguồn:** BC tr.77
- **Tiêu chí chấp nhận:**
  - Khi liên hệ xong, thì ghi được kết quả là quan tâm hoặc chưa quan tâm.
  - Khi khách chưa quan tâm hoặc từ chối, thì vẫn giữ trong danh sách để gửi sản phẩm mới.

### FR-CRM-04 · Tạo báo giá từ cơ hội (Must)

- **Người dùng:** Nhân viên chăm sóc
- **Màn hình:** SCR-15, SCR-02
- **Quy tắc:** BR-04
- **Nguồn:** BC tr.80, 81, 82, 83
- **Tiêu chí chấp nhận:**
  - Khi bấm **Báo giá mới** trên cơ hội, thì báo giá lấy sẵn khách hàng.
  - Khi mở lại cơ hội, thì thấy số lượng và danh sách báo giá đã tạo cho cơ hội đó.

### FR-CRM-05 · Đánh dấu thành công hoặc thất bại (Must)

- **Người dùng:** Nhân viên chăm sóc
- **Màn hình:** SCR-15
- **Quy tắc:** BR-28
- **Nguồn:** BC tr.81, 83
- **Tiêu chí chấp nhận:**
  - Khi khách đã thanh toán, thì cơ hội được đánh dấu thành công.
  - Khi khách không mua và bấm **Mất**, thì phải chọn lý do *(đề xuất BA, dựa trên nút Mất có sẵn trong Odoo)*.

### FR-CRM-06 · Tiếp nhận phản hồi sau bán (Should)

- **Người dùng:** Nhân viên chăm sóc
- **Màn hình:** SCR-15
- **Quy tắc:** BR-29
- **Nguồn:** BC tr.77, BPMN chăm sóc
- **Tiêu chí chấp nhận:**
  - Khi khách phản hồi tiêu cực, thì ghi nhận nội dung và đề xuất cải thiện.
  - Khi khách phản hồi tích cực, thì đóng lượt chăm sóc.

## 2.8 Công nợ khách hàng (FR-AR)

> **US-08.** Là **kế toán**, tôi muốn mỗi khoản khách nợ đều gắn với một hóa đơn và một khoản thu, để cuối kỳ đối chiếu được ngay.

Ca sử dụng: UC-10 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN công nợ khách hàng](../../diagrams/bpmn/README.md#q8).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-AR-01 | Lập hóa đơn khách hàng | Kế toán | Must |
| FR-AR-02 | Kiểm tra và ghi sổ hóa đơn | Kế toán | Must |
| FR-AR-03 | In hoặc gửi hóa đơn cho khách | Kế toán | Must |
| FR-AR-04 | Tạo và xác nhận phiếu thu | Kế toán | Must |
| FR-AR-05 | Đưa hóa đơn về nháp để sửa sai | Kế toán | Should |
| FR-AR-06 | Tổng kết công nợ theo kỳ | Kế toán | Must |

### FR-AR-01 · Lập hóa đơn khách hàng (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-16, SCR-05
- **Quy tắc:** BR-03, BR-30, BR-31
- **Nguồn:** BC tr.84, 85, 88, 89
- **Tiêu chí chấp nhận:**
  - Khi bấm **New** trong **Customers > Invoices**, thì nhập được khách, ngày lập, điều khoản thanh toán và dòng sản phẩm.
  - Khi chọn điều khoản 30 ngày, thì ngày đến hạn bằng ngày lập cộng 30 ngày.

### FR-AR-02 · Kiểm tra và ghi sổ hóa đơn (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05
- **Quy tắc:** BR-05
- **Nguồn:** BC tr.84, 85, 90
- **Tiêu chí chấp nhận:**
  - Khi bấm **Confirm**, thì hóa đơn chuyển từ **Draft** sang **Posted** và bút toán nợ, có được ghi.

### FR-AR-03 · In hoặc gửi hóa đơn cho khách (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05, SCR-03
- **Quy tắc:** BR-35
- **Nguồn:** BC tr.85, 91
- **Tiêu chí chấp nhận:**
  - Khi bấm **Print & Send**, thì gửi được email kèm PDF hoặc tải về.
  - Khi khách đã trả đủ, thì gửi lại được hóa đơn xác nhận đã thanh toán.

### FR-AR-04 · Tạo và xác nhận phiếu thu (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-06, SCR-17
- **Quy tắc:** BR-32, BR-33
- **Nguồn:** BC tr.91, 92, 93
- **Tiêu chí chấp nhận:**
  - Khi bấm **Create Payment**, thì phiếu thu ở trạng thái **In Process** và liên kết hóa đơn.
  - Khi bấm **Validate**, thì phiếu thu chuyển sang **Paid**.
  - Khi khách trả một phần, thì hóa đơn vẫn còn đúng số nợ còn lại.

### FR-AR-05 · Đưa hóa đơn về nháp để sửa sai (Should)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05
- **Quy tắc:** BR-40
- **Nguồn:** BC tr.93
- **Tiêu chí chấp nhận:**
  - Khi phát hiện nhập sai, thì bấm **Reset to Draft** để sửa rồi xác nhận lại.
  - Hệ thống lưu người và thời điểm đưa về nháp *(đề xuất BA)*.

### FR-AR-06 · Tổng kết công nợ theo kỳ (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-20, SCR-16
- **Quy tắc:** BR-41
- **Nguồn:** BC tr.85
- **Tiêu chí chấp nhận:**
  - Khi chọn kỳ, thì thấy số nợ đầu kỳ, phát sinh, đã thu và còn lại theo từng khách *(cột báo cáo do BA đề xuất)*.

## 2.9 Công nợ trễ hạn (FR-OD)

> **US-09.** Là **kế toán**, tôi muốn biết hôm nay cần nhắc ai và nhắc lần thứ mấy, để không bỏ sót khoản nợ nào.

Ca sử dụng: UC-11 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN công nợ trễ hạn](../../diagrams/bpmn/README.md#q9).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-OD-01 | Lọc hóa đơn quá hạn | Kế toán | Must |
| FR-OD-02 | Nhắc nợ lần 1 bằng email | Kế toán | Must |
| FR-OD-03 | Nhắc nợ lần 2 bằng email | Kế toán | Must |
| FR-OD-04 | Gọi điện nhắc nợ | Kế toán | Must |
| FR-OD-05 | Kết thúc nhắc nợ khi khách đã trả | Kế toán, Nhân viên bán hàng | Must |

### FR-OD-01 · Lọc hóa đơn quá hạn (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-16
- **Quy tắc:** BR-31
- **Nguồn:** BC tr.94, 95
- **Tiêu chí chấp nhận:**
  - Khi lọc **To Pay**, thì chỉ còn hóa đơn đã vào sổ và chưa trả đủ.
  - Khi quá ngày đến hạn, thì ngày hiện màu đỏ.

### FR-OD-02 · Nhắc nợ lần 1 bằng email (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05, SCR-03
- **Quy tắc:** BR-34
- **Nguồn:** BC tr.94, 95, BPMN trễ hạn
- **Tiêu chí chấp nhận:**
  - Khi hóa đơn trễ 1 ngày, thì gửi email nhắc lần 1 kèm hóa đơn.

### FR-OD-03 · Nhắc nợ lần 2 bằng email (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05, SCR-03
- **Quy tắc:** BR-34
- **Nguồn:** BC tr.94, 96
- **Tiêu chí chấp nhận:**
  - Khi trễ 15 ngày mà chưa trả, thì gửi email nhắc lần 2.
  - Khi khách đã trả trước mốc này, thì không gửi.

### FR-OD-04 · Gọi điện nhắc nợ (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-22
- **Quy tắc:** BR-34
- **Nguồn:** BC tr.94, 96
- **Tiêu chí chấp nhận:**
  - Khi trễ hơn 30 ngày, thì lấy số điện thoại từ hồ sơ khách để gọi.
  - Kết quả cuộc gọi được ghi lại trên hóa đơn *(đề xuất BA)*.

### FR-OD-05 · Kết thúc nhắc nợ khi khách đã trả (Must)

- **Người dùng:** Kế toán, Nhân viên bán hàng
- **Màn hình:** SCR-05, SCR-17
- **Quy tắc:** BR-35
- **Nguồn:** BC tr.94, 95, 97, 98
- **Tiêu chí chấp nhận:**
  - Khi khách trả ở bất kỳ mốc nào, thì dừng nhắc, gửi hóa đơn xác nhận và cập nhật sổ công nợ.

## 2.10 Công nợ nhà cung cấp (FR-AP)

> **US-10.** Là **kế toán**, tôi muốn chỉ trả tiền cho hàng đã đặt và đã nhận, để không trả thừa hoặc trả trùng.

Ca sử dụng: UC-12 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN công nợ nhà cung cấp](../../diagrams/bpmn/README.md#q10).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-AP-01 | Đối chiếu đơn mua và hàng nhận | Kế toán | Must |
| FR-AP-02 | Ghi nhận hóa đơn nhà cung cấp | Kế toán | Must |
| FR-AP-03 | Thanh toán cho nhà cung cấp | Kế toán | Must |
| FR-AP-04 | Theo dõi công nợ nhà cung cấp | Kế toán | Must |
| FR-AP-05 | Tổng kết công nợ phải trả theo kỳ | Kế toán | Must |

### FR-AP-01 · Đối chiếu đơn mua và hàng nhận (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-18, SCR-09
- **Quy tắc:** BR-36
- **Nguồn:** BC tr.99
- **Tiêu chí chấp nhận:**
  - Khi mở hóa đơn mua, thì xem được đơn mua và phiếu nhập liên quan.
  - Khi ba chứng từ lệch số lượng hoặc đơn giá, thì chưa xác nhận mà báo nhân viên mua hàng.

### FR-AP-02 · Ghi nhận hóa đơn nhà cung cấp (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-18
- **Quy tắc:** BR-30, BR-31
- **Nguồn:** BC tr.99, 100, 103, 104
- **Tiêu chí chấp nhận:**
  - Khi bấm **New** trong **Vendors > Bills**, thì nhập được nhà cung cấp, số tham chiếu, ngày hóa đơn, ngày hạch toán và điều khoản.
  - Khi trùng nhà cung cấp và số tham chiếu, thì hệ thống cảnh báo *(đề xuất BA)*.
  - Khi bấm **Confirm**, thì hóa đơn vào sổ.

### FR-AP-03 · Thanh toán cho nhà cung cấp (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-06, SCR-17
- **Quy tắc:** BR-32, BR-33, BR-36
- **Nguồn:** BC tr.99, 104, 105
- **Tiêu chí chấp nhận:**
  - Khi bấm **Pay**, thì chọn sổ nhật ký, phương thức, tài khoản nhận và số tiền.
  - Khi tài khoản nhận có nhãn **untrusted**, thì phải kiểm tra lại trước khi trả.

### FR-AP-04 · Theo dõi công nợ nhà cung cấp (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-20, SCR-18
- **Quy tắc:** BR-41
- **Nguồn:** BC tr.106, 107
- **Tiêu chí chấp nhận:**
  - Khi mở trang tổng quan kế toán, thì thấy số hóa đơn cần trả và số trễ hạn kèm tổng tiền.

### FR-AP-05 · Tổng kết công nợ phải trả theo kỳ (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-20
- **Quy tắc:** BR-41
- **Nguồn:** BC tr.99
- **Tiêu chí chấp nhận:**
  - Khi chọn kỳ, thì thấy số còn phải trả theo từng nhà cung cấp *(cột báo cáo do BA đề xuất)*.

## 2.11 Hoàn tiền cho khách hàng (FR-CRF)

> **US-11.** Là **kế toán**, tôi muốn mỗi lần hoàn tiền đều gắn với hóa đơn gốc và có lý do, để giải thích được từng khoản tiền đi ra.

Ca sử dụng: UC-13 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN hoàn tiền cho khách hàng](../../diagrams/bpmn/README.md#q11).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-CRF-01 | Xác minh yêu cầu hoàn tiền | Kế toán | Must |
| FR-CRF-02 | Tạo hóa đơn hoàn tiền | Kế toán | Must |
| FR-CRF-03 | Hoàn tiền kèm hóa đơn thay thế | Kế toán | Should |
| FR-CRF-04 | Xác nhận và ghi nhận khoản hoàn | Kế toán | Must |
| FR-CRF-05 | Thông báo đã hoàn tiền | Kế toán | Must |

### FR-CRF-01 · Xác minh yêu cầu hoàn tiền (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05
- **Quy tắc:** BR-38, BR-39
- **Nguồn:** BC tr.109, 111, 112
- **Tiêu chí chấp nhận:**
  - Khi yêu cầu thuộc một trong bốn trường hợp được hoàn, thì cho đi tiếp.
  - Khi không hợp lệ, thì từ chối và không tạo chứng từ nào.

### FR-CRF-02 · Tạo hóa đơn hoàn tiền (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05, SCR-19
- **Quy tắc:** BR-37
- **Nguồn:** BC tr.109, 112
- **Tiêu chí chấp nhận:**
  - Khi bấm **Credit Note** trên hóa đơn gốc, thì nhập được lý do, sổ nhật ký và ngày hiệu lực.
  - Khi bấm **Reverse**, thì tạo hóa đơn hoàn tiền nháp có liên kết hóa đơn gốc.
  - Trước khi xác nhận, thì chỉnh được số lượng và sản phẩm cần hoàn.

### FR-CRF-03 · Hoàn tiền kèm hóa đơn thay thế (Should)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-19
- **Quy tắc:** BR-37
- **Nguồn:** BC tr.112
- **Tiêu chí chấp nhận:**
  - Khi bấm **Reverse and Create Invoice**, thì có cả hóa đơn hoàn tiền và một hóa đơn mới để sửa.

### FR-CRF-04 · Xác nhận và ghi nhận khoản hoàn (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-05, SCR-17
- **Quy tắc:** BR-32, BR-37
- **Nguồn:** BC tr.109, 112, 113
- **Tiêu chí chấp nhận:**
  - Khi bấm **Confirm**, thì hóa đơn hoàn tiền vào sổ và có số (ví dụ `RINV/2024/00005`).
  - Tiền được trả qua phương thức ban đầu của khách.

### FR-CRF-05 · Thông báo đã hoàn tiền (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-03
- **Quy tắc:** BR-35
- **Nguồn:** BC tr.109, 113, 114
- **Tiêu chí chấp nhận:**
  - Khi hoàn xong và bấm **Print & Send**, thì khách nhận email kèm hóa đơn hoàn tiền.

## 2.12 Hoàn tiền từ nhà cung cấp (FR-SRF)

> **US-12.** Là **kế toán**, tôi muốn theo được yêu cầu hoàn tiền từ lúc gửi đến lúc nhận tiền, để không quên khoản nhà cung cấp còn nợ mình.

Ca sử dụng: UC-14 ở [chương 4](04-ca-su-dung.md). Sơ đồ: [BPMN hoàn tiền từ nhà cung cấp](../../diagrams/bpmn/README.md#q12).

| Mã | Tên | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-SRF-01 | Gửi yêu cầu hoàn tiền | Kế toán | Must |
| FR-SRF-02 | Ghi nhận phản hồi của nhà cung cấp | Kế toán | Must |
| FR-SRF-03 | Tạo hóa đơn hoàn tiền mua hàng | Kế toán | Must |
| FR-SRF-04 | Xác nhận tiền hoàn và cập nhật công nợ | Kế toán | Must |

### FR-SRF-01 · Gửi yêu cầu hoàn tiền (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-18, SCR-03
- **Quy tắc:** BR-38
- **Nguồn:** BC tr.115, 117, 118
- **Tiêu chí chấp nhận:**
  - Khi đối chiếu thấy hàng hoặc hóa đơn có vấn đề, thì gửi yêu cầu kèm lý do và hóa đơn gốc.

### FR-SRF-02 · Ghi nhận phản hồi của nhà cung cấp (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-18
- **Quy tắc:** BR-39
- **Nguồn:** BC tr.115, BPMN hoàn tiền NCC
- **Tiêu chí chấp nhận:**
  - Khi nhà cung cấp đồng ý, thì đi tiếp sang tạo hóa đơn hoàn tiền.
  - Khi không đồng ý, thì kết thúc và ghi lại lý do.

### FR-SRF-03 · Tạo hóa đơn hoàn tiền mua hàng (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-18, SCR-19
- **Quy tắc:** BR-37
- **Nguồn:** BC tr.115, 118
- **Tiêu chí chấp nhận:**
  - Khi bấm **Credit Note** trên hóa đơn mua, thì tạo hóa đơn hoàn tiền có ghi `Reversal of` số hóa đơn gốc và lý do.

### FR-SRF-04 · Xác nhận tiền hoàn và cập nhật công nợ (Must)

- **Người dùng:** Kế toán
- **Màn hình:** SCR-18, SCR-17
- **Quy tắc:** BR-37, BR-41
- **Nguồn:** BC tr.115, 118, 119
- **Tiêu chí chấp nhận:**
  - Khi nhà cung cấp đã chuyển tiền và bấm **Confirm**, thì hóa đơn hoàn tiền vào sổ (ví dụ `RBILL/2025/01/0003`) và công nợ giảm tương ứng.
