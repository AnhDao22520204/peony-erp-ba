# Peony ERP

<p align="center">
  <img src="diagrams/bpmn/00-tong-quan.png" alt="Sơ đồ tổng quan 12 quy trình của Cửa hàng thời trang Peony" width="900">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Odoo-18-714B67?style=flat" alt="Odoo 18">
  <img src="https://img.shields.io/badge/Quy%20tr%C3%ACnh%20BPMN-12-3B5B92?style=flat" alt="Quy trình BPMN: 12">
  <img src="https://img.shields.io/badge/Y%C3%AAu%20c%E1%BA%A7u%20ch%E1%BB%A9c%20n%C4%83ng-78-3A3A3D?style=flat" alt="Yêu cầu chức năng: 78">
  <img src="https://img.shields.io/badge/Quy%20t%E1%BA%AFc%20nghi%E1%BB%87p%20v%E1%BB%A5-41-3A3A3D?style=flat" alt="Quy tắc nghiệp vụ: 41">
  <img src="https://img.shields.io/badge/K%E1%BB%8Bch%20b%E1%BA%A3n%20ki%E1%BB%83m%20th%E1%BB%AD-48-3A3A3D?style=flat" alt="Kịch bản kiểm thử: 48">
  <img src="https://img.shields.io/badge/%C4%90i%E1%BB%83m%20c%E1%BA%A7n%20ch%E1%BB%91t-15-8A6D00?style=flat" alt="Điểm cần chốt: 15">
</p>

<p align="center">
  <b>Tài liệu phân tích nghiệp vụ cho việc đưa ERP Odoo 18 vào Cửa hàng thời trang Peony.</b>
  <br>
  Năm mảng bán hàng, mua hàng, kho, chăm sóc khách hàng và kế toán cùng dùng một nguồn dữ liệu.
</p>

<p align="center">
  <a href="docs/tom-tat/01-tong-quan.md"><b>Bản tóm tắt</b></a> &nbsp;&middot;&nbsp;
  <a href="docs/chi-tiet/02-yeu-cau-chuc-nang.md"><b>Yêu cầu chi tiết</b></a> &nbsp;&middot;&nbsp;
  <a href="diagrams/bpmn/README.md"><b>Sơ đồ BPMN</b></a> &nbsp;&middot;&nbsp;
  <a href="docs/huong-dan/HUONG_DAN_ODOO.md"><b>Hướng dẫn Odoo</b></a> &nbsp;&middot;&nbsp;
  <a href="docs/kiem-thu/README.md"><b>Kiểm thử</b></a>
</p>

---

> **English summary.** Business analysis documentation for an Odoo 18 ERP case study at Peony, a fashion retailer. It covers 12 BPMN processes across sales, purchasing, inventory, CRM and accounting, with 78 functional requirements, 41 business rules, 14 use cases, 48 UAT scripts (written, not yet executed) and full traceability. Based on a group course project (IS336.P21, UIT, June 2025). The documents are in Vietnamese.

Cửa hàng mua quần áo từ nhà cung cấp, cất ở một kho chính và ba kho phụ, rồi bán cho khách. Khi mỗi bộ phận giữ số liệu riêng thì dễ nhận đơn lúc hết hàng, giao rồi quên thu tiền, hoặc không ai nhắc khách trễ hạn. Dự án giải quyết bằng ba cách:

- **Một nguồn dữ liệu.** Bán hàng, kho và kế toán nhìn cùng một đơn.
- **Chứng từ nối nhau.** Từ hóa đơn tìm ngược được về đơn hàng và phiếu giao.
- **Việc nào cũng có người duyệt.** Xuất thiếu, sửa tồn và hoàn tiền đều có bước kiểm tra trước.

## Hành trình của một đơn hàng

Ví dụ với đơn `S00056` trong báo cáo:

1. Khách hỏi giá. Nhân viên bán hàng gửi báo giá một chân váy 250.000 ₫ và một quần short 200.000 ₫. Cộng thuế 45.000 ₫ thành **495.000 ₫**.
2. Khách đồng ý, báo giá thành **đơn bán hàng**.
3. Thủ kho kiểm tồn, lấy hàng và giao. Tồn giảm đúng số đã giao.
4. Nhân viên bán hàng gửi hóa đơn `INV/2025/00023`.
5. Kế toán ghi nhận tiền. Khách quên trả thì được nhắc khi trễ 1 ngày, 15 ngày và hơn 30 ngày.

Đọc kỹ hơn: [Các quy trình](docs/tom-tat/05-quy-trinh.md).

## Giao diện

Ảnh chụp Odoo 18 trong đồ án, số liệu là dữ liệu thử.

**Đơn bán hàng.** Một màn hình có cả sản phẩm, thuế, tình trạng giao và hóa đơn.

<p align="center"><img src="assets/odoo/ban-don-ban-hang.png" alt="Đơn bán hàng" width="860"></p>

**Kiểm kho.** Nhập số đếm được, hệ thống tự tính chênh lệch.

<p align="center"><img src="assets/odoo/kiem-dieu-chinh-ton.png" alt="Điều chỉnh tồn kho" width="860"></p>

## Bạn cần gì, đọc ở đâu

| Bạn là | Bắt đầu từ |
|---|---|
| Người mới, muốn hiểu dự án | [Bản tóm tắt](docs/tom-tat/01-tong-quan.md) |
| Người dùng hằng ngày | [Hướng dẫn dùng Odoo](docs/huong-dan/HUONG_DAN_ODOO.md) theo từng việc, có ảnh |
| Người cấu hình, người duyệt nghiệp vụ | [Yêu cầu chức năng](docs/chi-tiet/02-yeu-cau-chuc-nang.md), mỗi yêu cầu có mã và tiêu chí |
| Người kiểm thử | [Kịch bản kiểm thử](docs/kiem-thu/README.md) theo vai trò |
| Người chốt nghiệp vụ | [15 điểm cần chốt](issues/van-de-mo.md) |
| Muốn biết cái gì đến từ báo cáo gốc | [Đối chiếu với báo cáo](docs/phan-tich/README.md) |

## Bộ tài liệu

### Bản tóm tắt: 7 chương

| # | Tài liệu | Nội dung |
|---:|---|---|
| 1 | [Tổng quan](docs/tom-tat/01-tong-quan.md) | Vấn đề, cách làm, trong và ngoài phạm vi |
| 2 | [Kho và vị trí](docs/tom-tat/02-kho-va-vi-tri.md) | Bốn kho, bốn cách tồn thay đổi |
| 3 | [Vai trò và phân quyền](docs/tom-tat/03-vai-tro-va-phan-quyen.md) | Ai làm gì, ai được sửa gì |
| 4 | [Dữ liệu chính](docs/tom-tat/04-du-lieu.md) | Các loại hồ sơ và cách nối nhau |
| 5 | [Quy trình](docs/tom-tat/05-quy-trinh.md) | 12 quy trình, bắt đầu và kết thúc |
| 6 | [Trạng thái](docs/tom-tat/06-trang-thai.md) | Đơn, phiếu, hóa đơn đổi trạng thái ra sao |
| 7 | [Điểm cần chốt](docs/tom-tat/07-diem-can-chot.md) | Năm câu hỏi cần trả lời trước |

### Bản chi tiết: 9 chương

| # | Tài liệu | Nội dung |
|---:|---|---|
| 1 | [Giới thiệu và phạm vi](docs/chi-tiet/01-gioi-thieu-va-pham-vi.md) | Mục tiêu, phạm vi, các bên liên quan |
| 2 | [Yêu cầu chức năng](docs/chi-tiet/02-yeu-cau-chuc-nang.md) | 78 yêu cầu, tiêu chí "Khi … thì …" |
| 3 | [Quy tắc nghiệp vụ](docs/chi-tiet/03-quy-tac-nghiep-vu.md) | 41 quy tắc có nguồn |
| 4 | [Ca sử dụng](docs/chi-tiet/04-ca-su-dung.md) | 14 ca, nhánh chính và nhánh lỗi |
| 5 | [Mô hình dữ liệu](docs/chi-tiet/05-mo-hinh-du-lieu.md) | Sơ đồ quan hệ và danh sách trường |
| 6 | [Màn hình](docs/chi-tiet/06-man-hinh.md) | 23 màn hình, nút nào làm gì |
| 7 | [Báo cáo và thông báo](docs/chi-tiet/07-bao-cao-va-thong-bao.md) | 8 báo cáo, 12 thông báo |
| 8 | [Yêu cầu phi chức năng](docs/chi-tiet/08-yeu-cau-phi-chuc-nang.md) | Đề xuất của BA |
| 9 | [Ma trận truy vết](docs/chi-tiet/09-ma-tran-truy-vet.md) | Nối yêu cầu, quy tắc, màn hình, kiểm thử |

Muốn lọc bằng Excel: [BA_Traceability.xlsx](artifacts/BA_Traceability.xlsx).

## Sơ đồ quy trình

13 sơ đồ BPMN, gồm một sơ đồ tổng quan và 12 quy trình, đã vẽ lại từ báo cáo để nối các nhánh bị đứt. Phần BA thêm có viền tím nét đứt.

| Bán hàng và kho | Mua hàng và kho | Khách hàng và kế toán |
|---|---|---|
| [1. Bán hàng](diagrams/bpmn/README.md#q1) | [2. Mua hàng](diagrams/bpmn/README.md#q2) | [7. Chăm sóc khách hàng](diagrams/bpmn/README.md#q7) |
| [4. Xuất kho](diagrams/bpmn/README.md#q4) | [3. Nhập kho](diagrams/bpmn/README.md#q3) | [8. Công nợ khách hàng](diagrams/bpmn/README.md#q8) |
| [5. Kiểm kho](diagrams/bpmn/README.md#q5) | [10. Công nợ nhà cung cấp](diagrams/bpmn/README.md#q10) | [9. Công nợ trễ hạn](diagrams/bpmn/README.md#q9) |
| [6. Điều chuyển kho](diagrams/bpmn/README.md#q6) | [12. Hoàn tiền từ nhà cung cấp](diagrams/bpmn/README.md#q12) | [11. Hoàn tiền khách hàng](diagrams/bpmn/README.md#q11) |

File sửa được: [BPMN_Peony.drawio](diagrams/BPMN_Peony.drawio).

## Tình trạng hiện tại

- **Đã có:** quy trình, yêu cầu, quy tắc, dữ liệu, sơ đồ và kịch bản kiểm thử.
- **Chưa làm:** chưa chạy kịch bản nào, chưa vận hành thật tại cửa hàng.
- **Chờ duyệt:** 15 điểm cần chốt, bảng quyền, yêu cầu phi chức năng và mọi phần ghi *(đề xuất BA)*.

## Cấu trúc repo

```text
peony-erp-ba/
├── docs/
│   ├── tom-tat/       7 chương đọc nhanh
│   ├── chi-tiet/      9 chương đầy đủ
│   ├── huong-dan/     cách dùng Odoo, có ảnh
│   ├── kiem-thu/      48 kịch bản theo vai trò
│   └── phan-tich/     đối chiếu với báo cáo gốc
├── diagrams/
│   ├── BPMN_Peony.drawio
│   └── bpmn/          ảnh sơ đồ, bản gốc ở goc/
├── issues/            điểm cần chốt
├── artifacts/         ma trận truy vết Excel
├── assets/odoo/       ảnh chụp Odoo
└── tools/             vẽ sơ đồ, dựng ma trận, kiểm tra tài liệu
```

## Khi sửa tài liệu

| Sửa gì | Chạy lệnh |
|---|---|
| Yêu cầu, quy tắc, ca sử dụng, kịch bản | `python -X utf8 tools/build_ma_tran.py` |
| Sơ đồ, trong `tools/bpmn_noi_dung.py` | `python -X utf8 tools/ve_bpmn.py` |
| Bất kỳ file nào | `python -X utf8 tools/check_docs.py` để kiểm link và mã |

Cần Python 3 với `openpyxl`, và `playwright` cùng trình duyệt Edge nếu xuất ảnh sơ đồ.

## Nguồn

Nội dung dựa trên đồ án nhóm môn IS336.P21, Nhóm 7, Trường Đại học Công nghệ Thông tin (UIT), tháng 6/2025. Quy trình và ảnh màn hình là kết quả chung của nhóm. Yêu cầu có mã, tiêu chí, kịch bản kiểm thử, sơ đồ vẽ lại và điểm cần chốt là phần biên soạn thêm trong repo này.

## Lịch sử thay đổi

| Ngày | Thay đổi |
|---|---|
| 28/12/2026 | Viết lại toàn bộ bằng tiếng Việt theo báo cáo gốc, vẽ lại 13 sơ đồ BPMN, đổi tên repo thành `peony-erp-ba` |
