# -*- coding: utf-8 -*-
"""Lecture 07 — Karnaugh Maps (2 & 3 variables) and the One-bit Adder (slides 1–22)."""


def km(cols, rows, corner="", groups=None):
    """Build an HTML K-map using the .kmap/.kh/.kc/.one/.gN classes in style.css."""
    parts = ['<div class="kmap" style="grid-template-columns:repeat(%d,auto)">' % (len(cols) + 1),
             '<div class="kh"><span class="mono">%s</span></div>' % corner]
    for c in cols:
        parts.append('<div class="kh"><span class="mono">%s</span></div>' % c)
    for ri, (rh, cells) in enumerate(rows):
        parts.append('<div class="kh"><span class="mono">%s</span></div>' % rh)
        for ci, v in enumerate(cells):
            cls = "kc"
            if v == "1":
                cls += " one"
            if groups and groups[ri][ci]:
                cls += " g" + str(groups[ri][ci])
            parts.append('<div class="%s"><span class="mono">%s</span></div>' % (cls, v))
    parts.append('</div>')
    return "".join(parts)


LECTURE = {
    "num": 7,
    "title_ar": "تصغير الدوال بخرائط كارنوف — متغيران وثلاثة متغيرات والجامع أحادي البت",
    "title_en": "Minimization with Karnaugh Maps (2 & 3 variables) and the One-bit Adder",
    "slides": 22,
    "topics": ["خريطة كارنوف", "الترتيب الرمادي", "التجاور الحلقي", "قواعد التصغير",
               "من الدائرة إلى الحد", "خريطة الحمل", "خريطة المجموع", "الجامع أحادي البت"],
    "objectives": [
        "تحويل جدول الحقيقة إلى خريطة كارنوف <span class='en'>K-map</span> والعكس، وقراءة كل خانة كحد أصغري <span class='en'>minterm</span>.",
        "تطبيق قواعد التصغير: أقل عدد من الدوائر، وأكبر مستطيل قوة 2، مع جواز الالتفاف حول الحواف.",
        "تفسير الترتيب الرمادي <span class='en'>Gray code</span> ولماذا يضمن أن الخانتين المتجاورتين تختلفان في بت واحد.",
        "ربط حجم الدائرة بعدد الحروف في الحد: خانة = 3 حروف، خانتان = 2، أربع = 1، ثمانٍ = 1 دائماً.",
        "اشتقاق <span class='mono'>Cout = AB + ACin + BCin</span> جبرياً وبالخريطة، وإثبات أن <span class='mono'>S</span> لا يقبل التصغير.",
    ],
    "pages": [
        {
            "title_ar": "ما خريطة كارنوف؟",
            "title_en": "Overview — Truth Table to K-map · slides 1–3",
            "blocks": [
                ("p", "خريطة كارنوف <span class='en'>K-map</span> طريقة بديلة لتمثيل الدالة المنطقية: كل صف من جدول الحقيقة يصبح <b>خانة مربعة</b>، وكل خانة تمثل حداً أصغرياً واحداً <span class='en'>minterm</span>. التحويل سهل بين جدول الحقيقة والخريطة وصيغة <span class='en'>SOP</span>، ثم نستخدم قواعد بصرية بسيطة بدل خطوات الجبر المطوّلة."),
                ("cols", [
                    [("note", "sky", "<b>ما الذي ستنجزه؟</b><ul class='clean'><li>قراءة الخريطة ذهنياً.</li><li>تجميع الآحاد في مستطيلات.</li><li>كتابة أبسط صيغة <span class='en'>sum of products</span>.</li></ul>", "أهداف سريعة")],
                    [("note", "green", "<b>الفكرة الذهبية:</b> عدد الآحاد غير المُجمّعة = عدد الحدود في الصيغة غير المُحسَّنة. إذا جمعناهما تناقص عدد الحدود.", "المبدأ")],
                ], "1fr 1fr"),
                ("html", km(["0", "1"], [("0", ["1", "1"]), ("1", ["0", "0"])], corner="x\\y", groups=[[1, 1], [0, 0]]) +
                 '<div class="legend"><span><i style="background:#DCFCE7"></i>خانة تحتوي 1</span>'
                 '<span><i style="background:#BBF7D0"></i>دائرة واحدة تضم خانتين</span></div>'),
                ("table", {"head": ["x", "y", "F", "الحد الأصغري", "الخانة في الخريطة"],
                           "rows": [["0", "0", "1", "<span class='mono'>x'y'</span>", "صف 0 · عمود 0"],
                                    ["0", "1", "1", "<span class='mono'>x'y</span>", "صف 0 · عمود 1"],
                                    ["1", "0", "0", "<span class='mono'>xy'</span>", "صف 1 · عمود 0"],
                                    ["1", "1", "0", "<span class='mono'>xy</span>", "صف 1 · عمود 1"]],
                           "cls": "compact", "widths": ["10%", "10%", "10%", "36%", "34%"]}),
                ("ul", [
                    "نحدد المتغيرات: الصف يمثل <span class='mono'>x</span>، والعمود يمثل <span class='mono'>y</span>.",
                    "لكل صف في جدول الحقيقة نضع علامة في الخانة نفسها من الخريطة: <span class='mono'>1</span> أو <span class='mono'>0</span>.",
                    "نكتب الحد الأصغري للخانة: المتغير يكتب كما هو إذا كانت قيمته 1، ومتمّماً إذا كانت 0.",
                    "ثم نبدأ التطويق لتقليل عدد الحدود.",
                ]),
                ("example", {"title": "مثال السلايد 3 — دالة متغيرين", "en": "F = Σm(0,1)", "steps": [
                    "نضع 1 في الخانتين اللتين تمثلان <span class='mono'>x = 0</span> (أي <span class='mono'>m0</span> و<span class='mono'>m1</span>).",
                    "الصيغة غير المُحسَّنة: <span class='mono'>F = x'y' + x'y</span> — حد لكل خانة.",
                    "نضع دائرة واحدة حول الخانتين: <span class='mono'>x'</span> ثابت و<span class='mono'>y</span> يتغير ⇒ <span class='mono'>y + y' = 1</span>.",
                    "الناتج: <span class='mono'>F = x'</span> — حد واحد بدل حدين.",
                ], "answer": "<span class='mono'>F = Σm(0,1) = x'y' + x'y = x'</span>"}),
                ("drill", {"title": "تدريب سريع — أساسيات الخريطة", "items": [
                    ("ماذا تمثل كل خانة؟", "حداً أصغرياً واحداً"),
                    ("كم خانة في خريطة متغيرين؟", "<span class='mono'>4</span>"),
                    ("ما الصيغة غير المُحسَّنة لـ <span class='mono'>Σm(0,1)</span>؟", "<span class='mono'>x'y' + x'y</span>"),
                    ("ما الصيغة المُحسَّنة؟", "<span class='mono'>x'</span>")]}),
            ],
            "traps": [
                "كتابة حد لكل خانة 1 حتى بعد تجميعها — هذا يلغي فائدة الخريطة.",
                "ظن أن ترتيب الخانات <span class='mono'>00,01,10,11</span>؛ الترتيب الصحيح رمادي.",
                "نسيان أن الخريطة تمثل الدالة نفسها بتمثيل مختلف لا بدالة جديدة.",
            ],
            "memory": [
                "خانة = حد أصغري؛ آحاد غير مجمّعة = عدد حدود <span class='en'>SOP</span>.",
                "متغيران ⇒ <span class='mono'>2×2</span>؛ ثلاثة ⇒ <span class='mono'>2×4</span>؛ أربعة ⇒ <span class='mono'>4×4</span>.",
                "الدائرة تُلغي المتغير الذي يتغير داخلها.",
            ],
        },
        {
            "title_ar": "قواعد التصغير بالدوائر",
            "title_en": "Rules for K-map Minimization · slides 4–6",
            "blocks": [
                ("p", "التصغير يتم بتطويق الآحاد <span class='en'>circling the 1s</span> بأقل عدد ممكن من الدوائر. كل دائرة تعني تطبيق قاعدة التوزيع ثم قاعدة المتمّم، ولذلك تُنتج حداً واحداً أقل حروفاً من الحدود الأصلية."),
                ("ul", [
                    "كل خانة تحتوي <span class='mono'>1</span> يجب أن تدخل دائرة واحدة على الأقل.",
                    "كل دائرة يجب أن تكون مستطيلاً ضلعاه قوتان للعدد 2: <span class='mono'>1, 2, 4, 8…</span>.",
                    "كل دائرة يجب أن تكون <b>أكبر ما يمكن</b>، وعدد الدوائر <b>أقل ما يمكن</b>.",
                    "كل الخانات داخل الدائرة يجب أن تحتوي <span class='mono'>1</span> (أو <span class='mono'>X</span> في المحاضرة القادمة).",
                    "الدائرة قد تتلتفت حول حافة الخريطة <span class='en'>wrap around</span>.",
                    "يسمح بتطويق نفس الواحد أكثر من مرة إذا كان ذلك يقلل عدد الدوائر.",
                ]),
                ("formula", "One cell → 3 literals &nbsp;·&nbsp; Two cells → 2 literals &nbsp;·&nbsp; Four cells → 1 literal"),
                ("note", "amber", "<b>ترتيب العملية:</b> ابحث أولاً عن أكبر مستطيل يضم آحاداً، ثم ضع الدوائر الأصغر للخانات المتبقية. لو بدأت بالدوائر الصغيرة لاحتجت حدوداً أكثر؛ الترتيب وحده يحدد جودة الحل.", "ترتيب التطويق"),
                ("html", km(["00", "01", "11", "10"], [("0", ["1", "0", "0", "1"]), ("1", ["0", "0", "1", "1"])],
                            corner="A\\BC", groups=[[1, 0, 0, 1], [0, 0, 2, 2]])),
                ("example", {"title": "مثال — تصغير <span class='mono'>F = Σm(0,2,6,7)</span>", "en": "Two circles → two terms", "steps": [
                    "الآحاد في الصف <span class='mono'>A = 0</span> عند العمودين <span class='mono'>00</span> و<span class='mono'>10</span>؛ هما متجاوران بالالتفاف.",
                    "الدائرة الأولى تضمّهما: <span class='mono'>A = 0</span> ثابت، و<span class='mono'>B</span> يتغير، و<span class='mono'>C = 0</span> ⇒ <span class='mono'>A'C'</span>.",
                    "الآحاد في الصف <span class='mono'>A = 1</span> عند العمودين <span class='mono'>11</span> و<span class='mono'>10</span>؛ يتغير <span class='mono'>C</span> فقط.",
                    "الدائرة الثانية تعطي <span class='mono'>AB</span>؛ كل الآحاد الآن مغطاة بدائرتين.",
                ], "answer": "<span class='mono'>F = A'C' + AB</span>", "warn": "الدائرة الأكبر أولاً: لو بدأنا بآحاد مفردة لكانت الصيغة أطول."}),
                ("note", "red", "<b>خطأ شائع:</b> رسم دائرة <span class='mono'>2×3</span> أو دائرة تضم صفراً. المستطيل المسموح هو قوة 2 فقط، وكل خاناته يجب أن تكون آحاداً.", "قواعد ملزمة"),
                ("drill", {"title": "تدريب سريع — قواعد التطويق", "items": [
                    ("هل يجوز تكرار تغطية 1؟", "نعم إذا قلّ عدد الدوائر"),
                    ("هل المستطيل 2×3 مسموح؟", "لا — يجب أن يكون قوة 2"),
                    ("دائرة 4 خانات في 3 متغيرات =؟", "حد بحرف واحد"),
                    ("كم دائرة في المثال أعلاه؟", "<span class='mono'>2</span>")]}),
            ],
            "traps": [
                "رسم مستطيل غير قوة 2 مثل <span class='mono'>2×3</span>.",
                "إدخال خانة صفر داخل الدائرة بحجة أنها قريبة من الآحاد.",
                "اختيار دائرة صغيرة بينما تتوفر دائرة أكبر تغطي الآحاد نفسها.",
            ],
            "memory": [
                "أقل دوائر · أكبر مستطيلات · قوة 2 · تغطية كل 1.",
                "دائرة 1 / 2 / 4 / 8 خانة ⇒ 3 / 2 / 1 / 0 حروف.",
                "تكرار تغطية 1 مسموح إذا قلّ عدد الدوائر.",
            ],
        },
        {
            "title_ar": "الترتيب الرمادي والتجاور الحلقي",
            "title_en": "Gray-code Ordering & Wraparound · slides 7–9",
            "blocks": [
                ("p", "عناوين الصفوف والأعمدة لا تُكتب بالترتيب الثنائي المعتاد بل بالترتيب الرمادي <span class='en'>Gray code</span>: <span class='mono'>00, 01, 11, 10</span>. بهذا الترتيب تختلف كل خانتين متجاورتين في <b>بت واحد فقط</b>، وهو الشرط اللازم كي تُلغى المتغيرات عند التجميع."),
                ("cols", [
                    [("note", "sky", "<b>لماذا غراي؟</b><ul class='clean'><li><span class='mono'>00 → 01</span>: يتغير البت الثاني.</li><li><span class='mono'>01 → 11</span>: يتغير البت الأول.</li><li><span class='mono'>11 → 10</span>: يتغير البت الثاني.</li></ul>", "قاعدة البت الواحد")],
                    [("note", "amber", "<b>الالتفاف:</b> العمود الأخير <span class='mono'>10</span> يلتقي بالعمود الأول <span class='mono'>00</span>؛ تخيّل الخريطة أسطوانة ثم حلقة <span class='en'>torus</span>.", "الالتفاف")],
                ], "1fr 1fr"),
                ("svg", """<svg viewBox="0 0 660 132" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="20" y="20" fill="#0B2545" font-size="11" font-weight="700" font-family="Inter">Gray order on the columns: 00 → 01 → 11 → 10 → back to 00</text>
<g font-size="13" font-weight="700" fill="#0B2545" text-anchor="middle">
<rect x="60" y="38" width="96" height="30" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="108" y="58">00</text>
<rect x="190" y="38" width="96" height="30" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="238" y="58">01</text>
<rect x="320" y="38" width="96" height="30" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="368" y="58">11</text>
<rect x="450" y="38" width="96" height="30" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="498" y="58">10</text>
</g>
<path d="M250,80 Q340,112 430,80" fill="none" stroke="#19A93E" stroke-width="2" stroke-dasharray="5 4"/>
<path d="M108,74 Q-10,100 108,120 Q200,126 498,116 Q650,104 498,74" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="5 4"/>
<text x="330" y="102" fill="#138530" font-size="9" text-anchor="middle" font-family="Inter">one bit changes at every step — including the wrap from 10 back to 00</text>
<text x="330" y="130" fill="#B45309" font-size="8.5" text-anchor="middle" font-family="Inter">Left and right edges are neighbours: roll into a cylinder, then into a torus.</text>
</svg>""", "الترتيب الرمادي والالتفاف حول الحواف"),
                ("html", km(["00", "01", "11", "10"], [("0", ["1", "0", "0", "1"]), ("1", ["0", "0", "0", "0"])],
                            corner="A\\BC", groups=[[1, 0, 0, 1], [0, 0, 0, 0]])),
                ("example", {"title": "مثال الالتفاف — <span class='mono'>Σm(0,2)</span>", "en": "Edge pair", "steps": [
                    "الخانة <span class='mono'>m0</span> عند <span class='mono'>A=0, BC=00</span> والخانة <span class='mono'>m2</span> عند <span class='mono'>A=0, BC=10</span>.",
                    "رغم بُعدهما على الورق، هما متجاورتان: <span class='mono'>00</span> و<span class='mono'>10</span> يختلفان في <span class='mono'>B</span> فقط.",
                    "الدائرة الملفّة حول الحافة تُلغي <span class='mono'>B</span> ويبقى <span class='mono'>A=0, C=0</span>.",
                ], "answer": "<span class='mono'>F = A'C'</span>"}),
                ("drill", {"title": "تدريب سريع — غراي والالتفاف", "items": [
                    ("الترتيب الرمادي لـ 3 بتات?", "<span class='mono'>000,001,011,010,110,111,101,100</span>"),
                    ("هل 00 و10 متجاوران؟", "نعم — بالالتفاف"),
                    ("كم بتاً يتغير بين 01 و11؟", "بت واحد"),
                    ("ماذا يسمى شكل الخريطة الملفّ؟", "حلقي <span class='en'>torus</span>")]}),
            ],
            "traps": [
                "ترتيب العناوين <span class='mono'>00,01,10,11</span> — يكسر خاصية البت الواحد.",
                "اعتبار طرفي الخريطة غير متجاورين وإضافة دائرة زائدة.",
                "ظن أن الالتفاف يغير قيمة المتغيرات بدل تغيير موضع الخانتين فقط.",
            ],
            "memory": [
                "الترتيب: <span class='mono'>00, 01, 11, 10</span>.",
                "متجاور = يختلف في بت واحد، حتى عبر الحافة.",
                "الخريطة تُلفّ أسطوانة ثم حلقة <span class='en'>torus</span>.",
            ],
        },
        {
            "title_ar": "من الدائرة إلى الحد",
            "title_en": "Circle Size → Literal Count · slide 12",
            "blocks": [
                ("p", "قاعدة الترجمة بسيطة: <b>كل متغير يبقى ثابتاً داخل الدائرة يظهر في الحد</b>، وكل متغير يتغير داخلها يُحذف. لذلك كلما كبرت الدائرة قلّت حروف الحد."),
                ("table", {"head": ["حجم الدائرة", "المتغيرات المحذوفة", "عدد الحروف في 3 متغيرات", "النتيجة"],
                           "rows": [["<span class='mono'>1</span>", "لا شيء", "<span class='mono'>3</span>", "حد أصغري كامل"],
                                    ["<span class='mono'>2</span>", "متغير واحد", "<span class='mono'>2</span>", "اختزال ببت واحد"],
                                    ["<span class='mono'>4</span>", "متغيران", "<span class='mono'>1</span>", "حرف واحد"],
                                    ["<span class='mono'>8</span>", "كل المتغيرات", "<span class='mono'>0</span>", "الدالة = 1 دائماً"]],
                           "cls": "compact", "widths": ["18%", "28%", "30%", "24%"]}),
                ("html", km(["00", "01", "11", "10"], [("0", ["1", "1", "1", "1"]), ("1", ["0", "0", "1", "1"])],
                            corner="A\\BC", groups=[[1, 1, 1, 1], [0, 0, 2, 2]])),
                ("example", {"title": "مثال مركّب — دائرة رباعية ودائرة ثنائية", "en": "4-cell + 2-cell", "steps": [
                    "الصف <span class='mono'>A = 0</span> كامل مملوء بالآحاد ⇒ دائرة من 4 خانات تعطي <span class='mono'>A'</span> (حرف واحد).",
                    "تبقّى خانتان في الصف <span class='mono'>A = 1</span> عند العمودين <span class='mono'>11</span> و<span class='mono'>10</span>.",
                    "العمودان يتغير فيهما <span class='mono'>C</span> فقط؛ الثابت <span class='mono'>A=1, B=1</span> ⇒ <span class='mono'>AB</span> (خطوة وسيطة).",
                    "المجموع الوسيط <span class='mono'>A' + AB</span>، وبقاعدة الامتصاص <span class='mono'>A' + AB = A' + B</span> — حدان، والثاني بحرف واحد فقط.",
                ], "answer": "<span class='mono'>F = A' + AB = A' + B</span>"}),
                ("cols", [
                    [("note", "green", "<b>خانة واحدة:</b> لا شيء يُحذف ⇒ ثلاثة حروف، مثال <span class='mono'>ABC</span>.", "الحالة الأولى")],
                    [("note", "sky", "<b>ثماني خانات:</b> تغطي الخريطة كلها ⇒ <span class='mono'>F = 1</span> دون متغيرات.", "الحالة الثامنة")],
                ], "1fr 1fr"),
                ("table", {"head": ["المثال", "الدائرة", "الثابت داخل الدائرة", "الحد"], "rows": [
                    ["<span class='mono'>A'</span>", "صف كامل", "<span class='mono'>A=0</span>", "<span class='mono'>A'</span>"],
                    ["<span class='mono'>AB</span> ⇒ <span class='mono'>B</span>", "عمودان في صف واحد", "<span class='mono'>B=1</span>", "<span class='mono'>B</span>"],
                    ["<span class='mono'>BC</span>", "آحاد في صفين", "<span class='mono'>B=1,C=1</span>", "<span class='mono'>BC</span>"],
                    ["<span class='mono'>1</span>", "كل الخريطة", "لا شيء", "<span class='mono'>1</span>"]],
                    "cls": "compact", "widths": ["16%", "34%", "30%", "20%"]}),
                ("note", "green", "<b>قانون الحروف:</b> عدد الحروف = عدد المتغيرات − لوغاريتم حجم المجموعة للأساس 2. في ثلاثة متغيرات: <span class='mono'>3 − log2(2) = 2</span> و<span class='mono'>3 − log2(4) = 1</span>.", "القانون العام"),
                ("drill", {"title": "تدريب سريع — حجم الدائرة", "items": [
                    ("دائرة 2 خانات في 3 متغيرات", "حد بحرفين"),
                    ("دائرة 4 خانات", "حد بحرف واحد"),
                    ("دائرة 8 خانات", "الثابت <span class='mono'>1</span>"),
                    ("ما الذي يُحذف؟", "المتغير المتغير داخل الدائرة")]}),
            ],
            "traps": [
                "كتابة المتغير المتغير داخل الدائرة وحذف الثابت.",
                "اعتبار دائرة 8 خانات تعطي <span class='mono'>A+B+C</span> بدل الثابت 1.",
                "تجاهل أن الدائرة الرباعية تعطي حرفاً واحداً فقط.",
            ],
            "memory": [
                "الثابت يظهر · المتغير يختفي.",
                "<span class='mono'>1→3 · 2→2 · 4→1 · 8→0</span> حروف.",
                "كل دائرة = حد واحد في <span class='en'>SOP</span>.",
            ],
        },
        {
            "title_ar": "أمثلة إضافية على خريطة متغيرين",
            "title_en": "Extra Worked 2-variable Examples — slide 11",
            "blocks": [
                ("p", "قبل الانتقال إلى الجامع، نتدرب على مثالين وردا في السلايدات: الأول يوضح أن الدائرة قد تضم صفاً كاملاً، والثاني يوضح أن الدائرة الرأسية تُنتج متمّم المتغير."),
                ("html", km(["0", "1"], [("0", ["0", "0"]), ("1", ["1", "1"])], corner="a\\b", groups=[[1, 0], [1, 0]])),
                ("cols", [
                    [("example", {"title": "المثال (أ) — <span class='mono'>f = a</span>", "en": "Row circle", "steps": [
                        "نضع 1 في الصف <span class='mono'>a = 1</span> للعمودين <span class='mono'>b=0</span> و<span class='mono'>b=1</span>.",
                        "الدائرة الأفقية تُلغي <span class='mono'>b</span> ويبقى <span class='mono'>a</span>.",
                    ], "answer": "<span class='mono'>f = a</span>"})],
                    [("example", {"title": "المثال (ب) — <span class='mono'>g = b'</span>", "en": "Column circle", "steps": [
                        "نضع 1 في العمود <span class='mono'>b = 0</span> للصفين <span class='mono'>a=0</span> و<span class='mono'>a=1</span>.",
                        "الدائرة الرأسية تُلغي <span class='mono'>a</span> ويبقى <span class='mono'>b'</span>.",
                    ], "answer": "<span class='mono'>g = b'</span>"})],
                ], "1fr 1fr"),
                ("note", "sky", "<b>من السلايد 11 — مثال ثلاثة متغيرات:</b> خريطة صفوفها <span class='mono'>c</span> وأعمدتها <span class='mono'>ab</span> بالترتيب الرمادي. الآحاد عند <span class='mono'>c=0,ab=11</span> و<span class='mono'>c=1,ab=01,11,10</span> ⇒ <span class='mono'>cout = ab + bc + ac</span>.", "Slide 11 — carry"),
                ("html", km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "0"]), ("1", ["0", "1", "1", "1"])], corner="c\\ab", groups=[[0, 0, 1, 0], [0, 2, 2, 0]])),
                ("note", "green", "<b>من السلايد 11 — المثال <span class='mono'>f = a</span>:</b> الآحاد في العمودين <span class='mono'>ab=11</span> و<span class='mono'>ab=10</span> في كلا صفّي <span class='mono'>c</span>؛ الدائرة الأفقية تُلغي <span class='mono'>b</span> و<span class='mono'>c</span> ويبقى <span class='mono'>a</span>.", "Slide 11 — f = a"),
                ("html", km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "1"]), ("1", ["0", "0", "1", "1"])], corner="c\\ab", groups=[[0, 0, 1, 1], [0, 0, 1, 1]])),
                ("example", {"title": "مثال امتحاني — <span class='mono'>AB + A'B + AB'</span>", "en": "Full reduction", "steps": [
                    "نضع آحاداً في الخانات <span class='mono'>01</span> و<span class='mono'>11</span> و<span class='mono'>10</span>.",
                    "الدائرة الأولى تضم <span class='mono'>01</span> و<span class='mono'>11</span> ⇒ <span class='mono'>B</span>.",
                    "الدائرة الثانية تضم <span class='mono'>11</span> و<span class='mono'>10</span> ⇒ <span class='mono'>A</span> (تكرار تغطية <span class='mono'>11</span> مسموح).",
                    "الصيغة النهائية <span class='mono'>F = A + B</span>؛ خانة <span class='mono'>00</span> تبقى صفراً.",
                ], "answer": "<span class='mono'>F = AB + A'B + AB' = A + B</span>"}),
                ("table", {"head": ["الدالة", "الدائرة", "الحد الناتج"], "rows": [
                    ["<span class='mono'>f</span>", "صف كامل عند <span class='mono'>a=1</span>", "<span class='mono'>a</span>"],
                    ["<span class='mono'>g</span>", "عمود كامل عند <span class='mono'>b=0</span>", "<span class='mono'>b'</span>"],
                    ["<span class='mono'>F</span>", "دائرتان متداخلتان", "<span class='mono'>A + B</span>"]],
                    "cls": "compact", "widths": ["20%", "48%", "32%"]}),
                ("example", {"title": "مثال امتحاني إضافي — <span class='mono'>F = a + b'</span>", "en": "Two extra circles", "steps": [
                    "نضع 1 في كل خانات الصف <span class='mono'>a=1</span>، و1 في كل خانات العمود <span class='mono'>b=0</span>.",
                    "الدائرة الأفقية عند <span class='mono'>a=1</span> تعطي <span class='mono'>a</span>؛ الدائرة الرأسية عند <span class='mono'>b=0</span> تعطي <span class='mono'>b'</span>.",
                    "الخانة <span class='mono'>a=1,b=0</span> دخلت الدائرتين معاً؛ هذا جائز ويوفّر حدوداً.",
                    "الناتج حدان فقط: <span class='mono'>F = a + b'</span> بدل ثلاثة حدود أصغرية.",
                ], "answer": "<span class='mono'>F = a + b'</span>"}),
                ("drill", {"title": "تدريب سريع — أمثلة المتغيرين", "items": [
                    ("<span class='mono'>AB+A'B+AB'</span> =؟", "<span class='mono'>A+B</span>"),
                    ("دائرة العمود <span class='mono'>b=0</span>", "<span class='mono'>b'</span>"),
                    ("دائرة الصف <span class='mono'>a=1</span>", "<span class='mono'>a</span>"),
                    ("هل تكرار تغطية <span class='mono'>11</span> جائز؟", "نعم")]}),
            ],
            "traps": [
                "حذف الخانة <span class='mono'>00</span> من الدالة <span class='mono'>A+B</span> وإضافة حد زائد.",
                "ظن أن <span class='mono'>AB'</span> يختفي دون دائرة تغطيه.",
                "كتابة <span class='mono'>A'B</span> بدل <span class='mono'>B</span> للدائرة الأولى.",
            ],
            "memory": [
                "<span class='mono'>AB + A'B + AB' = A + B</span>.",
                "دائرة الصف تعطي متغير الصف؛ دائرة العمود تعطي متغير العمود.",
                "التداخل بين الدوائر مسموح.",
            ],
        },
        {
            "title_ar": "الجامع أحادي البت — جدول الحقيقة",
            "title_en": "One-bit Adder — Truth Table & Raw SOP · slides 15–16",
            "blocks": [
                ("p", "الجامع أحادي البت <span class='en'>full adder</span> ثلاثة مدخلات: <span class='mono'>A</span> و<span class='mono'>B</span> و<span class='mono'>Cin</span>، ومخرجان: المجموع <span class='mono'>S</span> والحمل <span class='mono'>Cout</span>. نبدأ بجدول الحقيقة ثم نكتب الصيغة غير المُحسَّنة قبل تطبيق الخريطة."),
                ("svg", """<svg viewBox="0 0 660 116" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<rect x="220" y="20" width="180" height="72" rx="8" fill="#EAF3FC" stroke="#1D4E89" stroke-width="2"/>
<text x="310" y="52" fill="#0B2545" font-size="15" font-weight="700" text-anchor="middle">Adder</text>
<text x="310" y="76" fill="#1D4E89" font-size="10" text-anchor="middle">A + B + Cin</text>
<g font-size="11" fill="#0B2545"><text x="30" y="44">A</text><text x="30" y="70">B</text><text x="30" y="96">Cin</text></g>
<line x1="50" y1="40" x2="216" y2="40" stroke="#475569" stroke-width="1.5"/>
<line x1="50" y1="66" x2="216" y2="66" stroke="#475569" stroke-width="1.5"/>
<line x1="50" y1="92" x2="216" y2="92" stroke="#475569" stroke-width="1.5"/>
<line x1="402" y1="40" x2="600" y2="40" stroke="#19A93E" stroke-width="1.5"/>
<line x1="402" y1="70" x2="600" y2="70" stroke="#B45309" stroke-width="1.5"/>
<text x="610" y="44" fill="#138530" font-size="12" font-weight="700">S</text>
<text x="610" y="74" fill="#B45309" font-size="12" font-weight="700">Cout</text>
</svg>""", "رمز الجامع الكامل — ثلاثة مدخلات ومخرجان"),
                ("table", {"head": ["A", "B", "Cin", "S", "Cout", "رقم الحد"],
                           "rows": [["0", "0", "0", "0", "0", "<span class='mono'>m0</span>"],
                                    ["0", "0", "1", "1", "0", "<span class='mono'>m1</span>"],
                                    ["0", "1", "0", "1", "0", "<span class='mono'>m2</span>"],
                                    ["0", "1", "1", "0", "1", "<span class='mono'>m3</span>"],
                                    ["1", "0", "0", "1", "0", "<span class='mono'>m4</span>"],
                                    ["1", "0", "1", "0", "1", "<span class='mono'>m5</span>"],
                                    ["1", "1", "0", "0", "1", "<span class='mono'>m6</span>"],
                                    ["1", "1", "1", "1", "1", "<span class='mono'>m7</span>"]],
                           "cls": "compact", "widths": ["10%", "10%", "14%", "10%", "16%", "40%"]}),
                ("example", {"title": "كتابة الصيغ غير المُحسَّنة", "en": "Raw SOP from truth table", "steps": [
                    "نقرأ صفوف <span class='mono'>Cout = 1</span>: <span class='mono'>m3, m5, m6, m7</span>.",
                    "نكتبها: <span class='mono'>A'BCin + AB'Cin + ABCin' + ABCin</span>.",
                    "نقرأ صفوف <span class='mono'>S = 1</span>: <span class='mono'>m1, m2, m4, m7</span>.",
                    "نكتبها: <span class='mono'>A'B'Cin + A'BCin' + AB'Cin' + ABCin</span>.",
                ], "answer": "أربعة حدود لكل مخرج قبل التصغير"}),
                ("formula", "Cout = A'BCin + AB'Cin + ABCin' + ABCin &nbsp;·&nbsp; S = A'B'Cin + A'BCin' + AB'Cin' + ABCin"),
                ("drill", {"title": "تدريب سريع — جدول الجامع", "items": [
                    ("عدد مدخلات الجامع الكامل", "<span class='mono'>3</span>"),
                    ("قيم <span class='mono'>Cout=1</span>", "<span class='mono'>m3,m5,m6,m7</span>"),
                    ("قيم <span class='mono'>S=1</span>", "<span class='mono'>m1,m2,m4,m7</span>"),
                    ("عدد حدود <span class='en'>SOP</span> قبل التصغير", "<span class='mono'>4</span> لكل مخرج")]}),
            ],
            "traps": [
                "خلط صفوف <span class='mono'>S</span> و<span class='mono'>Cout</span> في جدول الحقيقة.",
                "كتابة <span class='mono'>AB'Cin</span> بدل <span class='mono'>A'BCin</span> للحد <span class='mono'>m3</span>.",
                "نسيان أن <span class='mono'>Cin</span> متغير ثالث وليس ثابتاً.",
            ],
            "memory": [
                "<span class='mono'>Cout = Σm(3,5,6,7)</span>.",
                "<span class='mono'>S = Σm(1,2,4,7)</span>.",
                "الجامع الكامل = 3 مدخلات · 2 مخرجات.",
            ],
        },
        {
            "title_ar": "خريطة الحمل Cout — ثلاث دوائر",
            "title_en": "K-map for Cout · slides 13–15",
            "blocks": [
                ("p", "نرسم الخريطة بصفوف <span class='mono'>A</span> وأعمدة <span class='mono'>BC</span> بالترتيب الرمادي. الآحاد عند <span class='mono'>m3, m5, m6, m7</span>. الهدف: تغطيتها بأكبر المستطيلات وأقلها عدداً، مع قراءة الصف والعمود معاً لتحديد الثوابت."),
                ("html", km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "0"]), ("1", ["0", "1", "1", "1"])],
                            corner="A\\BC", groups=[[0, 0, 1, 0], [0, 2, 2, 0]])),
                ("html", '<div style="display:flex;gap:2mm;justify-content:space-around">'
                 '<div><div style="font-size:7pt;font-weight:800;text-align:center">الدائرة 1</div>'
                 + km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "0"]), ("1", ["0", "1", "1", "1"])], corner="A\\BC", groups=[[0, 0, 1, 0], [0, 0, 1, 0]]) + '</div>'
                 '<div><div style="font-size:7pt;font-weight:800;text-align:center">الدائرة 2</div>'
                 + km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "0"]), ("1", ["0", "1", "1", "1"])], corner="A\\BC", groups=[[0, 0, 1, 0], [0, 2, 2, 0]]) + '</div>'
                 '<div><div style="font-size:7pt;font-weight:800;text-align:center">الدائرة 3</div>'
                 + km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "0"]), ("1", ["0", "1", "1", "1"])], corner="A\\BC", groups=[[0, 0, 1, 0], [0, 2, 3, 3]]) + '</div></div>'),
                ("table", {"head": ["الدائرة", "الخانات المغطاة", "المتغير المتغير", "الحد"], "rows": [
                    ["1", "<span class='mono'>m3, m7</span>", "<span class='mono'>A</span>", "<span class='mono'>BCin</span>"],
                    ["2", "<span class='mono'>m5, m7</span>", "<span class='mono'>B</span>", "<span class='mono'>ACin</span>"],
                    ["3", "<span class='mono'>m6, m7</span>", "<span class='mono'>Cin</span>", "<span class='mono'>AB</span>"],
                    ["المجموع", "كل الآحاد الأربعة", "—", "<span class='mono'>3 حدود</span>"]],
                    "cls": "compact", "widths": ["14%", "34%", "30%", "22%"]}),
                ("example", {"title": "تغطية Cout خطوة بخطوة", "en": "Three overlapping circles", "steps": [
                    "الدائرة 1: العمود <span class='mono'>BC=11</span> في الصفين معاً ⇒ <span class='mono'>A</span> يتغير ويبقى <span class='mono'>BC</span> ⇒ <span class='mono'>BCin</span>.",
                    "الدائرة 2: في الصف <span class='mono'>A=1</span> نضم العمودين <span class='mono'>01</span> و<span class='mono'>11</span> ⇒ <span class='mono'>A=1, C=1</span> ⇒ <span class='mono'>ACin</span>.",
                    "الدائرة 3: في الصف <span class='mono'>A=1</span> نضم العمودين <span class='mono'>11</span> و<span class='mono'>10</span> ⇒ <span class='mono'>A=1, B=1</span> ⇒ <span class='mono'>AB</span>.",
                    "الخانة <span class='mono'>m7</span> دخلت ثلاث دوائر؛ هذا مسموح لأنه يقلل عدد الحدود.",
                ], "answer": "<span class='mono'>Cout = BCin + ACin + AB</span>"}),
                ("formula", "Cout = AB + ACin + BCin"),
                ("cols", [
                    [("note", "green", "<b>تحقق:</b> الحد <span class='mono'>AB</span> يغطي <span class='mono'>m6,m7</span>؛ <span class='mono'>ACin</span> يغطي <span class='mono'>m5,m7</span>؛ <span class='mono'>BCin</span> يغطي <span class='mono'>m3,m7</span>.", "التغطية")],
                    [("note", "amber", "<b>ترتيب السلايد:</b> تظهر الدوائر تدريجياً <span class='mono'>ACin</span> ثم <span class='mono'>AB</span> ثم <span class='mono'>BCin</span>؛ النتيجة واحدة.", "ترتيب الظهور")],
                ], "1fr 1fr"),
                ("drill", {"title": "تدريب سريع — خريطة Cout", "items": [
                    ("أول حد يظهر في السلايد", "<span class='mono'>ACin</span>"),
                    ("الدائرة الرأسية تعطي", "<span class='mono'>BCin</span>"),
                    ("الدائرة الأفقية اليمنى تعطي", "<span class='mono'>AB</span>"),
                    ("عدد الدوائر النهائي", "<span class='mono'>3</span>")]}),
            ],
            "traps": [
                "رسم دائرة رابعة للخانة <span class='mono'>m7</span> ظناً أنها لم تُغطَّ.",
                "كتابة <span class='mono'>A'B</span> بدل <span class='mono'>AB</span> للدائرة الأفقية.",
                "نسيان أن <span class='mono'>m6</span> يقع عند <span class='mono'>A=1,B=1,Cin=0</span>.",
            ],
            "memory": [
                "<span class='mono'>Cout = AB + ACin + BCin</span>.",
                "ثلاث دوائر: رأسية · أفقية وسطى · أفقية يمنى.",
                "تكرار تغطية <span class='mono'>m7</span> وفّر حداً رابعاً.",
            ],
        },
        {
            "title_ar": "الاشتقاق الجبري الكامل لـ Cout",
            "title_en": "Full Algebraic Derivation of Cout · slide 12",
            "blocks": [
                ("p", "الخريطة تعطي النتيجة بصرياً؛ والجبر يعطيها خطوة بخطوة. السلايد يكرر الحد <span class='mono'>ABCin</span> ثلاث مرات ليتمكن من تجميع كل زوج على حدة، ثم يطبق <span class='mono'>X + X' = 1</span>."),
                ("example", {"title": "الاشتقاق كما ورد في السلايد", "en": "Duplicate · group · simplify", "steps": [
                    "نبدأ: <span class='mono'>Cout = A'BCin + AB'Cin + ABCin' + ABCin</span>.",
                    "نضيف نسختين إضافيتين من <span class='mono'>ABCin</span> (قاعدة <span class='mono'>X = X + X</span>).",
                    "نرتب الأزواج: <span class='mono'>(A'BCin + ABCin) + (AB'Cin + ABCin) + (ABCin' + ABCin)</span>.",
                    "نأخذ العامل المشترك: <span class='mono'>(A'+A)BCin + (B'+B)ACin + (Cin'+Cin)AB</span>.",
                    "نطبق <span class='mono'>A'+A = 1</span> و<span class='mono'>B'+B = 1</span> و<span class='mono'>Cin'+Cin = 1</span>.",
                    "النتيجة: <span class='mono'>1·BCin + 1·ACin + 1·AB = BCin + ACin + AB</span>.",
                ], "answer": "<span class='mono'>Cout = AB + ACin + BCin</span>"}),
                ("cols", [
                    [("note", "sky", "<b>لماذا تكرار <span class='mono'>ABCin</span>؟</b> لأنه الحد الوحيد الذي يملك شريكاً مع كل حد آخر؛ تكراره يسمح بتكوين ثلاثة أزواج.", "حيلة التكرار")],
                    [("note", "amber", "<b>القاعدتان المستخدمتان:</b> التوزيع <span class='mono'>x(y+z)=xy+xz</span> والمتمّم <span class='mono'>x+x'=1</span>.", "القاعدتان")],
                ], "1fr 1fr"),
                ("table", {"head": ["الخطوة", "الجبر", "ما يقابلها في الخريطة"], "rows": [
                    ["1", "كتابة 4 حدود", "وضع 4 آحاد"],
                    ["2", "تكرار <span class='mono'>ABCin</span>", "تكرار تغطية <span class='mono'>m7</span>"],
                    ["3", "تجميع الأزواج", "رسم 3 دوائر"],
                    ["4", "إلغاء المتغير المتمّم", "حذف المتغير المتغير داخل الدائرة"]],
                    "cls": "compact", "widths": ["12%", "48%", "40%"]}),
                ("formula", "(A'+A)BCin + (B'+B)ACin + (Cin'+Cin)AB = BCin + ACin + AB"),
                ("html", '<div class="info-box sky"><h4>تحقق عددي</h4><b>تحقق سريع:</b> عند <span class="mono">A=1, B=0, Cin=1</span> نجد <span class="mono">AB=0</span> و<span class="mono">ACin=1</span> و<span class="mono">BCin=0</span>، فالمجموع <span class="mono">1</span> وهو <span class="mono">Cout</span> المتوقع من جدول الحقيقة.</div>'
                 + km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "0"]), ("1", ["0", "1", "1", "1"])], corner="A\\BC", groups=[[0, 0, 1, 0], [0, 2, 3, 3]])),
                ("example", {"title": "مسألة اشتقاق مكافئة", "en": "Verify with another value", "steps": [
                    "خذ <span class='mono'>A=1, B=1, Cin=0</span>؛ من الجدول <span class='mono'>Cout=1</span>.",
                    "بالصيغة الأصلية: <span class='mono'>AB=1</span> و<span class='mono'>ACin=0</span> و<span class='mono'>BCin=0</span>.",
                    "المجموع <span class='mono'>1+0+0=1</span> ✓ — الاشتقاق سليم.",
                ], "answer": "<span class='mono'>Cout = 1</span> عند <span class='mono'>A=1,B=1,Cin=0</span>"}),
                ("drill", {"title": "تدريب سريع — الاشتقاق", "items": [
                    ("القاعدة التي تسمح بتكرار الحد", "<span class='mono'>X = X + X</span>"),
                    ("حاصل <span class='mono'>A'+A</span>", "<span class='mono'>1</span>"),
                    ("عدد الأزواج بعد الترتيب", "<span class='mono'>3</span>"),
                    ("النتيجة النهائية", "<span class='mono'>AB+ACin+BCin</span>")]}),
            ],
            "traps": [
                "تكرار حد مختلف مثل <span class='mono'>A'B'Cin</span> بدل <span class='mono'>ABCin</span>.",
                "القول إن <span class='mono'>X+X = 2X</span> في الجبر المنطقي (الصحيح <span class='mono'>X</span>).",
                "إيقاف الاشتقاق عند <span class='mono'>(A'+A)BCin</span> دون إكمال الباقي.",
            ],
            "memory": [
                "انسخ الحد المركزي لتكوين الأزواج الثلاثة.",
                "<span class='mono'>X+X=X</span> و<span class='mono'>X+X'=1</span>.",
                "الجبر والخريطة يعطيان <span class='mono'>AB+ACin+BCin</span>.",
            ],
        },
        {
            "title_ar": "خريطة المجموع S — لا تصغير ممكن",
            "title_en": "K-map for Sum — No Possible Reduction · slides 16–20",
            "blocks": [
                ("p", "آحاد المخرج <span class='mono'>S</span> عند <span class='mono'>m1, m2, m4, m7</span>. عند رسمها على الخريطة نجدها على شكل رقعة شطرنج: لا خانتان متجاورتان، ولا حتى عبر الحافة. لذلك كل دائرة تبقى خانة واحدة."),
                ("html", km(["00", "01", "11", "10"], [("0", ["0", "1", "0", "1"]), ("1", ["1", "0", "1", "0"])], corner="A\\BC")),
                ("example", {"title": "أربع دوائر مفردة", "en": "Four single cells", "steps": [
                    "الخانة <span class='mono'>A=0, BC=01</span> تعطي <span class='mono'>A'B'Cin</span>.",
                    "الخانة <span class='mono'>A=0, BC=10</span> تعطي <span class='mono'>A'BCin'</span>.",
                    "الخانة <span class='mono'>A=1, BC=00</span> تعطي <span class='mono'>AB'Cin'</span>.",
                    "الخانة <span class='mono'>A=1, BC=11</span> تعطي <span class='mono'>ABCin</span>.",
                    "كل جار لأي واحد هو صفر ⇒ لا يمكن دمج أي حدين.",
                ], "answer": "<span class='mono'>S = A'B'Cin + A'BCin' + AB'Cin' + ABCin</span>", "warn": "السلايد يؤكد: <span class='en'>No Possible Reduction!</span>"}),
                ("formula", "S = A'B'Cin + A'BCin' + AB'Cin' + ABCin = A ⊕ B ⊕ Cin"),
                ("note", "red", "<b>لماذا لا يوجد تصغير؟</b> شرط الدمج هو وجود خانتين متجاورتين تختلفان في متغير واحد فقط. هنا كل ذات جوارها أصفار، حتى الخانتان <span class='mono'>00</span> و<span class='mono'>10</span> اللتان تلتقيان بالحافة: إحداهما صفر.", "رقعة شطرنج"),
                ("table", {"head": ["الخانة", "الإحداثيات", "الحد الأصغري"], "rows": [
                    ["<span class='mono'>m1</span>", "<span class='mono'>A=0, BC=01</span>", "<span class='mono'>A'B'Cin</span>"],
                    ["<span class='mono'>m2</span>", "<span class='mono'>A=0, BC=10</span>", "<span class='mono'>A'BCin'</span>"],
                    ["<span class='mono'>m4</span>", "<span class='mono'>A=1, BC=00</span>", "<span class='mono'>AB'Cin'</span>"],
                    ["<span class='mono'>m7</span>", "<span class='mono'>A=1, BC=11</span>", "<span class='mono'>ABCin</span>"]],
                    "cls": "compact", "widths": ["18%", "38%", "44%"]}),
                ("note", "amber", "<b>مقارنة مفيدة:</b> لو كانت الآحاد متجاورة لحذفنا متغيراً كما في <span class='mono'>Cout</span>؛ أما هنا فكل جار صفر، وبالتالي لا يوجد دمج. الصيغة الوحيدة هي أربعة حدود ثلاثية الحروف.", "لماذا تبقى أربعة؟"),
                ("drill", {"title": "تدريب سريع — خريطة S", "items": [
                    ("مواقع آحاد S", "<span class='mono'>m1,m2,m4,m7</span>"),
                    ("هل توجد خانتان متجاورتان؟", "لا"),
                    ("عدد حدود <span class='en'>SOP</span> النهائي", "<span class='mono'>4</span>"),
                    ("الصيغة المكافئة", "<span class='mono'>A⊕B⊕Cin</span>")]}),
            ],
            "traps": [
                "محاولة دمج <span class='mono'>m1</span> مع <span class='mono'>m2</span> رغم أنهما يختلفان في متغيرين.",
                "اعتبار <span class='mono'>m7</span> يستطيع الانضمام إلى <span class='mono'>m3</span> (وهو صفر).",
                "القول إن <span class='mono'>S</span> لا يمكن تمثيلها بـ <span class='en'>XOR</span>.",
            ],
            "memory": [
                "<span class='mono'>S = Σm(1,2,4,7)</span>.",
                "رقعة شطرنج ⇒ أربع دوائر مفردة.",
                "<span class='mono'>S = A⊕B⊕Cin</span> دون تصغير <span class='en'>SOP</span>.",
            ],
        },
        {
            "title_ar": "التنفيذ الفيزيائي للجامع",
            "title_en": "Physical Implementation of the One-bit Adder · slides 20–21",
            "blocks": [
                ("p", "بعد الحصول على الصيغتين النهائيتين نبني الدائرة: ثلاث بوابات <span class='en'>AND</span> ثنائية المدخلات تغذّي بوابة <span class='en'>OR</span> لـ <span class='mono'>Cout</span>، وأربع بوابات <span class='en'>AND</span> ثلاثية المدخلات تغذّي بوابة <span class='en'>OR</span> لـ <span class='mono'>S</span>. الدائرة غير المُصغّرة كانت ستحتاج أربعة حدود لكل مخرج."),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Cout = AB + ACin + BCin — three AND gates feeding one OR gate</text>
<g fill="#EAF3FC" stroke="#1D4E89">
<rect x="40" y="34" width="86" height="26" rx="4"/><rect x="40" y="70" width="86" height="26" rx="4"/><rect x="40" y="106" width="86" height="26" rx="4"/>
</g>
<g font-size="11" fill="#0B2545" text-anchor="middle"><text x="83" y="51">AB</text><text x="83" y="87">ACin</text><text x="83" y="123">BCin</text></g>
<path d="M126,47 L210,47 M126,83 L210,70 M126,119 L210,93" fill="none" stroke="#475569" stroke-width="1.4"/>
<path d="M210,58 Q236,70 210,82 L210,98 Q244,70 210,42 z" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.6"/>
<line x1="244" y1="70" x2="330" y2="70" stroke="#19A93E" stroke-width="1.8"/>
<text x="342" y="74" fill="#138530" font-size="12" font-weight="700">Cout</text>
<text x="392" y="50" fill="#475569" font-size="9" font-family="Inter">Sum needs four such terms — no reduction possible.</text>
<text x="392" y="70" fill="#475569" font-size="9" font-family="Inter">In practice: two XOR gates give S = A ⊕ B ⊕ Cin.</text>
</svg>""", "دائرة الحمل من ثلاثة حدود"),
                ("example", {"title": "خطوات بناء دائرة Cout", "en": "From SOP to gates", "steps": [
                    "نأخذ الحد <span class='mono'>AB</span> ⇒ بوابة <span class='en'>AND</span> مدخلاتها <span class='mono'>A, B</span>.",
                    "نأخذ الحد <span class='mono'>ACin</span> ⇒ بوابة <span class='en'>AND</span> مدخلاتها <span class='mono'>A, Cin</span>.",
                    "نأخذ الحد <span class='mono'>BCin</span> ⇒ بوابة <span class='en'>AND</span> مدخلاتها <span class='mono'>B, Cin</span>.",
                    "مخارج البوابات الثلاث تدخل بوابة <span class='en'>OR</span> ذات ثلاثة مداخل ⇒ <span class='mono'>Cout</span>.",
                ], "answer": "ثلاث بوابات <span class='en'>AND</span> + بوابة <span class='en'>OR</span> واحدة"}),
                ("table", {"head": ["المخرج", "عدد الحدود قبل التصغير", "عدد الحدود بعد التصغير", "عدد البوابات التقريبي"],
                           "rows": [["<span class='mono'>Cout</span>", "<span class='mono'>4</span>", "<span class='mono'>3</span>", "3 <span class='en'>AND</span> + 1 <span class='en'>OR</span>"],
                                    ["<span class='mono'>S</span>", "<span class='mono'>4</span>", "<span class='mono'>4</span>", "4 <span class='en'>AND</span> + 1 <span class='en'>OR</span> أو 2 <span class='en'>XOR</span>"]],
                           "cls": "compact", "widths": ["18%", "28%", "28%", "26%"]}),
                ("note", "green", "<b>الدرجة العملية:</b> التصغير وفر حداً واحداً في <span class='mono'>Cout</span>، بينما لم يوفر شيئاً في <span class='mono'>S</span>. ليس كل دالة قابلة للتصغير — وهذا ما يؤكده السلايد الختامي.", "الوفر في العتاد"),
                ("example", {"title": "اختبار الدائرة عند قيمة معينة", "en": "Circuit check", "steps": [
                    "عوّض <span class='mono'>A=1, B=0, Cin=1</span> في المدخلات.",
                    "مخارج البوابات: <span class='mono'>AB=0</span>، <span class='mono'>ACin=1</span>، <span class='mono'>BCin=0</span>.",
                    "بوابة <span class='en'>OR</span> تجمعها فتعطي <span class='mono'>Cout=1</span>، وهو المطلوب.",
                    "المجموع: <span class='mono'>S=1⊕0⊕1=0</span> ✓.",
                ], "answer": "<span class='mono'>Cout = 1, S = 0</span>"}),
                ("drill", {"title": "تدريب سريع — التنفيذ", "items": [
                    ("بوابات <span class='en'>AND</span> لـ <span class='mono'>Cout</span>", "<span class='mono'>3</span>"),
                    ("بوابة تجميع الحدود", "<span class='en'>OR</span>"),
                    ("عدد حدود S بعد التصغير", "<span class='mono'>4</span>"),
                    ("تنفيذ S العملي", "بوابتان <span class='en'>XOR</span>")]}),
            ],
            "traps": [
                "رسم أربع بوابات <span class='en'>AND</span> لـ <span class='mono'>Cout</span> بدل ثلاث.",
                "توصيل مخرج بوابة <span class='en'>OR</span> إلى مدخل بوابة <span class='en'>AND</span>.",
                "افتراض أن <span class='mono'>S</span> اختُصرت إلى حدين.",
            ],
            "memory": [
                "<span class='mono'>Cout</span>: 3 <span class='en'>AND</span> + <span class='en'>OR</span>.",
                "<span class='mono'>S</span>: 4 <span class='en'>AND</span> + <span class='en'>OR</span> أو بوابتا <span class='en'>XOR</span>.",
                "التصغير يقلل البوابات أو عدد مداخلها.",
            ],
        },
        {
            "title_ar": "خلاصة المحاضرة السابعة",
            "title_en": "Lecture 07 Summary · slides 21–22",
            "blocks": [
                ("p", "نجمع في هذه الصفحة القواعد الأربع والجامع كاملاً. واحفظ أن الخريطة أداة <b>تصغير بصري</b>، وأن كل دائرة هي تطبيق مباشر لقاعدتي التوزيع والمتمّم."),
                ("html", km(["00", "01", "11", "10"], [("0", ["0", "0", "1", "0"]), ("1", ["0", "1", "1", "1"])],
                            corner="A\\BC", groups=[[0, 0, 1, 0], [0, 2, 3, 3]])),
                ("cols", [
                    [("note", "sky", "<b>قواعد الخريطة:</b><ul class='clean'><li>أقل دوائر.</li><li>أكبر مستطيل قوة 2.</li><li>تغطية كل 1.</li><li>الالتفاف مسموح.</li></ul>", "القواعد")],
                    [("note", "green", "<b>الجامع:</b><ul class='clean'><li><span class='mono'>Cout = AB+ACin+BCin</span></li><li><span class='mono'>S = A⊕B⊕Cin</span></li><li><span class='mono'>S</span> بلا تصغير <span class='en'>SOP</span>.</li></ul>", "الجامع")],
                ], "1fr 1fr"),
                ("table", {"head": ["السؤال", "الإجابة"], "rows": [
                    ["ترتيب العناوين", "<span class='mono'>00,01,11,10</span>"],
                    ["دائرة خانتين", "حرفان"],
                    ["دائرة أربع خانات", "حرف واحد"],
                    ["دوائر <span class='mono'>Cout</span>", "<span class='mono'>3</span>"],
                    ["دوائر <span class='mono'>S</span>", "<span class='mono'>4</span>"]],
                    "cls": "compact", "widths": ["46%", "54%"]}),
                ("example", {"title": "مسألة ختامية مركّبة", "en": "Mixed exam question", "steps": [
                    "المطلوب: اكتب <span class='mono'>Cout</span> و<span class='mono'>S</span> للجامع عند <span class='mono'>A=1, B=0, Cin=1</span>.",
                    "من جدول الحقيقة: هذا هو <span class='mono'>m5</span>، وقيمة <span class='mono'>Cout=1</span> و<span class='mono'>S=0</span>.",
                    "تحقق جبرياً: <span class='mono'>Cout = AB + ACin + BCin = 0 + 1 + 0 = 1</span>.",
                    "تحقق للمجموع: <span class='mono'>1⊕0⊕1 = 0</span> ✓",
                ], "answer": "<span class='mono'>Cout = 1, S = 0</span>"}),
                ("note", "amber", "<b>قبل الاختبار:</b> ارسم الخريطة دائماً بالترتيب الرمادي، ضع الآحاد من جدول الحقيقة، ابحث عن أكبر مستطيل أولاً، ثم اكتب الحدود. لا تنسَ أن <span class='mono'>Cout</span> ثلاثة حدود و<span class='mono'>S</span> أربعة.", "خطة الحل"),
                ("drill", {"title": "تدريب سريع — الخلاصة", "items": [
                    ("عدد خانات خريطة 3 متغيرات", "<span class='mono'>8</span>"),
                    ("هل الالتفاف مسموح؟", "نعم"),
                    ("عدد دوائر Cout", "<span class='mono'>3</span>"),
                    ("هل S قابلة للتصغير؟", "لا")]}),
            ],
            "traps": [
                "حفظ <span class='mono'>Cout</span> بترتيب خاطئ مثل <span class='mono'>AB+AB'+ACin</span>.",
                "ظن أن كل دالة لا بد أن تتقص إلى حدين.",
                "نسيان أن ترتيب <span class='mono'>BC</span> في الخريطة رمادي.",
            ],
            "memory": [
                "أربع قواعد: أقل · أكبر · كل 1 · التفاف.",
                "<span class='mono'>Cout = AB + ACin + BCin</span>.",
                "<span class='mono'>S = A⊕B⊕Cin</span> (لا تصغير SOP).",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "دائرة تضم خانتين متجاورتين في خريطة ثلاثة متغيرات تُنتج حداً بعدد حروف:",
         "options": ["ثلاثة", "اثنان", "واحد", "صفر"], "answer": 1,
         "sol": "الدائرة ثنائية الخانات تُلغي متغيراً واحداً، فيبقى متغيران. القاعدة: 1→3، 2→2، 4→1، 8→0 حروف."},
        {"cat": "MCQ", "q": "الترتيب الصحيح لعناوين الأعمدة في خريطة ثلاثة متغيرات وفق الترميز الرمادي هو:",
         "options": ["<span class='mono'>00, 01, 11, 10</span>", "<span class='mono'>00, 01, 10, 11</span>", "<span class='mono'>00, 10, 01, 11</span>", "<span class='mono'>11, 10, 01, 00</span>"], "answer": 0,
         "sol": "الترتيب الرمادي يجعل كل خانتين متجاورتين تختلفان في بت واحد فقط، بما في ذلك العمود الأخير <span class='mono'>10</span> والأول <span class='mono'>00</span>."},
        {"cat": "MCQ", "q": "الصيغة المُصغّرة لحمل الجامع أحادي البت هي:",
         "options": ["<span class='mono'>A'B'Cin</span>", "<span class='mono'>AB + ACin + BCin</span>", "<span class='mono'>A + B + Cin</span>", "<span class='mono'>ABCin</span>"], "answer": 1,
         "sol": "الآحاد عند <span class='mono'>m3,m5,m6,m7</span> تغطى بثلاث دوائر تعطي <span class='mono'>BCin</span> و<span class='mono'>ACin</span> و<span class='mono'>AB</span>."},
        {"cat": "MCQ", "q": "لماذا لا يقبل <span class='mono'>S</span> في الجامع أحادي البت أي تصغير <span class='en'>SOP</span>؟",
         "options": ["لأنه يحتوي أربع آحاد", "لأن آحاده لا تتجاور", "لأنه مخرج ثانوي", "لأنه يحتوي على <span class='mono'>Cin</span>"], "answer": 1,
         "sol": "الآحاد عند <span class='mono'>m1,m2,m4,m7</span> موزعة كرقعة شطرنج؛ لا يوجد زوج متجاور، لذا لا يمكن حذف أي متغير."},

        {"cat": "TF", "q": "الخانة في أقصى يمين الخريطة والخانة في أقصى يسارها غير متجاورتين.",
         "answer": False,
         "sol": "خطأ. الخريطة تتلتفت حول نفسها؛ العمودان <span class='mono'>00</span> و<span class='mono'>10</span> يختلفان في بت واحد فقط، فيمكن تجميعهما."},
        {"cat": "TF", "q": "يجب أن يكون شكل الدائرة مستطيلاً ضلعاه قوتان للعدد 2.",
         "answer": True,
         "sol": "صح. الأشكال المسموحة <span class='mono'>1×1, 1×2, 1×4, 2×2, 2×4, 4×4…</span> فقط؛ المستطيل <span class='mono'>2×3</span> ممنوع."},
        {"cat": "TF", "q": "يسمح بتطويق نفس الواحد أكثر من مرة إذا كان ذلك يقلل عدد الدوائر.",
         "answer": True,
         "sol": "صح. في خريطة <span class='mono'>Cout</span> دخلت <span class='mono'>m7</span> ثلاث دوائر، وهذا وفّر حداً رابعاً."},
        {"cat": "TF", "q": "يمكن اختزال <span class='mono'>S = A'B'Cin + A'BCin' + AB'Cin' + ABCin</span> إلى حدين.",
         "answer": False,
         "sol": "خطأ. لا يوجد أي زوج متجاور من الآحاد، لذا تبقى الأربعة حدود كما هي في السلايد. <span class='en'>No Possible Reduction!</span>"},

        {"cat": "CALC", "q": "كم حرفاً في الحد الناتج عن دائرة تضم أربع خانات في خريطة ثلاثة متغيرات؟", "answers": ["1", "حرف واحد"], "ph": "عدد الحروف",
         "sol": "أربع خانات تعني حذف متغيرين من ثلاثة، فيبقى متغير واحد: <span class='mono'>n - log2(4) = 3 - 2 = 1</span>."},
        {"cat": "CALC", "q": "اكتب الحد الناتج من دمج الخانتين <span class='mono'>m0</span> و<span class='mono'>m2</span> في خريطة ثلاثة متغيرات بصفوف <span class='mono'>A</span> وأعمدة <span class='mono'>BC</span>.", "answers": ["A'C'", "A′C′"], "ph": "مثال: A'C'",
         "sol": "الخانتان عند <span class='mono'>A=0, BC=00</span> و<span class='mono'>A=0, BC=10</span>؛ يتغير <span class='mono'>B</span> ويثبت <span class='mono'>A', C'</span> ⇒ <span class='mono'>A'C'</span>."},
        {"cat": "CALC", "q": "أكمل: <span class='mono'>(A' + A)BCin =</span> …", "answers": ["BCin", "B Cin"], "ph": "الحد المبسّط",
         "sol": "لأن <span class='mono'>A' + A = 1</span>، فيصبح <span class='mono'>1·BCin = BCin</span>."},
        {"cat": "CALC", "q": "كم حدّاً في أبسط صيغة <span class='en'>SOP</span> للمجموع <span class='mono'>S</span> في الجامع الكامل؟", "answers": ["4", "أربعة"], "ph": "عدد الحدود",
         "sol": "الآحاد الأربعة معزولة، لذا كل خانة تعطي حداً ثلاثي الحروف: المجموع أربعة حدود."},

        {"cat": "ANALYSIS", "q": "في خريطة ثلاثة متغيرات: دائرة من خانتين ودائرة من أربع خانات. اكتب عدد حروف كل حد.",
         "fields": [{"label": "خانتان", "answers": ["2", "اثنان"], "ph": "..."},
                    {"label": "أربع خانات", "answers": ["1", "واحد"], "ph": "..."}],
         "sol": "القاعدة <span class='mono'>literals = n - log2(size)</span>: للخانتين <span class='mono'>3-1=2</span>، وللأربع <span class='mono'>3-2=1</span>."},
        {"cat": "ANALYSIS", "q": "لديك خريطة <span class='mono'>Cout</span> بآحاد عند <span class='mono'>m3,m5,m6,m7</span>. اكتب عدد الدوائر والصيغة النهائية.",
         "fields": [{"label": "عدد الدوائر", "answers": ["3", "ثلاث"], "ph": "..."},
                    {"label": "الصيغة", "answers": ["AB+ACin+BCin", "AB+BCin+ACin", "BCin+ACin+AB"], "ph": "..."}],
         "sol": "ثلاث دوائر: <span class='mono'>BCin</span> (رأسية)، <span class='mono'>ACin</span> و<span class='mono'>AB</span> (أفقيتان). الناتج <span class='mono'>AB+ACin+BCin</span>."},
        {"cat": "ANALYSIS", "q": "في خريطة <span class='mono'>S</span> للجامع: هل توجد خانتان متجاورتان؟ وكم دائرة مطلوبة؟",
         "fields": [{"label": "تجاور؟", "answers": ["لا", "no"], "ph": "نعم/لا"},
                    {"label": "عدد الدوائر", "answers": ["4", "أربع"], "ph": "..."}],
         "sol": "الآحاد <span class='mono'>m1,m2,m4,m7</span> على شكل رقعة شطرنج؛ كل واحد محاط بأصفار، وبالتالي أربع دوائر مفردة."},

        {"cat": "DESIGN", "q": "اكتب خطوات تصغير <span class='mono'>Cout</span> بدءاً من <span class='mono'>A'BCin + AB'Cin + ABCin' + ABCin</span> وانتهاءً بالصيغة النهائية.", "answers": ["AB+ACin+BCin", "BCin+ACin+AB"], "ph": "الصيغة النهائية",
         "sol": "نكرر <span class='mono'>ABCin</span>، نجمع الأزواج، نأخذ العامل المشترك: <span class='mono'>(A'+A)BCin+(B'+B)ACin+(Cin'+Cin)AB</span> ⇒ <span class='mono'>AB+ACin+BCin</span>."},
        {"cat": "DESIGN", "q": "اكتب أبسط صيغة <span class='en'>SOP</span> للمخرج <span class='mono'>S</span> في الجامع أحادي البت.", "answers": ["A'B'Cin+A'BCin'+AB'Cin'+ABCin"], "ph": "أربعة حدود",
         "sol": "الخانات <span class='mono'>m1,m2,m4,m7</span> معزولة ⇒ أربعة حدود ثلاثية الحروف، ولا حذف ممكن."},
        {"cat": "DESIGN", "q": "صمّم دائرة <span class='mono'>Cout</span> من صيغتها المُصغّرة: كم بوابة <span class='en'>AND</span> وكم بوابة <span class='en'>OR</span>؟", "answers": ["3 AND + 1 OR", "3AND+1OR"], "ph": "عدد البوابات",
         "sol": "كل حد يحتاج بوابة <span class='en'>AND</span> ثنائية المدخلات، ثم بوابة <span class='en'>OR</span> واحدة تجمع الحدود الثلاثة."},

        {"cat": "TRAP", "q": "طالب قال: «دائرة من أربع خانات في خريطة ثلاثة متغيرات تعطي حداً بحرفين». صحّح له.", "answers": ["حرف واحد", "1"], "ph": "التصحيح",
         "sol": "الصحيح حرف واحد: أربع خانات تعني حذف متغيرين من ثلاثة. مثال: صف كامل عند <span class='mono'>A=0</span> يعطي <span class='mono'>A'</span>."},
        {"cat": "TRAP", "q": "طالب كتب <span class='mono'>S = A'B'Cin + A'BCin'</span> بعد حذف حدّين «للتبسيط». ما الخطأ؟", "answers": ["لا يمكن التصغير", "أربعة حدود مطلوبة"], "ph": "التصحيح",
         "sol": "حذف حدين غيّر الدالة. آحاد <span class='mono'>S</span> غير متجاورة؛ الصيغة الصحيحة تبقى بأربعة حدود."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["حجم الدائرة", "الحروف"], "rows": [
                    ["<span class='mono'>1</span>", "<span class='mono'>3</span>"], ["<span class='mono'>2</span>", "<span class='mono'>2</span>"],
                    ["<span class='mono'>4</span>", "<span class='mono'>1</span>"], ["<span class='mono'>8</span>", "<span class='mono'>0</span> (1)"]], "cls": "compact"})],
                [("table", {"head": ["الدالة", "الصيغة"], "rows": [
                    ["<span class='mono'>Cout</span>", "<span class='mono'>AB+ACin+BCin</span>"],
                    ["<span class='mono'>S</span>", "<span class='mono'>A⊕B⊕Cin</span>"],
                    ["آحاد Cout", "<span class='mono'>3,5,6,7</span>"], ["آحاد S", "<span class='mono'>1,2,4,7</span>"]], "cls": "compact"})],
            ], "1fr 1.2fr"),
            ("note", "green", "<b>قواعد الحفظ الأربع:</b> أقل عدد دوائر · أكبر مستطيل قوة 2 · تغطية كل 1 · الالتفاف حول الحواف مسموح.", "القواعد الأساسية"),
            ("note", "red", "<b>أخطر الأخطاء:</b><ol class='clean'><li>ترتيب <span class='mono'>00,01,10,11</span>.</li><li>مستطيل <span class='mono'>2×3</span>.</li><li>محاولة تصغير <span class='mono'>S</span>.</li><li>نسيان تكرار <span class='mono'>ABCin</span> في الاشتقاق.</li></ol>", "أخطر الأخطاء"),
            ("note", "sky", "<b>طريقة التحقق:</b> لكل دائرة اسأل: ما المتغير الذي تغير؟ احذفه. ثم عوّض بقيمة اختبار مثل <span class='mono'>A=1,B=0,Cin=1</span> لتتأكد أن <span class='mono'>Cout=1</span> و<span class='mono'>S=0</span>.", "حيلة التحقق"),
        ]
    },
    "lab": {
        "title": "🧪 معمل تجميع خريطة كارنوف — من حجم الدائرة إلى عدد الحروف",
        "note": "اختر عدد المتغيرات وحجم المجموعة والثوابت؛ يعرض المعمل عدد الحروف والحد الناتج وقاعدة الالتفاف.",
        "controls": """<div class="lab-field"><label>عدد المتغيرات <span class='en'>Variables</span></label><select id="kmVars"><option value="2">2</option><option value="3" selected>3</option><option value="4">4</option></select></div>
<div class="lab-field"><label>حجم المجموعة <span class='en'>Group size</span></label><select id="kmSize"><option value="1">1</option><option value="2">2</option><option value="4" selected>4</option><option value="8">8</option><option value="16">16</option></select></div>
<div class="lab-field"><label>المتغيرات الثابتة <span class='en'>Fixed literals</span></label><input id="kmFixed" value="A" placeholder="مثال: A C'"></div>
<div class="lab-field"><label>نوع التجميع <span class='en'>Edge</span></label><select id="kmWrap"><option value="0">داخل الخريطة</option><option value="1">عبر الحافة</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, v=D.getElementById('kmVars'), s=D.getElementById('kmSize'),
        f=D.getElementById('kmFixed'), w=D.getElementById('kmWrap'), out=D.getElementById('labOut');
  function run(){
    const n=+v.value, size=+s.value, fixed=f.value.trim();
    const k=Math.log2(size), letters=Math.max(0,n-k);
    const names='ABCD'.slice(0,n).split('');
    let txt=' عدد المتغيرات = '+n+'   |   حجم المجموعة = '+size+'\n';
    txt+=' حجم المجموعة = 2^'+k+'  ⇒  يُحذف '+k+' متغير\n';
    txt+=' عدد الحروف في الحد = '+n+' - '+k+' = '+letters+'\n\n';
    if(size===1) txt+=' دائرة مفردة: لا يُحذف شيء ⇒ حد أصغري كامل.\n';
    else if(size===(1<<n)) txt+=' المجموعة تغطي الخريطة كلها ⇒ الحد = 1.\n';
    else txt+=' المتغيرات المحذوفة = '+k+' من '+names.join('')+'.\n';
    txt+=' الثوابت المدخلة: '+(fixed||'—')+'\n';
    const parts=fixed.split(/\s+/).filter(Boolean);
    const term=parts.slice(0,letters).join('');
    txt+=' الحد الناتج = '+(size===(1<<n)?'1':(term||'(حدّد الثوابت)'))+'\n';
    if(parts.length>letters) txt+=' تنبيه: لديك ثوابت أكثر من عدد الحروف!\n';
    txt+='\n '+(w.value==='1'
      ? ' عبر الحافة: الخانتان 00 و10 متجاورتان (يتغير B فقط).'
      : ' داخل الخريطة: الخانات المتجاورة تختلف في بت واحد.');
    out.textContent=txt;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{
    v.value='3'; s.value='4'; f.value='A'; w.value='0'; out.textContent='—';
  });
  run();
})();
""",
}
