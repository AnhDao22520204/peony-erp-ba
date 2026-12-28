"""Đọc tài liệu Markdown thành dữ liệu cho các công cụ khác. Không chạy riêng."""
import re
from pathlib import Path
GOC = Path(__file__).resolve().parent.parent
doc = lambda p: (GOC / p).read_text(encoding='utf-8')
o = lambda l: [x.strip() for x in l.strip().strip('|').split('|')]
sach = lambda s: re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s).replace('**', '').replace('`', '').replace('*', '')


def ma(s, dau):
    """Các mã trong một chuỗi, hiểu cả khoảng: FR-SAL-01 → 09, 12."""
    ra = []
    for m in re.finditer(rf'({dau}-(?:[A-Z]+-)?)(\d\d)((?:\s*(?:→|,)\s*(?:{dau}-(?:[A-Z]+-)?)?\d\d(?!\d))*)', s):
        p, truoc = m[1], int(m[2]); ra.append(p + m[2])
        for nối, p2, n in re.findall(rf'(→|,)\s*({dau}-(?:[A-Z]+-)?)?(\d\d)', m[3]):
            p = p2 or p; n = int(n)
            ra += [f'{p}{i:02}' for i in (range(truoc + 1, n + 1) if nối == '→' else [n])]; truoc = n
    return list(dict.fromkeys(ra))


def fr():
    ra = {}
    for k in re.split(r'^### ', doc('docs/chi-tiet/02-yeu-cau-chuc-nang.md'), flags=re.M)[1:]:
        m = re.match(r'(FR-[A-Z]+-\d\d) · (.*) \((Must|Should)\)', k)
        g = lambda t: (re.search(rf'\*\*{t}:\*\* (.*)', k) or ['', ''])[1]
        tc = re.findall(r'^  - (.*)$', k, re.M)
        ra[m[1]] = dict(ten=m[2], uu=m[3], nguoi=g('Người dùng'), scr=ma(g('Màn hình'), 'SCR'), br=ma(g('Quy tắc'), 'BR'), nguon=g('Nguồn'), tc=tc, uc=[], tc_uat=[])
    for m in re.finditer(r'^\| (UC-\d\d) \|.*\| ([^|]*) \|$', doc('docs/chi-tiet/04-ca-su-dung.md'), re.M):
        for f in ma(m[2], 'FR'): ra[f]['uc'].append(m[1])
    for c in uat():
        for f in c['fr']: ra[f]['tc_uat'].append(c['ma'])
    return ra


def us():
    return re.findall(r'^> \*\*(US-\d\d)\.\*\* (.*)$', doc('docs/chi-tiet/02-yeu-cau-chuc-nang.md'), re.M)


def bang(p, dau):
    return [o(l) for l in doc(p).split('\n') if re.match(rf'\| {dau}-\d\d \|', l)]


def uat():
    ra = []
    for p in sorted((GOC / 'docs/kiem-thu/uat').glob('*.md')):
        for k in re.split(r'^## ', p.read_text(encoding='utf-8'), flags=re.M)[1:]:
            m = re.match(r'(TC-[A-Z]+-\d\d) · (.*)', k)
            ra.append(dict(ma=m[1], ten=m[2], file=p.name, fr=ma(re.search(r'Kiểm tra:\*\* (.*)', k)[1], 'FR'),
                           chuan=re.search(r'Chuẩn bị:\*\* (.*)', k)[1], buoc=[o(l) for l in k.split('\n') if re.match(r'\| \d+ \|', l)]))
    return ra
