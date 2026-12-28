[← Về mục lục](../../README.md)

# 8. Yêu cầu phi chức năng

> Báo cáo gốc không có phần này. **Toàn bộ bảng dưới là đề xuất của BA**, con số là mức khởi điểm để thảo luận, chưa được cửa hàng duyệt và chưa đo.

| Mã | Nhóm | Yêu cầu | Cách kiểm tra |
|---|---|---|---|
| NFR-01 | Phân quyền | Mỗi người chỉ làm được việc của vai trò mình, theo [bảng quyền](../tom-tat/03-vai-tro-va-phan-quyen.md) | Đăng nhập từng vai trò, thử việc không được phép |
| NFR-02 | Phân quyền | Người đếm hàng không tự duyệt phiếu kiểm của mình | Thử duyệt bằng tài khoản đã đếm |
| NFR-03 | Bảo mật | Đăng nhập bằng tài khoản riêng, không dùng chung tài khoản quản trị | Rà danh sách người dùng |
| NFR-04 | Riêng tư | Email, điện thoại, địa chỉ khách chỉ hiện cho bộ phận cần dùng | Mở hồ sơ khách bằng tài khoản kho |
| NFR-05 | Lưu vết | Ghi lại người, thời điểm, giá trị cũ và mới khi đổi trạng thái, giá, tồn, hóa đơn | Xem lịch sử sau khi sửa |
| NFR-06 | Toàn vẹn | Tồn của mọi kho bằng tổng các phiếu nhập, xuất, chuyển và điều chỉnh | Đối chiếu tồn với lịch sử của 10 sản phẩm |
| NFR-07 | Toàn vẹn | Mỗi hóa đơn hoàn tiền tìm được về hóa đơn gốc | Kiểm mẫu mọi hóa đơn hoàn tiền trong kỳ |
| NFR-08 | Toàn vẹn | Hai người cùng xuất một sản phẩm không làm tồn âm | Hai tài khoản xác nhận cùng lúc món cuối cùng |
| NFR-09 | Tốc độ | Mở danh sách 1.000 khách hoặc hóa đơn dưới 3 giây | Đo trên mạng cửa hàng |
| NFR-10 | Dễ dùng | Giao diện tiếng Việt thống nhất cho mọi phân hệ | Rà nhãn, nút và email mẫu |
| NFR-11 | Dễ dùng | Thủ kho dùng được trên điện thoại hoặc máy tính bảng | Làm UC-05 trên màn hình 375 px |
| NFR-12 | Sẵn sàng | Hoạt động trong giờ bán hàng. Hỏng thì khôi phục trong 4 giờ | Diễn tập khôi phục |
| NFR-13 | Sao lưu | Sao lưu mỗi ngày, giữ 30 ngày | Khôi phục thử một bản |
| NFR-14 | Tuân thủ | Hóa đơn điện tử và báo cáo thuế theo quy định Việt Nam trước khi dùng thật | Kế toán xác nhận trước khi vận hành |

NFR-10 có lý do cụ thể: ảnh trong báo cáo cho thấy phân hệ bán hàng và kho dùng tiếng Việt, còn phân hệ kế toán dùng tiếng Anh.
