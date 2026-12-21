#!/usr/bin/env python3
"""slides-draft.html -> 면접 발표 PPTX (템플릿 표지·배너 유지, 본문은 편집 가능한 텍스트).

사용: python3 study-docs/interview/build_pptx.py
입력: study-docs/interview/slides-draft.html, study-docs/not-markdown/면접 발표자료/Architecture 설계 요약 문서.pptx
출력: study-docs/interview/Architecture 설계 요약 문서_이현철.pptx
"""
import math, re, sys, copy
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "study-docs/interview/slides-draft.html"
TPL = ROOT / "study-docs/not-markdown/면접 발표자료/Architecture 설계 요약 문서.pptx"
OUT = ROOT / "study-docs/interview/Architecture 설계 요약 문서_이현철.pptx"

ACCENT = RGBColor(0x1F, 0x4E, 0x8C)
INK = RGBColor(0x1A, 0x1A, 0x1A)
GRAY = RGBColor(0x59, 0x59, 0x59)
LINE = RGBColor(0xC8, 0xC8, 0xC8)
SOFT = RGBColor(0xEE, 0xF2, 0xF8)
FONT = "맑은 고딕"

X0, WIDTH = 330000, 12192000 - 660000
Y0, YMAX = 860000, 6858000 - 200000
GAP = 80000
PAD_X, PAD_Y = 110000, 60000
LABEL_W = 900000
SPACING = 1.0  # 줄간격 배수(슬라이드 종류별로 바뀐다)


# ---------------------------------------------------------------- 파싱
def inline(el, base=None, out=None):
    """요소를 [(text, style)] 런 목록으로. <br>은 ('\n', {})."""
    base = dict(base or {})
    out = [] if out is None else out
    for ch in el.children:
        if isinstance(ch, NavigableString):
            t = re.sub(r"\s+", " ", str(ch))
            if t:
                out.append((t, base))
        elif isinstance(ch, Tag):
            cls = ch.get("class") or []
            st = dict(base)
            if ch.name == "br":
                out.append(("\n", {}))
                continue
            if ch.name == "b":
                st["bold"] = True
                if base.get("accent_b"):
                    st["color"] = ACCENT
            if ch.name == "code":
                st["mono"] = True
            if "tac" in cls:
                st["bold"] = "sel" in cls
                st["color"] = ACCENT if "sel" in cls else GRAY
                out.append(("[" + ch.get_text(strip=True) + "] ", st))
                continue
            if "sub" in cls:
                st["color"] = GRAY
                st["small"] = True
            if "id" in cls:
                st["bold"] = True
                st["color"] = ACCENT
            inline(ch, st, out)
    return out


def split_lines(runs):
    """런 목록을 \n 기준으로 줄 목록으로."""
    lines, cur = [], []
    for t, s in runs:
        if t == "\n":
            lines.append(cur); cur = []
        else:
            cur.append((t, s))
    lines.append(cur)
    # 앞뒤 공백 정리
    res = []
    for ln in lines:
        if ln:
            ln[0] = (ln[0][0].lstrip(), ln[0][1])
            ln[-1] = (ln[-1][0].rstrip(), ln[-1][1])
        res.append([r for r in ln if r[0]])
    return [l for l in res if l]


def parse_rows(container):
    rows = []
    for r in container.find_all(class_="row", recursive=False):
        rk = r.find(class_="rk")
        val = [c for c in r.children if isinstance(c, Tag) and c is not rk][0]
        lines = []
        if "arr" in (val.get("class") or []):
            for sp in val.find_all("span", recursive=False):
                lines += split_lines(inline(sp, {"accent_b": True}))
        else:
            lines = split_lines(inline(val))
        why = "why2" in (r.get("class") or [])
        rows.append({"label": rk.get_text(strip=True), "lines": lines, "why": why})
    return rows


def parse_slide(sec, notes_div):
    cls = sec.get("class") or []
    h1 = sec.find("h1")
    d = {"title": h1.get_text(strip=True) if h1 else "", "notes": notes_text(notes_div), "cls": cls}
    if "cover" in cls:
        d["kind"] = "cover"
        return d
    blocks = []  # ("head", text) | ("card", {...})
    if "fbs" in cls:
        d["kind"] = "fb"
        a = sec.find(class_="attr2")
        if a:
            blocks.append(("head", a.get_text(strip=True)))
        for fb in sec.find_all(class_="fb"):
            qt = fb.find(class_="qt")
            q = split_lines(inline(qt))
            blocks.append(("card", {"head": None, "quote": q, "rows": parse_rows(fb)}))
    elif "tight" in cls:
        d["kind"] = "st"
        for grp in sec.find_all(class_="grp"):
            blocks.append(("head", grp.find(class_="attr2").get_text(strip=True)))
            for st in grp.find_all(class_="st"):
                txt = st.find(class_="txt")
                hd = txt.find(class_="hd")
                blocks.append(("card", {"head": inline(hd, {"bold": True}), "quote": None, "rows": parse_rows(txt)}))
    else:
        d["kind"] = "qa"
        for qa in sec.find_all(class_="qa"):
            attr = qa.find(class_="attr").get_text(strip=True)
            rows = []
            for tr in qa.find_all("tr"):
                k = tr.find("td", class_="k").get_text(strip=True)
                v = tr.find_all("td")[1]
                rows.append({"label": k, "lines": split_lines(inline(v)), "why": False})
            blocks.append(("card", {"head": [(attr, {"bold": True, "color": ACCENT, "big": True})], "quote": None, "rows": rows}))
    d["blocks"] = blocks
    return d


def notes_text(div):
    if div is None:
        return ""
    parts = []
    for ch in div.children:
        if isinstance(ch, NavigableString):
            parts.append(re.sub(r"[ \t]*\n[ \t]*", " ", str(ch)).strip(" "))
        elif ch.name == "br":
            parts.append("\n")
        elif ch.name == "b":
            parts.append("【" + ch.get_text(strip=True) + "】")
        else:
            parts.append(ch.get_text())
    t = "".join(parts)
    t = re.sub(r"[ ]*\n[ ]*", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    return t.replace("품질속품질속성마다", "품질속성마다")


# ---------------------------------------------------------------- 크기 추정
def text_width_pt(text, fs):
    w = 0.0
    for c in text:
        if ord(c) > 0x2E80:
            w += 1.0
        elif c == " ":
            w += 0.32
        elif c.isupper() or c.isdigit():
            w += 0.62
        else:
            w += 0.56
    return w * fs


def est_lines(runs, width_pt, fs):
    text = "".join(t for t, _ in runs)
    tw = text_width_pt(text, fs)
    return max(1, math.ceil(tw / max(width_pt, 10) * 1.04))


def pre_height(card, fs):
    """제목·인용 줄이 차지하는 높이(pt)."""
    width_pt = (WIDTH - 2 * PAD_X) / 12700.0
    h = 0.0
    if card["head"]:
        big = any(s.get("big") for _, s in card["head"])
        hfs = fs + (2 if big else 1)
        h += est_lines(card["head"], width_pt, hfs) * hfs * 1.22 * SPACING + 2
    if card["quote"]:
        h += sum(est_lines(l, width_pt, fs * 0.96) for l in card["quote"]) * fs * 0.96 * 1.22 * SPACING + 3
    return h


def card_height(card, fs):
    width_pt = (WIDTH - 2 * PAD_X) / 12700.0
    val_w = width_pt - LABEL_W / 12700.0
    lh = fs * 1.22 * SPACING
    h = 2 * PAD_Y / 12700.0 + pre_height(card, fs)
    for r in card["rows"]:
        for l in r["lines"]:
            h += est_lines(l, val_w - 4, fs) * lh
        h += 2.5
    return int(h * 12700)


# ---------------------------------------------------------------- 그리기
def set_run(run, text, st, fs, extra_bold=False):
    run.text = text
    f = run.font
    f.name = FONT
    f.size = Pt(fs * (0.92 if st.get("small") else 1) + (2 if st.get("big") else 0))
    f.bold = bool(st.get("bold") or extra_bold)
    f.color.rgb = st.get("color", INK)
    if st.get("mono"):
        f.name = "Consolas"
        rPr = run._r.get_or_add_rPr()
        ea = rPr.makeelement(qn("a:ea"), {"typeface": FONT})
        rPr.append(ea)
    else:
        rPr = run._r.get_or_add_rPr()
        ea = rPr.makeelement(qn("a:ea"), {"typeface": FONT})
        rPr.append(ea)


def para_fmt(p, marL=0, indent=0, space_before=0, tab=None):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(marL))
    pPr.set("indent", str(indent))
    if tab:
        tl = pPr.makeelement(qn("a:tabLst"), {})
        t = tl.makeelement(qn("a:tab"), {"pos": str(tab), "algn": "l"})
        tl.append(t)
        pPr.append(tl)
    p.space_before = Pt(space_before)
    p.space_after = Pt(0)
    p.alignment = PP_ALIGN.LEFT
    if SPACING != 1.0:
        p.line_spacing = SPACING


def add_card(slide, y, card, fs):
    h = card_height(card, fs)
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, X0, y, WIDTH, h)
    shp.adjustments[0] = 0.03
    shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor(255, 255, 255)
    shp.line.color.rgb = LINE; shp.line.width = Pt(0.9)
    shp.shadow.inherit = False
    tf = shp.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = PAD_X
    tf.margin_top = tf.margin_bottom = PAD_Y
    tf.vertical_anchor = MSO_ANCHOR.TOP
    # 라벨 칸과 내용 칸을 가르는 가는 세로선
    top = y + PAD_Y + int(pre_height(card, fs) * 12700) + 15000
    bot = y + h - PAD_Y + 10000
    if bot > top:
        lx = X0 + PAD_X + LABEL_W - 70000
        ln = slide.shapes.add_connector(1, lx, top, lx, bot)
        ln.line.color.rgb = LINE
        ln.line.width = Pt(0.75)
    first = [True]

    def newp():
        if first[0]:
            first[0] = False
            return tf.paragraphs[0]
        return tf.add_paragraph()

    if card["head"]:
        p = newp(); para_fmt(p)
        for t, s in card["head"]:
            set_run(p.add_run(), t, s, fs + 1)
    if card["quote"]:
        for i, l in enumerate(card["quote"]):
            p = newp(); para_fmt(p, space_before=2)
            if i == 0:
                set_run(p.add_run(), "피드백 ", {"bold": True, "color": ACCENT}, fs * 0.96)
            for t, s in l:
                set_run(p.add_run(), t, dict(s, color=RGBColor(0x33, 0x33, 0x33)), fs * 0.96)
    for r in card["rows"]:
        for i, l in enumerate(r["lines"]):
            p = newp()
            para_fmt(p, marL=LABEL_W, indent=-LABEL_W if i == 0 else 0, space_before=2.5 if i == 0 else 0, tab=LABEL_W)
            if i == 0:
                set_run(p.add_run(), r["label"] + "\t", {"bold": True, "color": ACCENT}, fs)
            for t, s in l:
                set_run(p.add_run(), t, s, fs)
    return h


def add_head(slide, y, text, fs):
    h = int((fs + 3) * 1.4 * 12700)
    tb = slide.shapes.add_textbox(X0, y, WIDTH, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = PAD_X; tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; para_fmt(p)
    set_run(p.add_run(), text, {"bold": True, "color": ACCENT}, fs + 3)
    return h


def set_label_w(blocks, fs):
    """라벨 칸 너비를 가장 긴 라벨(굵게)에 맞춘다. 줄이 넘어가도 값이 같은 칸에 정렬된다."""
    global LABEL_W
    labels = [r["label"] for k, b in blocks if k == "card" for r in b["rows"]] or ["가"]
    w = max(text_width_pt(l, fs * 1.06) for l in labels)
    LABEL_W = int((w * 1.15 + 16) * 12700)


def layout_slide(slide, blocks, sizes):
    for fs in sizes:
        set_label_w(blocks, fs)
        total = 0
        for kind, b in blocks:
            total += (int((fs + 3) * 1.4 * 12700) if kind == "head" else card_height(b, fs)) + GAP
        if Y0 + total <= YMAX - 120000 or fs == sizes[-1]:
            break
    y = Y0
    for kind, b in blocks:
        if kind == "head":
            y += add_head(slide, y, b, fs) + 20000
        else:
            y += add_card(slide, y, b, fs) + GAP
    return fs, y


def drop_slide(prs, idx):
    sldIdLst = prs.slides._sldIdLst
    sld = sldIdLst[idx]
    prs.part.drop_rel(sld.rId)
    sldIdLst.remove(sld)


def main():
    global SPACING
    soup = BeautifulSoup(HTML.read_text(encoding="utf-8"), "html.parser")
    prs = Presentation(str(TPL))
    layout = prs.slides[1].slide_layout
    title_color = None
    drop_slide(prs, 3); drop_slide(prs, 2); drop_slide(prs, 1)

    slides = []
    for sec in soup.find_all("section", class_="slide"):
        nxt = sec.find_next_sibling()
        notes = nxt if nxt is not None and "notes" in (nxt.get("class") or []) else None
        slides.append(parse_slide(sec, notes))

    # 표지
    cover = prs.slides[0]
    if slides[0]["notes"]:
        cover.notes_slide.notes_text_frame.text = slides[0]["notes"]

    sizes = {"qa": [16, 15, 14], "st": [13, 12.5, 12, 11.5, 11, 10.5, 10, 9.5, 9], "fb": [13.5, 13, 12.5, 12, 11.5, 11, 10.5]}
    for d in slides[1:]:
        s = prs.slides.add_slide(layout)
        for ph in s.placeholders:
            if ph.placeholder_format.type is not None and "TITLE" in str(ph.placeholder_format.type):
                ph.text_frame.text = d["title"]
                for r in ph.text_frame.paragraphs[0].runs:
                    r.font.color.rgb = RGBColor(255, 255, 255)
                    r.font.name = FONT
        SPACING = {"qa": 1.3, "fb": 1.2}.get(d["kind"], 1.0)
        fs, yend = layout_slide(s, d["blocks"], sizes[d["kind"]])
        s.notes_slide.notes_text_frame.text = d["notes"]
        print(f"{d['title'][:34]:34s} fs={fs} 끝y={yend/914400:.2f}in (한도 {YMAX/914400:.2f}in)")
    prs.save(str(OUT))
    print("저장:", OUT)


if __name__ == "__main__":
    main()
