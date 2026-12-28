[← Về mục lục](../../README.md)

# 4. Ca sử dụng

Mỗi ca sử dụng mô tả một việc trọn vẹn từ lúc bắt đầu đến lúc có kết quả. **A** là nhánh khác nhưng vẫn bình thường, **E** là nhánh lỗi hoặc bị từ chối.

| Mã | Ca sử dụng | Người thực hiện chính | Yêu cầu |
|---|---|---|---|
| UC-01 | Bán hàng từ báo giá đến thanh toán | Nhân viên bán hàng | FR-SAL-01 → 09, 12 |
| UC-02 | Hủy báo giá hoặc đơn bán hàng | Nhân viên bán hàng | FR-SAL-10, 11 |
| UC-03 | Mua hàng từ hỏi giá đến đặt hàng | Nhân viên mua hàng | FR-PUR-01 → 03, 06 → 09 |
| UC-04 | Hủy yêu cầu báo giá hoặc đơn mua | Nhân viên mua hàng | FR-PUR-04, 05 |
| UC-05 | Nhập kho | Thủ kho | FR-REC-01 → 07 |
| UC-06 | Xuất kho | Thủ kho | FR-OUT-01 → 07 |
| UC-07 | Kiểm kho | Thủ kho, Quản lý | FR-CNT-01 → 06 |
| UC-08 | Điều chuyển kho | Quản lý kho | FR-TRF-01 → 06 |
| UC-09 | Chăm sóc khách hàng | Nhân viên chăm sóc | FR-CRM-01 → 06 |
| UC-10 | Xử lý công nợ khách hàng | Kế toán | FR-AR-01 → 06 |
| UC-11 | Xử lý công nợ trễ hạn | Kế toán | FR-OD-01 → 05 |
| UC-12 | Xử lý công nợ nhà cung cấp | Kế toán | FR-AP-01 → 05 |
| UC-13 | Hoàn tiền cho khách hàng | Kế toán | FR-CRF-01 → 05 |
| UC-14 | Nhận hoàn tiền từ nhà cung cấp | Kế toán | FR-SRF-01 → 04 |

## UC-01 · Bán hàng từ báo giá đến thanh toán

- **Tác nhân:** Nhân viên bán hàng (chính), Khách hàng, Thủ kho, Kế toán
- **Điều kiện trước:** Sản phẩm đã có giá và thuế. Khách hàng đã có hồ sơ hoặc được tạo mới.
- **Yêu cầu:** FR-SAL-01 → FR-SAL-09, FR-SAL-12
- **Sơ đồ:** [BPMN bán hàng](../../diagrams/bpmn/README.md#q1)

**Luồng chính**

1. Khách hỏi giá. Nhân viên bán hàng bấm **Mới** để tạo báo giá.
2. Chọn khách, ngày hết hạn, bảng giá và thêm sản phẩm. Hệ thống tính thuế và tổng.
3. Gửi báo giá qua email. Trạng thái chuyển sang **Báo giá đã gửi**.
4. Khách đồng ý. Nhân viên bấm **Xác nhận**, báo giá thành **Đơn bán hàng**.
5. Thủ kho nhận chi tiết đơn, lấy hàng và giao cho khách (xem [UC-06](#uc-06--xuất-kho)).
6. Nhân viên tạo hóa đơn nháp, kiểm tra rồi xác nhận và gửi cho khách.
7. Kế toán nhận tiền, ghi nhận thanh toán. Hóa đơn gắn nhãn **Đã thanh toán**.

**Nhánh khác**

- **A1. Khách muốn sửa báo giá** (sau bước 3): sửa trên báo giá cũ rồi gửi lại, quay về bước 3.
- **A2. Khách trả trước** (bước 6): chọn loại hóa đơn trả trước theo phần trăm hoặc số tiền cố định.
- **E1. Khách không mua** (sau bước 3): chuyển sang [UC-02](#uc-02--hủy-báo-giá-hoặc-đơn-bán-hàng).
- **E2. Kho không đủ hàng** (bước 5): đi theo nhánh thiếu hàng của UC-06.

**Điều kiện sau:** Đơn bán, phiếu giao, hóa đơn và khoản thanh toán liên kết với nhau. Tồn kho giảm đúng số đã giao.

```mermaid
flowchart TD
  A[Khách hỏi giá] --> B[Tạo và gửi báo giá]
  B --> C{Khách trả lời}
  C -- Muốn sửa --> B
  C -- Không mua --> D[Hủy báo giá]
  C -- Đồng ý --> E[Xác nhận thành đơn bán hàng]
  E --> F[Kho lấy hàng và giao]
  F --> G[Tạo, kiểm tra và gửi hóa đơn]
  G --> H[Kế toán ghi nhận thanh toán]
```

**Ví dụ thật trong báo cáo:** đơn `S00056`, khách Doe mua *Chân Váy Tầng Dáng Dài* 250.000 ₫ và *Quần short jean nữ basic 1 (Trắng, S)* 200.000 ₫. Thuế 10% là 45.000 ₫, tổng **495.000 ₫**, hóa đơn `INV/2025/00023`.

## UC-02 · Hủy báo giá hoặc đơn bán hàng

- **Tác nhân:** Nhân viên bán hàng (chính), Khách hàng
- **Điều kiện trước:** Có báo giá hoặc đơn bán chưa giao hàng.
- **Yêu cầu:** FR-SAL-10, FR-SAL-11

**Luồng chính: hủy báo giá**

1. Khách báo không mua sau khi nhận báo giá.
2. Nhân viên mở báo giá và bấm **Hủy**. Trạng thái chuyển sang **Đã hủy**.

**Nhánh khác**

- **A1. Hủy đơn đã xác nhận:** mở đơn, vào phiếu **Giao hàng**, bấm **Hủy**. Phiếu đang **Sẵn sàng** hoặc **Đang chờ** chuyển sang **Đã hủy**.
- **A2. Khách đổi ý:** bấm **Đặt cho báo giá** để khôi phục.
- **E1. Đơn đã có hóa đơn:** báo cáo không nêu cách xử lý. Đề xuất BA: hoàn tiền theo [UC-13](#uc-13--hoàn-tiền-cho-khách-hàng) trước rồi mới hủy, chờ chốt ở [ISS-01](../../issues/van-de-mo.md).

**Điều kiện sau:** Đơn không còn giao hoặc xuất hóa đơn được. Lịch sử vẫn giữ lại.

## UC-03 · Mua hàng từ hỏi giá đến đặt hàng

- **Tác nhân:** Nhân viên mua hàng (chính), Nhà cung cấp, Thủ kho, Kế toán
- **Điều kiện trước:** Có nhu cầu mua. Sản phẩm và nhà cung cấp đã có hồ sơ.
- **Yêu cầu:** FR-PUR-01 → FR-PUR-03, FR-PUR-06 → FR-PUR-09
- **Sơ đồ:** [BPMN mua hàng](../../diagrams/bpmn/README.md#q2)

**Luồng chính**

1. Nhân viên mua hàng tạo yêu cầu báo giá: nhà cung cấp, sản phẩm, số lượng, hạn đặt, ngày hàng về, kho nhận.
2. Gửi yêu cầu qua email.
3. Nhà cung cấp phản hồi đồng ý. Nhân viên bấm **Xác nhận đơn hàng** và gửi đơn mua.
4. Thủ kho nhận và kiểm hàng (xem [UC-05](#uc-05--nhập-kho)), chuyển hóa đơn của nhà cung cấp cho nhân viên mua hàng.
5. Nhân viên mua hàng kiểm tra hóa đơn rồi gửi kế toán.
6. Kế toán kiểm tra lại và thanh toán (xem [UC-12](#uc-12--xử-lý-công-nợ-nhà-cung-cấp)).

**Nhánh khác**

- **E1. Không thống nhất được giá** (bước 3): hủy theo [UC-04](#uc-04--hủy-yêu-cầu-báo-giá-hoặc-đơn-mua).
- **E2. Hàng không đạt** (bước 4): trả hàng cho nhà cung cấp.

**Điều kiện sau:** Đơn mua liên kết với phiếu nhập và hóa đơn mua.

```mermaid
flowchart TD
  A[Tạo yêu cầu báo giá] --> B[Gửi nhà cung cấp]
  B --> C{Nhà cung cấp phản hồi}
  C -- Không thống nhất --> D[Hủy]
  C -- Đồng ý --> E[Xác nhận và gửi đơn mua]
  E --> F[Thủ kho nhận và kiểm hàng]
  F -- Không đạt --> G[Trả hàng]
  F -- Đạt --> H[Mua hàng kiểm tra hóa đơn]
  H --> I[Kế toán kiểm tra và thanh toán]
```

**Ví dụ thật trong báo cáo:** đơn `P00027` gồm ba sản phẩm 100.000 + 190.000 + 250.000 = 540.000 ₫, thuế 54.000 ₫, tổng **594.000 ₫**, nhập vào kho qua phiếu `WH02/IN/00013`.

## UC-04 · Hủy yêu cầu báo giá hoặc đơn mua

- **Tác nhân:** Nhân viên mua hàng
- **Điều kiện trước:** Chưa nhận hàng.
- **Yêu cầu:** FR-PUR-04, FR-PUR-05

**Luồng chính**

1. Mở yêu cầu báo giá không còn nhu cầu.
2. Bấm **Hủy**. Trạng thái chuyển sang **Đã hủy**.

**Nhánh khác**

- **A1. Hủy đơn mua** (đặt dư, đặt nhầm hoặc hết nhu cầu): mở đơn, bấm **Hủy**. Cả đơn và trạng thái nhận hàng chuyển sang **Đã hủy**.
- **A2. Dùng lại:** bấm **Đặt làm nháp**.
- **E1. Đã nhận hàng:** không hủy, chuyển sang trả hàng và [UC-14](#uc-14--nhận-hoàn-tiền-từ-nhà-cung-cấp) *(đề xuất BA)*.

**Điều kiện sau:** Không còn chờ nhận hàng cho đơn này.

## UC-05 · Nhập kho

- **Tác nhân:** Thủ kho (chính), Nhân viên mua hàng, Người giao hàng, Kế toán
- **Điều kiện trước:** Có đơn mua đã xác nhận và hàng đã về.
- **Yêu cầu:** FR-REC-01 → FR-REC-07
- **Sơ đồ:** [BPMN nhập kho](../../diagrams/bpmn/README.md#q3)

**Luồng chính**

1. Trên đơn mua, bấm **Nhận sản phẩm** để mở phiếu nhập.
2. Thủ kho kiểm số lượng và chất lượng, sửa số thực nhận nếu lệch.
3. Hàng đạt: tạo số lô nhập.
4. Bấm **Xác nhận**. Phiếu chuyển sang **Hoàn tất**, tồn tăng.
5. In phiếu. Thủ kho, nhân viên mua hàng và người giao ký.
6. Hai việc chạy song song: scan hồ sơ đính kèm lên hệ thống, và gửi hóa đơn cho kế toán thanh toán.
7. Kế toán lưu lịch sử thanh toán.

**Nhánh khác**

- **A1. Nhận thiếu** (bước 2): ghi đúng số thực nhận. Phần còn lại nhận sau.
- **E1. Hàng không đạt** (bước 2): gửi yêu cầu đổi trả, không nhập tồn.

**Điều kiện sau:** Tồn tại kho nhận bằng tồn cũ cộng số thực nhận. Phiếu nhập liên kết đơn mua.

```mermaid
flowchart TD
  A[Hàng về] --> B[Kiểm số lượng và chất lượng]
  B -- Không đạt --> C[Gửi yêu cầu đổi trả]
  B -- Đạt --> D[Tạo số lô nhập]
  D --> E[Xác nhận phiếu, tồn tăng]
  E --> F[In phiếu và ký]
  F --> G[Scan hồ sơ đính kèm]
  F --> H[Gửi hóa đơn và thanh toán]
```

## UC-06 · Xuất kho

- **Tác nhân:** Thủ kho (chính), Quản lý, Bộ phận yêu cầu
- **Điều kiện trước:** Có đơn bán đã xác nhận.
- **Yêu cầu:** FR-OUT-01 → FR-OUT-07
- **Sơ đồ:** [BPMN xuất kho](../../diagrams/bpmn/README.md#q4)

**Luồng chính**

1. Thủ kho nhận phiếu xuất và kiểm tra thông tin.
2. Kiểm tra tồn của từng sản phẩm.
3. Đủ hàng: xác nhận phiếu và lấy hàng.
4. Tạo số lô xuất và hạch toán. Tồn giảm.
5. In phiếu, bên nhận ký.
6. Tạo hóa đơn cho bên nhận, scan hồ sơ đính kèm.

**Nhánh khác**

- **E1. Phiếu không hợp lệ** (bước 1): báo quản lý và bộ phận yêu cầu, sửa xong kiểm tra lại.
- **A1. Chỉ còn một phần** (bước 2): báo quản lý.
  - Quản lý duyệt: xuất phần đang có, phần thiếu chờ đủ hàng rồi quay lại bước 2.
  - Quản lý từ chối: không xuất, quay lại bước 2 khi có thêm hàng.
- **A2. Hết hẳn** (bước 2): chuyển sang [UC-05](#uc-05--nhập-kho), có hàng thì quay lại.

**Điều kiện sau:** Tồn giảm đúng số đã xuất. Đơn bán cập nhật số đã giao.

```mermaid
flowchart TD
  A[Nhận phiếu xuất] --> B{Phiếu hợp lệ?}
  B -- Không --> C[Báo bộ phận yêu cầu sửa]
  C --> A
  B -- Có --> D{Tồn kho}
  D -- Đủ --> E[Xác nhận và xuất]
  D -- Còn một phần --> F{Quản lý duyệt xuất một phần?}
  D -- Hết --> G[Sang quy trình nhập kho]
  G --> D
  F -- Duyệt --> H[Xuất phần đang có, phần thiếu chờ]
  H --> D
  F -- Từ chối --> D
  E --> I[Số lô, in phiếu, ký]
  I --> J[Hóa đơn và scan hồ sơ]
```

## UC-07 · Kiểm kho

- **Tác nhân:** Bộ phận yêu cầu, Quản lý, Thủ kho
- **Điều kiện trước:** Có nhu cầu đối chiếu tồn.
- **Yêu cầu:** FR-CNT-01 → FR-CNT-06
- **Sơ đồ:** [BPMN kiểm kho](../../diagrams/bpmn/README.md#q5)

**Luồng chính**

1. Bộ phận yêu cầu gửi yêu cầu kiểm kho. Quản lý duyệt.
2. Thủ kho xác định sản phẩm và vị trí cần kiểm, tạo và in phiếu.
3. Đếm hàng thực tế, tổng hợp và nhập **Số lượng đã đếm**.
4. Hệ thống tính chênh lệch. Không lệch thì sang bước 5.
5. Quản lý duyệt kết quả và ký biên bản.
6. Bộ phận yêu cầu xác nhận.
7. Bấm **Áp dụng** để điều chỉnh tồn.

**Nhánh khác**

- **E1. Yêu cầu không được duyệt** (bước 1): kết thúc.
- **A1. Có chênh lệch** (bước 4): tìm và ghi nguyên nhân, rồi mới sang bước 5.
- **E2. Quản lý không duyệt kết quả** (bước 5): quay lại bước 3.
- **E3. Bộ phận yêu cầu không đồng ý** (bước 6): quay lại bước 2.

**Điều kiện sau:** Số trên hệ thống bằng số đã đếm và có lịch sử điều chỉnh.

> Trong sơ đồ gốc, ô "Tìm nguyên nhân" không có mũi tên đi tiếp. Sơ đồ vẽ lại đã nối sang bước quản lý duyệt, theo bảng bước của báo cáo. Xem [ISS-06](../../issues/van-de-mo.md).

```mermaid
flowchart TD
  A[Gửi yêu cầu kiểm kho] --> B{Quản lý duyệt?}
  B -- Không --> Z[Kết thúc]
  B -- Có --> C[Xác định sản phẩm và vị trí]
  C --> D[Đếm và nhập số thực tế]
  D --> E{Có chênh lệch?}
  E -- Có --> F[Tìm nguyên nhân]
  E -- Không --> G{Quản lý duyệt kết quả?}
  F --> G
  G -- Không --> D
  G -- Có --> H{Bộ phận yêu cầu đồng ý?}
  H -- Không --> C
  H -- Có --> I[Điều chỉnh tồn]
```

## UC-08 · Điều chuyển kho

- **Tác nhân:** Quản lý kho nhận, Quản lý kho xuất, Nhân viên kho xuất, Nhân viên kho nhận
- **Điều kiện trước:** Có ít nhất hai kho hoặc hai vị trí. Kho nhận thiếu hàng.
- **Yêu cầu:** FR-TRF-01 → FR-TRF-06
- **Sơ đồ:** [BPMN điều chuyển kho](../../diagrams/bpmn/README.md#q6)

**Luồng chính**

1. Quản lý kho nhận gửi email kèm danh sách sản phẩm thiếu.
2. Quản lý kho xuất kiểm kho.
3. Còn hàng: gửi danh sách cho nhân viên kho xuất.
4. Nhân viên kho xuất lấy hàng và tạo phiếu chuyển.
5. Nhân viên kho nhận kiểm hàng. Đạt thì bấm **Xác nhận**.

**Nhánh khác**

- **E1. Kho xuất hết hàng** (bước 2): hủy điều chuyển.
- **E2. Hàng không đạt** (bước 5): trả về kho xuất.

**Điều kiện sau:** Kho xuất giảm và kho nhận tăng cùng số lượng.

```mermaid
flowchart TD
  A[Kho nhận báo thiếu hàng] --> B[Kho xuất kiểm kho]
  B -- Hết hàng --> C[Hủy điều chuyển]
  B -- Còn hàng --> D[Lấy hàng, tạo phiếu chuyển]
  D --> E[Kho nhận kiểm hàng]
  E -- Đạt --> F[Xác nhận, cập nhật tồn hai kho]
  E -- Không đạt --> G[Trả về kho xuất]
```

## UC-09 · Chăm sóc khách hàng

- **Tác nhân:** Nhân viên chăm sóc khách hàng (chính), Khách hàng
- **Điều kiện trước:** Có thông tin liên hệ của khách.
- **Yêu cầu:** FR-CRM-01 → FR-CRM-06
- **Sơ đồ:** [BPMN chăm sóc khách hàng](../../diagrams/bpmn/README.md#q7)

**Luồng chính**

1. Tạo cơ hội với liên hệ và doanh thu dự kiến.
2. Gọi điện hoặc gửi email giới thiệu sản phẩm, khuyến mãi. Chuyển sang giai đoạn **Tư vấn**.
3. Khách có khả năng mua: chuyển sang **Đủ điều kiện**.
4. Khách đồng ý: bấm **Báo giá mới**, gửi báo giá và xác nhận đơn.
5. Khách thanh toán: đánh dấu cơ hội thành công.
6. Đóng gói và giao hàng.
7. Nhận phản hồi của khách sau khi mua.

**Nhánh khác**

- **A1. Không liên hệ được hoặc khách từ chối** (bước 2–4): tiếp tục gửi sản phẩm mới, quay lại bước 2.
- **E1. Khách chưa thanh toán** (bước 5): xem xét, xử lý hoặc hủy đơn.
- **A2. Phản hồi tiêu cực** (bước 7): ghi nhận và đề xuất cải thiện.

**Điều kiện sau:** Cơ hội có kết quả rõ ràng. Phản hồi được lưu lại.

```mermaid
flowchart TD
  A[Liên hệ khách] --> B{Liên hệ được?}
  B -- Không --> C[Gửi thông tin sản phẩm mới]
  C --> A
  B -- Có --> D[Tư vấn và báo giá]
  D --> E{Khách đồng ý?}
  E -- Không --> C
  E -- Có --> F[Tạo đơn và gửi thông tin]
  F --> G{Đã thanh toán?}
  G -- Chưa --> H[Xem xét, xử lý]
  G -- Rồi --> I[Giao hàng]
  I --> J[Nhận phản hồi]
  J -- Tiêu cực --> K[Ghi nhận và cải thiện]
```

## UC-10 · Xử lý công nợ khách hàng

- **Tác nhân:** Kế toán (chính), Nhân viên bán hàng, Khách hàng
- **Điều kiện trước:** Có đơn bán đã xác nhận.
- **Yêu cầu:** FR-AR-01 → FR-AR-06
- **Sơ đồ:** [BPMN công nợ khách hàng](../../diagrams/bpmn/README.md#q8)

**Luồng chính**

1. Nhân viên bán hàng lập đơn. Kế toán kiểm tra thông tin.
2. Kế toán lập hóa đơn và bấm **Confirm** để ghi sổ.
3. In hoặc gửi hóa đơn cho khách.
4. Khách trả tiền. Nhân viên bán hàng xác nhận với kế toán.
5. Kế toán bấm **Pay**, chọn sổ nhật ký, tạo phiếu thu rồi **Validate**.
6. Gửi lại hóa đơn xác nhận đã trả đủ.
7. Cuối kỳ, tổng kết công nợ.

**Nhánh khác**

- **A1. Khách trả một phần** (bước 5): sửa số tiền. Phần còn lại vẫn là công nợ.
- **E1. Nhập sai hóa đơn** (sau bước 2): **Reset to Draft**, sửa rồi xác nhận lại.
- **E2. Quá hạn chưa trả** (bước 4): chuyển sang [UC-11](#uc-11--xử-lý-công-nợ-trễ-hạn).

**Điều kiện sau:** Hóa đơn, phiếu thu và sổ công nợ khớp nhau.

## UC-11 · Xử lý công nợ trễ hạn

- **Tác nhân:** Kế toán (chính), Nhân viên bán hàng, Khách hàng
- **Điều kiện trước:** Hóa đơn đã vào sổ, quá ngày đến hạn và chưa trả đủ.
- **Yêu cầu:** FR-OD-01 → FR-OD-05
- **Sơ đồ:** [BPMN công nợ trễ hạn](../../diagrams/bpmn/README.md#q9)

**Luồng chính**

1. Kế toán lọc hóa đơn **To Pay** và kiểm tra từng hóa đơn.
2. Trễ 1 ngày: gửi email nhắc lần 1.
3. Trễ 15 ngày: gửi email nhắc lần 2.
4. Trễ hơn 30 ngày: gọi điện cho khách.
5. Khách trả tiền. Nhân viên bán hàng xác nhận, kế toán ghi nhận.
6. Gửi hóa đơn xác nhận, cập nhật sổ công nợ và tổng kết theo kỳ.

**Nhánh khác**

- **A1. Khách trả trước mốc tiếp theo:** bỏ các mốc còn lại, sang bước 5.
- **E1. Gọi điện vẫn chưa trả:** báo cáo không nêu bước tiếp theo, xem [ISS-05](../../issues/van-de-mo.md).

**Điều kiện sau:** Khoản nợ đã thu hoặc có lịch sử nhắc đầy đủ.

```mermaid
flowchart TD
  A[Hóa đơn trễ 1 ngày] --> B[Email nhắc lần 1]
  B --> C{Trả trước mốc 15 ngày?}
  C -- Có --> G[Ghi nhận và gửi hóa đơn]
  C -- Không --> D[Email nhắc lần 2]
  D --> E{Trả trước mốc 30 ngày?}
  E -- Có --> G
  E -- Không --> F[Gọi điện nhắc]
  F --> G
  G --> H[Cập nhật sổ và tổng kết kỳ]
```

## UC-12 · Xử lý công nợ nhà cung cấp

- **Tác nhân:** Kế toán (chính), Nhà cung cấp
- **Điều kiện trước:** Hàng đã nhận và có hóa đơn của nhà cung cấp.
- **Yêu cầu:** FR-AP-01 → FR-AP-05
- **Sơ đồ:** [BPMN công nợ nhà cung cấp](../../diagrams/bpmn/README.md#q10)

**Luồng chính**

1. Đối chiếu đơn mua, phiếu nhập và hóa đơn.
2. Vào **Vendors > Bills**, nhập hóa đơn và bấm **Confirm** để ghi sổ.
3. Bấm **Pay**, chọn sổ nhật ký, phương thức và số tiền rồi **Create Payment**.
4. **Validate** phiếu chi. Hóa đơn cập nhật đã thanh toán.
5. Cuối kỳ, tổng kết công nợ phải trả.

**Nhánh khác**

- **E1. Số liệu lệch** (bước 1): chưa ghi sổ, báo nhân viên mua hàng làm việc với nhà cung cấp.
- **A1. Hàng hoặc hóa đơn có vấn đề:** chuyển sang [UC-14](#uc-14--nhận-hoàn-tiền-từ-nhà-cung-cấp).

**Điều kiện sau:** Hóa đơn mua và phiếu chi liên kết nhau. Công nợ giảm đúng số đã trả.

## UC-13 · Hoàn tiền cho khách hàng

- **Tác nhân:** Kế toán (chính), Khách hàng
- **Điều kiện trước:** Có hóa đơn bán đã vào sổ.
- **Yêu cầu:** FR-CRF-01 → FR-CRF-05
- **Sơ đồ:** [BPMN hoàn tiền khách hàng](../../diagrams/bpmn/README.md#q11)

**Luồng chính**

1. Khách yêu cầu hoàn tiền. Kế toán đối chiếu hàng và đơn.
2. Yêu cầu hợp lệ: mở hóa đơn gốc, bấm **Credit Note**.
3. Nhập lý do, ngày hiệu lực rồi bấm **Reverse**. Chỉnh số lượng cần hoàn nếu chỉ hoàn một phần.
4. Trả tiền cho khách và bấm **Confirm**.
5. **Print & Send** để báo khách.
6. Cuối kỳ, tổng kết công nợ.

**Nhánh khác**

- **E1. Yêu cầu không hợp lệ** (bước 1): từ chối, không tạo chứng từ.
- **A1. Cần hóa đơn thay thế** (bước 3): bấm **Reverse and Create Invoice**.

**Điều kiện sau:** Hóa đơn hoàn tiền liên kết hóa đơn gốc và có lý do.

## UC-14 · Nhận hoàn tiền từ nhà cung cấp

- **Tác nhân:** Kế toán (chính), Nhà cung cấp
- **Điều kiện trước:** Có hóa đơn mua đã vào sổ và phát hiện vấn đề.
- **Yêu cầu:** FR-SRF-01 → FR-SRF-04
- **Sơ đồ:** [BPMN hoàn tiền nhà cung cấp](../../diagrams/bpmn/README.md#q12)

**Luồng chính**

1. Kế toán đối chiếu hàng, đơn mua và hóa đơn.
2. Gửi yêu cầu hoàn tiền kèm lý do.
3. Nhà cung cấp kiểm tra và đồng ý.
4. Mở hóa đơn mua, bấm **Credit Note**, nhập lý do rồi **Reverse**.
5. Nhận được tiền thì bấm **Confirm**.
6. Cập nhật và tổng kết công nợ.

**Nhánh khác**

- **E1. Nhà cung cấp không đồng ý** (bước 3): kết thúc, lưu lý do.

**Điều kiện sau:** Công nợ nhà cung cấp giảm đúng số được hoàn.

```mermaid
flowchart TD
  A[Đối chiếu hóa đơn mua] --> B[Gửi yêu cầu hoàn tiền]
  B --> C{Nhà cung cấp đồng ý?}
  C -- Không --> D[Kết thúc, lưu lý do]
  C -- Có --> E[Tạo hóa đơn hoàn tiền]
  E --> F[Nhận tiền và xác nhận]
  F --> G[Tổng kết công nợ]
```
