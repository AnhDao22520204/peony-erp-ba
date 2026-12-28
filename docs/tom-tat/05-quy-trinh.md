[← Về mục lục](../../README.md)

# 5. Quy trình

![Tổng quan các quy trình](../../diagrams/bpmn/00-tong-quan.png)

| Số | Quy trình | Bắt đầu khi | Xong khi |
|---:|---|---|---|
| [1](../../diagrams/bpmn/README.md#q1) | Bán hàng | Khách hỏi giá | Hóa đơn đã thanh toán |
| [2](../../diagrams/bpmn/README.md#q2) | Mua hàng | Có nhu cầu mua | Hóa đơn mua chuyển kế toán |
| [3](../../diagrams/bpmn/README.md#q3) | Nhập kho | Hàng về theo đơn mua | Tồn tăng, hồ sơ đã lưu |
| [4](../../diagrams/bpmn/README.md#q4) | Xuất kho | Đơn bán đã xác nhận | Đã xuất đủ |
| [5](../../diagrams/bpmn/README.md#q5) | Kiểm kho | Cần đối chiếu tồn | Tồn khớp thực tế |
| [6](../../diagrams/bpmn/README.md#q6) | Điều chuyển kho | Một kho thiếu hàng | Kho nhận đã xác nhận |
| [7](../../diagrams/bpmn/README.md#q7) | Chăm sóc khách hàng | Có khách cần chăm sóc | Đã nhận phản hồi sau mua |
| [8](../../diagrams/bpmn/README.md#q8) | Công nợ khách hàng | Có đơn bán | Đã chốt công nợ |
| [9](../../diagrams/bpmn/README.md#q9) | Công nợ trễ hạn | Hóa đơn trễ 1 ngày | Đã thu hoặc chuyển quản lý |
| [10](../../diagrams/bpmn/README.md#q10) | Công nợ nhà cung cấp | Có hóa đơn mua | Đã trả, đã chốt công nợ |
| [11](../../diagrams/bpmn/README.md#q11) | Hoàn tiền khách hàng | Khách yêu cầu hoàn | Đã hoàn hoặc từ chối |
| [12](../../diagrams/bpmn/README.md#q12) | Hoàn tiền từ nhà cung cấp | Hàng hoặc hóa đơn mua có vấn đề | Đã nhận hoàn hoặc bị từ chối |

Từng bước và các nhánh lỗi ở [Ca sử dụng](../chi-tiet/04-ca-su-dung.md).
