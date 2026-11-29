#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MET Academy — Jumum · A4 study-guide renderer (self-contained HTML output)."""
import os, re, json, html, importlib.util, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from assets import LOGO, QR
from fonts import FONT_CSS

AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")

QUIZ_BASE = "https://mahmoudalmodalal.github.io/umm-al-qura-quizzes/"
QUIZ_SLUGS = {
    1: "01-number-systems",
    2: "02-signed-numbers",
    3: "03-number-codes-registers",
    4: "04-boolean-algebra-1",
    5: "05-boolean-algebra-2",
    6: "06-nand-nor-xor",
    7: "07-karnaugh-maps",
    8: "08-karnaugh-dont-cares",
    9: "09-bubble-pushing-adders",
    10: "10-multiplexers-decoders",
    11: "11-latches-flipflops",
    12: "12-finite-state-machines",
    13: "13-microarchitecture",
}


def quiz_url(n):
    return QUIZ_BASE + QUIZ_SLUGS[n] + "/index.html"


def esc(s):
    return html.escape(str(s), quote=False)


# Subscripted / parenthesised numeric tokens are read backwards inside an RTL
# paragraph unless they carry their own LTR isolate. Wrap them automatically in
# text nodes (never inside an existing .mono/.formula span).
_SUBS = "₀₁₂₃₄₅₆₇₈₉ₙ₋"
_MATH_TOKEN = re.compile(r'\([0-9A-Fa-f.]+\)[' + _SUBS + r']+')


def isolate_math(s):
    parts = re.split(r'(<[^>]+>)', str(s))
    out = []
    in_mono = False
    for part in parts:
        if part.startswith('<'):
            out.append(part)
            if part.startswith('</span'):
                in_mono = False
            elif part.startswith('<span'):
                in_mono = 'mono' in part or 'formula' in part
        elif in_mono:
            out.append(part)
        else:
            out.append(_MATH_TOKEN.sub(lambda m: "<span class='mono'>" + m.group(0) + "</span>", part))
    return "".join(out)


def css():
    s = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()
    return s.replace("LOGO_URI", LOGO)


def render_blocks(blocks):
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "p":
            out.append(f'<p class="lead">{isolate_math(b[1])}</p>')
        elif kind == "ul":
            out.append('<ul class="clean">' + "".join(f"<li>{isolate_math(x)}</li>" for x in b[1]) + "</ul>")
        elif kind == "ol":
            out.append('<ol class="clean">' + "".join(f"<li>{isolate_math(x)}</li>" for x in b[1]) + "</ol>")
        elif kind == "tick":
            out.append('<ul class="clean tick">' + "".join(f"<li>{isolate_math(x)}</li>" for x in b[1]) + "</ul>")
        elif kind == "xlist":
            out.append('<ul class="clean xlist">' + "".join(f"<li>{isolate_math(x)}</li>" for x in b[1]) + "</ul>")
        elif kind == "formula":
            out.append(f'<div class="formula">{b[1]}</div>')
        elif kind == "table":
            d = b[1]
            cls = d.get("cls", "")
            widths = d.get("widths")
            colg = ""
            if widths:
                colg = "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>"
            head = ""
            if d.get("head"):
                head = "<thead><tr>" + "".join(f"<th>{isolate_math(h)}</th>" for h in d["head"]) + "</tr></thead>"
            body = "<tbody>" + "".join(
                "<tr>" + "".join(f"<td>{isolate_math(c)}</td>" for c in row) + "</tr>" for row in d["rows"]
            ) + "</tbody>"
            out.append(f'<table class="{cls}">{colg}{head}{body}</table>')
        elif kind == "example":
            d = b[1]
            steps = "".join(
                f'<div class="st"><span class="n">{i+1}</span><span>{isolate_math(s)}</span></div>'
                for i, s in enumerate(d.get("steps", []))
            )
            ans = f'<div class="answer-line">{isolate_math(d["answer"])}</div>' if d.get("answer") else ""
            warn = f'<div class="warn-line">{isolate_math(d["warn"])}</div>' if d.get("warn") else ""
            out.append(
                f'<div class="example"><div class="example-h"><span>{isolate_math(d["title"])}</span>'
                f'<span class="en">{d.get("en","")}</span></div>'
                f'<div class="example-b"><div class="steps">{steps}</div>{warn}{ans}</div></div>'
            )
        elif kind == "drill":
            d = b[1]
            items = "".join(
                f'<div class="drill-q"><span class="n">{i+1}</span><span>{isolate_math(q)} '
                f'<span class="a">← {a}</span></span></div>'
                for i, (q, a) in enumerate(d["items"]))
            out.append(
                f'<div class="drill"><div class="drill-h"><span>{isolate_math(d["title"])}</span>'
                f'<span class="en">{d.get("en","Quick Drill — answers in green")}</span></div>'
                f'<div class="drill-b">{items}</div></div>')
        elif kind == "note":
            variant, body = b[1], b[2]
            title = b[3] if len(b) > 3 else ""
            h = f"<h4>{isolate_math(title)}</h4>" if title else ""
            out.append(f'<div class="info-box {variant}">{h}{isolate_math(body)}</div>')
        elif kind == "svg":
            svg, cap = b[1], (b[2] if len(b) > 2 else "")
            out.append(f'<div class="svg-wrap">{svg}</div>' + (f'<div class="svg-cap">{cap}</div>' if cap else ""))
        elif kind == "cols":
            inner, tmpl = b[1], b[2] if len(b) > 2 else "1fr 1fr"
            cells = "".join(f"<div>{render_blocks(col)}</div>" for col in inner)
            out.append(f'<div class="cols" style="--cols:{tmpl}">{cells}</div>')
        elif kind == "html":
            out.append(b[1])
        else:
            raise ValueError("unknown block " + kind)
    return "".join(out)


def render_callouts(traps, memory):
    if not traps and not memory:
        return ""
    t = ""
    m = ""
    if traps:
        t = ('<div class="callout traps"><h4>⚠️ أخطاء شائعة في الاختبار '
             '<span class="tag">EXAM TRAPS</span></h4><ul>' +
             "".join(f"<li>{isolate_math(x)}</li>" for x in traps) + "</ul></div>")
    if memory:
        m = ('<div class="callout memory"><h4>🧠 بطاقة حفظ سريعة '
             '<span class="tag">MEMORY CARD</span></h4><ul>' +
             "".join(f"<li>{isolate_math(x)}</li>" for x in memory) + "</ul></div>")
    return f'<div class="callout-row">{t}{m}</div>'


def header(lec, page_no, total, label="Page"):
    return f'''<div class="page-header">
  <div class="met-logo" role="img" aria-label="MET Academy logo"></div>
  <div class="hdr-center">
    <div class="hdr-course">تصميم المنطق الرقمي — <span class="en">Digital Logic Design</span></div>
    <span class="hdr-branch">MET Academy — فرع الجموم | إعداد وشرح: د. محمود المدلل</span>
  </div>
  <div class="hdr-meta"><span class="lec-pill">Lecture {lec['num']:02d}</span>
  <span class="page-pill">{label} {page_no:02d} / {total:02d}</span></div>
</div>'''


def footer(lec, page_no, total):
    return f'''<div class="page-footer">
  <span><span class="en">Digital Logic Design</span> | إعداد وشرح: د. محمود المدلل</span>
  <span>فرع الجموم — <span class="en">MET Academy</span></span>
  <span class="fp">Page {page_no:02d} / {total:02d}</span>
</div>'''


def page_shell(lec, body, page_no, total, cls="", label="Page"):
    return (f'<section class="a4-page {cls}" id="p{page_no}" data-page="{page_no}">'
            + header(lec, page_no, total, label) + body + footer(lec, page_no, total) + "</section>")


def cover_page(lec, page_no, total):
    topics = "".join(f'<span class="pill">{t}</span>' for t in lec["topics"])
    roadmap = ""
    for i, p in enumerate(lec["pages"], 1):
        roadmap += (f'<div class="roadmap-card"><div class="n">PAGE {i+1:02d}</div>'
                    f'<b>{p["title_ar"]}</b><span class="en">{p.get("title_en","")}</span></div>')
    objectives = "".join(f"<li>{x}</li>" for x in lec["objectives"])
    body = f'''<div class="cover-hero">
  <div class="cover-badge">المحاضرة {lec['num']:02d} — النسخة الشاملة للاستعداد للاختبار</div>
  <div class="cover-title-ar">{lec['title_ar']}</div>
  <div class="cover-title-en">{lec['title_en']}</div>
  <div class="cover-pills">{topics}</div>
</div>
<div class="cover-body">
  <div class="cover-stats">
    <div class="stat"><b>{lec['slides']}</b><span>سلايد مصدر</span></div>
    <div class="stat"><b>{total}</b><span>صفحة A4</span></div>
    <div class="stat"><b>{len(lec['questions'])}</b><span>سؤالاً بنموذج حل</span></div>
    <div class="stat"><b>{len(lec['pages'])}</b><span>موضوعاً رئيسياً</span></div>
  </div>
  <div class="info-box sky"><h4>🎯 أهداف المحاضرة — <span class="en">Learning Outcomes</span></h4>
  <ul class="clean">{objectives}</ul></div>
  <div><div class="sec-head"><span class="sec-num">🗺</span><span class="sec-title">خريطة الطريق داخل الملف</span></div>
  <div class="roadmap">{roadmap}</div></div>
  <div class="grid-3" style="gap:2mm">
    <div class="info-box green" style="padding:1.6mm 2.2mm"><h4 style="font-size:8pt">1 · اقرأ بالترتيب</h4>
      <div style="font-size:7pt;line-height:1.4">كل صفحة موضوع مستقل: شرح + أمثلة محلولة + أخطاء شائعة + بطاقة حفظ.</div></div>
    <div class="info-box sky" style="padding:1.6mm 2.2mm"><h4 style="font-size:8pt">2 · حل ثم تحقق</h4>
      <div style="font-size:7pt;line-height:1.4">أجب في بنك الأسئلة واضغط «تحقق» لترى درجتك فوراً، ثم افتح الحل خطوة بخطوة.</div></div>
    <div class="info-box violet" style="padding:1.6mm 2.2mm"><h4 style="font-size:8pt">3 · اطبع النسختين</h4>
      <div style="font-size:7pt;line-height:1.4">زر «نسخة الطالب» يخفي الحلول، وزر «نسخة النموذج» يظهرها — كلاهما A4 جاهز.</div></div>
  </div>
  <div class="qr-banner">
    <div><b>امسح رمز المجموعة — <span class="en">Group QR</span></b>
    <p>ملخصات، بنوك أسئلة، ومعامل تفاعلية لكل محاضرات المساق.</p></div>
    <div class="qr-box"><img src="{QR}" alt="QR"><span>MET JUMUM</span></div>
  </div>
</div>'''
    return page_shell(lec, body, page_no, total, cls="cover-page", label="Cover")


def content_page(lec, p, page_no, total):
    blocks = render_blocks(p["blocks"])
    callouts = render_callouts(p.get("traps", []), p.get("memory", []))
    body = f'''<div class="page-body">
  <div class="page-title-bar">
    <h2 class="page-title-ar">{p['title_ar']}</h2>
    <div class="page-title-en">{p.get('title_en','')}</div>
  </div>
  {blocks}
  {callouts}
</div>'''
    return page_shell(lec, body, page_no, total)


def q_body(q, i):
    cat = q["cat"]
    head = (f'<div class="quiz-head"><div class="quiz-q"><span class="qnum">{i:02d}</span>'
            f'<span>{isolate_math(q["q"])}</span></div><span class="quiz-cat">{cat}</span></div>')
    sol = f'<div class="solution"><b>نموذج الإجابة:</b> {isolate_math(q["sol"])}</div>'
    if cat == "MCQ":
        opts = "".join(
            f'<label class="opt" data-i="{j}"><input type="radio" name="q{i}" value="{j}">'
            f'<span>{isolate_math(o)}</span></label>' for j, o in enumerate(q["options"]))
        cls = "opts two" if all(len(str(o)) < 30 for o in q["options"]) else "opts"
        inner = f'<div class="{cls}">{opts}</div>'
    elif cat == "TF":
        inner = (f'<div class="tf-row">'
                 f'<label><input type="radio" name="q{i}" value="T"> صح <span class="en">True</span></label>'
                 f'<label><input type="radio" name="q{i}" value="F"> خطأ <span class="en">False</span></label></div>'
                 f'<textarea class="just" rows="1" placeholder="علّل إجابتك إلزامياً — Justify (required)"></textarea>')
    elif cat == "ANALYSIS" and q.get("fields"):
        fields = "".join(
            f'<div class="field"><label>{isolate_math(f["label"])}</label>'
            f'<input class="ans-input" data-q="{i}" data-f="{k}" placeholder="{isolate_math(f.get("ph",""))}"></div>'
            for k, f in enumerate(q["fields"]))
        inner = f'<div class="ans-row">{fields}</div>'
    else:
        inner = (f'<input class="ans-input" data-q="{i}" placeholder="{isolate_math(q.get("ph","إجابتك…"))}">')
    fb = f'<div class="feedback" data-fb="{i}"></div>'
    btn = f'<button class="mini-btn no-print" data-reveal="{i}">الحل خطوة بخطوة</button>'
    return f'<div class="quiz-card" id="q{i}">{head}<div class="quiz-body">{inner}</div>{fb}<div style="display:flex;justify-content:flex-end">{btn}</div>{sol}</div>'


def questions_pages(lec, start_no, total):
    qs = lec["questions"]
    per = 5
    chunks = [qs[i:i + per] for i in range(0, len(qs), per)]
    pages = []
    for ci, chunk in enumerate(chunks):
        cards = "".join(q_body(q, ci * per + j + 1) for j, q in enumerate(chunk))
        if ci == 0:
            bar = (f'<div class="score-bar no-print"><span id="scoreBox">النتيجة: 0 / {len(qs)}</span>'
                   f'<div class="progress"><i id="progBar"></i></div>'
                   f'<span style="display:flex;gap:6px">'
                   f'<button class="btn green" id="checkBtn">✅ تحقق</button>'
                   f'<button class="btn blue" id="showAllBtn">📖 كل الحلول</button>'
                   f'<button class="btn dark" id="resetBtn">↺ إعادة</button></span></div>')
        else:
            bar = ""
        fmt_guide = ""
        if ci == len(chunks) - 1:
            fmt_guide = ('<div class="info-box sky"><h4>🧭 دليل الصيغ الست — كيف تُجيب كل نوع؟ '
                         '<span class="en">Answer strategy per format</span></h4>'
                         '<table class="compact"><thead><tr><th>الصيغة</th><th>ما يطلبه المصحح</th><th>الخطأ القاتل</th></tr></thead><tbody>'
                         '<tr><td class="mono">MCQ</td><td class="l">إجابة واحدة فقط — لا تشرح.</td><td class="l">اختيار أقرب رقم دون تحقق.</td></tr>'
                         '<tr><td class="mono">True / False</td><td class="l">الحكم + تبرير من سطر واحد.</td><td class="l">تبرير يعيد صياغة السؤال.</td></tr>'
                         '<tr><td class="mono">Calculation</td><td class="l">خطوات + وحدة/أساس الناتج.</td><td class="l">نتيجة بلا خطوات = صفر جزئي.</td></tr>'
                         '<tr><td class="mono">Analysis</td><td class="l">اقرأ الجدول/الدائرة قبل الحساب.</td><td class="l">الخلط بين صفوف الجدول.</td></tr>'
                         '<tr><td class="mono">Design</td><td class="l">مدخلات → مخرجات → تعبير → دائرة.</td><td class="l">القفز إلى الدائرة بلا تعبير.</td></tr>'
                         '<tr><td class="mono">Spot the mistake</td><td class="l">حدّد السطر + صحّحه.</td><td class="l">قول «خطأ» دون تحديد.</td></tr>'
                         '</tbody></table></div>')
        body = f'''<div class="page-body">
  <div class="page-title-bar"><h2 class="page-title-ar">بنك الأسئلة الشامل <span>({ci*per+1}–{ci*per+len(chunk)})</span></h2>
  <div class="page-title-en">Comprehensive Exam Bank — MCQ · True/False · Calculation · Analysis · Design · Spot-the-Mistake</div></div>
  {bar}<div class="quiz-list">{cards}</div>
  {fmt_guide}
  <div class="callout-row">
    <div class="callout traps"><h4>⚠️ قبل أن تجيب <span class="tag">EXAM TRAPS</span></h4>
    <ul><li>اقرأ المطلوب: «بأي صيغة؟» و«كم بت؟» قبل الحساب.</li><li>في T/F التبرير إلزامي — الإجابة بلا تبرير لا تُحتسب.</li></ul></div>
    <div class="callout memory"><h4>🧠 استراتيجية الدرجة الكاملة <span class="tag">MEMORY CARD</span></h4>
    <ul><li>اكتب الخطوة الوسيطة؛ المصحح يمنح درجات الجزئيات.</li><li>تحقق بالتحويل العشري أو بالتعويض في الدالة.</li></ul></div>
  </div>
</div>'''
        pages.append(page_shell(lec, body, start_no + ci, total, cls="quiz-page"))
    return pages


def key_pages(lec, start_no, total):
    qs = lec["questions"]
    per = 10
    chunks = [qs[i:i + per] for i in range(0, len(qs), per)]
    pages = []
    for ci, chunk in enumerate(chunks):
        items = "".join(
            f'<div class="info-box green key-item"><h4>Q{ci*per+j+1:02d} — '
            f'<span class="en">{q["cat"]}</span></h4><div class="key-sol">{isolate_math(q["sol"])}</div></div>'
            for j, q in enumerate(chunk))
        body = f'''<div class="page-body">
  <div class="page-title-bar"><h2 class="page-title-ar">نموذج الإجابة التفصيلي <span>({ci*per+1}–{ci*per+len(chunk)})</span></h2>
  <div class="page-title-en">Step-by-Step Model Answer Key — every mark is explained</div></div>
  <div class="key-list">{items}</div>
  <div class="callout-row">
    <div class="callout traps"><h4>⚠️ كيف تُفقد الدرجات <span class="tag">MARKING</span></h4>
    <ul><li>نتيجة صحيحة بلا خطوة وسيطة = نصف الدرجة فقط.</li><li>نسيان الأساس أو الوحدة في الناتج يُخصم عليه.</li></ul></div>
    <div class="callout memory"><h4>🧠 كيف تُكسبها كاملة <span class="tag">FULL MARKS</span></h4>
    <ul><li>اكتب القانون/القاعدة أولاً ثم عوّض.</li><li>اختم بجملة تحقق: «التحقق: … = العدد الأصلي».</li></ul></div>
  </div>
</div>'''
        pages.append(page_shell(lec, body, start_no + ci, total, cls="key-page", label="Key"))
    return pages


def lab_modal(lec):
    lab = lec["lab"]
    return f'''<div class="modal-backdrop no-print" id="labModal" role="dialog" aria-modal="true">
  <div class="modal-card">
    <div class="modal-head"><h3>{lab['title']}</h3><button class="modal-x" id="labClose">✕</button></div>
    <div class="modal-body">
      <div class="lab-note">{lab['note']}</div>
      <div class="lab-grid">{lab['controls']}</div>
      <div class="lab-out" id="labOut">—</div>
      <div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn green" id="labRun">▶ شغّل / احسب</button>
      <button class="btn dark" id="labReset">↺ إعادة</button></div>
    </div>
  </div>
</div>'''


def render(lec):
    total = 1 + len(lec["pages"]) + (len(lec["questions"]) + 4) // 5 + (len(lec["questions"]) + 9) // 10 + 1
    # pages: cover + content + question chunks + key chunks + memory/final
    qpages = (len(lec["questions"]) + 4) // 5
    kpages = (len(lec["questions"]) + 9) // 10
    total = 1 + len(lec["pages"]) + qpages + kpages + 1
    body = [cover_page(lec, 1, total)]
    n = 2
    for p in lec["pages"]:
        body.append(content_page(lec, p, n, total)); n += 1
    body += questions_pages(lec, n, total); n += qpages
    body += key_pages(lec, n, total); n += kpages
    # final memory sheet
    mem = lec["final"]
    body.append(page_shell(lec, f'''<div class="page-body">
  <div class="page-title-bar"><h2 class="page-title-ar">بطاقة الحفظ النهائية <span>— ليلة الاختبار</span></h2>
  <div class="page-title-en">Final Memory Sheet · One Page Before the Exam</div></div>
  {render_blocks(mem['blocks'])}
  <div class="quiz-cta no-print"><div><b>اختبر نفسك — اختبار المحاضرة {lec['num']:02d}</b>
  <p>تدرب على أسئلة المحاضرة مباشرة عبر الاختبار التفاعلي على موقع المساق.</p></div>
  <a class="quiz-cta-btn" href="{quiz_url(lec['num'])}" target="_blank" rel="noopener">افتح الاختبار ↗</a></div>
  <div class="qr-banner" style="margin-top:auto"><div><b>راجع ملفات المساق كاملة</b>
  <p>افتح بوابة الملخصات على جهازك، وابدأ من المحاضرة التي تحصل فيها على أقل درجة.</p></div>
  <div class="qr-box"><img src="{QR}" alt="QR"><span>MET JUMUM</span></div></div>
</div>''', n, total, cls="final-page", label="Summary"))

    nav = "".join(
        f'<button class="nav-btn{" active" if i==0 else ""}" data-target="{i}">'
        f'{("كل الصفحات" if i==0 else ("الغلاف" if i==1 else ("الأسئلة" if i==total-kpages else ("المفتاح" if i>total-kpages else f"ص{i}"))))}</button>'
        for i in range(total + 1))
    # simpler nav: all + first content + quiz + key
    nav = (f'<button class="nav-btn active" data-target="all">كل الصفحات ({total})</button>'
           f'<button class="nav-btn" data-target="p1">الغلاف</button>'
           f'<button class="nav-btn" data-target="p{1+len(lec["pages"])}">بنك الأسئلة</button>'
           f'<button class="nav-btn" data-target="p{1+len(lec["pages"])+qpages}">نموذج الإجابة</button>')

    html_doc = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>المحاضرة {lec['num']:02d} — {lec['title_ar']} | MET Academy فرع الجموم</title>
<style>{FONT_CSS}
{css()}</style>
</head>
<body data-lecture="{lec['num']}">
<header class="toolbar no-print">
  <div class="tb-brand"><span>MET Academy — فرع الجموم | إعداد وشرح: د. محمود المدلل</span><span class="badge">Lecture {lec['num']:02d}</span></div>
  <nav class="tb-nav" id="pageNav">{nav}</nav>
  <div class="tb-actions">
    <button class="btn blue" id="openLab">🧪 المعمل التفاعلي</button>
    <button class="btn ghost" id="toggleKeys">👁️ نموذج الإجابة</button>
    <button class="btn green" id="printStudent">🖨️ طباعة نسخة الطالب (PDF)</button>
    <button class="btn dark" id="printKey">✅ طباعة نسخة نموذج الإجابة (PDF)</button>
  </div>
</header>
<main class="pages-wrapper" id="pagesWrapper">
{''.join(body)}
</main>
{lab_modal(lec)}
<script>
const QUIZ = {json.dumps(lec['questions'], ensure_ascii=False)};
</script>
<script>{open(os.path.join(HERE,'engine.js'),encoding='utf-8').read()}</script>
<script>{lec.get('labjs','')}</script>
</body>
</html>'''
    return html_doc


def load(module_name):
    path = os.path.join(HERE, "content", module_name + ".py")
    spec = importlib.util.spec_from_file_location(module_name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.LECTURE


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "l01"
    lec = load(name)
    out = os.path.join(ROOT, f"lecture{lec['num']:02d}_summary_met_jumum.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(render(lec))
    print("wrote", out, os.path.getsize(out))
