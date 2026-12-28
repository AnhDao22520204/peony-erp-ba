"""Nội dung các sơ đồ BPMN của Cửa hàng thời trang Peony. Vẽ bằng ve_bpmn.py.

be  : [(tên bể, [(mã làn, tên làn, số hàng)])], bể không có làn là bên ngoài, nối bằng '@'
nut : mã: (loại, làn, cột, hàng, chữ). Chữ bắt đầu bằng * là phần BA đề xuất thêm
      S/SM/ST bắt đầu (thường, tin nhắn, hẹn giờ) · E kết thúc · IT/IM chờ giờ, chờ tin
      U làm trên Odoo · M làm bằng tay · V hệ thống tự làm · SD gửi tin · RC nhận tin · C gọi quy trình khác
      X rẽ nhánh · P chạy song song · EG chờ xem việc nào tới trước · N ghi chú · D chứng từ
noi : (từ, tới, nhãn, cạnh ra + cạnh vào nếu muốn ép: R L T B)
"""
PE = 'Cửa hàng thời trang Peony'
KH, NCC = ('Khách hàng', []), ('Nhà cung cấp', [])
B, K, T, Q, M = 'Nhân viên bán hàng', 'Thủ kho', 'Kế toán', 'Quản lý', 'Nhân viên mua hàng'

CHU_GIAI = [
    ('S', 'Bắt đầu', 'Vòng tròn viền mảnh.'), ('E', 'Kết thúc', 'Vòng tròn viền đậm.'),
    ('SM', 'Bắt đầu khi có tin', 'Ví dụ khách hỏi giá.'), ('ST', 'Bắt đầu theo giờ', 'Ví dụ mỗi ngày một lần.'),
    ('IM', 'Chờ tin', 'Ví dụ chờ khách trả lời.'), ('IT', 'Chờ tới giờ', 'Ví dụ trễ 15 ngày.'),
    ('U', 'Việc làm trên Odoo', 'Người dùng bấm, nhập, kiểm tra.'), ('M', 'Việc làm bằng tay', 'Đếm hàng, lấy hàng, ký giấy.'),
    ('V', 'Hệ thống tự làm', 'Không ai phải bấm.'), ('SD', 'Gửi tin', 'Email hoặc giấy tờ cho bên khác.'),
    ('C', 'Gọi quy trình khác', 'Làm tiếp ở trang có số tương ứng.'), ('*U', 'BA đề xuất thêm', 'Viền tím nét đứt. Báo cáo gốc không có, cần duyệt.'),
    ('X', 'Rẽ nhánh', 'Chỉ đi một đường, theo câu trả lời.'), ('P', 'Chạy song song', 'Mọi đường cùng chạy, gom lại khi xong hết.'),
    ('EG', 'Chờ việc tới trước', 'Việc nào tới trước thì đi đường đó.'), ('N', 'Ghi chú', 'Quy tắc, hoặc chỗ còn chờ chốt.'),
    ('->', 'Bước tiếp theo', 'Trong cùng một bên.'), ('-->', 'Tin, tiền hoặc hàng qua bên khác', 'Ví dụ gửi hóa đơn cho khách.'),
]

TRANG = [
 dict(ma='00-tong-quan', ten='0. Tổng quan các quy trình', be=[(PE, [('a', 'Bán hàng, chăm sóc khách hàng', 2), ('k', 'Kho', 2), ('m', 'Mua hàng', 1), ('t', T, 2)])],
  nut=dict(
    s=('S','a',0,0,'Có khách hàng'), c7=('C','a',1,0,'7. Chăm sóc khách hàng'), x1=('X','a',2,0,'Khách mua?'), c1=('C','a',3,0,'1. Bán hàng'), e1=('E','a',2,1,'Giữ liên hệ để chăm sóc tiếp'),
    x4=('X','k',4,0,'Kho đủ hàng?'), c6=('C','k',5,1,'6. Điều chuyển kho'), c4=('C','k',6,0,'4. Xuất kho'),
    st=('ST','k',0,0,'Đến đợt kiểm kho'), c5=('C','k',1,0,'5. Kiểm kho'), e5=('E','k',2,0,'Tồn khớp thực tế'), c3=('C','k',3,1,'3. Nhập kho'),
    sm=('S','m',0,0,'Cần mua hàng'), c2=('C','m',1.5,0,'2. Mua hàng'), n1=('N','k',7.3,1,'Hàng về thì đơn bán đang chờ được xuất tiếp ở quy trình 4.'),
    c8=('C','t',6,0,'8. Công nợ khách hàng'), x8=('X','t',7,0,'Quá hạn chưa trả?'), c9=('C','t',8,0,'9. Công nợ trễ hạn'), x9=('X','t',9,0,'Cần hoàn tiền?'), c11=('C','t',10,0,'11. Hoàn tiền khách hàng'), e8=('E','t',11,0,'Xong đơn bán'),
    c10=('C','t',3,1,'10. Công nợ nhà cung cấp'), x10=('X','t',4,1,'Hàng hoặc hóa đơn có vấn đề?'), c12=('C','t',5.2,1,'12. Hoàn tiền từ nhà cung cấp'), e10=('E','t',6.4,1,'Xong đơn mua')),
  noi=[('s','c7'),('c7','x1'),('x1','c1','Có'),('x1','e1','Chưa','BT'),('c1','x4','','RT'),('x4','c4','Đủ'),('x4','c6','Kho khác còn','BL'),('c6','c4','','RB'),('x4','c2','Hết hàng','BR'),
    ('st','c5'),('c5','e5'),('sm','c2'),('c2','c3','','TL'),('c3','c10','','BT'),('c4','n1'),('c4','c8','','RT'),('c8','x8'),('x8','c9','Có'),('x8','x9','Không','BB'),('c9','x9'),('x9','c11','Có'),('x9','e8','Không','TT'),('c11','e8'),
    ('c10','x10'),('x10','c12','Có'),('x10','e10','Không','BB'),('c12','e10')]),

 dict(ma='01-ban-hang', ten='1. Bán hàng', be=[KH, (PE, [('b', B, 3), ('k', K, 1), ('t', T, 2)])],
  nut=dict(
    s=('SM','b',0,0,'Khách hỏi giá'), b1=('U','b',1,0,'Chọn hoặc tạo khách hàng'), b2=('U','b',2,0,'Tạo báo giá: sản phẩm, số lượng, giá, thuế'), b3=('SD','b',3,0,'Gửi báo giá qua email'),
    g=('EG','b',4,0,''), i1=('IM','b',5,0,'Khách phản hồi'), x1=('X','b',6,0,'Khách trả lời sao?'), b4=('U','b',5,1,'Sửa báo giá'), i2=('IT','b',5,2,'*Báo giá hết hạn'), b6=('U','b',6,2,'Hủy báo giá'), e1=('E','b',7,2,'Báo giá đã hủy'),
    b5=('U','b',7,0,'Xác nhận thành đơn bán hàng'), v1=('V','b',8,0,'Tạo phiếu giao hàng'), k1=('C','k',8,0,'4. Xuất kho và giao hàng'),
    b7=('U','b',9,0,'Tạo hóa đơn nháp'), b8=('U','b',10,0,'Kiểm tra, xác nhận hóa đơn'), b9=('SD','b',11,0,'Gửi hóa đơn cho khách'), n1=('N','b',9,1,'Ba loại: thường, trả trước theo %, trả trước số tiền cố định.'),
    i3=('IM','t',12,0,'Khách trả tiền'), t1=('U','t',13,0,'Ghi nhận thanh toán'), x2=('X','t',14,0,'*Đã trả đủ?'), v2=('V','t',15,0,'Hóa đơn chuyển Đã thanh toán'), c8=('C','t',15,1,'8. Công nợ khách hàng'), e=('E','t',16,0,'Xong đơn bán'),
    n2=('N','b',3,1,'Gửi xong, trạng thái là Báo giá đã gửi.')),
  noi=[('@','s','Hỏi giá'),('s','b1'),('b1','b2'),('b2','b3'),('b3','@','Báo giá'),('b3','g'),('g','i1'),('@','i1','Phản hồi'),('g','i2','','BL'),('i1','x1'),('x1','b5','Đồng ý'),('x1','b4','Muốn sửa','BR'),('b4','b3','','LB'),('x1','b6','Không mua','BT'),('i2','b6'),('b6','e1'),
    ('b5','v1'),('v1','k1','','BT'),('k1','b7','','RB'),('b7','b8'),('b8','b9'),('b9','@','Hóa đơn'),('b9','i3','','BL'),('@','i3','Tiền','BT'),('i3','t1'),('t1','x2'),('x2','v2','Đủ'),('x2','c8','Còn nợ','BL'),('v2','e'),('c8','e','','RB'),('b7','n1'),('b3','n2')]),

 dict(ma='02-mua-hang', ten='2. Mua hàng', be=[NCC, (PE, [('m', M, 3), ('k', K, 1), ('t', T, 1)])],
  nut=dict(
    s=('S','m',0,0,'Có nhu cầu mua'), m1=('U','m',1,0,'Tạo yêu cầu báo giá'), m2=('SD','m',2,0,'Gửi yêu cầu báo giá'), i1=('IM','m',3,0,'Nhà cung cấp phản hồi'), x1=('X','m',4,0,'Thống nhất được?'),
    m3=('U','m',3,1,'*Sửa giá, số lượng, hỏi lại'), m4=('U','m',4,2,'Hủy yêu cầu báo giá'), e1=('E','m',5,2,'Đã hủy'), m5=('U','m',5,0,'Xác nhận đơn mua hàng'), m6=('SD','m',6,0,'Gửi đơn mua hàng'),
    k1=('C','k',6,0,'3. Nhập kho'), x2=('X','k',7,0,'Có hàng đạt?'), e2=('E','k',8,0,'Đã yêu cầu đổi trả'),
    m7=('U','m',7,0,'Kiểm tra hóa đơn của nhà cung cấp'), x3=('X','m',8,0,'*Khớp đơn mua và số nhận?'), m8=('SD','m',8,1,'*Yêu cầu nhà cung cấp sửa hóa đơn'), m9=('SD','m',9,0,'Gửi hóa đơn cho kế toán'),
    t1=('C','t',9,0,'10. Công nợ nhà cung cấp'), e3=('E','t',10,0,'Xong đơn mua'),
    n1=('N','m',1,1,'Bắt buộc: nhà cung cấp, hạn đặt, ngày hàng về, kho nhận, sản phẩm, tiền tệ.')),
  noi=[('s','m1'),('m1','m2'),('m2','@','Yêu cầu báo giá'),('m2','i1'),('@','i1','Phản hồi'),('i1','x1'),('x1','m5','Có'),('x1','m3','Sửa lại','BR'),('m3','m2','','LB'),('x1','m4','Không','BT'),('m4','e1'),('m5','m6'),('m6','@','Đơn mua'),
    ('m6','k1','','BT'),('k1','x2'),('x2','m7','Có','TB'),('x2','e2','Không'),('@','m7','Hóa đơn'),('m7','x3'),('x3','m9','Có'),('x3','m8','Không','BT'),('m8','m7','','LB'),('m9','t1','','BT'),('t1','e3'),('m1','n1')]),

 dict(ma='03-nhap-kho', ten='3. Nhập kho', be=[NCC, (PE, [('k', K, 2), ('m', M, 1), ('t', T, 1)])],
  nut=dict(
    s=('SM','k',0,0,'Hàng về theo đơn mua'), k1=('U','k',1,0,'Mở phiếu nhập từ đơn mua'), k2=('M','k',2,0,'Kiểm số lượng và chất lượng'), x1=('X','k',3,0,'Hàng đạt?'), k3=('SD','k',3,1,'Gửi yêu cầu đổi trả'), e1=('E','k',2,1,'Không nhập tồn hàng lỗi'),
    x2=('X','k',4,0,'*Đủ số đặt?'), k4=('U','k',5,1,'Sửa số thực nhận, phần thiếu nhận sau'), k5=('U','k',6,0,'Tạo số lô nhập'), k6=('U','k',7,0,'Xác nhận phiếu nhập'), v1=('V','k',8,0,'Tăng tồn theo số thực nhận'),
    k7=('U','k',9,0,'In phiếu nhập kho'), d1=('D','k',9,1,'Phiếu nhập kho'), k8=('M','k',10,0,'Thủ kho, mua hàng, người giao ký'), p1=('P','k',11,0,''),
    m1=('U','m',12,0,'Scan, đính kèm hồ sơ'), t1=('C','t',12,0,'10. Công nợ nhà cung cấp'), p2=('P','k',13,0,'*'), e=('E','k',14,0,'Đã nhập kho'),
    n1=('N','m',10,0,'Báo cáo ghi thủ kho scan, sơ đồ gốc ghi mua hàng scan (ISS-15).')),
  noi=[('@','s','Hàng, phiếu giao'),('s','k1'),('k1','k2'),('k2','x1'),('x1','k3','Không','BT'),('k3','@','','RB'),('k3','e1','','LR'),('x1','x2','Đạt'),('x2','k5','Đủ'),('x2','k4','Thiếu','BL'),('k4','k5','','RB'),('k5','k6'),('k6','v1'),('v1','k7'),('k7','d1'),('k7','k8'),('k8','p1'),
    ('p1','m1','','BL'),('p1','t1','','BL'),('m1','p2','','RB'),('t1','p2','','RB'),('p2','e'),('m1','n1')]),

 dict(ma='04-xuat-kho', ten='4. Xuất kho', be=[(PE, [('b', B, 1), ('k', K, 3), ('q', Q, 1)])],
  nut=dict(
    s=('S','b',0,0,'Đơn bán đã xác nhận'), b1=('SD','b',1,0,'Gửi yêu cầu xuất kho'), k1=('U','k',1,0,'Kiểm tra phiếu xuất'), x1=('X','k',2,0,'Phiếu hợp lệ?'), b2=('RC','b',2,0,'Nhận báo lỗi, sửa phiếu xuất'),
    k3=('U','k',3,0,'Kiểm tra tồn từng sản phẩm'), x2=('X','k',4,0,'Tồn kho còn?'), k4=('U','k',5,0,'Xác nhận phiếu, lấy hàng'), k5=('U','k',6,0,'Tạo hoặc chọn số lô xuất'), v1=('V','k',7,0,'Trừ tồn, hạch toán'), k6=('U','k',8,0,'In phiếu xuất kho'), d1=('D','k',8,1,'Phiếu xuất kho'), k7=('M','k',9,0,'Giao hàng, bên nhận ký'),
    b3=('SD','b',9,0,'Gửi hóa đơn cho bên nhận'), b4=('U','b',10,0,'Xác nhận đã hoàn thành'), k8=('U','k',10,0,'Scan, đính kèm hồ sơ'), x3=('X','k',11,0,'Còn phần thiếu?'), e=('E','k',12,0,'Đã xuất đủ'),
    w=('IM','k',3,1,'Chờ đủ hàng'), k9=('SD','k',5,1,'Báo quản lý chỉ còn một phần'), q1=('U','q',5,0,'Xem xét xuất một phần'), x4=('X','q',6,0,'Đồng ý?'), k10=('U','k',6,1,'Xác nhận xuất phần đang có'), c3=('C','k',4,2,'3. Nhập kho')),
  noi=[('s','b1'),('b1','k1','','BT'),('k1','x1'),('x1','b2','Không','TB'),('b2','k1'),('x1','k3','Có'),('k3','x2'),('x2','k4','Đủ'),('x2','k9','Một phần','BL'),('x2','c3','Hết','BT'),('c3','w','','LB'),('w','k3','','TB'),('k9','q1','','BT'),('q1','x4'),('x4','k10','Có','TB'),('x4','w','Không','BB'),('k10','k5','','TB'),
    ('k4','k5'),('k5','v1'),('v1','k6'),('k6','d1'),('k6','k7'),('k7','b3','','TB'),('b3','b4'),('b4','k8','','BT'),('k8','x3'),('x3','e','Không'),('x3','w','Có','BB')]),

 dict(ma='05-kiem-kho', ten='5. Kiểm kho', be=[(PE, [('y', 'Bộ phận yêu cầu', 1), ('q', Q, 1), ('k', K, 2)])],
  nut=dict(
    s=('S','y',0,0,'Cần kiểm kho'), y1=('SD','y',1,0,'Gửi yêu cầu kiểm kho'), q1=('U','q',1,0,'Xét duyệt yêu cầu'), x1=('X','q',2,0,'Duyệt?'), e1=('E','q',3,0,'Không kiểm'),
    k1=('U','k',2,0,'Xác định sản phẩm cần kiểm'), k2=('U','k',3,0,'Xác định vị trí cần kiểm'), k3=('U','k',4,0,'Tạo và in phiếu kiểm kê'), k4=('M','k',5,0,'Đếm hàng thực tế'), k5=('U','k',6,0,'Tổng hợp, nhập số đã đếm'), v1=('V','k',7,0,'Tính chênh lệch: đã đếm − hiện có'), x2=('X','k',8,0,'Có chênh lệch?'),
    k6=('M','k',8,1,'Tìm nguyên nhân'), k7=('U','k',9,1,'*Ghi nguyên nhân vào phiếu'), q2=('U','q',9,0,'Xét duyệt kết quả'), x3=('X','q',10,0,'Duyệt?'), q3=('M','q',11,0,'Ký biên bản xác nhận'),
    y2=('U','y',11,0,'Xem và xác nhận kết quả'), x4=('X','y',12,0,'Đồng ý?'), k8=('U','k',12,0,'Bấm Áp dụng để điều chỉnh tồn'), v2=('V','k',13,0,'*Cập nhật tồn, lưu lịch sử'), e=('E','k',14,0,'Tồn khớp thực tế'),
    n1=('N','k',11,1,'Sơ đồ gốc giao bước này cho bộ phận yêu cầu. BA đề xuất thủ kho làm (ISS-04).')),
  noi=[('s','y1'),('y1','q1','','BT'),('q1','x1'),('x1','e1','Không'),('x1','k1','Có','BT'),('k1','k2'),('k2','k3'),('k3','k4'),('k4','k5'),('k5','v1'),('v1','x2'),('x2','k6','Có','BT'),('k6','k7'),('x2','q2','Không','RB'),('k7','q2','','TB'),
    ('q2','x3'),('x3','k4','Không','BT'),('x3','q3','Có'),('q3','y2','','TB'),('y2','x4'),('x4','k8','Có','BT'),('x4','k1','Không','TT'),('k8','v2'),('v2','e'),('k8','n1')]),

 dict(ma='06-dieu-chuyen-kho', ten='6. Điều chuyển kho', be=[(PE, [('a', 'Quản lý kho nhận', 1), ('b', 'Quản lý kho xuất', 2), ('c', 'Nhân viên kho xuất', 1), ('d', 'Nhân viên kho nhận', 2)])],
  nut=dict(
    s=('S','a',0,0,'Kho thiếu hàng'), a1=('U','a',1,0,'Lập danh sách sản phẩm thiếu'), a2=('SD','a',2,0,'Gửi email yêu cầu chuyển hàng'), a3=('RC','a',4,0,'*Nhận báo hết hàng'), e1=('E','a',5,0,'Đã hủy, không chuyển'),
    b1=('C','b',2,0,'5. Kiểm kho'), x1=('X','b',3,0,'Còn hàng?'), b2=('U','b',4,0,'Hủy điều chuyển'), b3=('SD','b',4,1,'Gửi danh sách cho nhân viên kho'),
    c1=('U','c',4,0,'Tạo phiếu chuyển nội bộ'), d1=('D','c',3,0,'Phiếu điều chuyển'), c2=('M','c',5,0,'Lấy hàng và xuất kho'), c4=('M','c',9,0,'*Nhận lại và kiểm hàng'), e2=('E','c',10,0,'Hàng về kho xuất'),
    d2=('M','d',5,0,'Nhận và kiểm hàng'), x2=('X','d',6,0,'Hàng đạt?'), d3=('U','d',7,0,'Bấm Xác nhận trên phiếu'), v1=('V','d',8,0,'Trừ tồn kho xuất, cộng tồn kho nhận'), e3=('E','d',9,0,'Đã điều chuyển'), d4=('U','d',7,1,'Tạo phiếu trả hàng')),
  noi=[('s','a1'),('a1','a2'),('a2','b1','','BT'),('b1','x1'),('x1','b2','Hết'),('b2','a3','','TB'),('a3','e1'),('x1','b3','Còn','BL'),('b3','c1','','BT'),('c1','d1','','LR'),('c1','c2'),('c2','d2','','BT'),('d2','x2'),('x2','d3','Đạt'),('d3','v1'),('v1','e3'),('x2','d4','Không đạt','BL'),('d4','c4','','RB'),('c4','e2')]),

 dict(ma='07-cham-soc-khach-hang', ten='7. Chăm sóc khách hàng', be=[KH, (PE, [('c', 'Nhân viên chăm sóc khách hàng', 3), ('k', K, 1)])],
  nut=dict(
    s=('S','c',0,0,'Có khách cần chăm sóc'), c1=('U','c',1,0,'Tạo cơ hội: liên hệ, doanh thu dự kiến'), c2=('SD','c',2,0,'Gọi điện hoặc gửi email'), x1=('X','c',3,0,'Liên hệ được?'), c3=('SD','c',4,0,'Tư vấn và gửi báo giá'), i1=('IM','c',5,0,'Khách phản hồi'), x2=('X','c',6,0,'Đồng ý mua?'),
    c4=('SD','c',3,1,'Gửi thông tin sản phẩm mới'), i2=('IT','c',2,1,'*Đến hẹn liên hệ lại'), c5=('U','c',7,0,'Tạo đơn bán và hóa đơn'), c6=('SD','c',8,0,'Gửi thông tin đơn hàng'), i3=('IM','c',9,0,'Phản hồi thanh toán'), x3=('X','c',10,0,'Đã thanh toán?'),
    c7=('U','c',11,0,'Đánh dấu cơ hội thành công'), c8=('U','c',10,1,'Xem xét, xử lý'), x5=('X','c',11,1,'*Khách trả tiền?'), c9=('U','c',11,2,'*Hủy đơn, ghi lý do mất'), e2=('E','c',12,2,'Mất cơ hội'),
    k1=('C','k',12,0,'4. Xuất kho và giao hàng'), i4=('IM','c',13,0,'Phản hồi sau mua'), x4=('X','c',14,0,'Phản hồi thế nào?'), c10=('U','c',14,1,'Ghi nhận, đề xuất cải thiện'), e=('E','c',15,0,'Đã chăm sóc xong')),
  noi=[('s','c1'),('c1','c2'),('c2','@','Giới thiệu'),('c2','x1'),('x1','c3','Có'),('x1','c4','Không','BT'),('c4','i2','','LR'),('c4','@','','RB'),('i2','c2','','TB'),('c3','@','Báo giá'),('c3','i1'),('@','i1','Phản hồi'),('i1','x2'),('x2','c5','Có'),('x2','c4','Không','BB'),('c5','c6'),('c6','@','Đơn hàng'),('c6','i3'),('@','i3','Thanh toán'),('i3','x3'),
    ('x3','c7','Rồi'),('x3','c8','Chưa','BT'),('c8','x5'),('x5','c7','Có','TB'),('x5','c9','Không','BT'),('c9','e2'),('c7','k1','','RT'),('k1','i4','','RB'),('@','i4','Phản hồi'),('i4','x4'),('x4','e','Tích cực'),('x4','c10','Tiêu cực','BT'),('c10','e','','RB')]),

 dict(ma='08-cong-no-khach-hang', ten='8. Xử lý công nợ khách hàng', be=[KH, (PE, [('b', B, 1), ('t', T, 2)])],
  nut=dict(
    s=('S','b',0,0,'Khách chốt đơn'), b1=('U','b',1,0,'Lập đơn bán hàng'), b2=('U','b',2,0,'*Sửa đơn bán'), t1=('U','t',1,0,'Kiểm tra đơn hàng'), x1=('X','t',2,0,'*Đơn đúng?'), t2=('U','t',3,0,'Lập hóa đơn, chọn điều khoản trả'), t3=('U','t',4,0,'Bấm Confirm để ghi sổ'), t4=('SD','t',5,0,'In hoặc gửi hóa đơn'),
    g=('EG','t',6,0,''), i1=('IM','b',7,0,'Khách trả tiền'), b3=('U','b',8,0,'Xác nhận khách đã trả'), t5=('U','t',8,0,'Ghi nhận thanh toán: Pay, Validate'), x2=('X','t',9,0,'Trả đủ?'), i2=('IT','t',7,1,'Trễ hạn 1 ngày'), c9=('C','t',8,1,'9. Công nợ trễ hạn'), e1=('E','t',9,1,'Thu nợ ở quy trình 9'),
    t6=('SD','t',10,0,'Gửi hóa đơn xác nhận đã trả'), i3=('IT','t',11,0,'Cuối kỳ kế toán'), t7=('U','t',12,0,'Tổng kết công nợ theo kỳ'), e=('E','t',13,0,'Đã chốt công nợ'), n1=('N','t',4,1,'Nhập sai thì Reset to Draft, sửa rồi Confirm lại.')),
  noi=[('s','b1'),('b1','t1','','BT'),('t1','x1'),('x1','b2','Sai','TB'),('b2','t1'),('x1','t2','Đúng'),('t2','t3'),('t3','t4'),('t4','@','Hóa đơn'),('t4','g'),('g','i1','','TL'),('@','i1','Tiền'),('i1','b3'),('b3','t5','','BT'),('t5','x2'),('g','i2','','BL'),('i2','c9'),('c9','e1'),('x2','t6','Đủ'),('x2','g','Còn nợ'),('t6','@','Xác nhận đã trả'),('t6','i3'),('i3','t7'),('t7','e'),('t3','n1')]),

 dict(ma='09-cong-no-tre-han', ten='9. Xử lý công nợ trễ hạn', be=[KH, (PE, [('t', T, 2), ('b', B, 1)])],
  nut=dict(
    s=('ST','t',0,0,'Mỗi ngày làm việc'), t1=('U','t',1,0,'Lọc hóa đơn quá hạn chưa trả'), x0=('X','t',2,0,'Trễ từ 1 ngày?'), e0=('E','t',2,1,'Chưa cần nhắc'), t2=('SD','t',3,0,'Gửi email nhắc lần 1'), g1=('EG','t',4,0,''), i1=('IT','t',5,0,'Trễ 15 ngày'), t3=('SD','t',6,0,'Gửi email nhắc lần 2'), g2=('EG','t',7,0,''), i2=('IT','t',8,0,'Trễ hơn 30 ngày'), t4=('M','t',9,0,'Gọi điện nhắc nợ'), g3=('EG','t',10,0,'*'),
    i3=('IT','t',11,0,'*Trễ quá 45 ngày'), t5=('U','t',12,0,'*Chuyển quản lý, ngừng bán chịu'), e3=('E','t',13,0,'Quản lý xử lý'),
    r1=('IM','t',4,1,'Khách trả tiền'), r2=('IM','t',7,1,'Khách trả tiền'), r3=('IM','t',10,1,'Khách trả tiền'), b1=('U','b',10,0,'Xác nhận khách đã thanh toán'), t6=('U','t',11,1,'Ghi nhận thanh toán'), t7=('SD','t',12,1,'In hoặc gửi hóa đơn xác nhận'), t8=('U','t',13,1,'Cập nhật ghi sổ, công nợ'), t9=('U','t',14,1,'Tổng kết công nợ theo kỳ'), e=('E','t',15,1,'Đã thu nợ'),
    n1=('N','b',12,0,'Mốc 45 ngày và bước chuyển quản lý chờ chốt ở ISS-05.')),
  noi=[('s','t1'),('t1','x0'),('x0','t2','Có'),('x0','e0','Không','BT'),('t2','@','Nhắc lần 1'),('t2','g1'),('g1','i1'),('i1','t3'),('t3','@','Nhắc lần 2'),('t3','g2'),('g2','i2'),('i2','t4'),('t4','@','Cuộc gọi'),('t4','g3'),('g3','i3'),('i3','t5'),('t5','e3'),
    ('g1','r1','','BT'),('g2','r2','','BT'),('g3','r3','','BT'),('r1','b1','','RL'),('r2','b1','','RL'),('r3','b1','','RT'),('b1','t6','','RB'),('t6','t7'),('t7','@',''),('t7','t8'),('t8','t9'),('t9','e'),('t5','n1')]),

 dict(ma='10-cong-no-nha-cung-cap', ten='10. Xử lý công nợ nhà cung cấp', be=[NCC, (PE, [('t', T, 2), ('m', M, 1)])],
  nut=dict(
    s=('SM','t',0,0,'Có hóa đơn mua'), t1=('U','t',1,0,'Đối chiếu đơn mua, phiếu nhập, hóa đơn'), x1=('X','t',2,0,'*Ba chứng từ khớp?'), m1=('U','m',2,0,'*Làm việc với nhà cung cấp'), x2=('X','m',3,0,'*Xử lý thế nào?'), c12=('C','m',4,0,'*12. Hoàn tiền từ nhà cung cấp'), e1=('E','m',5,0,'Chờ hoàn tiền'),
    t2=('U','t',3,0,'Nhập hóa đơn, Confirm để ghi sổ'), d1=('D','t',3.7,1,'Phiếu công nợ'), i1=('IT','t',4,0,'*Đến hạn trả'), t3=('U','t',5,0,'Bấm Pay, tạo phiếu chi'), t4=('SD','t',6,0,'Chuyển tiền'), i2=('IM','t',7,0,'Xác nhận đã nhận tiền'), t5=('U','t',8,0,'Validate phiếu chi'), v1=('V','t',9,0,'Giảm công nợ, hóa đơn Đã thanh toán'),
    i3=('IT','t',10,0,'Cuối kỳ kế toán'), t6=('U','t',11,0,'Tổng kết công nợ theo kỳ'), e=('E','t',12,0,'Đã chốt công nợ')),
  noi=[('@','s','Hóa đơn'),('s','t1'),('t1','x1'),('x1','t2','Khớp'),('x1','m1','Lệch','BT'),('m1','x2'),('x2','t1','Sửa hóa đơn','TB'),('x2','c12','Hoàn tiền'),('c12','e1'),('t2','d1'),('t2','i1'),('i1','t3'),('t3','t4'),('t4','@','Tiền'),('t4','i2'),('@','i2','Xác nhận'),('i2','t5'),('t5','v1'),('v1','i3'),('i3','t6'),('t6','e')]),

 dict(ma='11-hoan-tien-khach-hang', ten='11. Hoàn tiền cho khách hàng', be=[KH, (PE, [('t', T, 2), ('k', K, 1)])],
  nut=dict(
    s=('SM','t',0,0,'Khách yêu cầu hoàn tiền'), t1=('U','t',1,0,'Đối chiếu, kiểm tra hóa đơn'), t0=('U','t',2,0,'Xác minh yêu cầu hoàn tiền'), x1=('X','t',3,0,'Hợp lệ?'), t2=('SD','t',3,1,'*Từ chối, nêu lý do'), e1=('E','t',2,1,'Không hoàn'),
    x2=('X','t',4,0,'*Khách có trả hàng?'), k1=('M','k',4,0,'*Nhận, kiểm hàng'), k2=('U','k',5,0,'*Nhập lại kho bằng phiếu trả'), t3=('U','t',5,0,'Bấm Credit Note, nhập lý do'), x3=('X','t',6,0,'Cần hóa đơn thay thế?'), t4=('U','t',7,0,'Bấm Reverse, chỉnh số lượng cần hoàn'), t5=('U','t',7,1,'Bấm Reverse and Create Invoice'),
    t6=('U','t',8,0,'Xác nhận hóa đơn hoàn tiền'), t7=('SD','t',9,0,'Trả tiền cho khách'), v1=('V','t',10,0,'Ghi nhận thanh toán hoàn tiền'), t8=('SD','t',11,0,'In hoặc gửi thông báo cho khách'), i1=('IT','t',12,0,'Cuối kỳ kế toán'), t9=('U','t',13,0,'Tổng kết công nợ theo kỳ'), e=('E','t',14,0,'Đã hoàn tiền'),
    n1=('N','k',7,0,'Báo cáo chưa nói hàng trả về kho thế nào (ISS-08).')),
  noi=[('@','s','Yêu cầu, lý do'),('s','t1'),('t1','t0'),('t0','x1'),('x1','x2','Có'),('x1','t2','Không','BT'),('t2','e1','','LR'),('t2','@','','RB'),('x2','t3','Không'),('x2','k1','Có','BT'),('k1','k2'),('k2','t3','','TB'),('t3','x3'),('x3','t4','Không'),('x3','t5','Có','BL'),('t5','t6','','RB'),('t4','t6'),('t6','t7'),('t7','@','Tiền'),('t7','v1'),('v1','t8'),('t8','@','Hóa đơn hoàn tiền'),('t8','i1'),('i1','t9'),('t9','e'),('k2','n1')]),

 dict(ma='12-hoan-tien-nha-cung-cap', ten='12. Nhận hoàn tiền từ nhà cung cấp', be=[('Nhà cung cấp', [('n', 'Nhà cung cấp', 2)]), (PE, [('t', T, 2)])],
  nut=dict(
    n1=('SM','n',2,0,'Có yêu cầu hoàn'), n2=('U','n',3,0,'Kiểm tra yêu cầu hoàn tiền'), n3=('SD','n',4,0,'Trả lời yêu cầu'), xn=('X','n',5,0,'Đồng ý?'), n4=('SD','n',7,0,'Chuyển tiền hoàn'), en=('E','n',8,0,'Đã hoàn'), en2=('E','n',6,1,'Từ chối'),
    s=('S','t',0,0,'Hàng hoặc hóa đơn mua có vấn đề'), t1=('U','t',1,0,'Kiểm tra hóa đơn, đơn mua, hàng'), t2=('SD','t',2,0,'Gửi yêu cầu hoàn kèm lý do'), i1=('IM','t',4,0,'Nhà cung cấp trả lời'), x1=('X','t',5,0,'Đồng ý hoàn?'), t3=('U','t',5,1,'*Lưu lý do từ chối'), e1=('E','t',6,1,'Không được hoàn'),
    t4=('U','t',6,0,'Tạo Credit Note từ hóa đơn mua'), i2=('IM','t',7,0,'Nhận được tiền'), t5=('U','t',8,0,'Xác nhận đã hoàn tiền'), v1=('V','t',9,0,'Ghi nhận thanh toán, giảm công nợ'), i3=('IT','t',10,0,'Cuối kỳ kế toán'), t6=('U','t',11,0,'Tổng kết công nợ theo kỳ'), e=('E','t',12,0,'Đã nhận hoàn tiền')),
  noi=[('n1','n2'),('n2','n3'),('n3','xn'),('xn','n4','Có'),('xn','en2','Không','BL'),('n4','en'),('s','t1'),('t1','t2'),('t2','n1','Yêu cầu hoàn'),('t2','i1'),('n3','i1','Trả lời'),('i1','x1'),('x1','t4','Có'),('x1','t3','Không','BT'),('t3','e1'),('t4','i2'),('n4','i2','Tiền'),('i2','t5'),('t5','v1'),('v1','i3'),('i3','t6'),('t6','e')]),
]
