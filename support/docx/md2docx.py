"""장별 md를 보고서 양식(docx)에 채워 넣는다.

사용:
  python3 support/docx/md2docx.py --chapters 1 [--chapters 2 ...] [--out report/<파일>.docx]

동작
  1) 양식을 복사해 연다. 지정한 장(Heading 1)만 바꾸고 나머지 장은 양식 그대로 둔다.
  2) 장 안의 절(Heading 2/3) 번호를 양식 순서로 매기고, md 제목의 번호(예: 1.2, 2.1.1)와 맞춘다.
     - 절 제목은 md 제목으로 바꾼다(번호는 양식의 자동 번호를 쓴다).
     - 절 아래 양식 내용(<작성 방법>, 예시 표, 빈 줄)은 모두 지우고 md 내용을 넣는다.
     - Heading 1 제목의 "(2페이지 이내)" 같은 분량 안내는 지운다.
  3) md 변환 범위: 문단, 글머리표(-, 들여쓰기 1단계), **굵게**, 표(<br> 줄바꿈), 그림(![캡션](경로)),
     번호 없는 소제목(### 제목) → 굵은 문단. <details> 블록과 "**그림 ...**" 캡션 줄은 건너뛴다.
  4) 표지의 <시스템 명>을 바꾸고, 열 때 목차가 갱신되도록 updateFields를 켠다.
  5) 목차 항목을 본문 제목으로 다시 만든다(쪽 번호는 Word에서 열 때 채워진다).
  6) 문서 속성(제목·작성자·마지막 수정한 사람)을 보고서 값으로 둔다.
"""
import argparse
import copy
import glob
import os
import re
import sys

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Emu, Pt
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TEMPLATE = os.path.join(ROOT, 'study-docs', 'not-markdown', '2026 AA 인증과제-보고서-양식-v4.2.docx')
SYSTEM_NAME = '공공 자전거 대여 시스템'
AUTHOR = '이현철'
REVISIONS = [('2026-11-30', 'Interim Report 작성'), ('2026-12-13', 'Final Report 작성')]
CHAPTER_DIRS = {
    1: '01-Project_Overview',
    2: '02-System_Overview',
    3: '03-Architectural_Drivers',
    4: '04-Architecture_Design_Decision',
    5: '05-Architectural_Design_Description',
    6: '06-Epilogue',
}
HEAD_RE = re.compile(r'^(#{1,4})\s+(?:(\d+(?:\.\d+)*)\.?\s+)?(.*)$')


# ---------- md 읽기 ----------

def read_chapter_md(ch):
    """장 폴더의 md를 절 번호 순으로 읽어 {절번호: [줄...]}로 나눈다. 장 제목(번호 1단계)은 따로 돌려준다."""
    d = os.path.join(ROOT, CHAPTER_DIRS[ch])
    files = sorted(glob.glob(os.path.join(d, '*.md')),
                   key=lambda p: [int(x) for x in re.findall(r'\d+', os.path.basename(p).split('-')[0])])
    sections, order, title, cur = {}, [], None, None
    for f in files:
        base = os.path.dirname(f)
        in_details = False
        for line in open(f, encoding='utf-8').read().split('\n'):
            if line.strip().startswith('<details'):
                in_details = True
            if in_details:
                if line.strip().startswith('</details'):
                    in_details = False
                continue
            m = HEAD_RE.match(line)
            if m and m.group(2):
                num = m.group(2)
                if '.' not in num:
                    # 장 제목 바로 아래 글(4장 머리말, 6장 본문)도 장 제목 뒤에 옮긴다
                    title = m.group(3).strip()
                    cur = num
                    if cur not in sections:
                        sections[cur] = {'title': title, 'lines': [], 'base': base}
                        order.append(cur)
                    continue
                cur = num
                sections[cur] = {'title': m.group(3).strip(), 'lines': [], 'base': base}
                order.append(cur)
                continue
            if cur:
                sections[cur]['lines'].append(line)
    return title, sections, order


# ---------- docx 조작 도우미 ----------

def set_text(p, text):
    """문단 서식(첫 run)을 살려 글자만 바꾼다."""
    runs = p.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r._r.getparent().remove(r._r)
    else:
        p.add_run(text)


LINK_RE = re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)')


def add_hyperlink(p, text, url):
    """문단에 하이퍼링크(파란 밑줄)를 넣는다."""
    rid = p.part.relate_to(url, docx.opc.constants.RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    h = OxmlElement('w:hyperlink')
    h.set(qn('r:id'), rid)
    r = OxmlElement('w:r')
    rpr = OxmlElement('w:rPr')
    c = OxmlElement('w:color')
    c.set(qn('w:val'), '0563C1')
    u = OxmlElement('w:u')
    u.set(qn('w:val'), 'single')
    rpr.append(c)
    rpr.append(u)
    r.append(rpr)
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    h.append(r)
    p._p.append(h)


def add_inline(p, text, bold=False):
    """**굵게**와 [글자](링크)를 run으로 나눠 넣는다."""
    pos = 0
    for m in list(LINK_RE.finditer(text)) + [None]:
        chunk = text[pos:m.start()] if m else text[pos:]
        for k, part in enumerate(re.split(r'\*\*', chunk)):
            if not part:
                continue
            r = p.add_run(part)
            if bold or k % 2 == 1:
                r.bold = True
        if m:
            add_hyperlink(p, m.group(1), m.group(2))
            pos = m.end()


def new_par(doc, anchor, style=None):
    """anchor 요소 뒤에 새 문단을 만들고 돌려준다."""
    p = OxmlElement('w:p')
    anchor.addnext(p)
    par = Paragraph(p, doc._body)
    if style:
        par.style = doc.styles[style]
    return par


def set_cell_text(doc, cell, text, bold=False, center=False):
    for extra in cell.paragraphs[1:]:  # 병합 셀에 남은 문단 정리
        extra._p.getparent().remove(extra._p)
    cell.paragraphs[0].text = ''
    parts = [t for t in re.split(r'<br\s*/?>', text)]
    for k, t in enumerate(parts):
        p = cell.paragraphs[0] if k == 0 else cell.add_paragraph()
        bullet = t.strip().startswith('- ')
        add_inline(p, ('• ' + t.strip()[2:]) if bullet else t.strip(), bold=bold)
        pf = p.paragraph_format
        pf.space_before = pf.space_after = Pt(0)
        pf.line_spacing = 1.1  # 표 안은 촘촘하게
        snap = OxmlElement('w:snapToGrid')  # 양식의 문서 격자(줄 간격 18pt)에 맞추지 않는다
        snap.set(qn('w:val'), '0')
        p._p.get_or_add_pPr().append(snap)
        for r in p.runs:
            r.font.size = Pt(TABLE_FONT_PT)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT


TABLE_FONT_PT = 9  # 표 글자 크기
PAGE_BREAK_SECTIONS = {'3.2'}  # 새 쪽에서 시작할 절 번호(장 제목과 UC·QA 명세 외)
LEGEND_FONT_PT = 8  # 그림 범례 글자 크기
BULLET_NUM_ID = '7'  # 양식 본문에 정의된 글머리표 번호(●, ■)


def set_bullet(p, ilvl):
    pPr = p._p.get_or_add_pPr()
    numPr = OxmlElement('w:numPr')
    lv = OxmlElement('w:ilvl')
    lv.set(qn('w:val'), str(ilvl))
    nid = OxmlElement('w:numId')
    nid.set(qn('w:val'), BULLET_NUM_ID)
    numPr.append(lv)
    numPr.append(nid)
    pPr.append(numPr)


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def build_table(doc, anchor, rows, text_width):
    """md 표를 양식 표 서식(테두리, 셀 위아래 여백)으로 만든다. 첫 열이 같은 값으로 이어지면 세로 병합한다."""
    header, body = rows[0], rows[1:]
    ncol = len(header)
    t = doc.add_table(rows=1 + len(body), cols=ncol)
    t.style = doc.styles['Table Grid']
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = t._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for side in ('top', 'bottom'):
        e = OxmlElement(f'w:{side}')
        e.set(qn('w:w'), '57')
        e.set(qn('w:type'), 'dxa')
        mar.append(e)
    tblPr.append(mar)
    # 열 너비: 각 열에 최소 너비(짧은 글자는 한 줄에 들어가게)를 주고, 남는 너비는 긴 열에 글자 양 비례로 나눈다
    def vis(t):  # 화면 폭 단위: 한글 2, 그 외 1
        return sum(2 if ord(ch) > 0x2E80 else 1 for ch in t)

    def cells(c, body_only=True):
        src = rows[1:] if body_only and len(rows) > 1 else rows
        return [re.sub(r'\*\*', '', r[c] if c < len(r) else '') for r in src]

    lens = [max(len(x) for x in cells(c, False)) for c in range(ncol)]
    twip = 635
    mins, weights = [], []
    for c in range(ncol):
        parts = [seg for x in cells(c) for seg in re.split(r'<br\s*/?>', x)]
        longest = max(vis(seg.strip()) for seg in parts)
        head_word = max(vis(w) for w in header[c].split()) if header[c].split() else 1
        need = max(min(longest, 12), head_word)  # 본문은 12단위(한글 6자)까지 한 줄, 머리글은 가장 긴 단어만
        mins.append((need * 90 + 340) * twip)
        total = sum(vis(x) for x in cells(c)) / max(len(rows) - 1, 1)
        weights.append(total ** 0.8 if longest > 12 else 0)
    extra = max(text_width - sum(mins), 0)
    wsum = sum(weights) or 1
    widths = [int(mins[c] + extra * weights[c] / wsum) for c in range(ncol)]
    if not any(weights):
        widths = [int(text_width * m / sum(mins)) for m in mins]
    scale = text_width / sum(widths)
    widths = [int(x * scale) for x in widths]
    # 고정 레이아웃 + tblGrid 너비(LibreOffice·Word 모두 반영되도록)
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    tblPr.append(layout)
    tblW = tblPr.find(qn('w:tblW'))
    if tblW is None:
        tblW = OxmlElement('w:tblW')
        tblPr.append(tblW)
    tblW.set(qn('w:w'), str(int(text_width / 635)))
    tblW.set(qn('w:type'), 'dxa')
    for gc, wd in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), widths):
        gc.set(qn('w:w'), str(int(wd / 635)))
    for c in range(ncol):
        for r in t.rows:
            r.cells[c].width = Emu(widths[c])
    for c, h in enumerate(header):
        set_cell_text(doc, t.rows[0].cells[c], h, bold=True, center=True)
        shade(t.rows[0].cells[c], 'D9D9D9')
    short = [lens[c] <= 6 for c in range(ncol)]  # 짧은 열(ID, I 등)은 가운데 정렬
    for i, r in enumerate(body):
        for c in range(ncol):
            set_cell_text(doc, t.rows[i + 1].cells[c], r[c] if c < len(r) else '', center=short[c])
    # 첫 열 세로 병합
    if header[0].strip() == 'Stakeholder' and ncol > 2:
        i = 0
        while i < len(body):
            j = i
            while j + 1 < len(body) and body[j + 1][0] == body[i][0]:
                j += 1
            if j > i:
                top = t.rows[i + 1].cells[0]
                merged = top.merge(t.rows[j + 1].cells[0])
                set_cell_text(doc, merged, body[i][0], center=True)
            i = j + 1
    anchor.addnext(t._tbl)
    return t._tbl


MAX_PIC_H = 0  # main에서 정한다(그림 높이 상한, EMU)


def add_picture(doc, anchor, path, caption, text_width):
    p = new_par(doc, anchor)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Emu(text_width))
    cap = new_par(doc, p._p, 'Caption')
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.add_run(caption)
    for q in (p, cap):  # 그림·캡션·범례가 붙어 보이도록 위아래 간격과 문서 격자 맞춤을 없앤다
        q.paragraph_format.space_before = q.paragraph_format.space_after = Pt(0)
        snap = OxmlElement('w:snapToGrid')
        snap.set(qn('w:val'), '0')
        q._p.get_or_add_pPr().append(snap)
    return cap._p


def parse_row(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def render(doc, anchor, lines, base, text_width):
    """md 줄들을 anchor 뒤에 차례로 넣는다. 마지막으로 넣은 요소를 돌려준다."""
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s or re.match(r'^\*\*그림 .*\*\*$', s):
            i += 1
            continue
        if s.startswith('|'):
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                if not re.match(r'^\|\s*:?-{2,}', lines[i].strip()):
                    rows.append(parse_row(lines[i]))
                i += 1
            anchor = build_table(doc, anchor, rows, text_width)
            gap = new_par(doc, anchor)  # 표 뒤 작은 간격(문서 격자에 맞추지 않는 4pt 빈 줄)
            snap = OxmlElement('w:snapToGrid')
            snap.set(qn('w:val'), '0')
            gap._p.get_or_add_pPr().append(snap)
            gap.paragraph_format.space_before = gap.paragraph_format.space_after = Pt(0)
            gap.add_run('').font.size = Pt(4)
            gap._p.set('gap', '1')  # 표 뒤 간격 표시(저장 전에 지운다)
            anchor = gap._p
            continue
        m = re.match(r'^!\[(.*?)\]\((.*?)\)(\{(width|scale|fit)=(\d+)%\})?', s)
        if m:
            path = os.path.join(base, m.group(2))
            # md의 {width|scale=..%}는 무시한다({fit=..%}만 따른다: 맞춘 크기 대비 비율). 그림은 본문 폭에 꽉 채우고,
            # 높이가 MAX_PIC_H(본문 높이의 80%)를 넘으면 높이에 맞춰 줄인다(캡션·범례가 같은 쪽에 남도록)
            from docx.image.image import Image as _Img
            img = _Img.from_file(path)
            w = text_width
            if MAX_PIC_H and text_width * img.px_height / img.px_width > MAX_PIC_H:
                w = int(MAX_PIC_H * img.px_width / img.px_height)
            if m.group(4) == 'fit':
                w = int(w * int(m.group(5)) / 100)
            anchor = add_picture(doc, anchor, path, m.group(1), w)
            i += 1
            continue
        m = HEAD_RE.match(s)
        if m and not m.group(2):  # 번호 없는 소제목 → 굵은 문단
            p = new_par(doc, anchor)
            add_inline(p, m.group(3), bold=True)
            anchor = p._p
            i += 1
            continue
        m = re.match(r'^(\s*)-\s+(.*)$', line)
        if m:
            level = 2 if len(m.group(1)) >= 2 else 1
            p = new_par(doc, anchor)
            set_bullet(p, level - 1)
            add_inline(p, m.group(2))
            anchor = p._p
            i += 1
            continue
        p = new_par(doc, anchor)
        add_inline(p, s)
        if s.startswith('**범례**'):  # 범례: 작은 글씨, 가운데, 문서 격자에 맞추지 않음
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pf = p.paragraph_format
            pf.space_before = pf.space_after = Pt(0)
            pf.line_spacing = 1.0
            snap = OxmlElement('w:snapToGrid')
            snap.set(qn('w:val'), '0')
            p._p.get_or_add_pPr().append(snap)
            for r in p.runs:
                r.font.size = Pt(LEGEND_FONT_PT)
        anchor = p._p
        i += 1
    return anchor


# ---------- 양식 구조 ----------

def heading_level(p):
    name = p.style.name if p.style is not None else ''
    m = re.match(r'Heading (\d)', name)
    return int(m.group(1)) if m else 0


def body_items(doc):
    for el in doc.element.body.iterchildren():
        if el.tag == qn('w:p'):
            yield el, Paragraph(el, doc._body)
        else:
            yield el, None


def number_headings(doc):
    """양식 제목에 번호를 매겨 [(번호, 단계, 요소)] 목록을 만든다(Heading 1~3)."""
    cnt = [0, 0, 0]
    out = []
    for el, p in body_items(doc):
        if p is None:
            continue
        lv = heading_level(p)
        if 1 <= lv <= 3:
            cnt[lv - 1] += 1
            for k in range(lv, 3):
                cnt[k] = 0
            out.append(('.'.join(str(c) for c in cnt[:lv]), lv, el))
    return out


def clear_between(start, stop):
    """start 다음부터 stop 앞까지의 형제 요소를 지운다(섹션 나눔 문단은 남긴다)."""
    el = start.getnext()
    while el is not None and el is not stop:
        nxt = el.getnext()
        if el.tag == qn('w:sectPr') or el.find('.//' + qn('w:sectPr')) is not None:
            el = nxt
            continue
        el.getparent().remove(el)
        el = nxt


def fill_chapter(doc, ch, text_width):
    title, sections, order = read_chapter_md(ch)
    heads = number_headings(doc)
    h1 = [h for h in heads if h[0] == str(ch)]
    if not h1:
        sys.exit(f'양식에서 {ch}장을 찾지 못했다')
    # 장 제목: 분량 안내 제거, md 제목 반영
    p1 = Paragraph(h1[0][2], doc._body)
    set_text(p1, title or re.sub(r'\s*\(.*?\)\s*$', '', p1.text))
    chapter_heads = [h for h in heads if h[0] == str(ch) or h[0].startswith(f'{ch}.')]
    nxt_h1 = next((h[2] for h in heads if h[1] == 1 and h[0] == str(ch + 1)), None)
    missing = [s for s in order if s not in {h[0] for h in chapter_heads}]
    # 양식에 없는 하위 절(예: 4.2.1)은 같은 단계의 양식 제목을 복사해 부모 절 끝에 새로 만든다
    made = []
    for num in missing:
        parent = num.rsplit('.', 1)[0]
        lv = num.count('.') + 1
        par = next((h for h in heads if h[0] == parent), None)
        proto = next((h for h in heads if h[1] == lv), None)
        if par is None or proto is None:
            continue
        k = heads.index(par)
        stop = next((h[2] for h in heads[k + 1:] if h[1] <= par[1]), nxt_h1)
        new = copy.deepcopy(proto[2])
        for c in list(new):
            if c.tag != qn('w:pPr'):
                new.remove(c)
        if stop is not None:
            stop.addprevious(new)
        else:
            heads[-1][2].getparent().append(new)
        set_text(Paragraph(new, doc._body), num)
        made.append(num)
    if made:
        heads = number_headings(doc)
        chapter_heads = [h for h in heads if h[0] == str(ch) or h[0].startswith(f'{ch}.')]
        nxt_h1 = next((h[2] for h in heads if h[1] == 1 and h[0] == str(ch + 1)), None)
    missing = [s for s in order if s not in {h[0] for h in chapter_heads}]
    if missing:
        print('경고: 양식에 없는 절 번호', missing)
    for k, (num, lv, el) in enumerate(chapter_heads):
        stop = chapter_heads[k + 1][2] if k + 1 < len(chapter_heads) else nxt_h1
        clear_between(el, stop)
        if num in sections:
            sec = sections[num]
            hp = Paragraph(el, doc._body)
            set_text(hp, sec['title'])
            if re.match(r'^(UC|QA)-\d+', sec['title']) or num in PAGE_BREAK_SECTIONS:  # UC 명세·QA 시나리오·지정 절은 새 쪽에서 시작
                hp.paragraph_format.page_break_before = True
            last = render(doc, el, sec['lines'], sec['base'], text_width)
            if last is not el and last.get('gap') == '1':  # 절 끝 표 뒤 간격은 지운다(넘쳐서 빈 쪽이 생기지 않게)
                last.getparent().remove(last)
    # 다음 장은 새 쪽에서 시작(쪽 나눔 문단 대신 '앞에서 쪽 나눔' 속성: 앞 쪽이 꽉 차도 빈 쪽이 생기지 않는다)
    if nxt_h1 is not None:
        Paragraph(nxt_h1, doc._body).paragraph_format.page_break_before = True


def update_cover(doc):
    for p in doc.paragraphs[:20]:
        if '<시스템 명>' in p.text:
            set_text(p, p.text.replace('<시스템 명>', SYSTEM_NAME))
        elif p.text.strip() == '작성자:':
            set_text(p, f'작성자: {AUTHOR}')
    # Revision History 표(문서의 첫 표): Version, Date, Summary
    rev = doc.tables[0]
    if [c.text.strip() for c in rev.rows[0].cells][:3] == ['Version', 'Date', 'Summary']:
        for row, (date, summary) in zip(rev.rows[1:], REVISIONS):
            for cell, text in zip(row.cells[1:3], (date, summary)):
                set_text(cell.paragraphs[0], text)


def set_properties(doc):
    """문서 속성(파일 → 정보)을 양식 값 대신 이 보고서 값으로 둔다."""
    import datetime
    cp = doc.core_properties
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None, microsecond=0)
    cp.title = f'{SYSTEM_NAME} 소프트웨어 아키텍처 명세'
    cp.subject = '소프트웨어 아키텍처 명세'
    cp.author = AUTHOR
    cp.last_modified_by = AUTHOR
    cp.keywords = cp.comments = cp.category = ''
    cp.created = cp.modified = now
    lp = cp._element.find(qn('cp:lastPrinted'))
    if lp is not None:
        cp._element.remove(lp)
    cp.revision = 1


# ---------- 목차 ----------

TOC_BOOKMARK_BASE = 900000  # 양식 책갈피 id와 겹치지 않게


def rebuild_toc(doc, text_width):
    """양식 목차(TOC 필드)의 저장된 항목을 지금 본문 제목(Heading 1~3)으로 다시 만든다.

    TOC 필드 코드는 그대로 두므로 Word에서 「필드 업데이트」를 해도 같은 결과가 나온다.
    제목마다 책갈피(_TocBRnnnn)를 달고 항목은 그 책갈피로 가는 링크와 PAGEREF 필드로 만든다.
    쪽 번호는 비워 두고, 열 때 필드 업데이트(updateFields)로 Word가 채운다.
    돌려주는 값: [(번호, 제목, 쪽 번호 글자 요소)]
    """
    paras = [p for p in doc.paragraphs if p.style.name.lower().startswith('toc ') and p.style.name[-1].isdigit()]
    if not paras:
        print('경고: 목차를 못 찾아 그대로 둔다')
        return []
    first = paras[0]._p
    # 필드 시작부(begin, instrText TOC, separate)는 첫 항목 앞에 있다
    field_head = [copy.deepcopy(r) for r in first.findall(qn('w:r'))
                  if r.find(qn('w:fldChar')) is not None or r.find(qn('w:instrText')) is not None]
    # 단계별 문단 서식(스타일·탭·들여쓰기). 오른쪽 탭은 본문 폭(좁은 여백)에 맞춘다
    right_tab = str(int(text_width / 635))  # EMU → twip
    ppr = {}
    for p in paras:
        lv = int(p.style.name[-1])
        if lv not in ppr:
            pp = copy.deepcopy(p._p.pPr)
            for t in pp.iter(qn('w:tab')):
                if t.get(qn('w:val')) == 'right':
                    t.set(qn('w:pos'), right_tab)
            ppr[lv] = pp
    anchor = paras[-1]._p.getnext()  # 필드 끝(end)이 든 문단 앞에 넣는다
    for p in paras:
        p._p.getparent().remove(p._p)

    def run(text=None, tab=False, fld=None, instr=None):
        r = OxmlElement('w:r')
        if tab:
            r.append(OxmlElement('w:tab'))
        if fld:
            f = OxmlElement('w:fldChar')
            f.set(qn('w:fldCharType'), fld)
            r.append(f)
        if instr:
            i = OxmlElement('w:instrText')
            i.set(qn('xml:space'), 'preserve')
            i.text = instr
            r.append(i)
        if text is not None:
            t = OxmlElement('w:t')
            t.set(qn('xml:space'), 'preserve')
            t.text = text
            r.append(t)
        return r

    entries = []
    for k, (num, lv, el) in enumerate(number_headings(doc)):
        if lv not in ppr:
            continue
        title = Paragraph(el, doc._body).text.strip()
        name = f'_TocBR{k + 1:04d}'
        bid = str(TOC_BOOKMARK_BASE + k)
        bs = OxmlElement('w:bookmarkStart')
        bs.set(qn('w:id'), bid)
        bs.set(qn('w:name'), name)
        be = OxmlElement('w:bookmarkEnd')
        be.set(qn('w:id'), bid)
        pPr = el.find(qn('w:pPr'))
        (pPr.addnext(bs) if pPr is not None else el.insert(0, bs))
        el.append(be)

        p = OxmlElement('w:p')
        p.append(copy.deepcopy(ppr[lv]))
        if not entries:
            for r in field_head:
                p.append(r)
        h = OxmlElement('w:hyperlink')
        h.set(qn('w:anchor'), name)
        h.set(qn('w:history'), '1')
        page = run('')
        for r in (run(f'{num}.'), run(tab=True), run(title), run(tab=True),
                  run(fld='begin'), run(instr=f' PAGEREF {name} \\h '), run(fld='separate'),
                  page, run(fld='end')):
            h.append(r)
        p.append(h)
        anchor.addprevious(p)
        entries.append((num, title, page.find(qn('w:t'))))
    return entries


def enable_update_fields(doc):
    settings = doc.settings.element
    if settings.find(qn('w:updateFields')) is None:
        e = OxmlElement('w:updateFields')
        e.set(qn('w:val'), 'true')
        settings.append(e)


# ---------- Interim 메모 ----------

FEEDBACK_MAP = os.path.join(os.path.dirname(__file__), 'feedback-comments.json')


def _anchor_runs(p):
    runs = p.runs
    return runs if runs else [p.add_run('')]


def add_feedback_comments(doc, chapters):
    """Interim 피드백 docx의 교수 메모를 원문 그대로 옮겨 달고, 같은 자리에 반영 메모를 단다.

    달 자리는 feedback-comments.json에 둔다: after(그 뒤에서 찾을 제목 글자), anchor(문단 글자).
    달 자리를 못 찾으면 경고를 내고 그 장 제목에 단다.
    """
    import json
    cfg = json.load(open(FEEDBACK_MAP, encoding='utf-8'))
    src = docx.Document(os.path.join(ROOT, cfg['source']))
    originals = {str(c.comment_id): c for c in src.comments}
    # 문서 순서의 모든 문단(표 안 포함)과 제목 여부
    pars = [Paragraph(e, doc._body) for e in doc.element.body.iter(qn('w:p'))]
    heads = {h[0]: h[2] for h in number_headings(doc)}
    added = 0
    for item in cfg['comments']:
        if item['chapter'] not in chapters:
            continue
        orig = originals.get(item['id'])
        if orig is None:
            print(f"경고: 원본에 메모 {item['id']}가 없다")
            continue
        start = 0
        if item.get('after'):
            start = next((k for k, p in enumerate(pars) if heading_level(p) and item['after'] in p.text), None)
        target = None
        if start is not None:
            target = next((p for p in pars[start:] if item['anchor'] in p.text), None)
        if target is None:
            print(f"경고: 메모 {item['id']}의 자리({item.get('after')} / {item['anchor']})를 못 찾아 {item['chapter']}장 제목에 단다")
            target = Paragraph(heads[str(item['chapter'])], doc._body)
        runs = _anchor_runs(target)
        texts = [p.text for p in orig.paragraphs] or [orig.text]
        c = doc.add_comment(runs, text=texts[0], author=orig.author, initials=orig.initials or '')
        for t in texts[1:]:
            c.add_paragraph(t)
        if orig.timestamp is not None:
            c._comment_elm.set(qn('w:date'), orig.timestamp.strftime('%Y-%m-%dT%H:%M:%SZ'))
        doc.add_comment(runs, text=item['reply'], author=cfg['reply_author'], initials=cfg['reply_initials'])
        added += 1
    print(f'메모 {added}개와 반영 메모 {added}개를 달았다')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--chapters', type=int, action='append', required=True)
    ap.add_argument('--out', default=os.path.join(ROOT, 'report', f'{SYSTEM_NAME} 소프트웨어 아키텍처 명세.docx'))
    a = ap.parse_args()
    doc = docx.Document(TEMPLATE)
    for sec in doc.sections:  # 여백 「좁게」(Word 기본값, 사방 1.27cm)
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(1.27)
    sec = doc.sections[0]
    text_width = sec.page_width - sec.left_margin - sec.right_margin
    global MAX_PIC_H
    MAX_PIC_H = int((sec.page_height - sec.top_margin - sec.bottom_margin) * 0.8)
    update_cover(doc)
    for ch in sorted(set(a.chapters)):
        fill_chapter(doc, ch, text_width)
    for e in doc.element.body.iter(qn('w:p')):  # 내부 표시 속성 제거
        e.attrib.pop('gap', None)
    add_feedback_comments(doc, set(a.chapters))
    toc = rebuild_toc(doc, text_width)
    set_properties(doc)
    enable_update_fields(doc)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    doc.save(a.out)
    if toc:
        print(f'목차 {len(toc)}개 항목(쪽 번호는 Word에서 열 때 「예」를 누르면 채워진다)')
    print('wrote', a.out)


if __name__ == '__main__':
    main()
