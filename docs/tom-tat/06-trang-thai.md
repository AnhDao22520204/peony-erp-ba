[← Về mục lục](../../README.md)

# 6. Trạng thái

## Báo giá và đơn bán

```mermaid
stateDiagram-v2
  [*] --> BaoGia
  BaoGia --> DaGui: Gửi qua email
  BaoGia --> DonBan: Xác nhận
  DaGui --> DonBan: Xác nhận
  BaoGia --> DaHuy: Hủy
  DaGui --> DaHuy: Hủy
  DonBan --> DaHuy: Hủy
  DaHuy --> BaoGia: Đặt cho báo giá
  BaoGia: Báo giá
  DaGui: Báo giá đã gửi
  DonBan: Đơn bán hàng
  DaHuy: Đã hủy
```

## Yêu cầu báo giá và đơn mua

```mermaid
stateDiagram-v2
  [*] --> YCBG
  YCBG --> DaGui: Gửi qua email
  YCBG --> DonMua: Xác nhận đơn hàng
  DaGui --> DonMua: Xác nhận đơn hàng
  YCBG --> DaHuy: Hủy
  DaGui --> DaHuy: Hủy
  DonMua --> DaHuy: Hủy
  DaHuy --> YCBG: Đặt làm nháp
  YCBG: Yêu cầu báo giá
  DaGui: YCBG đã gửi
  DonMua: Đơn mua hàng
  DaHuy: Đã hủy
```

## Phiếu kho

| Phiếu | Trạng thái |
|---|---|
| Phiếu nhập | Nháp → Sẵn sàng → Hoàn tất |
| Phiếu giao, phiếu chuyển nội bộ | Nháp → Đang chờ → Sẵn sàng → Hoàn tất |

**Đang chờ** là chưa đủ hàng. **Sẵn sàng** là đủ hàng, chờ người bấm xác nhận. Phiếu chưa hoàn tất có thể chuyển sang **Đã hủy**. Tồn chỉ thay đổi khi phiếu **Hoàn tất**.

## Hóa đơn và thanh toán

| Hồ sơ | Trạng thái |
|---|---|
| Hóa đơn | Nháp → Đã vào sổ. Bấm **Reset to Draft** để quay lại Nháp |
| Nhãn thanh toán | Chưa trả → Đang thanh toán → Đã thanh toán |
| Phiếu thu, phiếu chi | Draft → In Process → Paid |

## Cơ hội bán hàng

Mới → Tư vấn → Đủ điều kiện → Thành công, hoặc **Mất** ở bất kỳ bước nào. Tên giai đoạn còn chờ chốt ở [ISS-07](../../issues/van-de-mo.md).
