"""Dựng docs/chi-tiet/09-ma-tran-truy-vet.md và artifacts/BA_Traceability.xlsx từ các chương.

Chạy: python -X utf8 tools/build_ma_tran.py
"""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
import tai_lieu as t

FR, BR, UC, SCR = t.fr(), t.bang('docs/chi-tiet/03-quy-tac-nghiep-vu.md', 'BR'), t.bang('docs/chi-tiet/04-ca-su-dung.md', 'UC'), t.bang('docs/chi-tiet/06-man-hinh.md', 'SCR')
MT, NFR, ISS, UAT = t.bang('docs/chi-tiet/01-gioi-thieu-va-pham-vi.md', 'MT'), t.bang('docs/chi-tiet/08-yeu-cau-phi-chuc-nang.md', 'NFR'), t.bang('issues/van-de-mo.md', 'ISS'), t.uat()
j = lambda v: ', '.join(v) or '–'
dung = {b for f in FR.values() for b in f['br']}; man = {s for f in FR.values() for s in f['scr']}
must = [k for k, f in FR.items() if f['uu'] == 'Must']
thieu = lambda ds, co: j([x for x in ds if x not in co])

r = ['[← Về mục lục](../../README.md)', '', '# 9. Ma trận truy vết', '',
     'Bảng này nối mỗi yêu cầu với ca sử dụng, màn hình, quy tắc và kịch bản kiểm thử. File được dựng tự động bằng `tools/build_ma_tran.py`, đừng sửa tay. Bản Excel để lọc: [BA_Traceability.xlsx](../../artifacts/BA_Traceability.xlsx).', '',
     '## 9.1 Kiểm tra độ phủ', '', '| Kiểm tra | Kết quả | Còn thiếu |', '|---|---:|---|',
     f'| Yêu cầu có ca sử dụng | {sum(bool(f["uc"]) for f in FR.values())}/{len(FR)} | {j([k for k, f in FR.items() if not f["uc"]])} |',
     f'| Yêu cầu có kịch bản kiểm thử | {sum(bool(f["tc_uat"]) for f in FR.values())}/{len(FR)} | {j([k for k, f in FR.items() if not f["tc_uat"]])} |',
     f'| Yêu cầu Must có kịch bản kiểm thử | {sum(bool(FR[k]["tc_uat"]) for k in must)}/{len(must)} | {j([k for k in must if not FR[k]["tc_uat"]])} |',
     f'| Quy tắc được yêu cầu nhắc tới | {sum(b[0] in dung for b in BR)}/{len(BR)} | {thieu([b[0] for b in BR], dung)} |',
     f'| Màn hình được yêu cầu nhắc tới | {sum(s[0] in man for s in SCR)}/{len(SCR)} | {thieu([s[0] for s in SCR], man)} |', '',
     'Có kịch bản nghĩa là đã viết cách kiểm, **chưa có nghĩa là đã chạy và đạt**. Xem [trạng thái kiểm thử](../kiem-thu/README.md).', '',
     '## 9.2 Yêu cầu chức năng', '', '| Yêu cầu | Tên | Ưu tiên | Ca sử dụng | Màn hình | Quy tắc | Kiểm thử |', '|---|---|---|---|---|---|---|']
r += [f'| {k} | {f["ten"]} | {f["uu"]} | {j(f["uc"])} | {j(f["scr"])} | {j(f["br"])} | {j(f["tc_uat"])} |' for k, f in FR.items()]
r += ['', '## 9.3 Quy tắc nghiệp vụ', '', '| Quy tắc | Dùng trong yêu cầu |', '|---|---|'] + [f'| {b[0]} | {j([k for k, f in FR.items() if b[0] in f["br"]])} |' for b in BR]
(t.GOC / 'docs/chi-tiet/09-ma-tran-truy-vet.md').write_text('\n'.join(r) + '\n', encoding='utf-8', newline='\n')

wb = Workbook(); wb.remove(wb.active); vien = Border(*[Side(style='thin', color='D0D5DD')] * 4)
def trang(ten, cot, dong, rong):
    w = wb.create_sheet(ten); w.append(cot)
    for d in dong: w.append([t.sach(x) if isinstance(x, str) else x for x in d])
    for h in w.iter_rows():
        for c in h:
            c.border = vien; c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(name='Arial', size=10)
    for c in w[1]: c.font = Font(name='Arial', size=10, bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='3B5B92')
    for i, x in enumerate(rong, 1): w.column_dimensions[get_column_letter(i)].width = x
    w.freeze_panes = 'B2'; w.auto_filter.ref = w.dimensions
    return w
trang('Mục lục', ['Trang', 'Nội dung', 'Số dòng'], [
    ['Mục tiêu', 'Mục tiêu của dự án', len(MT)], ['Yêu cầu chức năng', 'Yêu cầu và tiêu chí chấp nhận', len(FR)], ['Quy tắc', 'Quy tắc nghiệp vụ', len(BR)], ['User story', 'Mỗi nhóm quy trình một câu chuyện', len(t.us())],
    ['Ca sử dụng', 'Các việc trọn vẹn', len(UC)], ['Phi chức năng', 'Đề xuất của BA, chưa duyệt', len(NFR)], ['UAT', 'Từng bước kiểm thử, chưa chạy', sum(len(c['buoc']) for c in UAT)], ['Ma trận', 'Nối yêu cầu với phần còn lại', len(FR)], ['Điểm cần chốt', 'Câu hỏi còn mở', len(ISS)]], [24, 44, 10])
trang('Mục tiêu', ['Mã', 'Mục tiêu', 'Nhóm yêu cầu đáp ứng'], MT, [10, 70, 40])
trang('Yêu cầu chức năng', ['Mã', 'Tên', 'Ưu tiên', 'Người dùng', 'Tiêu chí chấp nhận', 'Nguồn'], [[k, f['ten'], f['uu'], f['nguoi'], '\n'.join(f['tc']), f['nguon']] for k, f in FR.items()], [13, 34, 10, 26, 90, 24])
trang('Quy tắc', ['Mã', 'Quy tắc', 'Áp dụng cho', 'Nguồn'], BR, [9, 90, 26, 24])
trang('User story', ['Mã', 'Nội dung'], t.us(), [9, 110])
trang('Ca sử dụng', ['Mã', 'Tên', 'Người thực hiện chính', 'Yêu cầu'], UC, [9, 44, 28, 34])
trang('Phi chức năng', ['Mã', 'Nhóm', 'Yêu cầu', 'Cách kiểm tra'], NFR, [9, 16, 70, 50])
trang('UAT', ['Mã', 'Kịch bản', 'Yêu cầu', 'Chuẩn bị', 'Bước', 'Thao tác', 'Kết quả mong đợi', 'Kết quả thực tế', 'Trạng thái'], [[c['ma'], c['ten'], j(c['fr']), c['chuan'], int(b[0]), b[1], b[2], '', 'Chưa chạy'] for c in UAT for b in c['buoc']], [12, 32, 26, 32, 7, 50, 50, 24, 12])
trang('Ma trận', ['Yêu cầu', 'Tên', 'Ưu tiên', 'Ca sử dụng', 'Màn hình', 'Quy tắc', 'Kiểm thử'], [[k, f['ten'], f['uu'], j(f['uc']), j(f['scr']), j(f['br']), j(f['tc_uat'])] for k, f in FR.items()], [13, 36, 10, 14, 24, 26, 34])
trang('Điểm cần chốt', ['Mã', 'Vấn đề', 'Ảnh hưởng tới', 'Đề xuất hiện tại', 'Người chốt', 'Trạng thái'], ISS, [9, 50, 28, 60, 22, 11])
wb.save(t.GOC / 'artifacts/BA_Traceability.xlsx')
print('\n'.join(r[6:16])); print(len(UAT), 'kịch bản')
