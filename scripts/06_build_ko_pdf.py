#!/usr/bin/env python3
# 업데이트: 2026-12-30 20:20 KST
"""06_build_ko_pdf.py — Claude Conjecture #186 (A0A0E0RS31 DUF6590 x AU|ACGUU RNA) 국문 PDF 빌더.

ReportLab으로 publish/conj186-auacguu-rna-audit/MANUSCRIPT_KO.pdf를 만든다.
입력: results/summary_metrics.json (v1.2.0 코어 + v13_2x2_supplement + v14_dinuc_controls_supplement + v15_2x2x2_supplement) + figures/fig1–fig6 (*.png).
폰트: 한국어 폰트 자동 탐색 — CONJ186_FONT_DIR → 패키지 fonts/ → reports/assets/fonts/ →
      시스템 폰트 디렉터리(fc-list :lang=ko 포함). 아무 한국어 TTF도 없으면 ReportLab CID 폰트로
      폴백하므로 격리된 클론에서도 빌드가 실패하지 않는다.
모든 페이지(표지 포함)에 `업데이트: {UPDATE_TS}`가 들어간다.
"""
import glob
import os
import json
import subprocess

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS") or "2026-12-30 20:20 KST"
VERSION = "v1.5.0"
DATADATE = "2026-12-30"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
DATA_PATH = os.path.join(PKG, "results", "summary_metrics.json")
OUT_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

FONT_ROLES = [
    # (registered name, exact filename, family, weight hint)
    ("NotoSansKR", "NotoSansKR-Regular.ttf", "sans", "regular"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf", "sans", "medium"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf", "sans", "bold"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf", "serif", "regular"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf", "serif", "semibold"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf", "serif", "bold"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf", "serif", "black"),
]
FONT_MODE = None
FONT_MAP = {}


def discover_font_files():
    """Collect Korean-capable TTF/OTF files from env/package/workspace/system locations."""
    dirs = []
    env = os.environ.get("CONJ186_FONT_DIR")
    if env:
        dirs.append(env)
    dirs += [os.path.join(PKG, "fonts"), FONT_DIR,
             "/usr/share/fonts", "/usr/local/share/fonts",
             os.path.expanduser("~/.fonts"), os.path.expanduser("~/.local/share/fonts"),
             "/Library/Fonts", "/System/Library/Fonts", "/opt/homebrew/share/fonts"]
    files = []
    for d in dirs:
        if d and os.path.isdir(d):
            for ext in ("ttf", "otf", "TTF", "OTF"):
                files.extend(glob.glob(os.path.join(d, "**", "*." + ext), recursive=True))
    try:
        out = subprocess.run(["fc-list", ":lang=ko", "file"], capture_output=True, text=True,
                             timeout=10).stdout
        for line in out.splitlines():
            path = line.split(":", 1)[0].strip()
            if path and os.path.isfile(path):
                files.append(path)
    except Exception:
        pass
    seen, uniq = set(), []
    for f in sorted(files):
        if f not in seen:
            seen.add(f)
            uniq.append(f)
    return uniq


def _korean_pool(files, family):
    keys = ("Sans",) if family == "sans" else ("Serif",)
    pool = []
    for f in files:
        b = os.path.basename(f).lower()
        if ("kr" in b or "cjk" in b or "korean" in b or "nanum" in b) and any(k.lower() in b for k in keys):
            pool.append(f)
    return pool


def _pick(pool, weight):
    if not pool:
        return None
    order = {
        "regular": ["regular", "-r.", "normal", "medium", "bold"],
        "medium": ["medium", "regular", "bold"],
        "semibold": ["semibold", "semi-bold", "medium", "bold", "regular"],
        "bold": ["bold", "black", "heavy", "regular"],
        "black": ["black", "heavy", "bold", "regular"],
    }[weight]
    for key in order:
        for f in pool:
            if key in os.path.basename(f).lower():
                return f
    return pool[0]


def register_korean_fonts():
    """Register the 7 role fonts from available Korean TTF/OTF; CID fallback if none."""
    global FONT_MODE
    files = discover_font_files()
    by_name = {os.path.basename(f): f for f in files}
    chosen = {}
    for name, fn, family, weight in FONT_ROLES:
        if fn in by_name:
            chosen[name] = by_name[fn]
    if len(chosen) == len(FONT_ROLES):
        FONT_MODE = "noto-ttf-exact"
    elif files:
        for name, fn, family, weight in FONT_ROLES:
            if name not in chosen:
                p = _pick(_korean_pool(files, family), weight)
                if p:
                    chosen[name] = p
        if len(chosen) == len(FONT_ROLES):
            FONT_MODE = "korean-ttf-fallback"
    if len(chosen) == len(FONT_ROLES):
        for name, fn, family, weight in FONT_ROLES:
            pdfmetrics.registerFont(TTFont(name, chosen[name]))
            FONT_MAP[name] = chosen[name]
    else:
        # Last resort: ReportLab built-in CID fonts (not embedded; text still extractable).
        from reportlab.pdfbase.cidfonts import UnicodeCIDFont

        class AliasedCID(UnicodeCIDFont):
            def __init__(self, face, alias):
                super().__init__(face)
                self.name = self.fontName = alias

        for name, fn, family, weight in FONT_ROLES:
            face = "HYGothic-Medium" if family == "sans" else "HYSMyeongJo-Medium"
            pdfmetrics.registerFont(AliasedCID(face, name))
            FONT_MAP[name] = "CID:" + face
        FONT_MODE = "reportlab-cid-fallback"
    return FONT_MODE


register_korean_fonts()
print("Korean font mode:", FONT_MODE)
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
TEAL = HexColor("#1F6F8B")
BLUE = HexColor("#1F5F8B")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM

D = json.load(open(DATA_PATH))
RM_ = D["ranges_means"]
CMP = D["comparisons"]
CL = D["clash_analysis"]
MODELS = D["models"]
RT = D["ranking_score_inversion"]
TOPO = D["contact_topology"]
PROV = D["provenance"]
DES = D["dna_design"]
PROTS = D["proteins"]
ALN = D["pairwise_alignment"]
IC = D["input_checks"]
NE = D["not_executed_input"]
DESIGN = D["af3_design"]
CONJ = D["conjecture"]
S13 = D["v13_2x2_supplement"]
QA13 = S13["qa_anchors_v130"]
JS13 = S13["job_summaries"]
MS13 = S13["models"]
CL13 = S13["clash_analysis_v130"]
RK13 = S13["ranking_score_v130"]
CR13 = S13["cross_seed_replication"]
CT13 = S13["factorial_descriptive_contrasts"]["v130_only"]
CP13 = S13["cross_pair_5x5"]["comparisons"]
DID13 = S13["seed_186001_interaction_did"]
TRC13 = S13["shuf_terminal_reverse_complement"]
SD13 = S13["shuf_rna_sequence_descriptors"]

S14 = D["v14_dinuc_controls_supplement"]
QA14 = S14["qa_anchors_v140"]
JS14 = S14["job_summaries"]
MS14 = S14["models"]
SV14 = S14["sequence_verification"]
ES14 = S14["effect_sizes"]
CORR14 = S14["correction_i1rw29_native_seed186003"]
RSS14 = S14["rna_secondary_structure"]
CL14 = S14["clash_analysis_v140"]
RK14 = S14["ranking_score_v140"]

S15 = D["v15_2x2x2_supplement"]
QA15 = S15["qa_anchors_v150"]
JS15 = S15["job_summaries"]
MS15 = S15["models"]
ES15 = S15["effect_sizes"]
S3S2_15 = ES15["s3_minus_s2"]
DID15 = ES15["difference_in_differences"]
NDID15 = ES15["native_referenced_did"]
SEED15 = S15["seed_strengthening_check"]
CONF15 = S15["confounding_enumeration"]
CL15 = S15["clash_analysis_v150"]
RK15 = S15["ranking_score_v150"]


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def R(cond, key, fmt="{:.2f}"):
    r = RM_[cond]["ranges"].get(key)
    if r is None:
        return "—"
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def MD(cond, key, fmt="{:.2f}"):
    v = RM_[cond]["medians"].get(key)
    return "—" if v is None else fmt.format(v)


def MN(cond, key, fmt="{:.2f}"):
    v = RM_[cond]["means"].get(key)
    return "—" if v is None else fmt.format(v)


# ------------------------------------------------------------------ styles
S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=2)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            elif aligns and j < len(aligns) and aligns[j] == "r":
                st = S["cellr"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


TITLE_KO = "Claude Conjecture #186 독립 컴퓨테이션 감사 — DUF6590(A0A0E0RS31) × AU|ACGUU RNA의 AF3 3조건 15모델 (v1.3.0 보충: 2×2 요인설계 25모델; v1.4.0 보충: 이염기 보존 S2/S3 대조·I1RW29 shuf 186003 25모델; v1.5.0 보충: 2×2×2 seed-186003 완성 20모델)"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.4)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.0)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.5)
    c.drawRightString(W - LM, H - 70, f"기준일 {DATADATE} (KST) · {VERSION} GitHub main (8699d4b) · Release v1.0.0·DOI 유지")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.0)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #186  ·  DUF6590(A0A0E0RS31) × AU|ACGUU RNA  ·  AF3 15 (v1.2.0) + 2×2 25 (v1.3.0) + S2/S3 25 (v1.4.0) + 2×2×2 20 (v1.5.0)  ·  TEMPLATE-FREE")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.4)
    c.drawString(LM + 2, H - 188, "Claude Conjecture #186")
    c.setFont("NotoSerifKR-Black", 17.6)
    c.drawString(LM + 2, H - 224, "독립 컴퓨테이션 감사 — DUF6590 × AU|ACGUU RNA")
    c.setFont("NotoSerifKR-Black", 12.4)
    c.drawString(LM + 2, H - 255, "AF3 3조건 15모델 + v1.3.0 2×2 25 + v1.4.0 S2/S3 25 + v1.5.0 2×2×2 20모델 (누적 85)")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 6.8)
    c.drawString(LM + 4, H - 278,
                 "A0A0E0RS31 425 aa (DUF6590 259–403, MazF-like 예측) × 15-nt RNA AUAUAUACGUUCCUC (AU|ACGUU nt 5–11 · 절단 본드 U6|A7)")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.1)
    c.drawString(LM + 4, H - 294,
                 "— “native 모티프 RNA는 조성 동일 셔플보다 높은 계면 예측 신뢰도를 보이지 않고, 모티프 없는 paralog I1RW29가 더 높다 (탐색적 기술 5-vs-5 분리 · 결합·친화도 주장 아님)”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.2)
    c.drawString(LM + 4, H - 310,
                 "체인 검증 15/15 + 25/25 + 25/25 + 20/20 (v1.2.0–v1.5.0): A = 단백질 (425/364 aa) · B = 15-nt RNA — 재배치 없음 · 템플릿 0 (85/85 _ma_template = 0)")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 327, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 347, "핵심 수치 — v1.2.0 AF3 3조건 × 5모델 = 15모델 (전수 재계산)", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 503, W - 2 * LM - 8, 124
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("native — 모티프 RNA (계면 예측 신뢰도)", "ipTM 0.19–0.42 (med 0.23)",
         "1/5 모델만 ≥ 0.40 · RNA pLDDT med 27.6\nPAE 최소 8.6–15.9 Å (med 15.5) · 2.0–3.5 Å 접촉 31–83", BLUE),
        ("shufRNA — 조성 동일 셔플", "ipTM 0.18–0.45 (med 0.40)",
         "3/5 모델 ≥ 0.40 · RNA pLDDT med 34.4\nPAE 최소 9.0–9.4 (3/5) · 2.0–3.5 Å 접촉 0–113 (med 85)", GOLD_DARK),
        ("paralog I1RW29 — 모티프 부재", "PAE 최소 5.6–8.5 Å",
         "탐색적 5/5 우세 · native 8.6–15.9 Å와 완전 범위 분리 25/25\n2.0–3.5 Å 접촉 98–177쌍 vs 31–83쌍", GREEN),
        ("has_clash=0 vs ranking", "10/15 <2.0 Å 국소 중첩",
         "78쌍 (27쌍 <1.5 Å · 최소 0.76 Å) · 전역 임계치 이하\nranking은 공식 산식상 계면 지표와 불일치", RED_DARK),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.6)
        c.drawString(cx + 7, py + ph - 19, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 8.0 if len(val) > 19 else 9.6)
        c.drawString(cx + 6, py + ph - 47, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 4.35)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 64 - k * 8.5, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 583, 2.2, 44, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 6.8)
    c.drawString(LM + 18, H - 545,
                 "“정확한 주장은 ‘HG970332.2에서 ATACGTT가 stop+93 nt(94번째 염기)에 있고, AF3 15모델에서 native 모티프 RNA가")
    c.drawString(LM + 18, H - 558,
                 "조성 동일 셔플보다 높은 계면 예측 신뢰도를 보이지 않으며, 모티프가 없는 paralog I1RW29가 더 높은 계면 예측 신뢰도를 보인다(결합·친화도 주장 아님)’까지다.")
    c.drawString(LM + 18, H - 571,
                 "has_clash=0.0은 전역 임계치 이하 국소 중첩을 표시하지 않는 전역 플래그이고, ranking_score는 공식 산식상 계면 지표와 불일치한다.”  — Ⅳ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.2)
    c.drawString(LM + 18, H - 584, "본 논문 Ⅳ장 논의 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 600, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 666, W - 2 * LM - 8, 56
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("Phase 1 서열·좌표", "재현 (HG970332.2)", "ATACGTT 6,119,823–6,119,817\nstop+93 nt · 15-nt 일치", GREEN),
        ("native vs 셔플", "모티프 우위 없음", "0/29 지표 완전분리 · 중앙값은\n셔플 우세 (ipTM 0.23→0.40)", BLUE),
        ("paralog I1RW29", "역전 — 탐색적 5/5 우세", "PAE 최소·접촉 25/25 완전 범위 분리\n17/29 (P 14·N 2·무방향 1) · 12/12 부분집합", GOLD_DARK),
        ("has_clash=0 / ranking", "전역 임계치 · 지표 불일치", "10/15 <2.0 Å 국소 중첩 (78쌍, 0.76 Å)\nranking: paralog top 3위·중앙값 2위·평균 동률(0.002)", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.3)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.1)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 4.8)
        for k, line in enumerate(verdict.split("\n")):
            c.drawString(cx + 8, vy + 17 - k * 7.2, line)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-29 (KST)", LM + 4),
        ("작성일", "2026-12-28", LM + 104),
        ("업데이트", UPDATE_TS, LM + 176),
        ("버전", VERSION, LM + 340),
        ("작성", "Gilboda (@gilboda1), Ph.D.", LM + 394),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 6.8 if lab != "작성" else 5.9)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 6.5)
    c.drawString(LM + 4, 89, "프리프린트(Preprint) — 컴퓨테이션 · 동료심사 전 · 습식 없음 · v1.5.0 GitHub main (8699d4b; Release v1.0.0·DOI 유지) · Gilboda (@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 5.9)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  GitHub main v1.5.0 (8699d4b) · Release v1.0.0·DOI 유지")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_15models.py로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © Gilboda")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.2)
    c.drawString(LM, H - 46, "Claude Conjecture #186 독립 감사 · A0A0E0RS31 DUF6590 × AU|ACGUU RNA · v1.2.0 15 + v1.3.0 25 + v1.4.0 25 + v1.5.0 20모델")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION} (GitHub main 8699d4b)  ·  ORCID 0009-0007-7658-6561  ·  Release v1.0.0 · DOI 유지 · AF3 Terms 적용 · 의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="Gilboda (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #186 독립 감사 — A0A0E0RS31 DUF6590 x AU|ACGUU RNA, AF3 v1.2.0 15 + v1.3.0 25 + v1.4.0 25 + v1.5.0 20 models (85 models)",
                                 keywords="Claude Conjecture 186; A0A0E0RS31; DUF6590; PF20233; AUACGUU; RNA; I1RW29; AlphaFold 3; template-free; shuffle; paralog",
                                 creator="Gilboda (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>단일 seed 한계 (최상단 명시).</b> 세 조건은 각각 seed 1개(186001 / 186002 / 186003)로 실행되었고, 조건당 5모델은 그 한 seed의 "
        "확산(diffusion) 표본 5개 — <b>실질 n = 1/조건</b>이다. 조건 효과와 seed 효과는 분리되지 않으며, 아래의 모든 «5/5», «25/25», «17/29» "
        "진술은 독립 검증 횟수가 아닌 <b>탐색적 기술 분리(exploratory descriptive separation)</b>다. 모든 값은 AF3 계면 예측 신뢰도 지표이며 "
        "측정된 결합·친화도가 아니다.", "abstract"))
    st.append(P(
        f"<b>배경.</b> Claude Conjecture #186(버전 1, 2026-12-17T16:20:51Z; <code>conjectures.claude.com/genome-gazing/186</code>; "
        f"<code>content_sha256 21c08e1e…9fe3</code>; status conjecture/Open)는 «일부 사상균이 7-nt 모티프 <b>AU|ACGUU</b>의 두 번째 "
        f"본드에서 mRNA를 절단하고 상류 조각이 원형화된다»고 제안하며, 약하게 <b>DUF6590</b>(Pfam PF20233, 서열특이 endoribonuclease "
        f"MazF 유사 fold로 예측)을 절단 효소 후보로 지목한다. <i>Fusarium graminearum</i> PH-1의 DUF6590 유전자 "
        f"<i>FGRAMPH1_01T04499</i>(단백질 A0A0E0RS31, 425 aa; EMBL HG970332.2 complement)는 stop codon 하류 93 nt에 모티프를 "
        f"가진다. 원문은 RNA-seq 원형 conjuncion·5′-end 통계와 게놈 보존 수를 보고하지만 구조 모델은 없다. 본 감사는 1단계(서열·좌표·기록 "
        f"범위 재확인)와 2단계(AlphaFold Server v3 template-free 3조건 × 5모델 = 15모델)로 나뉜다[1].", "abstract"))
    st.append(P(
        f"<b>1단계 (서열·좌표).</b> HG970332.2 하류 창(6,119,400–6,119,920, gene direction, complement 가닥)에서 stop codon은 "
        f"6,119,917–6,119,919, DNA 모티프 <b>ATACGTT</b>(RNA AUACGUU)는 minus 가닥 6,119,823–6,119,817이다 — stop codon 끝과 모티프 "
        f"시작 사이 <b>93 nt</b>(모티프는 stop 이후 {PROV['motif_starts_at_nth_base_after_stop']}번째 염기에서 시작). 15-nt 창 "
        f"6,119,827–6,119,813은 <b>{DES['native_rna']}</b>(5′-flank AUAU + <b>AUACGUU</b> nt 5–11, 절단 본드 U6|A7 = U2|A3 + "
        f"3′-flank CCUC)이다. 같은 게놈의 두 번째 DUF6590 복사본 <b>I1RW29</b>(364 aa; FGRAMPH1_01T10073; HG970333.1)는 먼 paralog"
        f"(전장 정렬 {ALN['global_identity_fraction']*100:.1f}% / 최고 국소 블록 {ALN['local_best_block_columns']} aa "
        f"{ALN['local_best_block_identity_fraction']*100:.1f}%)이고, 그 하류 741 nt 창에는 ATACGTT도 ACGUU도 없다(모티프 부재 "
        f"교환 대조). CDS CEF74056.1 주석은 9 exon·총 CDS 1,278 nt·전체 범위 6,119,917–6,121,664이며 337-nt 구간 6,119,917..6,120,253은 첫 exon일 뿐이다(93-nt 간격·15-nt 추출은 유효). "
        f"5차 웨이브 스카우팅 시점(2026-12-28 17:37–18:00 KST)에 확인한 공개 인덱스(DataCite·Zenodo·GitHub repo/issue·"
        f"Europe PMC·OpenAlex·Crossref·허브 목록·웹)에서 선행 독립 감사는 <b>0팀</b>(범위 한정, 우선권 주장 아님; GitHub code search "
        f"미인증 401 = 미확인). 원문 RNA-seq 통계(1,181 / 406 / 278 / 246 junction, 87/204 cut-end, 31/54 genus 등)는 "
        f"<b>재계산하지 않았다</b>.", "abstract"))
    st.append(P(
        f"<b>2단계 (3조건 × 5모델 = 15모델, 전부 템플릿-프리; 조건당 seed 1개 = 실질 n = 1/조건).</b> 모든 값은 계면 예측 신뢰도 지표다. "
        f"(1) <b>native 모티프 RNA가 가장 낮은 계면 예측 신뢰도:</b> "
        f"A0A0E0RS31 + AUAUAUACGUUCCUC(seed 186001)는 ipTM {R('native','iptm')}(중앙값 {MD('native','iptm')}; 1/5만 ≥ 0.40), "
        f"RNA all-atom pLDDT {R('native','plddt_rna_all','{:.1f}')}(중앙값 {MD('native','plddt_rna_all','{:.1f}')}), PAE A→B 최소 "
        f"{R('native','pae_min_A_to_B','{:.1f}')} Å(중앙값 {MD('native','pae_min_A_to_B','{:.1f}')}), 3.5 Å 접촉 "
        f"{R('native','contacts_lt3_5','{:.0f}')}쌍(중앙값 {MD('native','contacts_lt3_5','{:.0f}')})이고, 2.0 Å 미만 쌍을 제외한 <b>2.0–3.5 Å 접촉은 31–83쌍(중앙값 34)</b>이다. "
        f"(2) <b>역전 1 — 조성 동일 셔플이 최소 동등:</b> A0A0E0RS31 + CAUUCUAAUCUCAUG(seed 186002; A4 U6 C4 G1 동일 조성)는 ipTM {R('shuf','iptm')}(중앙값 "
        f"{MD('shuf','iptm')}; 3/5 ≥ 0.40), RNA pLDDT {R('shuf','plddt_rna_all','{:.1f}')}(중앙값 {MD('shuf','plddt_rna_all','{:.1f}')}), "
        f"PAE A→B 최소 {R('shuf','pae_min_A_to_B','{:.1f}')} Å(중앙값 {MD('shuf','pae_min_A_to_B','{:.1f}')}; 3/5에서 ≤ 9.4 Å), "
        f"3.5 Å 접촉 {R('shuf','contacts_lt3_5','{:.0f}')}쌍(4/5 모델 83–126; m4 = 0), 2.0–3.5 Å 접촉 0–113쌍(4/5 모델 81–113; 중앙값 85). native vs 셔플은 "
        f"<b>{CMP['native_vs_shuf']['n_metrics_compared']}개 지표 중 완전 5-vs-5 분리가 {CMP['native_vs_shuf']['n_metrics_complete_separation']}개</b>"
        f"(범위 겹침) — 반전은 분포(중앙값·≥0.40 개수·최상위 모델) 수준이며 과장 없이 그렇게 표기한다. (3) <b>역전 2 — 모티프 부재 "
        f"paralog I1RW29가 native RNA에서 더 높은 계면 예측 신뢰도(탐색적 기술 5-vs-5 분리):</b> PAE A→B 최소 {R('paralog','pae_min_A_to_B','{:.1f}')} Å(native "
        f"{R('native','pae_min_A_to_B','{:.1f}')} Å; <b>완전 범위 분리 25/25 교차쌍</b>, 교환가능 가정 시 단측 정확 순열확률 "
        f"1/252 — 탐색적, 독립 검증 아님), PAE A→B 중앙값 {R('paralog','pae_median_A_to_B','{:.1f}')} vs {R('native','pae_median_A_to_B','{:.1f}')} Å(≈ −10 Å), "
        f"3.5 Å 접촉 {R('paralog','contacts_lt3_5','{:.0f}')}쌍(5/5 ≥ 100; <b>완전 범위 분리</b>), 2.0–3.5 Å 접촉 98–177쌍(native 31–83과 완전 범위 분리), ipTM {R('paralog','iptm')}"
        f"(중앙값 {MD('paralog','iptm')}), pTM {R('paralog','ptm')}(native 0.44). <b>이는 AF3 계면 예측 신뢰도의 차이일 뿐이며, 결합력·친화도 우위는 주장하지 않는다(AF3는 결합·친화도를 측정하지 않음).</b> "
        f"native–paralog를 분리하는 17/29 지표는 <b>paralog 우세 14 · native 우세 2(DUF 도메인 pLDDT, &lt;2.0 Å 겹침 수) · 무방향 1(<code>fraction_disordered</code>)</b>이며, "
        f"<b>shuf–paralog를 분리하는 12/12 지표는 이 17개의 진부분집합</b>이다(RNA 모티프 동일성보다 단백질 고유 차이 시사). "
        f"DUF6590 한정 2.0–3.5 Å 접촉은 native 31–59(중앙값 34)·shufRNA 0–113(85)·paralog 66–116(83) — native–paralog 분리는 유지되나 shuf–paralog 중앙값은 뒤집히고(85 vs 83), &lt;2.0 Å 겹침이 있는 모델을 제외하면 paralog 모델은 0개가 남는다. "
        f"(4) <b><code>has_clash = 0.0</code>은 전역 임계치 플래그이며 겹침 없음 보증이 아니다:</b> "
        f"AF3 공식 정의상 전역 플래그는 한 체인 원자의 50% 초과 또는 체인 쌍의 100개 원자 초과가 충돌할 때만 상승한다. 그런데도 재계산한 단백질–RNA 중원자 &lt;2.0 Å 쌍은 10/15 모델(native 2/5, 셔플 3/5, paralog 5/5)에 "
        f"있다 — 총 {CL['total_sub2_pairs']}쌍, {CL['total_sub15_pairs']}쌍 &lt;1.5 Å, 최소 {CL['global_min_dist']} Å"
        f"(paralog m1 42PHE CD2–nt4 U P; &lt;1.5 Å 14쌍) — <b>전역 충돌 임계치 이하의 국소 중첩</b>이다. (5) <b><code>ranking_score</code>와 계면 지표의 불일치:</b> 셔플 m0 "
        f"{RT['max_by_condition']['shuf']:.2f} &gt; native m0 {RT['m0_by_condition']['native']:.2f} &gt; paralog m0 "
        f"{RT['m0_by_condition']['paralog']:.2f}(최고 모델 기준 paralog 3위; 중앙값 shufRNA 0.67 &gt; paralog 0.57 &gt; native 0.54로 paralog 2위; 평균 shufRNA 0.638 &gt; native 0.562 ≈ paralog 0.560, 차이 0.002); "
        f"fraction_disordered는 A0A0E0RS31 10모델 중 <b>9모델 0.53, 1모델(shufRNA m3) 0.54</b>, I1RW29는 0.20–0.23이며 "
        f"15개 ranking_score 전부가 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>(여기서 has_clash = 0)로 재현된다(최대 |잔차| "
        f"{RT['max_abs_residual']:.3f}) — +0.5·fraction_disordered 항이 가장 높은 계면 신뢰도 조건(paralog)을 최고 모델 기준 최하위로 만든다(중앙값 2위, 평균은 native와 사실상 동률; 모든 모델의 보편적 순위 역전은 아님). 이는 공식 산식에서 예상되는 순위–계면 지표 불일치이며 알고리즘 결함이 아니다.", "abstract"))
    st.append(P(
        f"<b>결론 (범위 진술).</b> 이 감사는 원문의 절단·원형화 주장을 반증하지 않고, 촉매·결합을 시험하지 않으며, 원문 RNA-seq 통계를 재계산하지 "
        f"않는다. 확인한 것은 1단계 서열 기록(ATACGTT가 stop+93 nt에 존재; I1RW29 하류에는 부재)과 15개 template-free AF3 모델이 "
        f"보여 주는 것 — <b>15-nt native RNA는 A0A0E0RS31에서 조성 동일 셔플보다 높은 계면 예측 신뢰도를 받지 못하고, 모티프가 없는 DUF6590 paralog "
        f"I1RW29가 같은 native RNA에서 A0A0E0RS31보다 더 높은 계면 예측 신뢰도를 보인다(결합·친화도 주장 아님)</b> — 이며, "
        f"<code>has_clash = 0.0</code> 전역 플래그가 78쌍의 &lt;2.0 Å 국소 중첩을 표시하지 않고(전역 충돌 임계치 이하), "
        f"<code>ranking_score</code>가 가장 높은 계면 신뢰도 조건(paralog)을 최고 모델 기준 최하위로 채점한다(중앙값 2위·평균은 native와 0.002 차; 공식 산식상 예상되는 계면 지표와의 불일치). 습식 실험 없음, 동료심사 전.", "abstract"))
    st.append(P(
        "<b>감사 범위 한계.</b> 이 감사는 <b>(a) DUF6590의 실제 nuclease 활성, (b) AUACGUU 염기서열 특이성, (c) 자기 전사체(self-transcript) 선호, "
        "(d) circRNA 생합성 기전, (e) I1RW29 결합 친화도 우위를 판정할 수 없다</b>. 세 단일-seed 입력 사이의 <b>AF3 예측 신뢰도 차이만</b> 보고한다. "
        "<b>계획된 후속 실험(대기 — 아직 실행 안 함):</b> 기존 Native·Paralog 입력의 교차 seed 반복(2회 AF3 shot, 2026-12-29 09:00 KST 예정)으로 "
        "seed 분산과 단백질 고유 차이를 분리한 뒤 1-nt 교체·길이 절단을 시도한다.", "abstract"))
    st.append(P(
        "<b>v1.3.0 보충 (2026-12-29; 5작업 × 5모델 = 25모델, 전부 template-free).</b> 2단백질 × 2RNA 2×2 요인설계의 4번째 칸(I1RW29 × shufRNA)과 "
        "교차 seed를 추가했다(A0A0E0RS31×native 186003; A0A0E0RS31×shufRNA 186001·186003; I1RW29×native 186001; I1RW29×shufRNA 186001). "
        "셔플 RNA가 두 단백질 모두에서 native보다 높은 계면 예측 신뢰도를 보였다(중앙값 ipTM A0A0E0RS31 0.46 vs 0.24; I1RW29 0.47 vs 0.40; "
        "5×5 교차쌍 23/25·24/25·21/25 shufRNA 우위; seed 186001 상호작용 DiD +0.160, 625조합 +0.050~+0.205). 즉 «시험한 단백질 및 RNA "
        "조건에서 AUACGUU 모티프에 대한 선택적 인식을 지지하는 AF3 계면 신뢰도 우위는 관찰되지 않았으며, 조성 보존 셔플에서 오히려 높은 "
        "신뢰도가 반복 관찰되었다. 생물학적 특이 인식 자체를 기각하는 단계는 아니다.» 단일 shufRNA(CAUUCUAAUCUCAUG)는 말단 3-bp "
        "Watson–Crick 역상보(C1–G15, A2–U14, U3–A13; 동일 조성 3,153,150개 중 50,400개 = 1.60%, 사후 서열 특징 빈도이며 유의확률 아님)로 "
        "3-bp 말단 줄기(헤어핀 유사 자기구조)를 형성할 수 있어, 셔플 우위가 shufRNA 자기구조 효과일 가능성도 배제하지 않는다. "
        "has_clash = 0.0은 25/25 전역 플래그지만 23/25 모델에 <2.0 Å 국소 중첩(154쌍, 49쌍 <1.5 Å, 최소 0.30 Å)이 있다. "
        "추론적 p-값은 사용하지 않는다(5모델 = 한 seed의 확산 표본 = 의사반복). ranking_score에는 0.8·ipTM이 포함되어 독립 검증이 아니다. "
        "v1.2.0 코어 15모델 수치·본문은 무변경이다.", "abstract"))
    st.append(P(
        "<b>v1.4.0 보충 (2026-12-29 저녁; 5작업 × 5모델 = 25모델, 전부 template-free).</b> 챗지피티 95모델 독립 통계감사(2026-12-29 20:33 KST)의 정정 ①과 "
        "S2/S3 대조 설계를 반영했다. (i) 이염기 보존 대조 RNA <b>S2</b> <code>AUAUAUCGUUACCUC</code>·<b>S3</b> <code>AUAUUAUCGUACCUC</code>"
        "(단일염기·이염기 빈도 동일, 양쪽 4-nt 보존, AUACGUU 제거, native와 4자리 차이; 제약 공간 전수 열거 660→12→3→2 = 정확히 S2·S3)를 "
        "A0A0E0RS31·I1RW29(seed 186001)에, (ii) I1RW29×shufRNA seed 186003을 추가했다. A0A0E0RS31에서는 모든 대조가 seed 일치 native보다 높다: "
        "shufRNA 186001 +0.230(23/25)·186003 +0.220(24/25), S2 +0.200(23/25), S3 <b>+0.320</b>(25/25, 모델 삭제 민감도 +0.305~+0.360). "
        "<b>정정 ①:</b> 기존 원자료의 I1RW29 native seed 186003 중앙값은 <b>0.430</b>이므로 신규 shufRNA <b>0.420</b>은 ΔipTM <b>−0.010</b>"
        "(평균 +0.004, 삭제 민감도 −0.040~+0.030) — 사실상 동률(I1RW29 역전은 부분 재현). S2/S3는 UCGU·UACC를 새로 만들고 CGU를 보존"
        "(제약 만족 12/12, 660/660)하며 S3에는 내부 3-bp 줄기(U2–A11·A3–U10·U4–G9)가 있어 완전한 비특이성 증명이 아니라 AUACGUU 전체 모티프 "
        "필요성 대조군이다. ViennaRNA 2.8.0(37°C, 자유 RNA) 로컬 계산: 네 서열 MFE 0.00 kcal/mol, 비결합 확률 native 99.01%·shuf 98.14%·S2 96.61%·S3 97.30%"
        "(외부 감사와 일치), 3쌍 줄기 확률 shuf 말단 0.6455%(외부 0.646%)·S3 내부 1.2189%(외부 1.219%). 국소 &lt;2.0 Å 중첩 22/25 모델·137쌍"
        "(41쌍 &lt;1.5 Å, 최소 0.46 Å). 독립 감사 판정: S2/S3 설계 통과(잔여 편향), A0A0E0RS31 역전 견고, I1RW29 부분 재현, v1.4.0 보충 GO. "
        "추론적 p-값은 사용하지 않는다.", "abstract"))
    st.append(P(
        "<b>v1.5.0 보충 (2026-12-30; 4작업 × 5모델 = 20 신규 모델, 전부 template-free; 2×2×2 완성 시점 전체 85 고유 모델 · seed 186005 addendum 포함 95 고유 모델).</b> 이염기 보존 대조 S2/S3를 "
        "A0A0E0RS31·I1RW29에 <b>seed 186003</b>으로 적용해 균형 2×2×2 코어(단백질 × {S2, S3} × seed {186001, 186003} = 8세포 × 5 = 40모델)를 완성했다. "
        "두 seed 모두에서 <b>S3 − S2 순위가 단백질에 따라 역전</b>된다: A0A0E0RS31 +0.120(186001)·+0.220(186003), I1RW29 −0.100·−0.050. "
        "중앙값 pairwise-ipTM 상호작용 대비(DiD)는 <b>+0.220</b>(186001)과 <b>+0.270</b>(186003)이며 seed별 단일 삭제 625조합 모두에서 양성(625/625), "
        "PAE A→B DiD는 −2.45 Å·−3.75 Å(625/625 음성)다. 점추정의 +0.05 «seed 강화»는 5^8 = <b>390,625</b> 단일 삭제 조합 검사(최소 −0.030, 최대 +0.200; "
        "양성 379,985, 동률 2,560, 음성 8,080)로 <b>기각</b>한다. seed 일치 S2/S3 대조는 두 단백질·두 seed 모두에서 native 중앙값 ipTM보다 높다"
        "(Δ +0.040~+0.400; 18/25–25/25; native 참조 DiD S2 +0.060[535/625]·+0.090, S3 +0.280·+0.360[625/625]). S2/S3는 CGU를 보존(660/660; 12/12)하고 "
        "UCGU·UACC를 만들며(3/3), S3에는 내부 3-bp 줄기 후보(ViennaRNA 1.2189%)가 있어 서열 제약·잔여 구조적 혼란이 특정 인식 모티프나 생물학적 결합 선호로의 "
        "귀속을 배제한다. 결론의 상한: «두 AF3 seed에서 이염기 보존 대조 S2·S3의 상대 순위가 A0A0E0RS31과 I1RW29 사이에서 역전되었고, 중앙값 pairwise-ipTM "
        "상호작용 대비는 +0.22·+0.27로 seed별 625조합 모두 양성이었다 — 이는 예측된 계면 신뢰도의 재현 가능한 단백질 의존적 차이를 지지한다.» "
        "국소 &lt;2.0 Å 중첩 18/20 모델·120쌍(38쌍 &lt;1.5 Å, 최소 0.61 Å)이 <code>has_clash = 0.0</code> 20/20 아래에 있다. 추론적 p-값은 없다. "
        "<b>v1.5.0은 GitHub main에 공개(commits 2371271 → 8699d4b; Release v1.0.0·기존 DOI 유지; v1.5.0 Release·Zenodo 없음).</b>", "abstract"))
    st.append(P(
        "<b>v1.5.0 seed 186005 addendum (2026-12-30 저녁; A0A0E0RS31 × {S2, S3} seed 186005, 2작업 × 5모델 = 10 신규 모델, 전부 template-free, 전체 95 고유 모델, 19작업 × 5).</b> "
        "독립 재현 시드 186005에서 중앙값 ipTM은 S2 <b>0.320</b>(범위 0.270–0.470; PAE A→B 8.20 Å) · S3 <b>0.630</b>(0.560–0.740; PAE 3.80 Å), "
        "Δ(S3 − S2) <b>+0.310</b> → 세 시드 Δ <b>+0.120/+0.220/+0.310</b>. 실질 n = 3 시드(186005 native 미실행; 3/3 양성에 대한 정확 양측 부호검정 p=0.25), "
        "격차 확대는 S2 하락(0.420 → 0.320 vs S3 0.640 → 0.630)이 주도, S3 고유 G·U wobble 3-bp 줄기 후보(U2–A11·A3–U10·U4–G9; 고리 4 nt)는 미통제. "
        "국소 &lt;2.0 Å 중첩 9/10 모델·30쌍(5쌍 &lt;1.5 Å, 최소 0.83 Å)이 <code>has_clash = 0.0</code> 10/10 아래에 있다. 결합 친화도·새 모티프·DUF6590 촉매 활성·원 #186 반증 주장 없음. "
        "상세: README §2.9·<code>docs/v150_seed186005_supplement_2026-12-30.md</code>·<code>results/v150_seed186005_summary.json</code>.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P(
        "<b>키워드:</b> Claude Conjecture #186 · <i>Fusarium graminearum</i> · A0A0E0RS31 · DUF6590 (PF20233) · AU|ACGUU 7-nt RNA 모티프 · "
        "I1RW29 paralog · AlphaFold 3 · AlphaFold Server · 템플릿-프리 · 조성 동일 셔플 RNA 대조 · gene-swap 대조 · has_clash · ranking_score", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #186 독립 컴퓨테이션 감사 — DUF6590(A0A0E0RS31) × AU|ACGUU RNA의 AF3 3조건 15모델: native · 조성 동일 셔플 RNA · 모티프 부재 paralog I1RW29 교환 (template-free) · v1.3.0 보충: AF3 2×2 요인설계 5작업 × 5모델 = 25모델 · v1.4.0 보충: 이염기 보존 S2/S3 대조 + I1RW29 shuf 186003 5작업 × 5모델 = 25모델 · v1.5.0 보충: 2×2×2 seed-186003 완성 4작업 × 5모델 = 20모델 · seed 186005 addendum: A0A0E0RS31 × {S2, S3} 2작업 × 5모델 = 10모델"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} (v1.5.0 GitHub main: 2371271 2×2×2 seed 186003 → 8699d4b seed 186005 addendum; 공개 기록 v1.0.0) · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음 · <code>publish/conj186-auacguu-rna-audit/</code>"],
        ["상태 · DOI", "v1.5.0 보충(2026-12-30 KST; <b>GitHub main 반영 2371271 → 8699d4b; Release v1.0.0·기존 DOI 무변경, v1.5.0 Release·Zenodo 없음</b>) — 65기존 + 20신규 = 85 고유 모델, 2×2×2 코어 40모델 + seed 186005 addendum 10모델(전체 95 고유 모델, 19작업 × 5; 중앙 ipTM S2 0.320·S3 0.630, Δ(S3 − S2) +0.310 → 세 시드 +0.120/+0.220/+0.310; 부호검정 p=0.25; S3 고유 G·U wobble 3-bp 줄기 후보 U2–A11·A3–U10·U4–G9 미통제). v1.4.0 보충(2026-12-29 KST; <b>GitHub main 반영 0e701e5; Release v1.0.0·기존 DOI 무변경, v1.4.0 Release·Zenodo 없음</b>) — v1.2.0 코어 15모델·v1.3.0 25모델 수치 무변경. v1.3.0은 이후 GitHub main에 fast-forward 반영됨(2026-12-29 13:15 KST; e99a281). v1.2.0 수학·통계 교정(2026-12-28 KST; GitHub main 반영 2011dc47). 공개 기록 v1.0.0: GitHub Release v1.0.0(id 500668240) · Zenodo record 25713266(Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265). 동반 방법론 프리프린트: DOI 10.5281/zenodo.25705162 (Concept 10.5281/zenodo.25705161; 참조 [2])"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-30 (KST): Phase 1 서열·기록 스냅샷 + v1.2.0 AF3 3작업(2026-12-28) + v1.3.0 AF3 5작업(2026-12-29 낮) + v1.4.0 AF3 5작업(2026-12-29 저녁) + v1.5.0 AF3 4작업(2026-12-30)"],
        ["v1.5.0 보충 (2×2×2 seed-186003)", "2026-12-30 AF3 4작업 × 5모델 = <b>20 신규 모델</b>, 전부 <code>useStructureTemplate: false</code>·<code>has_clash = 0.0</code> 20/20: S2 <code>AUAUAUCGUUACCUC</code>·S3 <code>AUAUUAUCGUACCUC</code> × A0A0E0RS31·I1RW29(seed 186003). 중앙값 ipTM: A·D2-3 0.42 · A·D3-3 0.64 · I·D2-3 0.52 · I·D3-3 0.47. S3 − S2 ΔipTM: A0A0E0RS31 +0.120(186001)·+0.220(186003), I1RW29 −0.100·−0.050; DiD <b>+0.220</b>·<b>+0.270</b>(625/625 양성), PAE DiD −2.45·−3.75 Å(625/625 음성); seed 강화(+0.05)는 390,625조합 검사(최소 −0.030, 최대 +0.200; 양성 379,985, 동률 2,560, 음성 8,080)로 기각. 열거 660→12→3→2; CGU 660/660; UCGU·UACC 3/3. 국소 &lt;2.0 Å 중첩 18/20·120쌍(38쌍 &lt;1.5 Å, 최소 0.61 Å). 입력 <code>inputs/v150/</code>, 데이터 <code>results/v150_*</code>, 그림 6, 보충 S3·부록 F."],
        ["v1.5.0 seed 186005 addendum", "2026-12-30 저녁 AF3 2작업 × 5모델 = <b>10 신규 모델</b>, 전부 <code>useStructureTemplate: false</code>·<code>has_clash = 0.0</code> 10/10: A0A0E0RS31 × S2 <code>AUAUAUCGUUACCUC</code>·S3 <code>AUAUUAUCGUACCUC</code> (seed 186005; native·I1RW29 미실행). 중앙값 ipTM S2 <b>0.320</b>(0.270–0.470; PAE 8.20 Å)·S3 <b>0.630</b>(0.560–0.740; PAE 3.80 Å), Δ(S3 − S2) <b>+0.310</b> → 세 시드 Δ +0.120/+0.220/+0.310. 실질 n = 3 시드(정확 양측 부호검정 p=0.25); S2 하락(0.420 → 0.320)이 격차 확대 주도; S3 고유 G·U wobble 3-bp 줄기 후보(U2–A11·A3–U10·U4–G9; 고리 4 nt) 미통제; 국소 &lt;2.0 Å 중첩 9/10·30쌍(5쌍 &lt;1.5 Å, 최소 0.83 Å)이 <code>has_clash = 0.0</code> 아래. 입력 <code>inputs/v150_186005/</code>, 데이터 <code>results/v150_seed186005_*</code>, <code>docs/v150_seed186005_supplement_2026-12-30.md</code>, README §2.9."],
        ["v1.4.0 보충 (S2/S3·I1 shuf3)", f"2026-12-29 저녁 AF3 5작업 × 5모델 = <b>25모델</b>, 전부 <code>useStructureTemplate: false</code>·<code>has_clash = 0.0</code> 25/25: 이염기 보존 대조 S2 <code>AUAUAUCGUUACCUC</code>·S3 <code>AUAUUAUCGUACCUC</code>(× A0A0E0RS31·I1RW29, seed 186001) + I1RW29×shufRNA seed 186003. 중앙값 ipTM: A·S2 0.43 · A·S3 0.55 · I·S2 0.54 · I·S3 0.44 · I·Sh3 0.42. A0A0E0RS31 ΔipTM +0.200(S2)·+0.320(S3); <b>정정 ①</b> I1RW29 native 186003 0.430 vs shufRNA 186003 0.420 = ΔipTM <b>−0.010</b>(평균 +0.004; −0.040~+0.030) — 부분 재현. 공통 편향: UCGU·UACC 생성, CGU 보존(12/12), S3 내부 3-bp(U2–A11·A3–U10·U4–G9). ViennaRNA 2.8.0 자유 RNA: MFE 0.00·비결합 99.01/98.14/96.61/97.30%·줄기 0.6455%/1.2189%. 국소 &lt;2.0 Å 중첩 22/25·137쌍(41쌍 &lt;1.5 Å, 최소 0.46 Å). 입력 <code>inputs/v140/</code>, 데이터 <code>results/v140_*</code>, 그림 5, 보충 S2·부록 E."],
        ["v1.3.0 보충 (2×2)", "2026-12-29 AF3 5작업 × 5모델 = <b>25모델</b>, 전부 <code>useStructureTemplate: false</code>·<code>has_clash = 0.0</code> 25/25: A0A0E0RS31×native(<b>186003</b>), A0A0E0RS31×shufRNA(<b>186001·186003</b>), I1RW29×native(<b>186001</b>), I1RW29×shufRNA(<b>186001</b>) — 미실행 4번째 칸(I1RW29×shufRNA) 완성. 중앙값 ipTM: A0A0E0RS31 native 0.24 vs shufRNA 0.46 / I1RW29 native 0.40 vs shufRNA 0.47; 5×5 교차쌍 23/25·24/25·21/25 shufRNA 우위; seed 186001 상호작용 DiD <b>+0.160</b> (625조합 <b>+0.050~+0.205</b>, 625/625 양성). 단일 shufRNA 말단 3-bp WC 역상보(C1–G15, A2–U14, U3–A13; 50,400/3,153,150 = <b>1.60%</b>, 사후 빈도) 명시. 입력 <code>inputs/v130/</code>, 데이터 <code>results/v130_*</code>, 그림 4."],
        ["난제", "Claude Conjecture <b>#186</b> · 버전 1 (2026-12-17T16:20:51Z) · <b>conjecture (Open)</b> · <code>content_sha256 21c08e1e…9fe3</code> · 제목 “Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments”"],
        ["대표 단백질", "A0A0E0RS31 425 aa (FGRAMPH1_01T04499; <b>EMBL CDS CEF74056.1: 9 exon, 총 CDS 1,278 nt, 전체 범위 6,119,917–6,121,664</b> [첫 exon 6,119,917..6,120,253 = 337 nt]; DUF6590 259–403; disordered 70–149, 199–233; <i>F. graminearum</i> PH-1) · 하류 stop+93 nt에 DNA ATACGTT"],
        ["paralog 대조", "I1RW29 364 aa (FGRAMPH1_01T10073; DUF6590 204–291; disordered 11–33) — <b>하류 741 nt에 모티프 없음</b> · 전장 identity 16.2% (최고 국소 블록 23.6%) · 두 번째 DUF6590 복사본"],
        ["15-nt RNA", "<b>native</b> <code>AUAUAUACGUUCCUC</code>(5′ flank AUAU + <b>AUACGUU</b> nt 5–11 + 3′ flank CCUC; 절단 본드 U6|A7) · <b>shufRNA</b> <code>CAUUCUAAUCUCAUG</code>(A4 U6 C4 G1 동일 조성) · <b>1ntmutRNA</b> <code>AUAUAUAGGUUCCUC</code>(C8→G8) 미실행"],
        ["AF3 입력", "v1.2.0 제출 3작업 JSON(v3, dialect <code>alphafoldserver</code>, 전부 <code>useStructureTemplate: false</code>): native(<b>186001</b>, 440 tok), shufRNA(<b>186002</b>, 440 tok), paralog(<b>186003</b>, 379 tok) — 각 5모델 = <b>15모델</b>. 미실행: 1ntmutRNA 186004. | v1.3.0 보충 5작업: <code>inputs/v130/</code> JSON 5종(동일 형식) — 각 5모델 = <b>25모델</b> | v1.4.0 보충 5작업: <code>inputs/v140/</code> JSON 5종(동일 형식) — 각 5모델 = <b>25모델</b> | v1.5.0 보충 4작업: <code>inputs/v150/</code> JSON 4종(seed 186003, 동일 형식) — 각 5모델 = <b>20모델</b>"],
        ["템플릿", "<b>v1.2.0 3개 + v1.3.0 5개 + v1.4.0 5개 + v1.5.0 4개 출력 폴더 모두 <code>templates/</code> 없음; 85/85 mmCIF(15+25+25+20)에서 <code>_ma_template</code> 행 0</b>"],
        ["체인 귀속 (모델별 검증)", "<b>A = 단백질 (425 aa A0A0E0RS31 / 364 aa I1RW29) · B = 15-nt RNA</b> — 제출 순서 그대로, <b>AF3 체인 재배치 없음</b> · 토큰 440 / 379 · 원자 A 3,375 / 2,912 · B 312 (v1.2.0 15/15 + v1.3.0 25/25 + v1.4.0 25/25 + v1.5.0 20/20 별도 재검증; 제출 순서 [proteinChain, rnaSequence] → 출력 A=단백질, B=RNA)"],
        ["라이선스", "문서·표·그림·스크립트·파생 데이터 CC BY 4.0 (<code>LICENSE</code>, <code>LICENSE-DATA</code>) · AF3 파생 지표는 AlphaFold Server Output Terms of Use(<code>terms_of_use.md</code>)"],
        ["정직성 고지", "선행 감사 0팀(범위 한정); 원문 RNA-seq 통계 미재계산; 단일 seed(5 확산 표본 = 실질 n=1/조건; 5/5·25/25·17/29는 탐색적 기술 분리); 15-nt RNA; 1ntmut 미실행; native vs 셔플 완전분리 0/29; paralog 17/29 (paralog 우세 14·native 우세 2[DUF pLDDT, &lt;2.0 Å 겹침 수]·무방향 1), shuf-vs-paralog 12/29 모두 그 부분집합; DUF 한정 2.0–3.5 Å 접촉 native 31–59·shuf 0–113·paralog 66–116 &lt;2.0 Å 겹침 있는 모델 제외 시 paralog 0개; <code>has_clash = 0.0</code>은 전역 임계치 플래그이며 겹침 없음 보증 아님(10/15 &lt;2.0 Å 국소 중첩); ranking_score top/median/mean = paralog 3위/2위/평균 0.002 차; 결합·친화도 주장 아님; 습식 없음 | <b>v1.3.0 보충:</b> 단일 shufRNA 말단 3-bp WC 역상보(C1–G15·A2–U14·U3–A13; 1.60%, 사후 빈도·유의확률 아님), 국소 <2.0 Å 중첩 23/25 모델·154쌍·49쌍 &lt;1.5 Å·최소 0.30 Å, seed 배분 불균형(2/3/2/1), ranking_score에 0.8·ipTM 포함(독립 검증 아님), 추론적 p-값 없음, 생물학적 특이 인식 자체를 기각하지 않음"],
        ["감사 범위 한계", "이 감사는 (a) DUF6590의 실제 nuclease 활성, (b) AUACGUU 서열 특이성, (c) 자기 전사체(self-transcript) 선호, (d) circRNA 생합성 기전, (e) I1RW29 결합 친화도 우위를 <b>판정할 수 없다</b> — v1.2.0 15모델, v1.3.0 25모델(AF3 2×2), v1.4.0 25모델(S2/S3 이염기 대조·I1 shuf 186003), v1.5.0 20모델(2×2×2 seed-186003)의 예측 신뢰도 차이만 보고한다."],
        ["v1.5.0 보충 한계", "작업당 seed 1개(5 확산 표본 = 의사반복; AF3 m0–m4는 순위 모델), 추론적 p-값·대응검정 없음. 교차쌍 25쌍은 10모델 재사용(25 독립 관측 아님). seed 강화(+0.05)는 390,625조합 검사로 기각(최소 −0.030, 최대 +0.200; 양성 379,985, 동률 2,560, 음성 8,080). native 참조 DiD S2 186001은 535/625 > 0, 12 동률, 78 &lt; 0 — 완전 분리 아님. S2/S3는 CGU 보존(660/660; 12/12)·UCGU/UACC 생성(3/3)·S3 내부 3-bp(ViennaRNA 1.2189%, 기존 계산 인용) 한계로 AUACGUU 전체 모티프 필요성 대조군에 한정 — 특정 인식 모티프·생물학적 결합 선호로의 귀속 금지. ranking_score는 0.8·ipTM 포함(독립 검증 아님). 국소 &lt;2.0 Å 중첩 18/20·120쌍(38쌍 &lt;1.5 Å, 최소 0.61 Å). 결합·친화도 측정 아님."],
        ["v1.4.0 보충 한계", "작업당 seed 1개(5 확산 표본 = 의사반복; AF3 m0–m4는 순위 모델), 추론적 p-값·대응검정 없음. S2/S3는 UCGU·UACC 생성·CGU 보존(12/12)·S2 CGUU 보존·S3 내부 3-bp(U2–A11·A3–U10·U4–G9) 한계로 <b>AUACGUU 전체 모티프 필요성 대조군</b>에 한정(일반적 비특이성 증명 아님). 자유 RNA 2차구조는 단백질 결합 상태가 아님. I1RW29 S2/S3는 seed 186003 미실행. ranking_score는 0.8·ipTM 포함(독립 검증 아님). 국소 &lt;2.0 Å 중첩 22/25·137쌍. 결합·친화도 측정 아님."],
        ["후속 실험 (v1.3.0에서 실행)", "v1.2.0의 계획(기존 Native·Paralog 입력 교차 seed 반복 2회 AF3 shot, 2026-12-29 09:00 KST 예정)은 <b>2026-12-29 v1.3.0 보충으로 실행 완료</b> — 5작업 × 5모델 = 25모델(A0A0E0RS31×native 186003; A0A0E0RS31×shufRNA 186001·186003; I1RW29×native 186001; I1RW29×shufRNA 186001). 1ntmutRNA(186004)·단백질 단독 apo는 여전히 미실행."],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.7, leading=8.9)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.5.0</b>", f"2026-12-30<br/><b>업데이트: {UPDATE_TS}</b>",
         "<b>GitHub main 반영(2371271 → 8699d4b; Release v1.0.0·기존 DOI 무변경; v1.5.0 Release·Zenodo 없음).</b> "
         "2026-12-30 AF3 4작업 × 5모델 = <b>20 신규 모델</b>(전부 template-free·has_clash 0.0): S2/S3 × A0A0E0RS31·I1RW29, seed 186003 — 2×2×2 코어(8세포 × 5 = 40모델) 완성, 2×2×2 시점 전체 85 고유 모델. "
         "두 seed 모두에서 S3 − S2 순위 역전(A0A0E0RS31 +0.120/+0.220; I1RW29 −0.100/−0.050); DiD +0.220·+0.270(625/625 양성), PAE DiD −2.45·−3.75 Å(625/625 음성); "
         "seed 강화 +0.05는 390,625조합 검사(최소 −0.030, 최대 +0.200; 양성 379,985, 동률 2,560, 음성 8,080)로 기각; native 참조 DiD S2 +0.060(535/625)·+0.090, S3 +0.280·+0.360; "
         "열거 660→12→3→2, CGU 660/660, UCGU·UACC 3/3, S3 내부 3-bp(ViennaRNA 1.2189%); 국소 &lt;2.0 Å 중첩 18/20·120쌍(38쌍 &lt;1.5 Å, 최소 0.61 Å). "
         "허용 vs 금지 주장 표·상한 결론(영문) 명시; 보충 S3·부록 F·그림 6 추가; v1.2.0·v1.3.0·v1.4.0 수치 무변경. "
         "<b>seed 186005 addendum:</b> A0A0E0RS31 × {S2, S3} 2작업 × 5 = <b>10 신규 모델</b>(전체 95 고유 모델, 19작업 × 5; template-free·has_clash 0.0 10/10), 중앙 ipTM S2 0.320·S3 0.630, Δ(S3 − S2) +0.310 → 세 시드 +0.120/+0.220/+0.310, 실질 n = 3 시드(정확 양측 부호검정 p=0.25), S2 하락(0.420 → 0.320)이 격차 확대 주도, S3 고유 G·U wobble 3-bp 줄기 후보(U2–A11·A3–U10·U4–G9) 미통제, 국소 &lt;2.0 Å 중첩 9/10·30쌍(5쌍 &lt;1.5 Å, 최소 0.83 Å)이 has_clash = 0.0 아래; README §2.9·docs/v150_seed186005_supplement_2026-12-30.md·results/v150_seed186005_summary.json."],
        ["<b>v1.4.0</b>", f"2026-12-29 저녁<br/><b>업데이트: {UPDATE_TS}</b>",
         "<b>GitHub main 반영(0e701e5; Release v1.0.0·기존 DOI 무변경; v1.4.0 Release·Zenodo 없음).</b> "
         "저녁 AF3 5작업 × 5모델 = <b>25모델</b>(전부 template-free·has_clash 0.0): 이염기 보존 대조 RNA S2 <code>AUAUAUCGUUACCUC</code>·S3 <code>AUAUUAUCGUACCUC</code> × A0A0E0RS31·I1RW29(seed 186001) + I1RW29×shufRNA seed 186003. "
         "A0A0E0RS31: 모든 대조 우세(shuf 186001 +0.230·186003 +0.220·S2 +0.200·S3 +0.320; S3 25/25, 삭제 민감도 +0.305~+0.360). "
         "I1RW29: shuf 186001 +0.070(21/25)이나 seed 186003 ΔipTM −0.010(native 0.430 vs shufRNA 0.420; 평균 +0.004; −0.040~+0.030) — 부분 재현(정정 ①). "
         "DiD +0.160/+0.230/+0.060/+0.280. S2/S3는 UCGU·UACC 생성·CGU 보존(12/12)·S3 내부 3-bp(U2–A11·A3–U10·U4–G9) 한계 명시; ViennaRNA 2.8.0 자유 RNA MFE 0.00·비결합 96.61–99.01%·줄기 ≤1.22%; 국소 <2.0 Å 중첩 22/25·137쌍; 독립 95모델 감사 판정 반영(GO). "
         "v1.2.0·v1.3.0 수치 무변경; 보충 S2·부록 E·그림 5 추가."],
        ["<b>v1.3.0</b>", f"2026-12-29<br/><b>업데이트: {UPDATE_TS}</b>",
         "<b>GitHub main에 fast-forward 반영(e99a281; Release v1.0.0·기존 DOI 무변경; v1.3.0 Release·Zenodo 없음).</b> "
         "AF3 2×2 요인설계 5작업 × 5모델 = <b>25모델</b>(2026-12-29, 전부 template-free·has_clash 0.0): A0A0E0RS31×native 186003 / A0A0E0RS31×shufRNA 186001·186003 / I1RW29×native 186001 / I1RW29×shufRNA 186001 — 4번째 칸 완성. "
         "shufRNA가 두 단백질 모두에서 native보다 높은 계면 예측 신뢰도(중앙값 ipTM A0A 0.46 vs 0.24; I1 0.47 vs 0.40; min PAE 9.15 vs 14.2 Å / 5.1 vs 7.7 Å), 5×5 교차쌍 23/25·24/25·21/25, seed 186001 DiD +0.160(625조합 +0.050~+0.205, 625/625 양성) — AUACGUU 선택적 인식 지지 안 함, 생물학적 특이 인식 자체를 기각하는 단계 아님. "
         "단일 shufRNA 한계(말단 3-bp WC 역상보 C1–G15·A2–U14·U3–A13; 50,400/3,153,150 = 1.60%, 사후 빈도), 국소 <2.0 Å 중첩 23/25·154쌍(49쌍 <1.5 Å, 최소 0.30 Å), ranking_score에 0.8·ipTM 포함 한계 명시; 추론적 p-값 없음. v1.2.0 코어 15모델 수치 무변경; 그림 4·부록 D 추가."],
        ["<b>v1.2.0</b>", f"2026-12-28<br/><b>업데이트: {UPDATE_TS}</b>",
         "<b>수학·통계 교정(GitHub main 반영 2011dc47; Release v1.0.0·기존 DOI 무변경; v1.2.0 Release·Zenodo 없음).</b> "
         "fig2·fig3를 중립적 계면 예측 신뢰도·전역 충돌 임계치 용어로 재생성하고 <code>MANUSCRIPT_KO.pdf</code>를 새 그림으로 재빌드; "
         "원 난제의 한계와 감사가 시험할 수 있는 범위 분리; 17/29 방향성 분해(paralog 14·native 2[DUF pLDDT, &lt;2.0 Å 겹침 수]·무방향 1)와 12/12 부분집합 강조; "
         "<code>fraction_disordered</code> 0.53 9모델·0.54 1모델(shufRNA m3) 정정; ranking top/median/mean 병기(paralog 3위/2위/동률); "
         "CEF74056.1 9 exon·1,278 nt·6,119,917–6,121,664 정정; DUF6590 한정 겹침 제거 접촉 민감도 추가; 코드·패키지 재현성 수정; 교차 seed 후속 실험 pending 명시."],
        ["<b>v1.1.0</b>", "2026-12-28<br/><b>2026-12-28 20:45 KST</b>",
         "<b>Major Revision — GitHub main 반영(Release v1.0.0·기존 DOI 무변경; v1.1.0 Release·Zenodo 없음).</b> "
         "초록 내부 불일치 제거(결합·친화도 주장 철회 → 계면 예측 신뢰도만), <code>has_clash = 0.0</code>을 전역 충돌 임계치 이하 국소 중첩으로 재정의, "
         "2.0–3.5 Å 접촉 재계산 병기(native 31–83, shufRNA 0–113, paralog 98–177), 단일 seed(5 확산 표본 = 실질 n=1/조건) 한계 최상단 명시, "
         "5/5·25/25·17/29를 탐색적 기술 분리로 격하, <code>ranking_score</code>를 공식 산식상 순위–계면 지표 불일치로 재정의. "
         "v1.0.0 과학 수치 무변경; 국문 PDF 재빌드(전 페이지 스탬프 갱신)."],
        ["<b>v1.0.0</b>", f"2026-12-28<br/><b>업데이트: {UPDATE_TS}</b>",
         "초기 빌드 — GitHub 공개·Release v1.0.0(id 500668240)·Zenodo record 25713266(Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265). "
         "1단계 서열·좌표 재확인(HG970332.2 ATACGTT 6,119,823–6,119,817, stop+93 nt; HG970333.1 하류 모티프 부재; 선행 감사 0팀 범위 한정). "
         "<b>AF3 3조건 × 5모델 = 15모델</b>(native 186001; shufRNA 186002; paralog 186003) — 전부 <code>useStructureTemplate: false</code>, "
         "<code>_ma_template</code> 0행; 출력 mmCIF·토큰 수로 체인 귀속 확인. 1ntmutRNA(186004)는 NOT EXECUTED 표시. "
         "전 지표 원시 출력에서 재계산 → <code>results/summary_metrics.json</code> (+ CSV 4종). 그림 1–3(300 dpi PNG+PDF), "
         "15모델 전체 표(부록 A), 주장별 판정표(부록 B), 용어·좌표(부록 C), 국문 PDF."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 v1.2.0 3조건(15모델) + v1.3.0 2×2 보충 5작업(25모델) + v1.4.0 S2/S3 보충 5작업(25모델) + v1.5.0 2×2×2 보충 4작업(20모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #186와 원문이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #186(Anthropic, 버전 1, 2026-12-17T16:20:51Z; <code>conjectures.claude.com/genome-gazing/186</code>; "
        "status conjecture/Open; <code>content_sha256 21c08e1e573ff90a051c82ade38ff0f669894cf0a5a994ea1c0f7740e9ef9fe3</code>)는 "
        "«일부 사상균의 미지의 nuclease가 7-nt 모티프 <b>AU|ACGUU</b>의 두 번째 본드에서 mRNA를 절단하고 상류 조각이 원형이 된다»고 제안한다[1]. "
        "원문의 근거 블록: <i>F. graminearum</i> RNA-seq에서 221개 AU|ACGUU 자리의 1,181개 원형 junction(<i>N. crassa</i> 406, "
        "<i>T. reesei</i> 278, <i>F. asiaticum</i> 246; 9 nt 떨어진 대조 1–2개); 16,384개 7-mer 중 junction 비율 1위(3종; <i>N. crassa</i> "
        "junction/온전 read 비율 3위); template-switching 대조 33 mates vs 기대 683; <i>Clonostachys</i> 5′-end 라이브러리 87/204 "
        "모티프 자리(43%)에서 ≥4× 배경 vs 전체 1.2%; coding sequence 보존 248 vs 기대 52.8(최대 75, Dothideomycetes+Leotiomycetes), "
        "다른 Sordariomycetes 254 vs 52; 그리고 마지막 근거 블록에서 Sordariomycetes 유전자 중 stop codon 뒤 400 nt 내에 AU|ACGUU가 "
        "가장 자주 따르는 유전자가 <b>DUF6590</b>(Pfam PF20233; 31/54 genus vs 기대 1.6; 다음 유전자 14/53; 103 copy 중 33)이며, "
        "서열특이 endoribonuclease MazF와 유사한 fold로 <i>예측</i>된다는 진술과 <i>Clonostachys</i> DUF6590 mRNA 자체의 5′-end "
        "peak(모티프 756 reads vs 상류 8곳 0–5)가 제시된다. 원문은 스스로 한계(DUF6590은 nuclease로 미검증; junction은 DUF6590 유무를 "
        "추종하지 않음; <i>Ampelomyces</i>에 유전자 없어도 자리 보존)를 명시한다. 원문 본문에는 <b>AlphaFold/ESMFold 구조 모델이 없다</b>.", "body"))
    st.extend(h2("1.2 이 감사의 범위 — 무엇을 주장하고 무엇을 주장하지 않는가"))
    st.append(P(
        "이 감사는 2단계다. <b>1단계</b>는 공개 게놈 기록에서 A0A0E0RS31 하류의 모티프·좌표와 15-nt RNA 설계를 재유도하고, 같은 게놈 "
        "두 번째 DUF6590 복사본 I1RW29의 모티프 부재를 확인하며, 스카우팅 시점의 선행 감사 확인 범위를 정직하게 기록한다. <b>2단계</b>는 "
        "AlphaFold Server v3(template-free)로 (N) <b>native</b> A0A0E0RS31 + 15-nt RNA AUAUAUACGUUCCUC, (S) <b>shufRNA</b> "
        "A0A0E0RS31 + 조성 동일 셔플 CAUUCUAAUCUCAUG, (P) <b>paralog</b> I1RW29(모티프 부재) + native RNA를 각 5모델씩 비교한다 "
        "(조건당 seed 1개 — 5모델은 한 seed의 확산 표본 5개, 실질 n = 1/조건). "
        "네 번째 입력인 1nt 변이 RNA(<b>1ntmutRNA</b>, C8→G8, seed 186004)는 준비만 하고 <b>실행하지 않았다</b>. 원문의 RNA-seq 통계는 "
        "재계산하지 않았고, 한 대표 locus의 구조 검증만 수행했다.", "body"))
    st.append(P(
        "<b>주장하는 것:</b> (i) HG970332.2에서 ATACGTT가 A0A0E0RS31 stop codon 하류 93 nt(94번째 염기)에 있고 I1RW29 하류에는 없다; "
        "(ii) template-free AF3에서 native 모티프 RNA는 조성 동일 셔플보다 높은 계면 예측 신뢰도를 보이지 않고, 모티프 없는 paralog I1RW29가 "
        "같은 native RNA에서 A0A0E0RS31보다 높은 계면 예측 신뢰도를 보인다(탐색적 기술 5-vs-5 분리); "
        "(iii) <code>has_clash = 0.0</code> 전역 플래그는 10/15 모델의 2.0 Å 미만 국소 중첩을 표시하지 않는다(전역 충돌 임계치 이하); "
        "(iv) AF3 <code>ranking_score</code>는 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>(has_clash = 0)에서 "
        "예상되는 대로 계면 지표와 불일치한다 — 가장 높은 계면 신뢰도 조건(paralog)이 최고 모델 기준 최하위로 채점된다(중앙값 2위; 평균은 native와 0.002 차; 알고리즘 결함 아님). "
        "<b>주장하지 않는 것:</b> 난제의 반증, 생체 내 절단 부재, 결합·촉매 부재, 결합 강도·친화도(AF3는 결합·친화도를 측정하지 않음), "
        "DUF6590의 인과적 효소 동정, 우선권, 원문 RNA-seq 통계의 재현. "
        "<b>이 감사가 판정할 수 없는 것:</b> (a) DUF6590의 실제 nuclease 활성, (b) AUACGUU 서열 특이성, (c) 자기 전사체 선호, (d) circRNA 생합성 기전, (e) I1RW29 결합 친화도 우위 — 세 단일-seed 입력 사이의 AF3 예측 신뢰도 차이만 보고한다. "
        "<b>계획된 후속 실험(대기 — 아직 실행 안 함):</b> 기존 Native·Paralog 입력의 교차 seed 반복(2회 AF3 shot, 2026-12-29 09:00 KST 예정)으로 seed 분산과 단백질 고유 차이를 분리한 뒤 1-nt 교체·길이 절단을 시도한다.", "body"))
    st.append(P(
        "<b>문맥 한 줄.</b> 다른 난제 #301은 1회 AF3 음성(ipTM 0.12, 접촉 0쌍)을 보였으나 #301은 이 감사에 포함되지 않으며 그 결과를 "
        "여기에 결합하지 않는다.", "body"))

    # ================= Ⅱ. Phase 1 =================
    st.extend(h1("Ⅱ", "1단계 — 서열·좌표·기록 범위 (2026-12-28)"))
    st.extend(h2("2.1 선행 독립 감사 — 0 (범위 한정)"))
    t_prior = [
        ["소스", "쿼리 / 범위", "결과"],
        ["DataCite", "3쿼리(`\"Claude Conjecture 186\"`, `\"#186\"`, `\"genome-gazing/186\"`)", "0"],
        ["Zenodo API", "`\"Claude Conjecture 186\"`", "0"],
        ["GitHub", "`claude conjecture` repo 검색 128건(2페이지)", "0 (#186 무관 1건) · issues 0 · code 검색 401(미인증, 미확인)"],
        ["Europe PMC", "`\"Claude Conjecture\"` + 186", "0"],
        ["OpenAlex / Crossref", "광역 검색", "무관 제목뿐 (전담 감사 0)"],
        ["허브·EvoMeter·Pinho", "허브 README 15개 라이브 재수취 · 131건 · 100건", "#186 미출현"],
        ["웹 검색", "1회 쿼리", "전담 감사 0"],
    ]
    st.extend(table_split(3, "선행 독립 감사 라이브 확인 (5차 웨이브 스카우팅 2026-12-28 17:37–18:00 KST)", make_table(t_prior, [74, 190, 239], font_size=6.3, leading=8.4)))
    st.append(P("판정: 확인한 공개 인덱스 범위에서 선행 전담 감사 <b>0팀</b>(우선권 주장 아님). GitHub code 검색은 미인증 401로 미확인, OpenAlex/Crossref 히트는 무관 제목뿐이었다. 5차 스카우팅 시점의 확인 범위를 그대로 기록하며, 그 이후의 신규 공개는 미확인이다.", "body"))

    st.extend(h2("2.2 서열 회수와 좌표 — HG970332.2 vs HG970333.1"))
    t_prov = [
        ["단계", "결과"],
        ["유전자 / 단백질", "<i>F. graminearum</i> PH-1 A0A0E0RS31 (425 aa; FGRAMPH1_01T04499; <b>EMBL CDS CEF74056.1: 9 exon, 총 CDS 1,278 nt, 전체 범위 6,119,917–6,121,664</b>, complement; 첫 exon 6,119,917..6,120,253 = 337 nt; HG970332.2)"],
        ["stop codon", "6,119,917–6,119,919 (complement 가닥, gene direction)"],
        ["하류 창", "HG970332.2 6,119,400–6,119,920 (plus 가닥 521 nt; gene direction 역상보 521 nt)"],
        ["모티프 (DNA / RNA)", "<b>ATACGTT / AUACGUU</b> — minus 가닥 6,119,823–6,119,817; rc index 97 (1-based)"],
        ["stop으로부터 거리", f"<b>{PROV['bases_between_stop_and_motif']} nt</b> (모티프 시작 = stop 이후 {PROV['motif_starts_at_nth_base_after_stop']}번째 염기)"],
        ["15-nt RNA 설계", f"6,119,827–6,119,813 → <b>{DES['native_rna']}</b> (5′ flank AUAU + <b>AUACGUU</b> nt 5–11 + 3′ flank CCUC; 절단 본드 U6|A7 = U2|A3)"],
        ["조성 동일 셔플", f"<b>{DES['shuf_rna']}</b> — 동일 조성 A4 U6 C4 G1; AUACGUU 없음"],
        ["1-nt 변이 대조", f"<b>{DES['not_executed_1ntmut_rna']}</b> (C8→G8) — 준비만, <b>NOT EXECUTED</b> (seed 186004)"],
        ["paralog I1RW29 하류", "HG970333.1 1,565,400–1,566,140 (gene direction 741 nt): <b>ATACGTT 없음, ACGUU 없음</b>"],
    ]
    st.extend(table_split(4, "서열 회수·좌표 재유도 (스크립트 <code>provenance_checks()</code>가 포장 FASTA에서 재계산)", make_table(t_prov, [94, 409], font_size=6.3, leading=8.4)))
    st.append(P(
        "<b>좌표 정정(v1.2.0).</b> 이전 판본은 6,119,917..6,120,253을 유전자 전체 범위로 적었으나, 그 337-nt 구간은 <b>첫 exon</b>일 뿐이다. "
        "NCBI/ENA <code>CEF74056.1</code> CDS 주석은 complement 가닥에서 <b>9 exon, 총 CDS 1,278 nt, 전체 게놈 범위 6,119,917–6,121,664</b>다 "
        "(exon: 6,119,917..6,120,253, 6,120,299..6,120,444, 6,120,494..6,120,534, 6,120,587..6,120,682, 6,120,738..6,120,887, 6,120,942..6,120,995, "
        "6,121,055..6,121,267, 6,121,360..6,121,503, 6,121,568..6,121,664). 유전자 시작(stop codon 6,119,917–6,119,919), 모티프까지의 <b>93-nt 간격</b>, "
        "<b>15-nt RNA 추출</b>(6,119,827–6,119,813)은 그대로 유효하다.", "body"))
    st.append(P(
        "좌표 산술은 포장 FASTA <code>data/HG970332_down_6119400_6119920.fa</code>에서 <code>scripts/01_analyze_15models.py</code>가 "
        "재유도했다: 521-nt 창의 역상보 index 97(0-based)이 ATACGTT 첫 염기 → minus 가닥 6,119,920 − 97 = 6,119,823, stop codon 끝 "
        "6,119,917과의 간격 93 nt(6,119,916…6,119,824), 15-nt 추출 rc[93:108] = ATATATACGTTCCTC = AUAUAUACGUUCCUC. HG970333.1 "
        "741-nt 창에는 ATACGTT도 ACGUU도 없다.", "body"))
    st.append(P(
        "<b>1단계 자기반증.</b> (i) 좌표 확인은 한 게놈 빌드(HG970332.2, HG970333.1)와 한 하류 창만 사용했고 다른 isoform/주석 빌드는 "
        "보지 않았다. (ii) 15-nt RNA 길이(4-nt flank)는 설계 선택이며 원문 모티프는 7-nt, 절단 본드는 U2|A3이다. (iii) 원문 RNA-seq 통계"
        "(junction 수, 5′-end 농축, ortholog 보존, genus 수)는 <b>재계산하지 않았고</b> 가설 배경으로만 인용했다. (iv) ‘MazF-like fold’ "
        "진술은 원문의 예측이며 그 근거(Pfam/문헌/fold search)는 원문에 밝혀져 있지 않다.", "body"))

    st.extend(h2("2.3 단백질 배경 — DUF6590 도메인, disordered 영역, paralog"))
    t_prot = [
        ["단백질", "길이", "DUF6590 (PF20233)", "disordered (UniProt)", "EMBL / 유전자"],
        ["<b>A0A0E0RS31</b>", "425 aa", "259–403", "70–149, 199–233", "HG970332.2 / FGRAMPH1_01T04499"],
        ["<b>I1RW29</b>", "364 aa", "204–291", "11–33", "HG970333.1 / FGRAMPH1_01T10073"],
    ]
    st.extend(table_split(5, "대표 단백질과 paralog 대조 (UniProt 스냅샷 <code>data/uniprot_*.json</code>)", make_table(t_prot, [62, 40, 80, 86, 235], font_size=6.3, leading=8.4)))
    st.append(P(
        f"Pairwise 정렬(Biopython PairwiseAligner, BLOSUM62, gap open −11, extend −1): 전장 identity {ALN['global_identity_fraction']*100:.1f}% "
        f"({ALN['global_alignment_columns']} 정렬 열), 최고 국소 블록 {ALN['local_best_block_columns']} aa "
        f"{ALN['local_best_block_identity_fraction']*100:.1f}%(A {ALN['local_best_block_A_range']} / B {ALN['local_best_block_B_range']}). "
        f"두 단백질 모두 DUF6590/PF20233으로 주석되어 있으나 I1RW29는 <b>먼</b> paralog(같은 게놈의 두 번째 DUF6590 복사본)이지 "
        f"가까운 상동체가 아니다. 본 패키지에서 ‘paralog’는 이 gene-swap 대조를 뜻한다. A0A0E0RS31은 추가로 low-complexity/polar/acidic "
        f"주석(70–84, 100–120, 126–135, 209–220)을 가진다.", "body"))

    st.extend(h2("2.4 템플릿-프리 상태와 구조 배경"))
    st.append(P(
        "• A0A0E0RS31·I1RW29 모두 AlphaFold DB 모델(AF-A0A0E0RS31-F1, AF-I1RW29-F1; v6)이 있고 InterPro PF20233의 실험 구조는 0건"
        "(5차 스카우팅에서 확인)이나, 이 감사는 그것들을 사용하지 않았다. 모든 AF3 입력이 <code>useStructureTemplate: false</code>이고, "
        "출력 폴더 3개 모두 <code>templates/</code>가 없으며, <b>15/15 mmCIF에서 <code>_ma_template</code> 행 0</b>이다.<br/>"
        "• 원문이 제시한 MazF-like fold 예측은 여기서 별도로 검증하지 않는다 — 본 감사의 AF3 모델은 현재 서열의 RNA 결합 계면 신뢰도가 "
        "모든 조건에서 낮음을 보여 줄 뿐이다(Ⅲ장).", "body"))

    st.extend(h2("2.5 AF3 입력 설계 — 4종 생성, 3종 실행 · 1종 미실행"))
    t_in = [
        ["키", "seed", "파일", "토큰", "설계", "상태"],
        ["<b>N</b>", "186001", "<code>af3_186_A0A0E0RS31_nativeRNA.json</code>", "440", "A0A0E0RS31 425 aa + native RNA (AU|ACGUU nt 5–11)", "<b>실행</b> (<code>af3_nativeRNA/</code>)"],
        ["<b>S</b>", "186002", "<code>af3_186_A0A0E0RS31_shufRNA.json</code>", "440", "A0A0E0RS31 425 aa + 조성 동일 셔플 RNA", "<b>실행</b> (<code>af3_shufRNA/</code>)"],
        ["<b>P</b>", "186003", "<code>af3_186_I1RW29_nativeRNA.json</code>", "379", "I1RW29 364 aa(모티프 부재 paralog) + native RNA", "<b>실행</b> (<code>af3_I1RW29_nativeRNA/</code>)"],
        ["—", "186004", "<code>not_executed/af3_186_A0A0E0RS31_1ntmutRNA.json</code>", "440", "A0A0E0RS31 + 1-nt 변이 RNA (C8→G8)", "<b>미실행</b>"],
    ]
    st.extend(table_split(6, "AF3 v3 입력 4종 — 실행 3종(440 / 440 / 379 tokens)과 미실행 1종",
                          make_table(t_in, [16, 30, 154, 24, 130, 149], font_size=5.8, leading=7.7)))
    st.append(P(
        "공통 형식: top-level 1-element list · <code>dialect: alphafoldserver</code> · <code>version 3</code> · <code>modelSeeds</code> "
        "문자열 1개 · <code>useStructureTemplate: false</code> · name/stem <code>[A-Za-z0-9_]+</code> · 단백질 1체인 + RNA 1체인"
        "(<code>rnaSequence</code>). 포장 JSON은 제출된 <code>job_request.json</code>과 객체 수준에서 동일하다. 출력 체인 순서는 3작업 모두 "
        "제출 순서 그대로 <b>A = 단백질(425/364 aa), B = 15-nt RNA</b>이며 AF3 체인 재배치는 없다.", "body"))
    st.append(Spacer(1, 4))

    # ================= Ⅲ. Phase 2 =================
    st.extend(h1("Ⅲ", "2단계 — AF3 3조건 × 5모델 = 15모델 (전부 템플릿-프리)"))
    st.extend(h2("3.1 체인 검증 · 템플릿-프리 · 입력 일치"))
    st.append(P(
        "모든 모델은 출력 mmCIF와 full-data JSON에서 검증했다(입력 순서를 가정하지 않음): <b>chain A</b> CA 서열 = 입력 단백질 서열 그대로"
        "(A0A0E0RS31 425 aa; I1RW29 364 aa), <b>chain B</b> P 서열 = 15-nt RNA 설계 그대로(<code>AUAUAUACGUUCCUC</code> 또는 "
        "<code>CAUUCUAAUCUCAUG</code>); 토큰 수 A=425(native·셔플)/364(paralog), B=15(440/379 tokens); 중원자 수 A=3,375/2,912, B=312; "
        "full-data <code>token_chain_ids</code>/<code>atom_chain_ids</code> 수가 mmCIF와 일치; 요약 <code>chain_ids</code> = "
        "[\"A\",\"B\"], <code>chain_pair_iptm[0][1]</code> = <code>iptm</code>. full-data PAE 최소 A→B는 요약 "
        "<code>chain_pair_pae_min</code>과 ±0.05 Å 안에서 일치(full-data PAE 행렬은 0.1 Å 저장, 요약은 소수 2자리). mmCIF "
        "<code>B_iso_or_equiv</code> pLDDT와 full-data <code>atom_plddts</code>는 최대 차이 0.10(평균 ≈0.012, 반올림)이며 pLDDT 지표는 "
        "mmCIF 값을 쓴다. 템플릿-프리: 작업 요청 3/3 <code>useStructureTemplate: false</code>, <code>templates/</code> 디렉터리 0개, "
        "<b>15/15 mmCIF에서 <code>_ma_template</code> 행 0</b>.", "body"))

    st.extend(h2("3.2 조건 요약 — 이중 역전 (계면 예측 신뢰도)"))
    t_sum = [["지표 (5모델 범위, 중앙값)", "N native RNA", "S shufRNA", "P paralog I1RW29 + native RNA"]]
    for key, lab, fmt in [
        ("iptm", "ipTM (chain-pair A–B)", "{:.2f}"),
        ("ptm", "pTM", "{:.2f}"),
        ("pae_min_A_to_B", "PAE A→B 최소 (Å, 낮을수록 좋음)", "{:.1f}"),
        ("pae_median_A_to_B", "PAE A→B 중앙값 (Å)", "{:.1f}"),
        ("pae_median_AA", "단백질 내 PAE 중앙값 (Å)", "{:.1f}"),
        ("plddt_protein_CA", "단백질 Cα pLDDT", "{:.2f}"),
        ("plddt_rna_all", "RNA all-atom pLDDT", "{:.2f}"),
        ("contacts_lt3_5", "단백질–RNA 원자쌍 &lt;3.5 Å", "{:.0f}"),
        ("contacts_lt2_0", "단백질–RNA 원자쌍 &lt;2.0 Å", "{:.0f}"),
        ("min_prot_rna_dist", "최소 단백질–RNA 거리 (Å)", "{:.2f}"),
        ("ranking_score", "ranking_score", "{:.2f}"),
        ("fraction_disordered", "fraction_disordered", "{:.2f}"),
    ]:
        t_sum.append([lab,
                      f"{R('native', key, fmt)} (med {MD('native', key, fmt)})",
                      f"{R('shuf', key, fmt)} (med {MD('shuf', key, fmt)})",
                      f"{R('paralog', key, fmt)} (med {MD('paralog', key, fmt)})"])
    t_sum.append(["ipTM ≥ 0.40 모델", f"{RM_['native']['n_iptm_ge_0_40']}/5", f"{RM_['shuf']['n_iptm_ge_0_40']}/5", f"{RM_['paralog']['n_iptm_ge_0_40']}/5"])
    t_sum.append(["PAE 최소 ≤ 10.0 Å 모델", f"{RM_['native']['n_pae_min_le_10']}/5", f"{RM_['shuf']['n_pae_min_le_10']}/5", f"{RM_['paralog']['n_pae_min_le_10']}/5"])
    t_sum.append(["접촉 &lt;3.5 Å ≥ 100쌍 모델", f"{RM_['native']['n_contacts_lt3_5_ge100']}/5", f"{RM_['shuf']['n_contacts_lt3_5_ge100']}/5", f"{RM_['paralog']['n_contacts_lt3_5_ge100']}/5"])
    t_sum.append(["&lt;2.0 Å 쌍이 있는 모델", f"{RM_['native']['n_models_sub2_gt0']}/5", f"{RM_['shuf']['n_models_sub2_gt0']}/5", f"{RM_['paralog']['n_models_sub2_gt0']}/5"])
    v235 = {c: sorted(m["contacts_lt3_5"] - m["contacts_lt2_0"] for m in MODELS if m["condition"] == c)
            for c in ("native", "shuf", "paralog")}
    t_sum.append(["단백질–RNA 원자쌍 2.0–3.5 Å (&lt;2.0 Å 제외)",
                  f"{v235['native'][0]:.0f}–{v235['native'][-1]:.0f} (med {v235['native'][2]:.0f})",
                  f"{v235['shuf'][0]:.0f}–{v235['shuf'][-1]:.0f} (med {v235['shuf'][2]:.0f})",
                  f"{v235['paralog'][0]:.0f}–{v235['paralog'][-1]:.0f} (med {v235['paralog'][2]:.0f})"])
    st.extend(table_split(7, "조건별 5모델 범위·중앙값과 핵심 개수 (PAE는 full-data, pLDDT는 mmCIF; 2.0–3.5 Å 접촉은 contacts_lt3_5 − contacts_lt2_0)", make_table(t_sum, [138, 122, 122, 121], font_size=5.9, leading=8.0)))
    st.append(P(
        f"<b>역전 1 — native 모티프 RNA vs 조성 동일 셔플 (계면 예측 신뢰도).</b> 모티프를 가진 native RNA는 같은 조성(A4 U6 C4 G1)의 셔플 RNA보다 "
        f"A0A0E0RS31에서 더 높은 계면 예측 신뢰도나 폴딩 신뢰도를 보이지 않는다: ipTM 중앙값 {MD('native','iptm')} vs {MD('shuf','iptm')}(≥0.40 1/5 vs 3/5), "
        f"RNA pLDDT 중앙값 {MD('native','plddt_rna_all','{:.1f}')} vs {MD('shuf','plddt_rna_all','{:.1f}')}, PAE A→B 최소 중앙값 "
        f"{MD('native','pae_min_A_to_B','{:.1f}')} vs {MD('shuf','pae_min_A_to_B','{:.1f}')} Å(셔플 3/5에서 ≤ 9.4 Å), &lt;3.5 Å 접촉 "
        f"중앙값 {MD('native','contacts_lt3_5','{:.0f}')} vs {MD('shuf','contacts_lt3_5','{:.0f}')}(셔플 4/5 모델 83–126 vs native 31–87; &lt;2.0 Å 쌍을 제외한 2.0–3.5 Å 접촉은 "
        f"native 31–83·중앙값 34 vs 셔플 0–113·중앙값 85, 셔플 4/5 모델 81–113). "
        f"형식 비교에서 <b>{CMP['native_vs_shuf']['n_metrics_compared']}개 지표 중 native와 셔플을 완전 5-vs-5로 분리하는 지표는 "
        f"{CMP['native_vs_shuf']['n_metrics_complete_separation']}개</b>(모든 범위가 겹침; 셔플 m4는 ipTM 0.18, PAE 최소 17.8 Å, "
        f"접촉 0쌍의 저신뢰 모델). 따라서 반전은 <b>분포 수준</b>(중앙값·≥0.40 개수·최상위 모델) 반전이며 5-vs-5 완전 분리로 과장하지 않는다(탐색적 기술 분리; 조건당 seed 1개).", "body"))
    st.append(P(
        f"<b>역전 2 — 모티프 부재 paralog I1RW29가 native RNA에서 더 높은 계면 예측 신뢰도(탐색적 기술 5-vs-5 분리).</b> 자신의 하류에 모티프가 없는 두 번째 DUF6590 복사본 "
        f"I1RW29 + 같은 native RNA는 PAE A→B 최소 {R('paralog','pae_min_A_to_B','{:.1f}')} Å vs native {R('native','pae_min_A_to_B','{:.1f}')} Å — "
        f"<b>완전 범위 분리(25/25 교차쌍; 탐색적 기술 분리, 독립 검증 아님)</b>, PAE A→B 중앙값 {R('paralog','pae_median_A_to_B','{:.1f}')} vs {R('native','pae_median_A_to_B','{:.1f}')} Å"
        f"(≈ −10 Å), &lt;3.5 Å 접촉 {R('paralog','contacts_lt3_5','{:.0f}')} vs {R('native','contacts_lt3_5','{:.0f}')}(완전 범위 분리; "
        f"paralog 5/5 ≥ 100), 2.0–3.5 Å 접촉 98–177 vs native 31–83(완전 범위 분리), pTM {R('paralog','ptm')} vs {R('native','ptm')}(25/25), 단백질 Cα pLDDT {R('paralog','plddt_protein_CA')} vs "
        f"{R('native','plddt_protein_CA')}(25/25), ipTM {R('paralog','iptm')} vs {R('native','iptm')}(paralog 우세 23/25 교차쌍). 비교한 "
        f"{CMP['native_vs_paralog']['n_metrics_compared']}개 지표 중 <b>{CMP['native_vs_paralog']['n_metrics_complete_separation']}개가 완전 "
        f"5-vs-5 분리</b>이며, <b>paralog 우세 14 · native 우세 2(DUF 도메인 pLDDT, &lt;2.0 Å 겹침 수) · 무방향 1(<code>fraction_disordered</code>)</b>이다. "
        f"<b>shuf–paralog를 분리하는 12/12 지표는 이 17개의 진부분집합</b>(ptm, PAE 5종, 단백질 pLDDT 3종, non-DUF pLDDT, DUF pLDDT, fraction_disordered)이어서 "
        f"RNA 모티프 동일성보다 <b>단백질 고유 차이</b>를 시사한다. DUF6590 한정 2.0–3.5 Å 접촉은 native 31–59(중앙값 34)·shufRNA 0–113(85)·paralog 66–116(83) — "
        f"native–paralog 분리는 유지되나 shuf–paralog 중앙값은 뒤집히고(85 vs 83), &lt;2.0 Å 겹침이 있는 모델을 제외하면 paralog 모델은 0개(3 native, 2 shuf)가 남는다. "
        f"이는 모티프 특이 인식 모형과 반대 방향이다: 자기 유전자 하류에 모티프를 가진 단백질이 모티프가 없는 paralog보다 모티프 RNA에서 더 높은 계면 예측 신뢰도를 보이지 않는다. "
        f"<b>이것은 AF3 계면 예측 신뢰도의 차이일 뿐이며, 결합력·친화도 우위는 주장하지 않는다(AF3는 결합·친화도를 측정하지 않음).</b>", "body"))
    st.append(P(
        f"전체 비교: <code>native_vs_shuf</code> 완전 분리 {CMP['native_vs_shuf']['n_metrics_complete_separation']}/{CMP['native_vs_shuf']['n_metrics_compared']} · "
        f"<code>native_vs_paralog</code> {CMP['native_vs_paralog']['n_metrics_complete_separation']}/{CMP['native_vs_paralog']['n_metrics_compared']} · "
        f"<code>shuf_vs_paralog</code> {CMP['shuf_vs_paralog']['n_metrics_complete_separation']}/{CMP['shuf_vs_paralog']['n_metrics_compared']} (paralog 우세 10 · shuf 우세 1[DUF pLDDT] · 무방향 1; 12/12 모두 native–paralog 17개의 부분집합). "
        f"완전 분리 시 교환가능성 가정의 정확 순열확률은 단측 1/252(양측 2/252). 조건당 seed 1개이므로 5모델은 의사반복(한 seed의 확산 표본 5개, 실질 n=1/조건)이며 "
        f"5/5·25/25·17/29는 독립 검증 횟수가 아닌 탐색적 기술 분리(exploratory descriptive separation)로만 읽는다.", "body"))

    st.extend(h2("3.3 비교 표 — native vs 셔플, native vs paralog"))
    t_cmp = [["지표 (5모델 범위)", "N native", "S shufRNA", "P paralog", "N vs S 분리", "N vs P 분리"]]
    for key, lab, fmt in [
        ("iptm", "ipTM", "{:.2f}"),
        ("ptm", "pTM", "{:.2f}"),
        ("pae_min_A_to_B", "PAE A→B 최소 (Å)", "{:.1f}"),
        ("pae_median_A_to_B", "PAE A→B 중앙값 (Å)", "{:.1f}"),
        ("contacts_lt3_5", "접촉 &lt;3.5 Å", "{:.0f}"),
        ("plddt_protein_CA", "단백질 Cα pLDDT", "{:.2f}"),
        ("plddt_rna_all", "RNA pLDDT", "{:.2f}"),
        ("rna_pos5_11_contacts", "motif nt 5–11 접촉 (&lt;3.5 Å)", "{:.0f}"),
        ("scissile_contacts", "절단 본드 nt 6–7 접촉", "{:.0f}"),
    ]:
        cs = CMP["native_vs_shuf"]["metrics"][key]
        cp = CMP["native_vs_paralog"]["metrics"][key]
        t_cmp.append([lab, R('native', key, fmt), R('shuf', key, fmt), R('paralog', key, fmt),
                      ("<b>예</b>" if cs["complete_separation"] else "아니오"),
                      ("<b>예 (P 우세)</b>" if cp["complete_separation"] else "아니오")])
    st.extend(table_split(8, "핵심 지표 비교 — 완전 5-vs-5 분리 여부", make_table(t_cmp, [125, 68, 68, 68, 66, 108], font_size=5.9, leading=8.0)))

    st.extend(h2("3.4 접촉 토폴로지 (보조 관찰)"))
    st.append(P(
        f"native 15-mer에서 뉴클레오타이드 5–11이 AUACGUU 모티프, 절단 본드 부위는 nt 6–7(U6|A7)이다. &lt;3.5 Å 중원자 쌍 중 native "
        f"A0A0E0RS31의 nt 5–11 접촉은 모델당 {R('native','rna_pos5_11_contacts','{:.0f}')}쌍(중앙값 {MD('native','rna_pos5_11_contacts','{:.0f}')}; "
        f"평균 {float(MN('native','rna_pos5_11_contact_frac'))*100:.0f}%), 절단 본드 nt 6–7 접촉 중앙값 {MD('native','scissile_contacts','{:.0f}')}"
        f"(1/5 모델에서 &gt;0). paralog I1RW29 + native RNA의 nt 5–11 접촉은 {R('paralog','rna_pos5_11_contacts','{:.0f}')}"
        f"(중앙값 {MD('paralog','rna_pos5_11_contacts','{:.0f}')}; 평균 {float(MN('paralog','rna_pos5_11_contact_frac'))*100:.0f}%), 절단 본드 "
        f"접촉 {R('paralog','scissile_contacts','{:.0f}')}(중앙값 {MD('paralog','scissile_contacts','{:.0f}')}; 5/5 모델 &gt;0). 셔플 RNA는 서열이 "
        f"다르므로 nt 5–11은 위치 창일 뿐 모티프가 아니다(전체 뉴클레오타이드별 표: <code>results/contacts_per_nucleotide_15.csv</code>).", "body"))
    st.append(P(
        f"도메인 배치: DUF6590은 안정된 folded core(평균 pLDDT {R('native','plddt_duf_mean')} [425 aa], {R('paralog','plddt_duf_mean')} [I1RW29])이고 "
        f"A0A0E0RS31의 나머지 구간은 저신뢰도({R('native','plddt_nonduf_mean')})다. native의 접촉은 DUF6590 안에 주로 있고(모델 평균 "
        f"{RM_['native']['stats']['contact_pairs_duf']['mean']:.0f}쌍 vs 도메인 밖 {RM_['native']['stats']['contact_pairs_out_duf']['mean']:.0f}쌍), "
        f"paralog은 DUF6590({RM_['paralog']['stats']['contact_pairs_duf']['mean']:.0f})과 도메인 밖({RM_['paralog']['stats']['contact_pairs_out_duf']['mean']:.0f})을 "
        f"모두 쓴다. 15-nt RNA·단일 seed 모델의 관찰이며 기전이 아니다.", "body"))

    st.extend(h2("3.5 has_clash = 0.0 vs 2.0 Å 미만 겹침 — 전역 충돌 임계치 이하 국소 중첩 (10/15 모델)"))
    st.append(P(
        "<b>AF3의 <code>has_clash</code> 정의.</b> 공식 AlphaFold 3 정의에서 <code>has_clash</code>는 전역 대규모 충돌 플래그다 — "
        "한 체인 원자의 50% 초과 또는 체인 쌍의 100개 초과 원자가 충돌할 때만 상승한다. 따라서 작은 국소 중첩은 표시하지 않으며 "
        "0.0이 겹침 없음 보증(clash-free certificate)은 아니다. 아래에서 재계산한 단백질–RNA &lt;2.0 Å 쌍은 "
        "<b>전역 충돌 임계치 이하의 국소 중첩(local overlaps below the global clash thresholds)</b>이며, 이 전역 임계치 정의와 일관된다.", "body"))
    t_cl = [["조건", "has_clash=0", "min&lt;2.0 Å 모델", "min&lt;1.5 Å 모델", "쌍 &lt;2.0 Å", "쌍 &lt;1.5 Å", "최소 거리 (Å)", "모델당 쌍"]]
    for cond, nm in [("native", "native"), ("shuf", "shufRNA"), ("paralog", "paralog")]:
        b = CL["by_condition"][cond]
        t_cl.append([nm, f"{b['n_models_has_clash_0']}/5", f"{b['n_models_min_dist_lt2']}/5", f"{b['n_models_min_dist_lt1_5']}/5",
                     str(b["sub2_pairs_total"]), str(b["sub15_pairs_total"]),
                     f"{b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f}",
                     f"{b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f}"])
    t_cl.append(["<b>합계</b>", f"<b>{CL['n_models_has_clash_0']}/15</b>", f"<b>{CL['n_models_min_dist_lt2']}/15</b>",
                 f"<b>{CL['n_models_min_dist_lt1_5']}/15</b>", f"<b>{CL['total_sub2_pairs']}</b>", f"<b>{CL['total_sub15_pairs']}</b>",
                 f"<b>{CL['global_min_dist']}</b>", "0–26"])
    st.extend(table_split(9, "has_clash 플래그 vs 재계산 단백질–RNA 중원자 겹침 (&lt;2.0 Å; 선형 거리, vdW 반경 보정 없음)", make_table(t_cl, [48, 46, 60, 60, 48, 46, 62, 43], font_size=6.0, leading=8.0)))
    top_res = ", ".join(f"res {r}({n}쌍)" for r, n in CL["sub2_pair_residue_top"])
    ex = "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']} Å" for e in CL["examples"])
    st.append(P(
        f"겹침 다발 잔기: {top_res}. 예: {ex}. <code>has_clash</code> 플래그는 15/15 모델에서 0.0이며 이 국소 겹침들을 표시하지 않는다(전역 충돌 임계치 이하). "
        f"전체 쌍 목록은 <code>results/clashes_15.csv</code>(78행).", "body"))
    st.append(P(
        f"<b>&lt;2.0 Å 쌍을 제외한 2.0–3.5 Å 접촉 수 재계산.</b> 모델별로 <code>contacts_lt3_5 − contacts_lt2_0</code>로 계산하고 mmCIF 중원자 좌표에서도 재유도했다: "
        f"native 31–83쌍(중앙값 34; 평균 43.4; 모델별 83, 31, 33, 34, 36), shufRNA 0–113(중앙값 85; 평균 74.6; 모델별 94, 113, 85, 81, 0), "
        f"paralog 98–177(중앙값 148; 평균 140.2; 모델별 148, 175, 177, 103, 98). "
        f"&lt;2.0 Å의 비물리적 쌍을 제외해도 native–paralog 분리는 유지되고(paralog 최소 98 &gt; native 최대 83, 25/25 교차쌍), "
        f"native 중앙값(34)은 shufRNA 중앙값(85, 4/5 모델 81–113) 아래에 머물러 분리가 중첩 효과만은 아니지만, 중첩 좌표 자체의 물리적 신뢰성 한계는 남는다.", "body"))
    st.append(P(
        "<b>DUF6590 한정 겹침 제거 민감도(2.0–3.5 Å).</b> 2.0–3.5 Å 접촉 수를 DUF6590 잔기로 한정하면 native <b>31–59(중앙값 34)</b>, shufRNA <b>0–113(85)</b>, "
        "paralog <b>66–116(83)</b>(모델별 66, 108, 116, 83, 78; 평균 38.6 / 74.6 / 90.2)다. native–paralog 분리는 유지(paralog 최소 66 &gt; native 최대 59)되지만, "
        "<b>shufRNA–paralog 중앙값은 뒤집힌다(85 vs 83)</b>(전체 접촉 중앙값은 paralog 154 vs shufRNA 85). "
        "<b>&lt;2.0 Å 겹침이 있는 모델을 제외하면 paralog 모델은 0개</b>(native 3, shufRNA 2) — 겹치는 쌍을 산술적으로 제거하는 것은 나머지 좌표의 물리적 타당성을 확립하지 못한다.", "body"))

    st.extend(h2("3.6 ranking_score와 계면 지표의 불일치 — top/median/mean 요약을 나란히 비교"))
    t_rk = [["조건", "m0", "m1", "m2", "m3", "m4", "최고", "fraction_disordered"]]
    for cond, nm in [("native", "native"), ("shuf", "shufRNA"), ("paralog", "paralog")]:
        v = [x["ranking_score"] for x in RT["by_condition"][cond]]
        fd = RM_[cond]["ranges"]["fraction_disordered"]
        t_rk.append([nm] + [f"{x:.2f}" for x in v] + [f"<b>{max(v):.2f}</b>", f"{fd[0]:.2f}–{fd[1]:.2f}"])
    st.extend(table_split(10, "AF3 ranking_score (조건별 5모델)과 fraction_disordered", make_table(t_rk, [52, 44, 44, 44, 44, 44, 56, 84], font_size=6.3, leading=8.3)))
    st.append(P(
        f"15개 모델 중 가장 높은 <code>ranking_score</code>는 <b>shufRNA m0({RT['max_by_condition']['shuf']:.2f})</b>이며 native m0"
        f"({RT['m0_by_condition']['native']:.2f})·paralog m0({RT['m0_by_condition']['paralog']:.2f})보다 높다. 그러나 paralog는 모든 모델에서 "
        f"가장 높은 계면 예측 신뢰도 지표(ipTM 0.36–0.48, PAE 최소 5.6–8.5 Å, 접촉 108–201쌍)를 가진다. "
        f"<b>조건 요약 3종을 나란히 비교(선택 편향 방지):</b> 최고 모델 기준 <code>shuf 0.72 &gt; native 0.69 &gt; paralog 0.60</code>(paralog <b>3위</b>), "
        f"중앙값 기준 <code>shuf 0.67 &gt; paralog 0.57 &gt; native 0.54</code>(paralog <b>2위</b>), 평균 기준 <code>shuf 0.638 &gt; native 0.562 ≈ paralog 0.560</code>(차이 <b>0.002</b>) — "
        f"따라서 모든 모델의 보편적 순위 역전으로 일반화하지 않는다. 원인은 <code>fraction_disordered</code> — "
        f"<b>A0A0E0RS31 10모델 중 9모델 0.53, 1모델(shufRNA m3) 0.54</b>, I1RW29 5모델 0.20–0.23이다. 15개 요약 전부에서 <code>ranking_score</code>는 공식 산식 "
        f"<b><code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code></b>(여기서 has_clash = 0)로 재현된다(최대 |잔차| {RT['max_abs_residual']:.3f}, 소수 2자리 입력). "
        f"즉 +0.5 가중의 fraction_disordered 항이 425-aa 모델에 ≈+0.15–0.17의 ranking 이점을 주어 paralog의 더 높은 계면 신뢰도를 상쇄한다. "
        f"ranking 기반 모델 선택은 셔플 RNA 복합체(shufRNA m0)를 1위로 고르고 가장 높은 계면 신뢰도 조건(paralog)을 최고 모델 기준 최하위로 채점한다(중앙값 2위·평균 동률) — "
        f"<b>이는 공식 산식에서 예상되는 순위–계면 지표 불일치이며 알고리즘 결함이 아니다.</b>", "body"))
    st.append(Spacer(1, 4))

    # ================= figures =================
    st.extend(h1("Ⅲ-그림", "그림 1–3"))
    st.append(figure_block(1, "fig1_design_and_sequence.png",
                           "HG970332.2 서열 유래와 15-nt RNA 설계(A), 단백질 구조(DUF6590·disordered·paralog)(B), AF3 입력 4종(C), 검증 요약(D)."))
    st.append(figure_block(2, "fig2_double_reversal_15models.png",
                           "15모델 산점+범위 4패널 — A ipTM · B min PAE A→B · C RNA pLDDT · D &lt;3.5 Å 접촉: native vs 셔플 vs paralog 이중 역전."))
    st.append(figure_block(3, "fig3_clash_and_ranking_trap.png",
                           "has_clash=0.0(전역 임계치 플래그) vs 재계산 &lt;2.0 Å 국소 중첩(A) · ranking_score–계면 지표 불일치(B) · 공식 산식과 +0.5·fraction_disordered 분해(C)."))

    # ================= Ⅳ. 논의 =================
    st.extend(h1("Ⅳ", "논의와 정직한 해석"))
    st.append(P(
        "1. <b>서열 좌표는 확인된다.</b> HG970332.2 complement 가닥은 DNA 모티프 ATACGTT(RNA AUACGUU)를 A0A0E0RS31 stop codon 하류 "
        "93 nt(모티프 시작 = stop 이후 94번째 염기; minus 가닥 6,119,823–6,119,817)에 두며, 15-nt RNA AUAUAUACGUUCCUC는 게놈 추출과 "
        "정확히 일치한다. 같은 게놈의 DUF6590 paralog I1RW29는 하류 741 nt 창에 ATACGTT/ACGUU가 없다. 이는 원문 구조 시험의 서열 전제를 "
        "확인할 뿐 절단을 확인하지는 않는다.", "body"))
    st.append(P(
        "2. <b>native 모티프 RNA의 계면 예측 신뢰도 우위는 검출되지 않는다.</b> A0A0E0RS31이 AUACGUU를 특이적으로 인식한다면 native RNA가 조성 동일 셔플보다 "
        "더 높은 계면 예측 신뢰도를 보여야 한다. 실제로는 native가 중앙값 ipTM(0.23)·RNA pLDDT(27.6)·PAE 최소(15.5 Å)·접촉(중앙값 36)에서 가장 낮고, 셔플이 "
        "최소 동등하다(중앙값 0.40 / 34.4 / 9.4 Å / 85; ipTM ≥0.40 3/5 vs 1/5; 2.0–3.5 Å 접촉 31–83 vs 0–113). 조건당 seed 1개이고 셔플 m4가 저신뢰 모델이어서 어느 단일 지표도 "
        "완전 5-vs-5 분리에 이르지 못하므로, 정직한 진술은 «native는 셔플보다 높지 않다; 분포는 셔플 쪽으로 기운다»이며 탐색적 기술 진술이다.", "body"))
    st.append(P(
        "3. <b>모티프 부재 paralog가 native RNA에서 더 높은 계면 예측 신뢰도를 보인다(탐색적 기술 5-vs-5 분리).</b> I1RW29 + native RNA는 A0A0E0RS31 + native RNA보다 "
        "PAE A→B 최소(완전 범위 분리 25/25), PAE A→B 중앙값(−10 Å), &lt;3.5 Å 접촉(완전 범위 분리 25/25; 108–201 vs 31–87), 2.0–3.5 Å 접촉(98–177 vs 31–83), pTM, 단백질 pLDDT에서 "
        "앞서고 ipTM은 23/25 교차쌍에서 높다. 하류 모티프가 없는 쪽이 모티프 RNA에서 더 높은 계면 예측 신뢰도를 보인다. 이는 모티프 기반 자기인식과 반대 "
        "방향이다(더 잘 접힌 DUF6590 계면 때문일 수도 있고, 15-nt RNA가 특이성을 담기엔 짧기 때문일 수도 있다 — Ⅴ장). DUF6590 한정 2.0–3.5 Å 접촉에서도 native–paralog 분리는 유지되지만(66–116 vs 31–59) shuf–paralog 중앙값은 뒤집히고(83 vs 85), &lt;2.0 Å 겹침이 있는 모델을 제외하면 paralog 모델은 0개다. <b>결합력·친화도 주장은 아니다(AF3는 결합·친화도를 측정하지 않음).</b>", "body"))
    st.append(P(
        "4. <b>AF3 요약 플래그·산식의 해석 2종이 재현·설명된다.</b> (i) <code>has_clash = 0.0</code>은 전역 대규모 충돌 플래그(한 체인 원자 50% 초과 또는 체인 쌍 100개 초과 원자 충돌 시에만 상승)로, 15/15 모델에서 0.0인데도 10/15 모델의 단백질–RNA 중원자 "
        "&lt;2.0 Å 국소 중첩 78쌍(native 2/5, 셔플 3/5, paralog 5/5; &lt;1.5 Å 27쌍; 최소 0.76 Å)이 공존한다 — 전역 충돌 임계치 이하의 국소 중첩이다. (ii) <code>ranking_score</code>는 "
        "paralog를 최고 모델 기준 최하위(중앙값 2위; 평균 0.560 vs native 0.562, 차이 0.002)로, shufRNA m0를 1위로 채점하며, 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>"
        "(15개 전부 0.007 이내)가 fraction_disordered 차이(0.53 9모델·0.54 1모델[shufRNA m3] vs 0.20–0.23)로 이 순위–계면 지표 불일치를 설명한다(알고리즘 결함 아님).", "body"))
    st.append(P(
        "5. <b>해석을 바꿀 것.</b> 단백질 단독 apo 기저, 1-nt 변이 RNA(준비·미실행), 더 긴 RNA(예 20–30 nt), 조건당 두 번째 seed, "
        "그리고 paralog × 셔플 RNA 교차가 필요하다. 습식 결합·절단 실험(또는 원문 RNA-seq 통계의 재현)은 실험 영역이다. "
        "<b>계획된 후속 실험(대기 — 아직 실행 안 함):</b> 기존 Native·Paralog 입력의 교차 seed 반복(2회 AF3 shot, 2026-12-29 09:00 KST 예정)으로 seed 분산과 단백질 고유 차이를 분리한 뒤 1-nt 교체·길이 절단을 시도한다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 자기반증"))
    st.append(P(
        "1. <b>조건당 seed 1개</b> — 조건당 5모델은 한 seed의 확산 표본 5개(실질 n = 1/조건)인 의사반복이며, 정확 순열확률(1/252)은 교환가능성 가정하의 기술적 값이고 5/5·25/25·17/29는 탐색적 기술 분리다.<br/>"
        "2. <b>짧은 RNA</b> — 15 nt(4-nt flank); 원문 모티프는 7 nt(AU|ACGUU); 더 긴 RNA, 구조 문맥, 전장 mRNA 구간이면 결합이 달라질 수 있다.<br/>"
        "3. <b>단백질 단독 apo · RNA 단독 · 두 번째 seed(예정) · 1ntmutRNA 없음</b> — 준비한 1-nt 변이 대조(AUAUAUAGGUUCCUC, seed 186004)는 NOT EXECUTED; 교차 seed 반복(2회 AF3 shot, 2026-12-29 09:00 KST)은 <b>대기(pending), 아직 실행 안 함</b>.<br/>"
        "4. <b>원문 RNA-seq 통계 미재계산</b> — junction 수(1,181/406/278/246), 5′-end 농축(87/204), ortholog 보존(248 vs 52.8), genus 수(31/54)는 배경 인용만 했다.<br/>"
        "5. <b>선행 감사 검색은 범위 한정</b> — 5차 스카우팅 인덱스만; GitHub code search 미인증 401(미확인); 우선권 주장 아님.<br/>"
        "6. <b>paralog 정의</b> — I1RW29는 같은 게놈의 두 번째 DUF6590/PF20233 복사본이지만 먼 친척(전장 identity 16.2%; 최고 국소 블록 55 aa 23.6%)이며 gene-swap 대조이지 가까운 상동체가 아니다.<br/>"
        "7. <b>AF3는 친화도·촉매를 측정하지 않는다</b> — 음성 구조 판독이 난제를 반증하지 않고, 양성 판독도 결합을 증명하지 않는다; AF3 신뢰도 지표는 계면 예측 신뢰도일 뿐 측정된 결합·친화도가 아니다. 습식 실험 없음, 동료심사 전, v1.2.0 교정(GitHub main 반영 2011dc47; Release v1.0.0·기존 DOI 유지).<br/>"
        "8. <b>구조 예측만</b> — MazF-like 활성부위 기하·RNA 절단은 시험하지 않았다; ‘MazF-like fold’ 진술은 원문의 예측이다.", "body"))

    # ================= Ⅵ. 재현 =================
    st.extend(h1("Ⅵ", "재현과 파일 목록"))
    st.append(P(
        "<code>cd publish/conj186-auacguu-rna-audit</code><br/>"
        "<code>python3 scripts/01_analyze_15models.py --af3-root ../../research/conjecture-186</code><br/>"
        "<code>python3 scripts/02_make_fig1_design_and_sequence.py</code> · <code>03_make_fig2_double_reversal.py</code> · <code>04_make_fig3_clash_and_ranking_trap.py</code><br/>"
        "<code>python3 scripts/08_analyze_v130_2x2.py --af3-root ../../tmp/af3_today</code> · <code>09_make_fig4_v130_2x2.py</code><br/>"
        f"<code>CONJ186_UPDATE_TS=\"{UPDATE_TS}\" python3 scripts/05_write_manuscript_md.py</code> · <code>06_build_ko_pdf.py</code><br/>"
        "<code>python3 scripts/07_verify_package.py --write-manifest</code>", "body"))
    t_files = [
        ["경로", "내용"],
        ["<code>results/summary_metrics.json</code>", "v1.2.0 15모델 전체 값·범위·중앙값·비교·clash 국소 중첩·ranking_score 불일치·접촉 토폴로지·provenance·입력 검증 + <code>v13_2x2_supplement</code>(v1.3.0 25모델)"],
        ["<code>results/models_15.csv</code>", "v1.2.0 15모델 표"],
        ["<code>results/clashes_15.csv</code>", "v1.2.0 단백질–RNA 중원자 &lt;2.0 Å 쌍 78행"],
        ["<code>results/clashes_summary_15.csv</code>", "v1.2.0 모델별 clash 개수·최소 거리 (15행)"],
        ["<code>results/contacts_per_nucleotide_15.csv</code>", "v1.2.0 모델×RNA 뉴클레오타이드 225행"],
        ["<code>results/v130_2x2_summary.json</code> · <code>v130_models_25.csv</code> · <code>v130_clashes_25.csv</code> · <code>v130_clashes_summary_25.csv</code> · <code>v130_contacts_per_nucleotide_25.csv</code>", "v1.3.0 보충 25모델 파생 데이터 (clash 154행, 뉴클레오타이드 375행 포함)"],
        ["<code>results/sha256_manifest.txt</code>", "패키지 전 파일(.git·manifest 제외) SHA-256"],
        ["<code>inputs/</code> · <code>inputs/not_executed/</code> · <code>inputs/v130/</code>", "v1.2.0 실행 3종 JSON + 메타·FASTA·<code>EXECUTION_STATUS.json</code> · 미실행 1ntmutRNA JSON · v1.3.0 입력 5종 JSON"],
        ["<code>data/</code>", "난제 페이지 스냅샷, UniProt 스냅샷, HG970332/HG970333 하류 FASTA 창"],
        ["<code>docs/</code>", "서열 provenance·선행 감사 범위 노트 + v1.3.0 보충 노트"],
        ["<code>figures/</code>", "그림 4장 (300 dpi PNG + PDF; fig4 = v1.3.0 2×2 보충)"],
        ["<code>scripts/</code>", "재현·검증 스크립트 9종 + README"],
    ]
    st.extend(table_split(11, "패키지 파일 목록", make_table(t_files, [170, 333], font_size=6.3, leading=8.4)))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "[1] Anthropic — Claude Conjectures — Conjecture #186: <i>Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments</i>, Version 1, 17 Dec 2026, https://conjectures.claude.com/genome-gazing/186 (content_sha256 21c08e1e573ff90a051c82ade38ff0f669894cf0a5a994ea1c0f7740e9ef9fe3).",
        "[2] Gilboda (@gilboda1), Ph.D. — <i>Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus</i>, v1.0.0, 2026-12-28, DOI 10.5281/zenodo.25705162 (Concept 10.5281/zenodo.25705161).",
        "[3] Gilboda (@gilboda1), Ph.D. — <i>#186 DUF6590 × AU|ACGUU 7-nt RNA — sequence provenance and scope note</i>, 2026-12-28, docs/sequence_provenance_2026-12-28.md.",
        "[4] Abramson, J. et al. — Accurate structure prediction of biomolecular interactions with AlphaFold 3, Nature 630, 493–500 (2024).",
        "[5] Google DeepMind — AlphaFold Server Output Terms of Use, terms_of_use.md, https://alphafoldserver.com/output-terms.",
        "[6] UniProt — A0A0E0RS31 (425 aa) and I1RW29 (364 aa), TrEMBL; snapshots data/uniprot_*.json.",
        "[7] EMBL/ENA — Fusarium graminearum chromosome 1 HG970332.2 (A0A0E0RS31 CDS CEF74056.1: 9 exons, total CDS 1,278 nt, full span 6,119,917–6,121,664, complement; first exon 6,119,917..6,120,253 = 337 nt); chromosome 2 HG970333.1 (I1RW29 gene complement 1,566,139..1,567,233).",
        "[8] Pfam — PF20233 DUF6590; InterPro IPR046497.",
        "[9] Masuda & Inouye 2017, Toxins — sequence-specific endoribonuclease toxins (MazF-hw cleaves UU^ACUCA) (as cited in the conjecture).",
    ]
    for r in refs:
        st.append(Paragraph(esc(r).replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>"), S["ref"]))
    st.append(Spacer(1, 6))

    # ================= 부록 A =================
    st.extend(h1("부록 A", "15모델 전체 표"))
    t_all = [["C", "m", "seed", "ipTM", "pTM", "rank", "clash", "fd", "Cα pLDDT", "RNA pLDDT", "PAE min", "PAE med", "&lt;3.5", "&lt;2.0", "min Å", "DUF", "non-DUF", "nt5–11", "nt6–7"]]
    for r in MODELS:
        t_all.append([r["short"], str(r["model"]), r["seed"], f"{r['iptm']:.2f}", f"{r['ptm']:.2f}", f"{r['ranking_score']:.2f}",
                      f"{r['has_clash']:.1f}", f"{r['fraction_disordered']:.2f}", f"{r['plddt_protein_CA']:.2f}",
                      f"{r['plddt_rna_all']:.2f}", f"{r['pae_min_A_to_B']:.1f}", f"{r['pae_median_A_to_B']:.1f}",
                      f"{r['contacts_lt3_5']:.0f}", f"{r['contacts_lt2_0']:.0f}", f"{r['min_prot_rna_dist']:.2f}",
                      f"{r['plddt_duf_mean']:.2f}", f"{r['plddt_nonduf_mean']:.2f}",
                      f"{r['rna_pos5_11_contacts']:.0f}", f"{r['scissile_contacts']:.0f}"])
    st.extend(table_split("A1", "AF3 15모델 전체 지표 (C = N native · S shufRNA · P paralog; seed 186001/186002/186003; PAE min/med = A→B; nt5–11·nt6–7 = native 15-mer 위치 접촉, 셔플은 위치 창)",
                          make_table(t_all, [14, 11, 27, 20, 20, 22, 22, 20, 30, 30, 26, 26, 20, 20, 24, 26, 30, 26, 24], font_size=4.9, leading=6.6)))
    st.append(Spacer(1, 6))

    # ================= 부록 B =================
    st.extend(h1("부록 B", "주장별 판정표"))
    t_verdict = [
        ["#", "주장 / 검사 항목", "검사", "결과", "판정"],
        ["B1", "모티프가 A0A0E0RS31 stop+93 nt에 존재", "HG970332.2 rc 서열", "ATACGTT 6,119,823–6,119,817; 94번째 염기", "<b>확인</b>"],
        ["B2", "paralog I1RW29 하류 모티프 부재", "HG970333.1 741-nt 창", "ATACGTT 없음 · ACGUU 없음", "<b>확인</b>"],
        ["B3", "선행 독립 감사", "DataCite·Zenodo·GitHub·EPMC·OpenAlex·Crossref·허브·웹", "0팀(범위 한정); GitHub code 401 미확인", "<b>0팀(한정)</b>"],
        ["B4", "템플릿 순환성", "useStructureTemplate / templates / _ma_template", "false 3/3; dirs 0; 15/15 행 0", "<b>없음</b>"],
        ["B5", "native 모티프 RNA가 셔플보다 높은 계면 예측 신뢰도", "ipTM·PAE·pLDDT·접촉", "native가 중앙값 열세; 탐색적 완전분리 0/29", "<b>미지지</b>"],
        ["B6", "A0A0E0RS31이 모티프 부재 paralog보다 모티프 RNA에서 높은 계면 신뢰도", "native vs paralog", "paralog 우세 25/25 (PAE 최소·접촉); 17/29 (P 14 · N 2 · 무방향 1); 12/12 shuf-vs-paralog 부분집합", "<b>역전 (계면 신뢰도)</b>"],
        ["B7", "<code>has_clash = 0.0</code> = 겹침 없음", "중원자 거리 재계산", "10/15 &lt;2.0 Å; 78쌍; 27쌍 &lt;1.5 Å; 최소 0.76 Å", "<b>전역 임계치 이하 국소 중첩 (플래그 한계)</b>"],
        ["B8", "ranking_score가 최상의 계면 모델을 고른다", "15모델 순위", "top: shuf 0.72 &gt; native 0.69 &gt; paralog 0.60 (P 3위); 중앙값: shuf 0.67 &gt; P 0.57 &gt; N 0.54 (P 2위); 평균: 0.638 &gt; 0.562 ≈ 0.560 (차 0.002); fd 0.53 9모델·0.54 1모델", "<b>공식 산식상 지표 불일치</b>"],
        ["B9", "DUF6590이 생체 내 AU|ACGUU nuclease", "—", "습식 없음; 원문 RNA-seq 미재계산; 1ntmut 미실행", "<b>미결</b>"],
        ["B10", "이 감사가 DUF6590 활성·AUACGUU 특이성·자기 전사체 선호·circRNA 기전·I1RW29 친화도를 판정", "—", "세 단일-seed 입력 사이의 AF3 예측 신뢰도 차이만 보고 (a–e 범위 밖)", "<b>범위 밖</b>"],
        ["B11", "교차 seed 반복", "v1.3.0 보충으로 실행", "2026-12-29 5작업 × 5모델 = 25모델(4번째 칸 포함); 중앙값 ipTM shufRNA 우위 — 미지지", "<b>실행 완료 (v1.3.0)</b>"],
        ["B12", "AUACGUU 선택적 인식 (v1.3.0 2×2)", "5×5 교차쌍 · DiD", "23/25·24/25·21/25 shufRNA 우위; DiD +0.160 (625조합 +0.050~+0.205); 단일 shufRNA 말단 3-bp WC 역상보 1.60%", "<b>미지지 (생물학적 특이 인식 기각 아님)</b>"],
    ]
    st.extend(table_split("B1", "주장별 판정표 — 지지/미지지/역전/미결을 분리",
                          make_table(t_verdict, [22, 115, 76, 190, 92], font_size=5.9, leading=8.0)))
    st.append(Spacer(1, 6))

    # ================= 부록 C =================
    st.extend(h1("부록 C", "용어와 좌표"))
    st.append(P(
        "• <b>native (N)</b> = A0A0E0RS31 + AUAUAUACGUUCCUC(seed 186001) · <b>shufRNA (S)</b> = A0A0E0RS31 + CAUUCUAAUCUCAUG(seed 186002) · "
        "<b>paralog (P)</b> = I1RW29 + native RNA(seed 186003) · <b>1ntmut</b> = A0A0E0RS31 + AUAUAUAGGUUCCUC(C8→G8; seed 186004; NOT EXECUTED).<br/>"
        "• <b>RNA 좌표</b> — 15-nt RNA의 1–15번; 5–11번 = AUACGUU(native); 절단 본드 U6|A7 = AU|ACGUU의 U2|A3 = genomic minus 가닥 6,119,822와 6,119,821 사이.<br/>"
        f"• <b>게놈 좌표</b> — HG970332.2(plus) stop codon 6,119,917–6,119,919; 모티프 minus 가닥 6,119,823–6,119,817; 15-nt 창 6,119,827–6,119,813; CDS CEF74056.1: 9 exon, 총 CDS 1,278 nt, 전체 범위 6,119,917–6,121,664; "
        f"stop 끝–모티프 시작 사이 {PROV['bases_between_stop_and_motif']} nt. 하류 창 6,119,400–6,119,920(plus 521 nt; gene direction 역상보).<br/>"
        "• <b>ipTM / pTM / PAE / pLDDT</b> — AlphaFold 3 계면 predicted TM, predicted TM, predicted aligned error(Å; 최소·중앙값), 원자별 신뢰도(0–100). 이들은 <b>계면 예측 신뢰도(interface prediction confidence)</b> 지표이며 측정된 결합·친화도가 아니다.<br/>"
        "• <b>fraction_disordered</b> — AF3 요약 필드; A0A0E0RS31 10모델 중 9모델 0.53, 1모델(shufRNA m3) 0.54, I1RW29 5모델 0.20–0.23.<br/>"
        "• <b>has_clash</b> — AF3의 전역 대규모 충돌 플래그(한 체인 원자 50% 초과 또는 체인 쌍 100개 초과 원자 충돌 시에만 상승). 0.0이 충돌 없음 보증은 아니며, 재계산한 &lt;2.0 Å 쌍은 전역 충돌 임계치 이하의 국소 중첩이다.<br/>"
        "• <b>완전 분리 / 탐색적 기술 분리</b> — 두 조건의 5모델 범위가 겹치지 않음; 교환가능성 가정에서 정확 순열확률 단측 1/252. 조건당 seed 1개(5 확산 표본 = 실질 n=1/조건)이므로 5/5·25/25·17/29는 독립 검증이 아닌 탐색적 기술 분리(exploratory descriptive separation)다.<br/>"
        "• <b>pLDDT 일치</b> — mmCIF <code>B_iso_or_equiv</code> vs full-data <code>atom_plddts</code> 최대 차이 0.10(반올림); 지표는 mmCIF 값 사용.", "body"))

    # ================= 보충 S1 (v1.3.0) =================
    st.extend(h1("보충 S1", "v1.3.0 — AF3 2×2 요인설계 후속 (2026-12-29, 5작업 × 5모델 = 25모델, template-free)"))
    st.extend(h2("S1.1 설계·검증 — 4번째 칸(I1RW29 × shufRNA) 완성 + 교차 seed"))
    st.append(P(
        "v1.2.0 코어(15모델, 3조건)의 계획된 교차 seed 후속과 미실행 4번째 칸(I1RW29 × shufRNA)을 2026-12-29(KST) AF3 5작업 × 5모델 = <b>25모델</b>으로 완성했다: "
        "A0A0E0RS31×native <b>186003</b> · A0A0E0RS31×shufRNA <b>186001·186003</b> · I1RW29×native <b>186001</b> · I1RW29×shufRNA <b>186001</b>. "
        "전부 <code>useStructureTemplate: false</code>(5/5 작업 요청), <code>templates/</code> 디렉터리 0, <b>25/25 mmCIF에서 <code>_ma_template</code> 0행</b>, <b><code>has_clash = 0.0</code> 25/25</b>. "
        "포장 입력은 <code>inputs/v130/</code> 5종 JSON(제출된 <code>job_request.json</code>과 객체 수준 동일). 모든 모델은 출력 mmCIF·full-data JSON에서 재검증해 체인 A = 단백질(425/364 aa), 체인 B = 15-nt RNA, "
        "토큰 440/379, 원자 A 3,375/2,912 · B 312, <code>chain_pair_iptm[0][1] = iptm</code>, full-data PAE 최소 ↔ 요약 <code>chain_pair_pae_min</code> 차이 ≤ 0.05 Å, pLDDT 차이 ≤ 0.10임을 확인했다. "
        "<b>시드 배분은 불균형</b>이다(5작업 기준 A0A0E0RS31×shufRNA만 2 seed, 나머지 1 seed; v1.2.0과 합치면 2/3/2/1 seed).", "body"))

    st.extend(h2("S1.2 작업별 요약 — 25모델 (기술 통계만)"))
    t_s1 = [["작업(seed)", "ipTM", "PAE 최소 Å(full; med)", "summary PAE 중앙", "RNA pLDDT", "Cα pLDDT", "&lt;3.5 Å", "2.0–3.5 Å", "&lt;2.0 Å", "최소거리 Å", "ranking", "fd"]]
    for k in S13["design"]["order"]:
        js = JS13[k]
        def _rm(key, fmt):
            r = js["ranges"][key]
            return f"{fmt.format(r[0])}–{fmt.format(r[1])} (med {fmt.format(js['medians'][key])})"
        t_s1.append([f"{k} ({S13['design']['jobs'][k]['seed']})", _rm("iptm", "{:.2f}"), _rm("pae_min_A_to_B", "{:.1f}"),
                     f"{QA13['pae_min_summary_medians_by_job'][k]:.2f}", _rm("plddt_rna_all", "{:.1f}"), _rm("plddt_protein_CA", "{:.2f}"),
                     _rm("contacts_lt3_5", "{:.0f}"), _rm("contacts_2_0_3_5", "{:.0f}"),
                     f"{js['ranges']['contacts_lt2_0'][0]:.0f}–{js['ranges']['contacts_lt2_0'][1]:.0f} (Σ{js['sub2_pairs_total']})",
                     _rm("min_prot_rna_dist", "{:.2f}"), _rm("ranking_score", "{:.2f}"), f"{js['ranges']['fraction_disordered'][0]:.2f}–{js['ranges']['fraction_disordered'][1]:.2f}"])
    st.extend(table_split("S1", "v1.3.0 5작업 25모델 — 범위(5모델)와 중앙값. PAE 최소는 full-data(0.1 Å), summary PAE는 요약 필드 중앙값",
                          make_table(t_s1, [58, 42, 48, 32, 40, 38, 40, 38, 36, 36, 42, 28], font_size=5.2, leading=7.1)))
    c130 = CT13["cell_values"]
    st.append(P(
        f"<b>2×2 세포 값(작업/seed 등가중; 2 seed 세포는 작업 중앙값의 평균):</b> "
        f"A0A0E0RS31×native ipTM <b>{c130['A0A0E0RS31_native']['iptm']:.2f}</b> · PAE 최소 {c130['A0A0E0RS31_native']['pae_min_A_to_B']:.2f} Å · RNA pLDDT {c130['A0A0E0RS31_native']['plddt_rna_all']:.2f} · 2.0–3.5 Å 접촉 {c130['A0A0E0RS31_native']['contacts_2_0_3_5']:.1f} / "
        f"A0A0E0RS31×shufRNA ipTM <b>{c130['A0A0E0RS31_shuf']['iptm']:.2f}</b> · PAE 최소 {c130['A0A0E0RS31_shuf']['pae_min_A_to_B']:.2f} Å · RNA pLDDT {c130['A0A0E0RS31_shuf']['plddt_rna_all']:.2f} · 접촉 {c130['A0A0E0RS31_shuf']['contacts_2_0_3_5']:.1f} / "
        f"I1RW29×native ipTM <b>{c130['I1RW29_native']['iptm']:.2f}</b> · PAE 최소 {c130['I1RW29_native']['pae_min_A_to_B']:.2f} Å · RNA pLDDT {c130['I1RW29_native']['plddt_rna_all']:.2f} · 접촉 {c130['I1RW29_native']['contacts_2_0_3_5']:.1f} / "
        f"I1RW29×shufRNA ipTM <b>{c130['I1RW29_shuf']['iptm']:.2f}</b> · PAE 최소 {c130['I1RW29_shuf']['pae_min_A_to_B']:.2f} Å · RNA pLDDT {c130['I1RW29_shuf']['plddt_rna_all']:.2f} · 접촉 {c130['I1RW29_shuf']['contacts_2_0_3_5']:.1f}.", "body"))

    st.extend(h2("S1.3 5×5 교차쌍 비교 (v1.2.0 + v1.3.0 병합) — 기존 GitHub 원자료 포함"))
    st.append(P(
        "같은 단백질·같은 seed의 native 5모델 각각을 shufRNA 5모델 각각과 대조한 25쌍의 방향(ipTM 기준)이다. "
        "A0A0E0RS31/186001: native 0.230 vs shufRNA 0.460 (<b>+0.230</b>, <b>23/25</b> 쌍에서 shufRNA 우위); "
        "A0A0E0RS31/186003: 0.240 vs 0.460 (<b>+0.220</b>, <b>24/25</b>); I1RW29/186001: 0.400 vs 0.470 (<b>+0.070</b>, <b>21/25</b>); "
        "I1RW29/186003: native 0.430 vs shufRNA 미실행.", "body"))
    t_s2 = [["단백질", "seed", "native 작업 (중앙값; 범위)", "shufRNA 작업 (중앙값; 범위)", "Δ 중앙값", "shufRNA &gt; native (/25)"]]
    for e in CP13:
        nv = e["native_values"]
        if e["shuf_job"] is None:
            t_s2.append([e["protein"], e["seed"], f"{e['native_job']} — {e['native_median']:.3f} ({min(nv):.2f}–{max(nv):.2f})", "— (미실행)", "—", "—"])
        else:
            sv = e["shuf_values"]
            t_s2.append([e["protein"], e["seed"], f"{e['native_job']} — {e['native_median']:.3f} ({min(nv):.2f}–{max(nv):.2f})",
                         f"{e['shuf_job']} — {e['shuf_median']:.3f} ({min(sv):.2f}–{max(sv):.2f})",
                         f"<b>{e['delta_median']:+.3f}</b>",
                         f"<b>{e['n_shuf_gt_native']}/25</b> (<{e['n_native_gt_shuf']}, ={e['n_equal']})"])
    st.extend(table_split("S2", "5×5 교차쌍 표 — v1.2.0(native 186001/paralog 186003) + v1.3.0(shufRNA 등) 병합; 방향만 기술(추론통계 없음)",
                          make_table(t_s2, [46, 26, 124, 124, 38, 64], font_size=5.4, leading=7.3)))

    st.extend(h2("S1.4 seed 186001 상호작용 — Difference-in-Differences (기술 통계)"))
    st.append(P(
        f"<b>DiD = (A0A0E0RS31 shuf − A0A0E0RS31 native) − (I1RW29 shuf − I1RW29 native) = "
        f"({DID13['medians']['a0a_shuf']:.3f} − {DID13['medians']['a0a_native']:.3f}) − ({DID13['medians']['i1_shuf']:.3f} − {DID13['medians']['i1_native']:.3f}) = "
        f"<b>{DID13['did']:+.3f}</b></b>. 네 조건(seed 186001)에서 1모델씩 제외한 5^4 = <b>{DID13['leave_one_out']['n_combinations']}조합</b>"
        f"(남은 4모델 중앙값으로 DiD 재계산)에서 범위 <b>{DID13['leave_one_out']['min']:+.3f} ~ {DID13['leave_one_out']['max']:+.3f}</b>, "
        f"양성 <b>{DID13['leave_one_out']['n_positive']}/{DID13['leave_one_out']['n_combinations']}</b> (방향 유지). "
        "원자료에서 직접 재검산했으며, 의사반복이므로 추론적 p-값·순열검정은 쓰지 않는다.", "body"))

    st.extend(h2("S1.5 단일 shufRNA 한계 — 숨어 있는 셔플 편향 후보(말단 3-bp Watson–Crick 역상보)"))
    st.append(P(
        f"단일 셔플 <code>{SD13['shuf']}</code>는 native 15-mer와 단일염기 조성이 같지만(A4 U6 C4 G1; GC {SD13['gc_count']}/15 = {SD13['gc_fraction']*100:.1f}%), "
        f"다이뉴클레오타이드·위치 맥락이 다르다(AU-only 최장 연속 {SD13['longest_AU_only_run_shuf']} nt vs native {SD13['longest_AU_only_run_native']} nt; G 위치 nt {SD13['g_position_1based_shuf']} vs nt {SD13['g_position_1based_native']}; "
        f"모티프 AUACGUU와 공유하는 k-mer는 2-mer {', '.join(SD13['shared_kmers_with_motif_AUACGUU']['2'])}뿐, 3–7-mer 0). 또한 <code>{TRC13['shuf']}</code>에는 "
        f"<b>양 말단 3-bp Watson–Crick 역상보성</b>(<b>nt1 C ↔ nt15 G, nt2 A ↔ nt14 U, nt3 U ↔ nt13 A</b>)이 있다(native는 없음). "
        f"동일 조성의 전체 <b>{TRC13['n_single_nt_composition_permutations']:,}개</b> 서열 중 이 말단 3-bp 역상보를 가진 것은 <b>{TRC13['n_with_terminal_3bp_wc_reverse_complement']:,}개 = {TRC13['percent']:.2f}%</b> — "
        "<b>사후 서열 특징 빈도이며 유의확률이 아니다</b>. 말단 3-bp 역상보는 3-bp 말단 줄기(헤어핀 유사 자기구조)를 형성할 수 있어, "
        "<b>shufRNA가 native보다 높은 계면 신뢰도를 보인 이유가 서열 특이성 기각이 아니라 shufRNA 자체 구조 효과일 가능성</b>을 "
        "정직히 배제할 수 없다(RNA 단독·구조 앙상블 미실행). 추가 독립 셔플·조성 대조 앙상블도 미실행.", "body"))

    st.extend(h2("S1.6 국소 <2.0 Å 중첩 — has_clash = 0.0은 다시 전역 플래그"))
    st.append(P(
        f"25/25 요약 모두 <code>has_clash = 0.0</code>이지만, 재계산한 단백질–RNA 중원자 &lt;2.0 Å 쌍은 <b>{CL13['n_models_min_dist_lt2']}/25 모델</b>에 있다 "
        f"(<b>{CL13['total_sub2_pairs']}쌍</b>; {CL13['total_sub15_pairs']}쌍 &lt;1.5 Å; 전역 최소 <b>{CL13['global_min_dist']:.2f} Å</b> "
        f"{CL13['global_min_pair']['protein_res']} {CL13['global_min_pair']['protein_aa']} {CL13['global_min_pair']['protein_atom']} – nt{CL13['global_min_pair']['rna_res']} {CL13['global_min_pair']['rna_base']} {CL13['global_min_pair']['rna_atom']}). "
        "표·그림 4의 2.0–3.5 Å 접촉은 중첩 제거 값이며, 중첩 쌍을 산술적으로 빼는 것이 나머지 좌표의 물리적 타당성을 보장하지는 않는다.", "body"))
    t_s3 = [["작업", "min&lt;2.0 Å 모델", "쌍 &lt;2.0", "쌍 &lt;1.5", "최소 거리 범위 Å", "모델당 쌍"]]
    for k in S13["design"]["order"]:
        b = CL13["by_job"][k]
        t_s3.append([k, f"{b['n_models_min_dist_lt2']}/5", str(b["sub2_pairs_total"]), str(b["sub15_pairs_total"]),
                     f"{b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f}",
                     f"{b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f}"])
    t_s3.append(["<b>합계</b>", f"<b>{CL13['n_models_min_dist_lt2']}/25</b>", f"<b>{CL13['total_sub2_pairs']}</b>",
                 f"<b>{CL13['total_sub15_pairs']}</b>", f"<b>{CL13['global_min_dist']:.2f}</b>", "<b>0–18</b>"])
    st.extend(table_split("S3", "v1.3.0 25모델의 has_clash 플래그 vs 재계산 &lt;2.0 Å 국소 중첩",
                          make_table(t_s3, [88, 64, 56, 56, 76, 60], font_size=5.6, leading=7.5)))
    st.append(P(
        "겹침 다발 잔기(전체 &lt;2.0 Å 쌍): " + ", ".join(f"res {r}({n}쌍)" for r, n in CL13["sub2_pair_residue_top"]) + ". "
        "최단 예: " + "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']:.2f} Å" for e in CL13["examples"]) + ".", "body"))

    st.extend(h2("S1.7 ranking_score (25모델) — 공식 산식 재현과 한계"))
    st.append(P(
        f"25개 전부 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>(has_clash = 0)로 재현된다(최대 |잔차| {RK13['max_abs_residual']:.3f}). "
        f"작업별 중앙값: " + "; ".join(f"{k} {RK13['median_by_job'][k]:.2f}(최고 {RK13['max_by_job'][k]:.2f})" for k in S13["design"]["order"]) +
        f". 25모델 중 최고 ranking은 <b>{RK13['top_model']['condition']} m{RK13['top_model']['model']} ({RK13['top_model']['ranking_score']:.2f}; ipTM {RK13['top_model']['iptm']:.2f})</b> — shufRNA 복합체다. "
        f"fraction_disordered는 A0A0E0RS31 0.50–0.54 vs I1RW29 0.19–0.26이며 +0.5·fd 항이 A0A0E0RS31에 ≈+0.13–0.16의 순위 이점을 준다. "
        "<b>ranking_score는 0.8·ipTM을 포함하므로 계면 신뢰도와 독립이 아니며, 독립 검증으로 쓸 수 없다.</b>", "body"))

    st.extend(h2("S1.8 정직한 해석·권장 문구·한계"))
    st.append(P(
        f"<b>권장 문구.</b> “{S13['recommended_wording']['ko']}”<br/>"
        f"<i>EN: “{S13['recommended_wording']['en']}”</i><br/>"
        "(i) 시험한 단백질·RNA 조건에서 AUACGUU 선택적 인식을 지지하는 AF3 계면 신뢰도 우위는 관찰되지 않았다: A0A0E0RS31 ipTM 중앙값 0.46 vs 0.24, I1RW29 0.47 vs 0.40; "
        "PAE 최소 9.15 vs 14.2 Å / 5.1 vs 7.7 Å; 5×5 교차쌍 23/25·24/25·21/25; seed 186001 DiD +0.160(625조합 +0.050~+0.205). "
        "(ii) v1.2.0의 'paralog 우세(native RNA)' 방향은 seed를 넘어 재현되지만(I1RW29 0.43/0.40 vs A0A0E0RS31 0.23/0.24), 셔플 세포에서는 ipTM 차이가 거의 사라진다(0.47 vs 0.46; PAE 최소는 여전히 I1이 낮음 5.1 vs 9.15 Å) — RNA 의존적 상호작용(기술적). "
        "(iii) 이는 <b>생물학적 특이 인식 자체를 기각하는 단계가 아니며</b>, 결합·친화도 측정도 아니다. "
        "(iv) 한계: 작업당 seed 1개(5 확산 표본 = 의사반복), 2×2 seed 배분 불균형, 단일 shufRNA(말단 3-bp WC 역상보 1.60%), 15-nt RNA, "
        "국소 &lt;2.0 Å 중첩 23/25·154쌍, ranking_score에 0.8·ipTM 포함, 1ntmut·apo 미실행, 추론적 p-값 없음, GitHub main 반영 2011dc47 (Release v1.0.0·DOI 유지).", "body"))

    st.extend(h2("S1.9 그림 4"))
    st.append(figure_block(4, "fig4_v130_2x2_25models.png",
                           "v1.3.0 보충 25모델 — 5작업(2×2 세포)별 산접+중앙값/범위 4패널: A ipTM · B min PAE A→B · C RNA pLDDT · D 2.0–3.5 Å 접촉(중첩 제거). 각 패널 노트에 v1.2.0 참조 중앙값."))

    # ================= 부록 D =================
    st.extend(h1("부록 D", "v1.3.0 25모델 전체 표"))
    t_d = [["작업", "m", "seed", "ipTM", "pTM", "rank", "clash", "fd", "Cα pLDDT", "RNA pLDDT", "PAE min", "PAE med", "&lt;3.5", "2.0–3.5", "&lt;2.0", "min Å", "DUF", "non-DUF", "nt5–11", "nt6–7"]]
    for r in MS13:
        t_d.append([r["short"], str(r["model"]), r["seed"], f"{r['iptm']:.2f}", f"{r['ptm']:.2f}", f"{r['ranking_score']:.2f}",
                    f"{r['has_clash']:.1f}", f"{r['fraction_disordered']:.2f}", f"{r['plddt_protein_CA']:.2f}",
                    f"{r['plddt_rna_all']:.2f}", f"{r['pae_min_A_to_B']:.1f}", f"{r['pae_median_A_to_B']:.1f}",
                    f"{r['contacts_lt3_5']:.0f}", f"{r['contacts_2_0_3_5']:.0f}", f"{r['contacts_lt2_0']:.0f}",
                    f"{r['min_prot_rna_dist']:.2f}", f"{r['plddt_duf_mean']:.2f}", f"{r['plddt_nonduf_mean']:.2f}",
                    f"{r['rna_pos5_11_contacts']:.0f}", f"{r['scissile_contacts']:.0f}"])
    st.extend(table_split("D1", "AF3 v1.3.0 25모델 전체 지표 (작업 키 A·N3 = A0A0E0RS31×native 186003 · A·S1 = A0A0E0RS31×shufRNA 186001 · A·S3 = A0A0E0RS31×shufRNA 186003 · I·N1 = I1RW29×native 186001 · I·S1 = I1RW29×shufRNA 186001)",
                          make_table(t_d, [16, 11, 27, 19, 19, 21, 21, 19, 29, 29, 25, 25, 19, 24, 19, 22, 25, 29, 24, 22], font_size=4.8, leading=6.5)))
    st.append(Spacer(1, 6))

    # ================= 보충 S2 (v1.4.0) =================
    st.extend(h1("보충 S2", "v1.4.0 — 이염기 보존 S2/S3 대조 RNA와 I1RW29×shufRNA seed 186003 재현 (2026-12-29 저녁, 5작업 × 5모델 = 25모델, template-free)"))
    st.extend(h2("S2.1 설계·검증 — 이염기 보존 대조 S2/S3 + I1RW29 shufRNA seed 186003"))
    st.append(P(
        "챗지피티 95모델 독립 통계감사(2026-12-29 20:33 KST)의 정정 ①과 S2/S3 대조 설계를 반영해 2026-12-29 저녁(KST) AF3 5작업 × 5모델 = <b>25모델</b>을 추가했다: "
        "이염기 보존 대조 RNA <b>S2</b> <code>AUAUAUCGUUACCUC</code>·<b>S3</b> <code>AUAUUAUCGUACCUC</code> × A0A0E0RS31·I1RW29(seed 186001) 4작업 + "
        "I1RW29×shufRNA <b>seed 186003</b> 1작업. 전부 <code>useStructureTemplate: false</code>(5/5), <code>templates/</code> 0, <b>25/25 mmCIF에서 <code>_ma_template</code> 0행</b>, "
        "<b><code>has_clash = 0.0</code> 25/25</b>. 포장 입력은 <code>inputs/v140/</code> 5종 JSON(제출 <code>job_request.json</code>과 객체 수준 동일). "
        "체인 A = 단백질(425/364 aa), 체인 B = 15-nt RNA, 토큰 440/379, 원자 A 3,375/2,912 · B 312, full-data PAE↔요약 PAE ≤ 0.05 Å, pLDDT ≤ 0.10을 모델별 재검증했다. "
        "이로써 패키지 전체는 v1.2.0 3작업 + v1.3.0 5작업 + v1.4.0 5작업 = <b>13작업 × 5모델 = 65모델</b>이 된다.", "body"))
    st.append(P(
        "<b>PAE 방향 주의.</b> 저장소 관례는 단백질→RNA(A→B) 요약 필드 <code>chain_pair_pae_min[0][1]</code>이다. 이번 배치의 I1RW29 3작업에 대해 인계된 PAE_min 배열은 "
        "모델별 양방향 최소 min(A→B, B→A)이었고, A→B 요약 중앙값은 <b>6.20 / 5.68 / 6.09 Å</b>(I·Sh3 / I·D2 / I·D3), B→A 요약 중앙값은 7.12 / 5.19 / 6.11 Å이다. "
        "일관된 A→B 관례로 I1RW29 ΔPAE는 −2.62(shufRNA 186001) · −1.02(shufRNA 186003) · −2.04(S2) · −1.63(S3) Å이며, 독립 감사의 −2.53 / −1.90 Å(S2/S3)은 B→A가 더 낮은 중앙값을 쓴 것이다. "
        "모델별 B→A 값은 <code>pae_min_B_to_A</code>에 함께 저장했다.", "body"))
    t_s4 = [["작업 키(seed) · 키", "단백질 (길이) + RNA", "작업명", "토큰", "입력"]]
    for k in S14["design"]["order"]:
        d = S14["design"]["jobs"][k]
        t_s4.append([f"{k} ({d['seed']}) · {d['short']}", f"{d['protein']} ({d['protein_len']} aa) + {d['rna']}",
                     d["job_name"], str(d["tokens"]), d["input_json"]])
    st.extend(table_split("S4", "v1.4.0 5작업 입력 — 전부 template-free (A·D2 = A0A0E0RS31+S2 · A·D3 = A0A0E0RS31+S3 · I·D2 = I1RW29+S2 · I·D3 = I1RW29+S3 · I·Sh3 = I1RW29+shufRNA 186003)",
                          make_table(t_s4, [78, 128, 132, 22, 143], font_size=5.0, leading=6.8)))

    st.extend(h2("S2.2 작업별 요약 — v1.4.0 25모델 (기술 통계만)"))
    t_s5 = [["작업(seed)", "ipTM", "PAE 최소 Å(full; med)", "summary PAE 중앙", "RNA pLDDT", "Cα pLDDT", "&lt;3.5 Å", "2.0–3.5 Å", "&lt;2.0 Å", "최소거리 Å", "ranking", "fd"]]
    for k in S14["design"]["order"]:
        js = JS14[k]
        def _rm14(key, fmt):
            r = js["ranges"][key]
            return f"{fmt.format(r[0])}–{fmt.format(r[1])} (med {fmt.format(js['medians'][key])})"
        t_s5.append([f"{k} ({S14['design']['jobs'][k]['seed']})", _rm14("iptm", "{:.2f}"), _rm14("pae_min_A_to_B", "{:.1f}"),
                     f"{QA14['pae_min_summary_medians_by_job'][k]:.2f}", _rm14("plddt_rna_all", "{:.1f}"), _rm14("plddt_protein_CA", "{:.2f}"),
                     _rm14("contacts_lt3_5", "{:.0f}"), _rm14("contacts_2_0_3_5", "{:.0f}"),
                     f"{js['ranges']['contacts_lt2_0'][0]:.0f}–{js['ranges']['contacts_lt2_0'][1]:.0f} (Σ{js['sub2_pairs_total']})",
                     _rm14("min_prot_rna_dist", "{:.2f}"), _rm14("ranking_score", "{:.2f}"), f"{js['ranges']['fraction_disordered'][0]:.2f}–{js['ranges']['fraction_disordered'][1]:.2f}"])
    st.extend(table_split("S5", "v1.4.0 5작업 25모델 — 범위(5모델)와 중앙값. PAE 최소는 full-data(0.1 Å), summary PAE는 요약 필드 중앙값",
                          make_table(t_s5, [62, 42, 46, 34, 42, 38, 40, 38, 42, 38, 42, 30], font_size=5.0, leading=6.9)))

    st.extend(h2("S2.3 S2/S3 서열 전수 검증 — 숨은 편향 공개"))
    st.append(P(
        "이염기 보존 대조 S2·S3를 native 15-mer <code>AUAUAUACGUUCCUC</code>와 전수 비교했다: 15 nt · 단일염기 조성(A4 U6 C4 G1) 동일 · 이염기 빈도"
        "(AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1) 동일 · 양쪽 4-nt 말단(AUAU / CCUC) 보존 · AUACGUU 제거 · native와 정확히 4자리 차이"
        "(S2 nt 7·8·9·11; S3 nt 5·6·7·11) · 말단 3-bp Watson–Crick 역상보 없음. 제약 공간 전수 열거: 이염기 빈도+첫 염기 A 고정 <b>660종</b> → "
        "양쪽 4-nt 고정 <b>12종</b> → AUACGUU 최소 불일치 ≥3 <b>3종</b> → native와 정확히 4자리 차이 <b>2종</b> = 정확히 <b>S2와 S3</b>다"
        "(12종 중 4자리 차이 4종 가운데 나머지 2종은 모티프에 더 가깝다).", "body"))
    t_s6 = [["RNA", "서열", "조성", "이염기", "5′/3′ 4-nt", "AUACGUU", "최소 불일치", "native와 다른 자리", "말단 3-bp RC"]]
    for code in ("native", "shuf", "S2", "S3"):
        d = SV14["per_rna"][code]
        comp = " ".join(f"{b}{d['single_nt_composition'][b]}" for b in "AUCG")
        din = "동일" if d["same_dinucleotide_counts_as_native"] else "다름"
        pos = ", ".join(str(x) for x in d["positions_differing_from_native_1based"]) or "—"
        rc = "있음" if d["terminal_3bp_wc_reverse_complement_present"] else "없음"
        t_s6.append([code, d["sequence"], comp, din, f"{d['ends_5']} / {d['ends_3']}", "있음" if d["contains_AUACGUU"] else "없음",
                     str(d["min_mismatch_to_AUACGUU_7mer"]), f"{d['n_positions_differing_from_native']} ({pos})", rc])
    st.extend(table_split("S6", "S2/S3 서열 검증 — 이염기 빈도·양 끝 4-nt 보존·AUACGUU 제거·4자리 차이·말단 3-bp 역상보 없음",
                          make_table(t_s6, [28, 78, 42, 26, 50, 32, 30, 110, 34], font_size=5.0, leading=6.8)))
    st.append(P(
        "<b>숨은 편향 공개 — S2/S3는 완전한 비특이성 증명이 아니다.</b> S2·S3 모두 native에 없는 <b>UCGU</b>·<b>UACC</b>를 새로 만들고 "
        "<b>CGU를 보존</b>한다(S2는 CGUU도 보존). 제약 조건을 만족하는 <b>12/12</b> 서열(그리고 이염기 동일 공간 <b>660/660</b>)이 CGU를 보존한다"
        "(4/12 CGUU 보존, 6/12 UCGU 생성, 6/12 UACC 생성). 따라서 S2/S3는 <b>AUACGUU 전체 7-nt 모티프의 필요성</b>을 평가하는 대조군으로 한정하며 "
        "CGU 핵심이나 일반적 서열 비특이성의 증명이 아니다. 또한 <b>S3에는 내부 3-bp 줄기 후보</b>(U2–A11, A3–U10 Watson–Crick; U4–G9 G–U wobble; 4-nt 고리 nt 5–8)가 있다.", "body"))

    st.extend(h2("S2.4 효과 크기·교차쌍·삭제 민감도·Difference-in-Differences (기술 통계)"))
    st.append(P("Δ = 대조 − seed 일치 native(작업 중앙값). ΔPAE &lt; 0은 대조의 최소 PAE A→B(요약 필드)가 더 낮음(좋음)을 뜻한다. "
                "교차쌍 = 25 모델쌍(5 native × 5 대조), 삭제 민감도(LOO) = 양쪽에서 모델 1개씩 제외한 25조합의 ΔipTM 범위. 추론적 통계 없음.", "body"))
    t_s7 = [["단백질", "대조", "seed", "native 작업 → ipTM 중앙", "대조 작업 → ipTM 중앙", "ΔipTM 중앙", "Δ 평균", "교차쌍 대조 &gt; native", "LOO 25조합 범위", "ΔPAE A→B Å", "ΔRNA pLDDT"]]
    for c in ES14["comparisons"]:
        loo = c["leave_one_out_one_each"]
        t_s7.append([c["protein"], c["control"], c["seed"], f"{c['native_job']} → {c['native_iptm_median']:.3f}", f"{c['control_job']} → {c['control_iptm_median']:.3f}",
                     f"<b>{c['delta_iptm_median']:+.3f}</b>", f"{c['delta_iptm_mean']:+.3f}", f"<b>{c['n_control_gt_native']}/25</b> (= {c['n_equal']})",
                     f"{loo['min']:+.3f}~{loo['max']:+.3f}", f"{c['delta_pae_min_summary']:+.2f}", f"{c['delta_rna_plddt']:+.2f}"])
    st.extend(table_split("S7", "seed 일치 대조 vs native — 8개 비교(작업 중앙값). ΔPAE는 A→B 요약 필드 관례",
                          make_table(t_s7, [42, 34, 24, 68, 68, 32, 28, 40, 54, 30, 28], font_size=4.6, leading=6.3)))
    st.append(P(
        f"<b>정정 ① — I1RW29 native seed 186003 중앙값은 0.430(v1.2.0 코어 paralog 조건).</b> 기존 원자료 <code>CONJ186_I1RW29_nativeRNA</code>(seed 186003) "
        f"ipTM <b>0.48, 0.46, 0.43, 0.37, 0.36 → 중앙값 0.430</b>(평균 {CORR14['native_iptm_mean']:.3f}); 신규 I1RW29×shufRNA seed 186003은 0.49, 0.44, 0.42, 0.39, 0.38 → "
        f"중앙값 <b>0.420</b>(평균 {CORR14['new_shuf_186003_iptm_mean']:.3f}). <b>ΔipTM = {CORR14['delta_iptm_median']:+.3f}(중앙값) / {CORR14['delta_iptm_mean']:+.3f}(평균); "
        f"LOO {CORR14['leave_one_out_one_each']['min']:+.3f}~{CORR14['leave_one_out_one_each']['max']:+.3f}</b> — 사실상 <b>동률</b>이다. "
        "I1RW29 shufRNA 역전은 seed 186001에서는 재현(+0.070, 21/25)되지만 seed 186003에서는 아니다(−0.010, 14/25) — <b>부분 재현</b>.", "body"))
    t_s8 = [["대조(seed)", "A0A0E0RS31 Δ", "I1RW29 Δ", "DiD", "LOO 625조합 범위", "양성"]]
    for name, d in ES14["difference_in_differences"].items():
        loo = d["leave_one_out"]
        t_s8.append([f"{d['control']} ({d['seed']})", f"{d['a0a_delta']:+.3f}", f"{d['i1_delta']:+.3f}", f"<b>{d['did']:+.3f}</b>",
                     f"{loo['min']:+.3f}~{loo['max']:+.3f}", f"{loo['n_positive']}/625"])
    st.extend(table_split("S8", "단백질 수준 Difference-in-Differences — DiD = (A0A 대조 − A0A native) − (I1 대조 − I1 native); 네 조건에서 1모델씩 제외(5^4 = 625)",
                          make_table(t_s8, [80, 56, 56, 44, 96, 44], font_size=5.4, leading=7.2)))
    st.append(P(
        "<b>판독.</b> (i) A0A0E0RS31에서는 모든 대조가 seed 일치 native보다 높다: shufRNA 186001 +0.230(23/25) · 186003 +0.220(24/25) · S2 +0.200(23/25) · "
        "S3 <b>+0.320(25/25)</b>(native 최댓값 0.42 &lt; S3 최솟값 0.50; 양쪽 1모델씩 삭제 민감도 +0.305~+0.360, 25/25 양성) — A0A0E0RS31 역전은 견고한 기술적 결과다. "
        "(ii) I1RW29는 seed 186001에서 대조가 높지만(shufRNA +0.070 21/25; S2 +0.140 22/25; S3 +0.040 22/25), shufRNA seed 186003은 동률(−0.010, 14/25)이다; S2/S3는 seed 186003 미실행. "
        "(iii) DiD는 네 대조 모두 양성이다(+0.160, +0.230, +0.060, +0.280; LOO 625조합 양성 수 625/625, 625/625, 535/625, 625/625) — 대조 우위가 A0A0E0RS31에서 더 크다. "
        "(iv) S3는 A0A0E0RS31에서 가장 강한 대조지만 내부 3-bp 줄기(S2.3)와 UCGU/UACC 생성을 동반한다.", "body"))

    st.extend(h2("S2.5 자유 RNA 2차구조 (ViennaRNA 2.8.0, 37°C) — 보충 계산"))
    t_s9 = [["RNA", "서열", "MFE kcal/mol", "P(완전 비결합) %", "최대 염기쌍 확률 %"]]
    for code in ("native", "shuf", "S2", "S3"):
        r = RSS14["per_rna"][code]
        t_s9.append([code, r["sequence"], f"{r['mfe_kcal_mol']:.2f} (<code>{r['mfe_structure']}</code>)",
                     f"<b>{r['p_fully_unpaired_percent']:.2f}</b>", f"{r['max_base_pair_probability_percent']:.3f}"])
    st.extend(table_split("S9", "ViennaRNA 2.8.0(Python RNA 모듈, 37°C, 자유 RNA·단백질 없음, 기본 dangles 2) — MFE·완전 비결합 확률·최대 염기쌍 확률",
                          make_table(t_s9, [34, 80, 92, 62, 54], font_size=5.2, leading=7.0)))
    st.append(P(
        f"3쌍 줄기 확률(자유 RNA, 세 쌍을 모두 포함하는 모든 구조 확률의 합): <b>shufRNA 말단 3-bp</b>(nt 1–15·2–14·3–13; C1–G15, A2–U14, U3–A13) "
        f"<b>{RSS14['stem_shuf_terminal_3bp']['probability_all_pairs_formed_percent']:.4f}%</b> (주 구조 <code>(((.........)))</code> "
        f"{RSS14['stem_shuf_terminal_3bp']['structures'][0]['probability_percent']:.4f}%); <b>S3 내부 3-bp</b>(nt 2–11·3–10·4–9; U2–A11, A3–U10, U4–G9 wobble) "
        f"<b>{RSS14['stem_s3_internal_3bp']['probability_all_pairs_formed_percent']:.4f}%</b> (주 구조 <code>.(((....)))....</code> "
        f"{RSS14['stem_s3_internal_3bp']['structures'][0]['probability_percent']:.4f}%). "
        f"<b>외부 검산 일치:</b> 독립 95모델 감사(2026-12-29 20:33 KST)는 MFE 0.00 전부, 완전 비결합 확률 native {RSS14['external_cross_check']['p_fully_unpaired_percent']['native']:.2f}% · "
        f"shuf {RSS14['external_cross_check']['p_fully_unpaired_percent']['shuf']:.2f}% · S2 {RSS14['external_cross_check']['p_fully_unpaired_percent']['S2']:.2f}% · "
        f"S3 {RSS14['external_cross_check']['p_fully_unpaired_percent']['S3']:.2f}%, 줄기 확률 {RSS14['external_cross_check']['stem_probability_percent']['shuf_terminal_3bp']:.3f}% / "
        f"{RSS14['external_cross_check']['stem_probability_percent']['S3_internal_3bp']:.3f}%를 보고했고, 로컬 계산은 네 비결합 확률을 정확히(최대 차이 "
        f"{RSS14['local_vs_external_agreement']['p_unpaired_max_abs_diff_pp']:.3f} pp), 줄기 확률은 {max(RSS14['local_vs_external_agreement']['stem_shuf_abs_diff_pp'], RSS14['local_vs_external_agreement']['stem_s3_abs_diff_pp']):.4f} pp 이내로 재현한다. "
        "<b>판독:</b> 네 서열 모두 MFE 구조가 완전히 풀려 있고 앙상블의 ≥96.6%가 비결합이며 자유 RNA에서 줄기 형성은 ≤ ~1.2%이므로, 안정적인 자유 RNA 헤어핀이 결과를 설명한다는 근거는 약하다. "
        "단백질 결합 상태에서의 구조 유도 가능성은 남는다. 기존 1.60%는 동일 조성 서열 중 특징 빈도이며 헤어핀 형성 확률이 아니다(외부 0.646% / 로컬 0.6455%).", "body"))

    st.extend(h2("S2.6 국소 &lt;2.0 Å 중첩 — v1.4.0 25모델"))
    st.append(P(
        f"25/25 요약 모두 <code>has_clash = 0.0</code>이지만 재계산한 단백질–RNA 중원자 &lt;2.0 Å 쌍은 <b>{CL14['n_models_min_dist_lt2']}/25 모델</b>에 있다 "
        f"(<b>{CL14['total_sub2_pairs']}쌍</b>; {CL14['total_sub15_pairs']}쌍 &lt;1.5 Å; 전역 최소 <b>{CL14['global_min_dist']:.2f} Å</b> "
        f"{CL14['global_min_pair']['protein_res']} {CL14['global_min_pair']['protein_aa']} {CL14['global_min_pair']['protein_atom']} – nt{CL14['global_min_pair']['rna_res']} "
        f"{CL14['global_min_pair']['rna_base']} {CL14['global_min_pair']['rna_atom']}) — 전역 충돌 임계치 이하의 국소 중첩이다. 2.0–3.5 Å 접촉은 중첩 제거 값이다.", "body"))
    t_s10 = [["작업", "min&lt;2.0 Å 모델", "쌍 &lt;2.0", "쌍 &lt;1.5", "최소 거리 범위 Å", "모델당 쌍"]]
    for k in S14["design"]["order"]:
        b = CL14["by_job"][k]
        t_s10.append([k, f"{b['n_models_min_dist_lt2']}/5", str(b["sub2_pairs_total"]), str(b["sub15_pairs_total"]),
                      f"{b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f}",
                      f"{b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f}"])
    t_s10.append(["<b>합계</b>", f"<b>{CL14['n_models_min_dist_lt2']}/25</b>", f"<b>{CL14['total_sub2_pairs']}</b>",
                  f"<b>{CL14['total_sub15_pairs']}</b>", f"<b>{CL14['global_min_dist']:.2f}</b>", "—"])
    st.extend(table_split("S10", "v1.4.0 25모델 has_clash 플래그 vs 재계산 &lt;2.0 Å 국소 중첩",
                          make_table(t_s10, [88, 64, 56, 56, 76, 60], font_size=5.6, leading=7.5)))
    st.append(P("최단 예: " + "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']:.2f} Å" for e in CL14["examples"]) + ".", "body"))

    st.extend(h2("S2.7 ranking_score (v1.4.0 25모델)"))
    st.append(P(
        f"25개 전부 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>(has_clash = 0)로 재현된다(최대 |잔차| {RK14['max_abs_residual']:.3f}). "
        "작업별 중앙값: " + "; ".join(f"{k} {RK14['median_by_job'][k]:.2f}(최고 {RK14['max_by_job'][k]:.2f})" for k in S14["design"]["order"]) +
        f". 최고는 <b>{RK14['top_model']['condition']} m{RK14['top_model']['model']} ({RK14['top_model']['ranking_score']:.2f}; ipTM {RK14['top_model']['iptm']:.2f})</b>. "
        "fraction_disordered는 A0A0E0RS31 0.53–0.54 vs I1RW29 0.20–0.24. <b>ranking_score는 0.8·ipTM을 포함하므로 독립 검증이 아니다.</b>", "body"))

    st.extend(h2("S2.8 해석·독립 감사 판정·한계 (v1.4.0)"))
    st.append(P(
        "<b>권장 문구.</b> “A0A0E0RS31에서 AUACGUU 함유 native RNA가 더 높은 계면 예측 신뢰도를 나타낼 것이라는 가설은 이번 대조 조건에서 지지되지 않았으며"
        "(조성·이염기 보존 셔플과 S2/S3 대조 모두 우세), I1RW29의 역전은 seed 186001에서만 재현되고 seed 186003에서는 사실상 동률이었다. "
        "기존 셔플의 말단 역상보성만으로 역전을 설명하기도 어려워졌다. 다만 실제 결합 친화도, 모티프 인식 및 절단 기능의 부재까지 입증되지는 않았다.”<br/>"
        "<i>EN: “The hypothesis that the AUACGUU-containing native RNA gives higher AF3 interface prediction confidence in A0A0E0RS31 was not supported in these control conditions; "
        "the I1RW29 reversal replicated at seed 186001 but was effectively a tie at seed 186003. The terminal reverse complement of the original shuffle no longer explains the reversal, "
        "but absence of binding affinity, motif recognition and cleavage function is not proven.”</i>", "body"))
    st.append(P(
        "(i) A0A0E0RS31은 모든 대조에서 native보다 높다(shuf 186001 +0.230 · 186003 +0.220 · S2 +0.200 · S3 +0.320) — 견고한 기술적 결과. "
        "(ii) I1RW29는 부분 재현(shuf 186001 +0.070 / 186003 −0.010; S2 +0.140 · S3 +0.040은 seed 186001만). "
        "(iii) 말단 역상보성만으로 역전을 설명할 수 없다 — S2/S3는 말단 역상보가 없는데도 A0A0E0RS31에서 더 높고, 자유 RNA ViennaRNA 줄기 형성 확률도 ≤ ~1.2%다. "
        "(iv) S2/S3는 AUACGUU 전체 모티프 필요성 대조군에 한정: UCGU·UACC 생성, CGU 보존(12/12, 660/660), S2 CGUU 보존, S3 내부 3-bp(U2–A11·A3–U10·U4–G9) — "
        "일반적 비특이성 증명이 아니며 결합·친화도·모티프 인식·절단 부재의 증명도 아니다. "
        "(v) <b>독립 감사 판정(ChatGPT 95모델 감사, 2026-12-29 20:33 KST):</b> #186 S2/S3 대조 설계 통과(잔여 편향 존재) · A0A0E0RS31 역전 견고한 기술적 결과 · "
        "I1RW29 역전 부분 재현 · #186 v1.4.0 보충 <b>GO</b>. "
        "(vi) 작업당 seed 1개(5 확산 표본 = 의사반복; AF3 m0–m4는 순위 모델) — 모든 교차쌍·삭제 민감도·DiD는 기술 통계이며 추론적 p-값·유의검정은 없다. "
        "(vii) 상태: v1.4.0 GitHub main 공개(0e701e5; Release v1.0.0·기존 DOI 유지; v1.4.0 Release·Zenodo 없음). "
        "v1.2.0 코어 15모델·v1.3.0 25모델 수치는 무변경.", "body"))

    st.extend(h2("S2.9 그림 5"))
    st.append(figure_block(5, "fig5_v140_dinuc_controls.png",
                           "v1.4.0 보충 25모델 — A: 작업별 ipTM(대조+seed 일치 참조) · B: ΔipTM(대조 − seed 일치 native) 8비교와 교차쌍 수 · "
                           "C: 최소 PAE A→B(요약) · D: 자유 RNA ViennaRNA 완전 비결합 확률과 3쌍 줄기 확률."))

    # ================= 부록 E =================
    st.extend(h1("부록 E", "v1.4.0 25모델 전체 표"))
    t_e = [["작업", "m", "seed", "ipTM", "pTM", "rank", "clash", "fd", "Cα pLDDT", "RNA pLDDT", "PAE min", "PAE med", "&lt;3.5", "2.0–3.5", "&lt;2.0", "min Å", "DUF", "non-DUF", "nt5–11", "nt6–7"]]
    for r in MS14:
        t_e.append([r["short"], str(r["model"]), r["seed"], f"{r['iptm']:.2f}", f"{r['ptm']:.2f}", f"{r['ranking_score']:.2f}",
                    f"{r['has_clash']:.1f}", f"{r['fraction_disordered']:.2f}", f"{r['plddt_protein_CA']:.2f}",
                    f"{r['plddt_rna_all']:.2f}", f"{r['pae_min_A_to_B']:.1f}", f"{r['pae_median_A_to_B']:.1f}",
                    f"{r['contacts_lt3_5']:.0f}", f"{r['contacts_2_0_3_5']:.0f}", f"{r['contacts_lt2_0']:.0f}",
                    f"{r['min_prot_rna_dist']:.2f}", f"{r['plddt_duf_mean']:.2f}", f"{r['plddt_nonduf_mean']:.2f}",
                    f"{r['rna_pos5_11_contacts']:.0f}", f"{r['scissile_contacts']:.0f}"])
    st.extend(table_split("E1", "AF3 v1.4.0 25모델 전체 지표 (작업 키 A·D2 = A0A0E0RS31×S2 186001 · A·D3 = A0A0E0RS31×S3 186001 · I·D2 = I1RW29×S2 186001 · I·D3 = I1RW29×S3 186001 · I·Sh3 = I1RW29×shufRNA 186003)",
                          make_table(t_e, [16, 11, 27, 19, 19, 21, 21, 19, 29, 29, 25, 25, 19, 24, 19, 22, 25, 29, 24, 22], font_size=4.8, leading=6.5)))
    st.append(Spacer(1, 6))

    # ================= 보충 S3 (v1.5.0) =================
    st.extend(h1("보충 S3", "v1.5.0 — 2×2×2 seed-186003 완성: S2/S3 대조 RNA × A0A0E0RS31/I1RW29 × seed 186003 (4작업 × 5모델 = 20 신규 모델; 전체 85모델, template-free)"))
    st.extend(h2("S3.1 설계·아카이브 추출·검증"))
    st.append(P(
        "2026-12-30(KST) AF3 4작업 × 5모델 = <b>20 신규 모델</b>로 이염기 보존 대조 RNA <b>S2</b> <code>AUAUAUCGUUACCUC</code>·<b>S3</b> <code>AUAUUAUCGUACCUC</code>를 "
        "두 단백질(A0A0E0RS31·I1RW29) × <b>seed 186003</b>에 적용해 균형 <b>2×2×2 코어</b>(단백질 {A0A0E0RS31, I1RW29} × RNA {S2, S3} × seed {186001, 186003} = 8세포 × 5모델 = "
        "<b>40모델</b>)를 완성했다. 전부 <code>useStructureTemplate: false</code>(4/4), <code>templates/</code> 0, <b>20/20 mmCIF에서 <code>_ma_template</code> 0행</b>, "
        "<b><code>has_clash = 0.0</code> 20/20</b>. 포장 입력은 <code>inputs/v150/</code> 4종 JSON(제출 <code>job_request.json</code>과 객체 수준 동일). "
        "네 AF3 zip 아카이브(<code>attachments/2026-12-30/fold_conj186_*.zip</code>)를 깨끗하게 추출해(각 19파일, 모든 파일이 아카이브 원소와 바이트 동일) "
        "<code>tmp/af3_2026-12-30/{1_186_A0A_S2_186003, 2_186_A0A_S3_186003, 3_186_I1RW29_S2_186003, 4_186_I1RW29_S3_186003}/</code>에 두었다. 같은 폴더의 무관한 "
        "#135 폴더(<code>5_135_native_135002</code>, <code>6_135_GCex_135002</code>)는 읽지도 쓰지도 않았다. "
        "이로써 2×2×2 완성 시점 패키지는 기존 65모델(v1.2.0 15 + v1.3.0 25 + v1.4.0 25) + 신규 20모델 = <b>85 고유 모델</b>(17작업 × 5; seed 186005 addendum 포함 전체 95 고유 모델, 19작업 × 5) — 40(2×2×2 코어) + 20(seed 일치 native 참조 4작업) + "
        "25(shufRNA·이전 대조 5작업)이다. 체인 A = 단백질(425/364 aa), 체인 B = 15-nt RNA(제출 순서 그대로, 재배치 없음), 토큰 440/379, 원자 A 3,375/2,912 · B 312, "
        "full-data PAE ↔ 요약 PAE ≤ 0.05 Å, pLDDT ≤ 0.10을 모델별 재검증했다. 원시 파일 4×19개의 SHA-256과 zip SHA-256은 <code>results/v150_2x2x2_summary.json → raw_archives</code>에 기록한다.", "body"))
    st.append(P(
        "<b>PAE 방향 주의.</b> 저장소 관례는 단백질→RNA(A→B) 요약 필드 <code>chain_pair_pae_min[0][1]</code>이다. 신규 4작업의 B→A 요약 중앙값은 "
        "A·D2-3 8.68 Å · A·D3-3 4.57 Å · I·D2-3 5.39 Å · I·D3-3 6.18 Å(full-data B→A 8.7 / 4.6 / 5.4 / 6.2 Å)로 별도 보고하며 A→B와 섞지 않는다. "
        "모델별 값 <code>results/v150_models_20.csv</code>, 뉴클레오타이드별 접촉 <code>results/v150_contacts_per_nucleotide_20.csv</code>(300행).", "body"))
    t_s11 = [["작업 키(seed) · 키", "단백질 (길이) + RNA", "작업명", "토큰", "입력"]]
    for k in S15["design"]["order"]:
        d = S15["design"]["jobs"][k]
        t_s11.append([f"{k} ({d['seed']}) · {d['short']}", f"{d['protein']} ({d['protein_len']} aa) + {d['rna']}",
                      d["job_name"], str(d["tokens"]), d["input_json"]])
    st.extend(table_split("S11", "v1.5.0 4작업 입력 — 전부 template-free (A·D2-3 = A0A0E0RS31+S2 · A·D3-3 = A0A0E0RS31+S3 · I·D2-3 = I1RW29+S2 · I·D3-3 = I1RW29+S3, seed 186003)",
                          make_table(t_s11, [78, 128, 132, 22, 143], font_size=5.0, leading=6.8)))

    st.extend(h2("S3.2 작업별 요약 — v1.5.0 20모델 (기술 통계만)"))
    t_s12 = [["작업(seed)", "ipTM", "PAE 최소 Å(full; med)", "summary PAE 중앙", "RNA pLDDT", "Cα pLDDT", "&lt;3.5 Å", "2.0–3.5 Å", "&lt;2.0 Å", "최소거리 Å", "ranking", "fd"]]
    for k in S15["design"]["order"]:
        js = JS15[k]
        def _rm15(key, fmt, js=js):
            r = js["ranges"][key]
            return f"{fmt.format(r[0])}–{fmt.format(r[1])} (med {fmt.format(js['medians'][key])})"
        t_s12.append([f"{k} ({S15['design']['jobs'][k]['seed']})", _rm15("iptm", "{:.2f}"), _rm15("pae_min_A_to_B", "{:.1f}"),
                      f"{QA15['pae_min_summary_medians_by_job'][k]:.2f}", _rm15("plddt_rna_all", "{:.1f}"), _rm15("plddt_protein_CA", "{:.2f}"),
                      _rm15("contacts_lt3_5", "{:.0f}"), _rm15("contacts_2_0_3_5", "{:.0f}"),
                      f"{js['ranges']['contacts_lt2_0'][0]:.0f}–{js['ranges']['contacts_lt2_0'][1]:.0f} (Σ{js['sub2_pairs_total']})",
                      _rm15("min_prot_rna_dist", "{:.2f}"), _rm15("ranking_score", "{:.2f}"), f"{js['ranges']['fraction_disordered'][0]:.2f}–{js['ranges']['fraction_disordered'][1]:.2f}"])
    st.extend(table_split("S12", "v1.5.0 4작업 20모델 — 범위(5모델)와 중앙값. PAE 최소는 full-data(0.1 Å), summary PAE는 요약 필드 중앙값",
                          make_table(t_s12, [62, 42, 46, 34, 42, 38, 40, 38, 42, 38, 42, 30], font_size=5.0, leading=6.9)))
    st.append(P(
        "모델별 ipTM: <code>a0a_s2_186003</code> 0.46, 0.42, 0.42, 0.31, 0.22 · <code>a0a_s3_186003</code> 0.67, 0.65, 0.64, 0.64, 0.60 · "
        "<code>i1_s2_186003</code> 0.55, 0.52, 0.52, 0.52, 0.31 · <code>i1_s3_186003</code> 0.51, 0.51, 0.47, 0.43, 0.39. "
        "20개 ranking_score 전부 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>(has_clash = 0)로 재현된다"
        f"(최대 |잔차| {RK15['max_abs_residual']:.3f}); 최고는 <b>{RK15['top_model']['condition']} m{RK15['top_model']['model']} ({RK15['top_model']['ranking_score']:.2f}; ipTM {RK15['top_model']['iptm']:.2f})</b>. "
        "<b>ranking_score는 0.8·ipTM을 포함하므로 독립 검증이 아니다.</b>", "body"))

    st.extend(h2("S3.3 seed 일치 대조 vs native (8비교) — 대조 우위가 모든 단백질·seed에서 관찰"))
    st.append(P("Δ = 대조 − seed 일치 native(작업 중앙값). ΔPAE &lt; 0은 대조의 최소 PAE A→B가 더 낮음(좋음)을 뜻한다. "
                "교차쌍 25쌍은 5+5 = 10모델을 재사용하므로 <b>25개의 독립 관측이 아니다</b>. LOO = 양쪽에서 모델 1개씩 제외한 25조합의 ΔipTM 범위. 추론적 통계 없음.", "body"))
    t_s13 = [["단백질", "대조", "seed", "native → ipTM 중앙", "대조 → ipTM 중앙", "ΔipTM 중앙", "Δ 평균", "교차쌍 대조 &gt; native", "LOO 25조합", "ΔPAE A→B Å"]]
    for c in ES15["comparisons"]:
        loo = c["leave_one_out_one_each"]
        t_s13.append([c["protein"], c["control"], c["seed"], f"{c['native_job']} → {c['native_iptm_median']:.3f}", f"{c['control_job']} → {c['control_iptm_median']:.3f}",
                      f"<b>{c['delta_iptm_median']:+.3f}</b>", f"{c['delta_iptm_mean']:+.3f}", f"<b>{c['n_control_gt_native']}/25</b> (= {c['n_equal']})",
                      f"{loo['min']:+.3f}~{loo['max']:+.3f}", f"{c['delta_pae_min_summary']:+.2f}"])
    st.extend(table_split("S13", "seed 일치 대조 vs native — 8비교(작업 중앙값). ΔPAE는 A→B 요약 필드 관례, 200/200 LOO 조합 양성(ΔipTM)·음성(ΔPAE)",
                          make_table(t_s13, [44, 30, 26, 72, 72, 32, 28, 42, 54, 30], font_size=4.6, leading=6.3)))

    st.extend(h2("S3.4 핵심 결과 — 단백질 의존적 S3 − S2 순위 역전(두 seed 모두), DiD, 자기반증"))
    st.append(P("8세포 × 5모델 = 40 코어 모델의 S3 − S2 대비. A0A0E0RS31은 두 seed 모두 S3 &gt; S2, I1RW29는 두 seed 모두 S2 &gt; S3다.", "body"))
    t_s14 = [["단백질", "seed", "S2 중앙", "S3 중앙", "S3 − S2 ΔipTM", "Δ 평균", "교차쌍 S3 &gt; S2", "LOO 25조합", "S3 − S2 ΔPAE Å"]]
    for key in ("A0A0E0RS31/186001", "A0A0E0RS31/186003", "I1RW29/186001", "I1RW29/186003"):
        e = S3S2_15[key]
        loo = e["leave_one_out_one_each"]
        t_s14.append([e["protein"], e["seed"], f"{e['s2_iptm_median']:.3f}", f"{e['s3_iptm_median']:.3f}",
                      f"<b>{e['delta_iptm_median']:+.3f}</b>", f"{e['delta_iptm_mean']:+.3f}", f"{e['n_s3_gt_s2']}/25",
                      f"{loo['min']:+.3f}~{loo['max']:+.3f}", f"{e['delta_pae_min_summary']:+.2f}"])
    st.extend(table_split("S14", "S3 − S2 대비(작업 중앙값) — A0A0E0RS31 +0.120/+0.220 vs I1RW29 −0.100/−0.050: 단백질 의존적 순위 역전이 두 seed에서 재현",
                          make_table(t_s14, [56, 40, 40, 40, 52, 44, 50, 66, 52], font_size=5.2, leading=7.0)))
    st.append(P(
        "<b>Difference-in-differences</b> <code>DiD = ((A0A0E0RS31 S3 − A0A0E0RS31 S2) − (I1RW29 S3 − I1RW29 S2))</code>, 네 세포에서 1모델씩 제외(5^4 = 625조합): "
        f"<b>seed 186001 DiD +{DID15['S3_minus_S2_186001']['iptm']['did']:.3f}</b> (LOO {DID15['S3_minus_S2_186001']['iptm']['leave_one_out']['min']:+.3f}~"
        f"{DID15['S3_minus_S2_186001']['iptm']['leave_one_out']['max']:+.3f}, {DID15['S3_minus_S2_186001']['iptm']['leave_one_out']['n_positive']}/625 &gt; 0; "
        f"PAE DiD <b>{DID15['S3_minus_S2_186001']['pae_min_summary']['did']:+.2f} Å</b>, {DID15['S3_minus_S2_186001']['pae_min_summary']['leave_one_out']['n_negative']}/625 &lt; 0) · "
        f"<b>seed 186003 DiD +{DID15['S3_minus_S2_186003']['iptm']['did']:.3f}</b> (LOO {DID15['S3_minus_S2_186003']['iptm']['leave_one_out']['min']:+.3f}~"
        f"{DID15['S3_minus_S2_186003']['iptm']['leave_one_out']['max']:+.3f}, {DID15['S3_minus_S2_186003']['iptm']['leave_one_out']['n_positive']}/625 &gt; 0; "
        f"PAE DiD <b>{DID15['S3_minus_S2_186003']['pae_min_summary']['did']:+.2f} Å</b>, {DID15['S3_minus_S2_186003']['pae_min_summary']['leave_one_out']['n_negative']}/625 &lt; 0).", "body"))
    st.append(P(
        f"<b>seed 강화 주장의 자기반증.</b> 점추정은 +{SEED15['did_186001']:.2f}에서 +{SEED15['did_186003']:.2f}로 올랐다(차이 +{SEED15['observed_difference']:.2f}). "
        f"8세포의 모든 단일 삭제 조합(5^8 = <b>{SEED15['n_combinations']:,}</b>조합)에서 <code>D = DiD(186003) − DiD(186001)</code>는 "
        f"<b>최소 −0.030, 최대 +0.200; 양성 {SEED15['sign_counts_3dec']['n_positive']:,}, 동률 {SEED15['sign_counts_3dec']['n_tie']:,}, 음성 {SEED15['sign_counts_3dec']['n_negative']:,}</b>"
        f"(소수 3자리 반올림 값; 음성 {SEED15['fraction_negative']*100:.2f}%). <b>«seed 사이에 상호작용이 강화되었다»는 주장은 기각한다.</b>", "body"))
    st.append(P(
        "<b>native 참조 DiD</b> <code>((A_ctrl − A_native) − (I_ctrl − I_native))</code>(625조합, 3자리 반올림 부호): "
        "S2−native 186001 <b>+0.060</b>(535/625 &gt; 0, 12 동률, 78 &lt; 0 — 완전 분리 아님), 186003 <b>+0.090</b>(625/625 &gt; 0); "
        "S3−native 186001 <b>+0.280</b>(625/625 &gt; 0), 186003 <b>+0.360</b>(625/625 &gt; 0). "
        "S2의 seed 186001 결과는 완전 분리로 보고하지 않는다.", "body"))

    st.extend(h2("S3.5 혼란 요인 열거(파이썬 재검증) — 서열 제약과 잔여 구조적 혼란"))
    st.append(P(
        "native 단일염기 조성(A4 U6 C4 G1)·이염기 빈도(AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1)와 첫 염기 A를 가진 15-nt 서열의 전수 열거: "
        f"<b>{CONF15['enumeration']['n_dinuc_first_base_fixed']}종</b> → 양쪽 4-nt 말단 고정 <b>{CONF15['enumeration']['n_both_4nt_ends_fixed']}종</b> → "
        f"모티프(AUACGUU) 최소 불일치 ≥3 <b>{CONF15['enumeration']['n_both_ends_and_AUACGUU_min_mismatch_ge_3']}종</b>"
        f"({', '.join(CONF15['enumeration']['sequences_motif_mismatch_ge_3'])}) → native와 정확히 4자리 차이 <b>{CONF15['enumeration']['n_both_ends_motif_mismatch_ge_3_and_exact_4_differences']}종</b> "
        "= 정확히 <b>S2와 S3</b>. <b>CGU는 660/660</b>(양 끝 고정 12/12)에서 보존되고, <b>UCGU·UACC는 3/3</b> 모티프-불일치≥3 서열에서 강제로 생기며(S2·S3 모두 생성), "
        "S3에는 내부 3-bp 줄기 후보(U2–A11, A3–U10 Watson–Crick; U4–G9 G–U wobble)가 있다(기존 저장소 계산 — ViennaRNA 2.8.0, 37°C, 자유 RNA; v1.4.0 보충; 확률 "
        f"{CONF15['vienna_s3_internal_3bp_probability_percent_existing_repo_calculation']:.4f}%, 이번 빌드에서 재실행하지 않고 인용). "
        "따라서 S2/S3는 <b>AUACGUU 전체 모티프의 필요성</b> 대조군에 한정되며, 서열 제약과 잔여 구조적 혼란이 특정 인식 모티프나 생물학적 결합 선호로의 귀속을 배제한다.", "body"))

    st.extend(h2("S3.6 허용 vs 금지 주장"))
    t_s18 = [["#", "주장", "판정", "근거"]]
    for i, c in enumerate(S15["claims_table"], 1):
        t_s18.append([str(i), c["claim"], f"<b>{c['status']}</b>", c["basis"]])
    st.extend(table_split("S18", "v1.5.0 허용(ALLOWED) vs 금지(PROHIBITED) 주장 표",
                          make_table(t_s18, [14, 232, 56, 201], font_size=4.8, leading=6.4)))
    st.append(P(
        "<b>상한 결론(정확한 영문).</b> <i>“" + S15["upper_bound_conclusion_en"] + "”</i>", "body"))

    st.extend(h2("S3.7 국소 &lt;2.0 Å 중첩 — v1.5.0 20모델"))
    st.append(P(
        f"20/20 요약 모두 <code>has_clash = 0.0</code>이지만 재계산한 단백질–RNA 중원자 &lt;2.0 Å 쌍은 <b>{CL15['n_models_min_dist_lt2']}/20 모델</b>에 있다 "
        f"(<b>{CL15['total_sub2_pairs']}쌍</b>; <b>{CL15['total_sub15_pairs']}쌍 &lt;1.5 Å</b>; 최소 거리 &lt;1.5 Å 모델 {CL15['n_models_min_dist_lt1_5']}/20; 전역 최소 "
        f"<b>{CL15['global_min_dist']:.2f} Å</b> {CL15['global_min_pair']['protein_res']} {CL15['global_min_pair']['protein_aa']} {CL15['global_min_pair']['protein_atom']} – "
        f"nt{CL15['global_min_pair']['rna_res']} {CL15['global_min_pair']['rna_base']} {CL15['global_min_pair']['rna_atom']}) — 전역 충돌 임계치 이하의 국소 중첩이다.", "body"))
    t_s19 = [["작업", "min&lt;2.0 Å 모델", "쌍 &lt;2.0", "쌍 &lt;1.5", "최소 거리 범위 Å", "모델당 쌍"]]
    for k in S15["design"]["order"]:
        b = CL15["by_job"][k]
        t_s19.append([k, f"{b['n_models_min_dist_lt2']}/5", str(b["sub2_pairs_total"]), str(b["sub15_pairs_total"]),
                      f"{b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f}",
                      f"{b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f}"])
    t_s19.append(["<b>합계</b>", f"<b>{CL15['n_models_min_dist_lt2']}/20</b>", f"<b>{CL15['total_sub2_pairs']}</b>",
                  f"<b>{CL15['total_sub15_pairs']}</b>", f"<b>{CL15['global_min_dist']:.2f}</b>", "—"])
    st.extend(table_split("S19", "v1.5.0 20모델 has_clash 플래그 vs 재계산 &lt;2.0 Å 국소 중첩",
                          make_table(t_s19, [88, 64, 56, 56, 76, 60], font_size=5.6, leading=7.5)))
    st.append(P("최단 예: " + "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']:.2f} Å" for e in CL15["examples"]) +
                ". 전체 쌍 목록: <code>results/v150_clashes_20.csv</code>.", "body"))

    st.extend(h2("S3.8 해석·한계·상태 (v1.5.0)"))
    st.append(P(
        "(i) seed-186003 완성은 seed 186001에서 본 단백질 의존적 S3 vs S2 역전을 재현한다 — S3 − S2 중앙 ipTM: A0A0E0RS31 +0.120(186001)·+0.220(186003), "
        "I1RW29 −0.100·−0.050. DiD +0.220 / +0.270, 625/625 양성; PAE A→B DiD −2.45 / −3.75 Å, 625/625 음성. "
        "(ii) +0.22 → +0.27의 +0.05 «seed 강화»는 390,625조합 검사(최소 −0.030, 최대 +0.200; 양성 379,985, 동률 2,560, 음성 8,080)로 <b>기각</b>. "
        "(iii) 모든 S2/S3 대조가 seed 일치 native보다 높고(Δ +0.040~+0.400; 18/25–25/25), native 참조 DiD도 네 조합 모두 양성(S2 186001은 535/625 — 완전 분리 아님). "
        "(iv) S2/S3는 CGU 보존(660/660; 12/12)·UCGU·UACC 생성(3/3), S3 내부 3-bp 줄기(ViennaRNA 1.2189%) 때문에 특정 모티프·생물학적 결합 선호로의 귀속은 금지된다 — "
        "AUACGUU 전체 모티프 필요성 대조군에 한정. (v) 작업당 seed 1개(5 확산 표본 = 의사반복; AF3 m0–m4는 순위 모델) — 모든 교차쌍·LOO·DiD·390,625조합 검사는 기술 통계이며 추론적 p-값은 없다. "
        "(vi) <b>상태: v1.5.0은 GitHub main에 공개(commits 2371271 → 8699d4b).</b> Release v1.0.0·Zenodo DOI 10.5281/zenodo.25713266 무변경; v1.5.0 Release·Zenodo 없음. "
        "seed 186005 addendum(A0A0E0RS31 × {S2, S3}, 2작업 × 5 = 10모델; 전체 95 고유 모델): 중앙 ipTM S2 0.320·S3 0.630, Δ(S3 − S2) +0.310(세 시드 +0.120/+0.220/+0.310), 실질 n = 3 시드(정확 양측 부호검정 p=0.25), "
        "S3 고유 G·U wobble 3-bp 줄기 후보(U2–A11·A3–U10·U4–G9) 미통제 — 상세는 README §2.9·docs/v150_seed186005_supplement_2026-12-30.md·results/v150_seed186005_summary.json. "
        "v1.2.0 코어 15모델·v1.3.0 25모델·v1.4.0 25모델 수치 무변경.", "body"))

    st.extend(h2("S3.9 그림 6"))
    st.append(figure_block(6, "fig6_v150_2x2x2_reversal.png",
                           "v1.5.0 보충 — A: 2×2×2 코어 8세포 ipTM 중앙값(S2 vs S3, 각 5모델) · B: 단백질·seed별 S3 − S2 ΔipTM과 25조합 LOO 범위 · "
                           "C: seed별 S3 − S2 DiD와 625조합 LOO 범위·PAE DiD · D: 390,625조합 DiD(186003) − DiD(186001) 분포 — seed 강화 주장 기각."))

    # ================= 부록 F =================
    st.extend(h1("부록 F", "v1.5.0 20모델 전체 표"))
    t_f = [["작업", "m", "seed", "ipTM", "pTM", "rank", "clash", "fd", "Cα pLDDT", "RNA pLDDT", "PAE min", "PAE med", "&lt;3.5", "2.0–3.5", "&lt;2.0", "min Å", "DUF", "non-DUF", "nt5–11", "nt6–7"]]
    for r in MS15:
        t_f.append([r["short"], str(r["model"]), r["seed"], f"{r['iptm']:.2f}", f"{r['ptm']:.2f}", f"{r['ranking_score']:.2f}",
                    f"{r['has_clash']:.1f}", f"{r['fraction_disordered']:.2f}", f"{r['plddt_protein_CA']:.2f}",
                    f"{r['plddt_rna_all']:.2f}", f"{r['pae_min_A_to_B']:.1f}", f"{r['pae_median_A_to_B']:.1f}",
                    f"{r['contacts_lt3_5']:.0f}", f"{r['contacts_2_0_3_5']:.0f}", f"{r['contacts_lt2_0']:.0f}",
                    f"{r['min_prot_rna_dist']:.2f}", f"{r['plddt_duf_mean']:.2f}", f"{r['plddt_nonduf_mean']:.2f}",
                    f"{r['rna_pos5_11_contacts']:.0f}", f"{r['scissile_contacts']:.0f}"])
    st.extend(table_split("F1", "AF3 v1.5.0 20모델 전체 지표 (작업 키 A·D2-3 = A0A0E0RS31×S2 186003 · A·D3-3 = A0A0E0RS31×S3 186003 · I·D2-3 = I1RW29×S2 186003 · I·D3-3 = I1RW29×S3 186003)",
                          make_table(t_f, [16, 11, 27, 19, 19, 21, 21, 19, 29, 29, 25, 25, 19, 24, 19, 22, 25, 29, 24, 22], font_size=4.8, leading=6.5)))
    st.append(Spacer(1, 6))

    st.append(Spacer(1, 8))
    st.append(Rule(CONTENT_W, 0.8, RULE, 2, 4, "left"))
    st.append(P(
        f"<i>업데이트: {UPDATE_TS} · {VERSION} (GitHub main 2371271 → 8699d4b · seed 186005 addendum 포함 95 고유 모델 · Release v1.0.0 · 기존 DOI 유지) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
        "v1.2.0 AF3 지표는 <code>scripts/01_analyze_15models.py</code>, v1.3.0 보충 25모델 지표는 <code>scripts/08_analyze_v130_2x2.py</code>, "
        "v1.4.0 보충 25모델 지표는 <code>scripts/10_analyze_v140_controls.py</code>, v1.5.0 보충 20모델 지표는 <code>scripts/12_analyze_v150_2x2x2.py</code>가 <code>results/summary_metrics.json</code>으로 재계산.</i>", "note"))
    return st


def main():
    doc = PaperDoc(OUT_PDF)
    story = build_story()
    doc.build(story)
    print("wrote", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")


if __name__ == "__main__":
    main()
