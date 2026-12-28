"""Kiểm link, mục (anchor), ảnh và mã trong mọi file Markdown.

Chạy: python -X utf8 tools/check_docs.py
"""
import re, sys
from urllib.parse import unquote
import tai_lieu as t


def neo(p):
    s = re.sub(r'```.*?```', '', p.read_text(encoding='utf-8'), flags=re.S); ra = set(re.findall(r'<a id="([^"]+)"', s)); dem = {}
    for h in re.findall(r'^#{1,6} (.*)$', s, re.M):
        k = re.sub(r'[^\w\s-]', '', t.sach(h).lower().strip()).replace(' ', '-'); n = dem.get(k, 0); dem[k] = n + 1
        ra.add(k if not n else f'{k}-{n}')
    return ra


F = t.fr()
co = set(F) | {c['ma'] for c in t.uat()} | {u[0] for u in t.us()}
for p, d in (('docs/chi-tiet/01-gioi-thieu-va-pham-vi.md', 'MT'), ('docs/chi-tiet/03-quy-tac-nghiep-vu.md', 'BR'), ('docs/chi-tiet/04-ca-su-dung.md', 'UC'), ('docs/chi-tiet/06-man-hinh.md', 'SCR'),
             ('docs/chi-tiet/07-bao-cao-va-thong-bao.md', 'RP'), ('docs/chi-tiet/07-bao-cao-va-thong-bao.md', 'NT'), ('docs/chi-tiet/08-yeu-cau-phi-chuc-nang.md', 'NFR'), ('issues/van-de-mo.md', 'ISS')):
    co |= {x[0] for x in t.bang(p, d)}
loi, link, anh = [], 0, set()
for p in sorted(t.GOC.rglob('*.md')):
    if '.git' in p.parts: continue
    s = re.sub(r'```.*?```', '', p.read_text(encoding='utf-8'), flags=re.S); ten = p.relative_to(t.GOC).as_posix()
    for u in re.findall(r'\]\(([^)\s]+)\)', s) + re.findall(r'(?:src|href)="([^"]+)"', s):
        if re.match(r'https?:|mailto:', u): continue
        link += 1; f, _, a = unquote(u).partition('#'); q = (p.parent / f).resolve() if f else p
        if not q.exists(): loi.append(f'{ten}: không có {u}')
        elif a and q.suffix == '.md' and a not in neo(q): loi.append(f'{ten}: không có mục {u}')
        if q.suffix == '.png': anh.add(q)
    for m in set(re.findall(r'\b(?:FR|TC)-[A-Z]+-\d\d\b|\b(?:BR|UC|SCR|ISS|NFR|MT|US|RP|NT)-\d\d\b', s)):
        if m not in co: loi.append(f'{ten}: mã {m} không tồn tại')
for q in (t.GOC / 'assets').rglob('*.png'):
    if q not in anh: loi.append(f'ảnh chưa dùng: {q.name}')
print('\n'.join(loi) or 'Không có lỗi.'); print(f'{link} link, {len(anh)} ảnh, {len(co)} mã')
sys.exit(bool(loi))
