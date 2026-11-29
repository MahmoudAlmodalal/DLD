# -*- coding: utf-8 -*-
"""Lecture 08 — 4-variable K-maps, Prime Implicants and Don't Cares (slides 1–23)."""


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
    "num": 8,
    "title_ar": "خرائط كارنوف رباعية المتغيرات والمبسّطات والحالات غير المحددة",
    "title_en": "More Karnaugh Maps, Prime Implicants and Don't Cares",
    "slides": 23,
    "topics": ["خريطة أربعة متغيرات", "مثال LT", "مثال EQ", "مثال GT", "الخطوات العملية",
               "المبسّطات الأولية", "المبسّطات الجوهرية", "الحالات غير المحددة", "التغطيات البديلة"],
    "objectives": [
        "رسم خريطة كارنوف <span class='en'>K-map</span> من 16 خانة لدالة لها أربعة مدخلات وتطبيق قواعد التصغير نفسها.",
        "تصميم دوائر المقارنة <span class='mono'>LT</span> و<span class='mono'>EQ</span> و<span class='mono'>GT</span> من جدول الحقيقة إلى الخريطة إلى بوابات فعلية.",
        "التمييز بين المبسّط <span class='en'>implicant</span> والمبسّط الأولي <span class='en'>prime implicant</span> والجوهري <span class='en'>essential</span>.",
        "استخدام الحالات غير المحددة <span class='mono'>X</span> لتكبير المجموعات وتقليل عدد الحدود، مع قبول أكثر من تغطية صحيحة.",
        "تطبيق المثال <span class='mono'>f = Σm(4,5,6,12,13) + d(3,7,9)</span> والحصول على <span class='mono'>A'D + B'C'D</span> ثم <span class='mono'>A'D + C'D</span> — مع التنبيه إلى أن هذا المثال يرقّم الخانات بترتيب <span class='mono'>CDAB</span> (<span class='mono'>C</span> هو البت الأعلى) تماشياً مع السلايد، بخلاف بقية المحاضرة التي تستخدم <span class='mono'>ABCD</span>.",
    ],
    "pages": [
        {
            "title_ar": "خريطة أربعة متغيرات",
            "title_en": "Four-input K-maps — 16 Minterms · slides 2–3",
            "blocks": [
                ("p", "لدالة لها أربعة مدخلات <span class='mono'>A, B, C, D</span> نحتاج <span class='mono'>16</span> خانة: صفوفها <span class='mono'>AB</span> وأعمدتها <span class='mono'>CD</span>، وكلاهما بالترتيب الرمادي <span class='mono'>00, 01, 11, 10</span>. القواعد هي نفسها في خريطة الثلاثة متغيرات، ولكن عدد الاحتمالات أكبر."),
                ("cols", [
                    [("note", "sky", "<b>عدد الخانات:</b> <span class='mono'>2⁴ = 16</span>؛ كل خانة تقابل حداً أصغرياً واحداً. التجميع يلغي متغيراً واحداً في كل مرة يتضاعف فيها حجم المجموعة.", "الحجم")],
                    [("note", "green", "<b>القاعدة نفسها:</b> مستطيلات قوة 2، أكبر حجم ممكن، أقل عدد، وتغطية كل خانة تحتوي 1.", "القواعد")],
                ], "1fr 1fr"),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["0", "0", "0", "0"]),
                             ("01", ["1", "1", "0", "0"]),
                             ("11", ["1", "1", "0", "0"]),
                             ("10", ["0", "0", "0", "0"])],
                            corner="AB\\CD", groups=[[0, 0, 0, 0], [1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 0, 0]])),
                ("formula", "عدد الحروف = 4 − لوغاريتم حجم المجموعة للأساس 2"),
                ("table", {"head": ["حجم المجموعة", "المتغيرات المحذوفة", "عدد الحروف"], "rows": [
                    ["<span class='mono'>1</span>", "لا شيء", "<span class='mono'>4</span>"],
                    ["<span class='mono'>2</span>", "متغير واحد", "<span class='mono'>3</span>"],
                    ["<span class='mono'>4</span>", "متغيران", "<span class='mono'>2</span>"],
                    ["<span class='mono'>8</span>", "ثلاثة متغيرات", "<span class='mono'>1</span>"],
                    ["<span class='mono'>16</span>", "كل المتغيرات", "<span class='mono'>0</span>"]],
                    "cls": "compact", "widths": ["30%", "44%", "26%"]}),
                ("example", {"title": "قراءة دائرة في خريطة رباعية", "en": "Rows 01 & 11, columns 00 & 01", "steps": [
                    "الدائرة تضم الصفين <span class='mono'>01</span> و<span class='mono'>11</span>: فيهما <span class='mono'>B=1</span> ثابت و<span class='mono'>A</span> يتغير.",
                    "وتضم العمودين <span class='mono'>00</span> و<span class='mono'>01</span>: فيهما <span class='mono'>C=0</span> ثابت و<span class='mono'>D</span> يتغير.",
                    "إذن المتغيران <span class='mono'>A</span> و<span class='mono'>D</span> يُحذفان.",
                    "الحد الناتج حرفان: <span class='mono'>BC'</span> — يغطي أربع خانات.",
                ], "answer": "<span class='mono'>BC'</span>"}),
                ("drill", {"title": "تدريب سريع — خريطة 4 متغيرات", "items": [
                    ("عدد الخانات", "<span class='mono'>16</span>"),
                    ("دائرة 4 خانات ⇒ حروف", "<span class='mono'>2</span>"),
                    ("دائرة 8 خانات ⇒ حروف", "<span class='mono'>1</span>"),
                    ("هل تتغير القواعد عن 3 متغيرات؟", "لا")]}),
            ],
            "traps": [
                "رسم الخريطة بترتيب <span class='mono'>00,01,10,11</span> للأعمدة أو الصفوف.",
                "ظن أن دائرة 4 خانات في 4 متغيرات تعطي حرفاً واحداً (الصحيح حرفان).",
                "خلط صفوف <span class='mono'>AB</span> مع أعمدة <span class='mono'>CD</span> عند قراءة الثوابت.",
            ],
            "memory": [
                "خريطة 4 متغيرات = <span class='mono'>4×4 = 16</span> خانة.",
                "<span class='mono'>1→4 · 2→3 · 4→2 · 8→1</span> حروف.",
                "نفس قواعد خريطة الثلاثة متغيرات.",
            ],
        },
        {
            "title_ar": "مثال التصميم — أقل من LT",
            "title_en": "Design Example — LT (A&lt;B) · slide 4",
            "blocks": [
                ("p", "نقارن العددين الثنائيين <span class='mono'>AB</span> و<span class='mono'>CD</span> (كل منهما بتان). المخرج <span class='mono'>LT</span> يساوي 1 عندما يكون <span class='mono'>AB &lt; CD</span>. الآحاد عند <span class='mono'>m1, m2, m3, m6, m7, m11</span>."),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["0", "1", "1", "1"]),
                             ("01", ["0", "0", "1", "1"]),
                             ("11", ["0", "0", "0", "0"]),
                             ("10", ["0", "0", "1", "0"])],
                            corner="AB\\CD", groups=[[0, 1, 1, 2], [0, 0, 2, 2], [0, 0, 0, 0], [0, 0, 3, 0]])),
                ("example", {"title": "تجميع خريطة LT", "en": "Three prime implicants", "steps": [
                    "الدائرة 1: الصف <span class='mono'>A=0, B=0</span> مع العمودين <span class='mono'>01</span> و<span class='mono'>11</span> ⇒ <span class='mono'>A'B'D</span> (يغطي <span class='mono'>m1,m3</span>).",
                    "الدائرة 2: الصفان <span class='mono'>A=0</span> مع العمودين <span class='mono'>11</span> و<span class='mono'>10</span> ⇒ <span class='mono'>A'C</span> (يغطي <span class='mono'>m2,m3,m6,m7</span>).",
                    "الدائرة 3: الصفان <span class='mono'>B=0</span> مع العمود <span class='mono'>11</span> ⇒ <span class='mono'>B'CD</span> (يغطي <span class='mono'>m3,m11</span>).",
                    "كل الآحاد الستة مغطاة؛ لا حاجة إلى دائرة رابعة.",
                ], "answer": "<span class='mono'>LT = A'B'D + A'C + B'CD</span>"}),
                ("formula", "LT = A'B'D + A'C + B'CD"),
                ("table", {"head": ["AB", "CD", "المقارنة", "LT"], "rows": [
                    ["<span class='mono'>00</span>", "<span class='mono'>01,10,11</span>", "أصغر", "<span class='mono'>1</span>"],
                    ["<span class='mono'>01</span>", "<span class='mono'>10,11</span>", "أصغر", "<span class='mono'>1</span>"],
                    ["<span class='mono'>10</span>", "<span class='mono'>11</span>", "أصغر", "<span class='mono'>1</span>"],
                    ["باقي الحالات", "—", "ليست أصغر", "<span class='mono'>0</span>"]],
                    "cls": "compact", "widths": ["20%", "28%", "28%", "24%"]}),
                ("note", "sky", "<b>ملاحظة تصميمية:</b> الدائرة <span class='mono'>A'C</span> تغطي أربع خانات، لذا أعطت حداً بحرفين فقط؛ هذا هو أثر تكبير المجموعة في تقليل الحروف.", "توفير الحدود"),
                ("note", "amber", "<b>تحقق سريع:</b> عند <span class='mono'>AB=10</span> و<span class='mono'>CD=11</span> يتحقق <span class='mono'>LT</span>؛ خذ الخانة <span class='mono'>m11</span> وابحث عن الدائرة <span class='mono'>B'CD</span> التي تغطيها.", "تحقق عددي"),
                ("drill", {"title": "تدريب سريع — LT", "items": [
                    ("مواقع آحاد LT", "<span class='mono'>1,2,3,6,7,11</span>"),
                    ("الدائرة الرباعية في LT", "<span class='mono'>A'C</span>"),
                    ("عدد حدود LT", "<span class='mono'>3</span>"),
                    ("هل LT=1 عند AB=10, CD=11؟", "نعم")]}),
            ],
            "traps": [
                "اعتبار <span class='mono'>AB</span> و<span class='mono'>CD</span> رقمين منفصلين دون مقارنة قيمتهما.",
                "كتابة <span class='mono'>A'C</span> بدل <span class='mono'>A'C'</span> للدائرة الرباعية.",
                "نسيان الحد <span class='mono'>B'CD</span> الذي يغطي <span class='mono'>m11</span>.",
            ],
            "memory": [
                "<span class='mono'>LT = A'B'D + A'C + B'CD</span>.",
                "آحاد LT: <span class='mono'>1,2,3,6,7,11</span>.",
                "المقارنة تتم بين قيمتي <span class='mono'>AB</span> و<span class='mono'>CD</span>.",
            ],
        },
        {
            "title_ar": "مثال التصميم — المساواة EQ",
            "title_en": "Design Example — Equality · slide 4",
            "blocks": [
                ("p", "المخرج <span class='mono'>EQ</span> يساوي 1 إذا كان <span class='mono'>AB = CD</span>. في هذه الحالة تتطابق الأرقام: <span class='mono'>00=00</span> أو <span class='mono'>01=01</span> أو <span class='mono'>10=10</span> أو <span class='mono'>11=11</span>، أي عند <span class='mono'>m0, m5, m10, m15</span> فقط."),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["1", "0", "0", "0"]),
                             ("01", ["0", "1", "0", "0"]),
                             ("11", ["0", "0", "1", "0"]),
                             ("10", ["0", "0", "0", "1"])],
                            corner="AB\\CD")),
                ("example", {"title": "قراءة الآحاد الأربعة", "en": "Four isolated minterms", "steps": [
                    "الخانة <span class='mono'>m0</span> عند <span class='mono'>AB=00, CD=00</span> ⇒ <span class='mono'>A'B'C'D'</span>.",
                    "الخانة <span class='mono'>m5</span> عند <span class='mono'>AB=01, CD=01</span> ⇒ <span class='mono'>A'BC'D</span>.",
                    "الخانة <span class='mono'>m10</span> عند <span class='mono'>AB=10, CD=10</span> ⇒ <span class='mono'>AB'CD'</span>.",
                    "الخانة <span class='mono'>m15</span> عند <span class='mono'>AB=11, CD=11</span> ⇒ <span class='mono'>ABCD</span>.",
                    "الآحاد على القطر ولا تتجاور ⇒ لا يوجد أي تصغير.",
                ], "answer": "<span class='mono'>EQ = A'B'C'D' + A'BC'D + ABCD + AB'CD'</span>"}),
                ("formula", "EQ = A'B'C'D' + A'BC'D + ABCD + AB'CD'"),
                ("table", {"head": ["الحالة", "AB", "CD", "الحد"], "rows": [
                    ["0", "<span class='mono'>00</span>", "<span class='mono'>00</span>", "<span class='mono'>A'B'C'D'</span>"],
                    ["1", "<span class='mono'>01</span>", "<span class='mono'>01</span>", "<span class='mono'>A'BC'D</span>"],
                    ["2", "<span class='mono'>10</span>", "<span class='mono'>10</span>", "<span class='mono'>AB'CD'</span>"],
                    ["3", "<span class='mono'>11</span>", "<span class='mono'>11</span>", "<span class='mono'>ABCD</span>"]],
                    "cls": "compact", "widths": ["14%", "22%", "22%", "42%"]}),
                ("note", "amber", "<b>مقارنة مع <span class='mono'>S</span> في الجامع:</b> كلتاهما حالة «لا تصغير ممكن». ليس العيب في الخريطة، بل في طبيعة الدالة نفسها.", "لا تصغير"),
                ("note", "green", "<b>تطبيق عملي:</b> دوائر المساواة مفيدة في المقارنة بين سجلين <span class='en'>registers</span>؛ حيث يقارن كل بت زوجاً، ثم تجمع النتائج. هنا قارنا زوجاً واحداً فقط.", "تطبيق"),
                ("drill", {"title": "تدريب سريع — EQ", "items": [
                    ("مواقع آحاد EQ", "<span class='mono'>0,5,10,15</span>"),
                    ("هل الآحاد متجاورة؟", "لا"),
                    ("عدد حدود EQ", "<span class='mono'>4</span>"),
                    ("ما الحد عند m15؟", "<span class='mono'>ABCD</span>")]}),
            ],
            "traps": [
                "إضافة آحاد عند <span class='mono'>m1</span> أو <span class='mono'>m4</span> ظناً أنهما متساويان.",
                "محاولة تجميع <span class='mono'>m0</span> مع <span class='mono'>m5</span> رغم اختلافهما في بتين.",
                "كتابة <span class='mono'>ABCD</span> بدل <span class='mono'>ABCD'</span> للخانة <span class='mono'>m15</span>.",
            ],
            "memory": [
                "<span class='mono'>EQ = Σm(0,5,10,15)</span>.",
                "أربعة حدود من أربعة حروف — بلا تصغير.",
                "المساواة تعني تطابق البتات واحداً بواحد.",
            ],
        },
        {
            "title_ar": "مثال التصميم — أكبر من GT",
            "title_en": "Design Example — Greater Than · slide 4",
            "blocks": [
                ("p", "المخرج <span class='mono'>GT</span> يساوي 1 عندما <span class='mono'>AB &gt; CD</span>. الآحاد عند <span class='mono'>m4, m8, m9, m12, m13, m14</span>. لاحظ أنها «معكوسة» مواقع آحاد <span class='mono'>LT</span> حول القطر، وهو تذكير بصري بأن المقارنة تعتمد على قيمة العددين لا على موضع الخانة وحده."),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["0", "0", "0", "0"]),
                             ("01", ["1", "0", "0", "0"]),
                             ("11", ["1", "1", "0", "1"]),
                             ("10", ["1", "1", "0", "0"])],
                            corner="AB\\CD", groups=[[0, 0, 0, 0], [1, 0, 0, 0], [3, 3, 0, 1], [3, 3, 0, 0]])),
                ("example", {"title": "تجميع خريطة GT", "en": "Three terms", "steps": [
                    "الدائرة 1: الصفان <span class='mono'>B=1</span> مع العمود <span class='mono'>00</span> ⇒ <span class='mono'>BC'D'</span> (يغطي <span class='mono'>m4,m12</span>).",
                    "الدائرة 2: الصفان <span class='mono'>A=1</span> مع العمودين <span class='mono'>00,01</span> ⇒ <span class='mono'>AC'</span> (يغطي <span class='mono'>m8,m9,m12,m13</span>).",
                    "الدائرة 3: الصف <span class='mono'>A=1,B=1</span> مع العمودين <span class='mono'>00,10</span> بالالتفاف ⇒ <span class='mono'>ABD'</span>.",
                    "الحدود الثلاثة تغطي الآحاد الستة كلها.",
                ], "answer": "<span class='mono'>GT = BC'D' + AC' + ABD'</span>"}),
                ("formula", "GT = BC'D' + AC' + ABD'"),
                ("table", {"head": ["AB", "CD التي تحقق GT", "عدد الحالات"], "rows": [
                    ["<span class='mono'>01</span>", "<span class='mono'>00</span>", "<span class='mono'>1</span>"],
                    ["<span class='mono'>10</span>", "<span class='mono'>00,01</span>", "<span class='mono'>2</span>"],
                    ["<span class='mono'>11</span>", "<span class='mono'>00,01,10</span>", "<span class='mono'>3</span>"]],
                    "cls": "compact", "widths": ["24%", "52%", "24%"]}),
                ("note", "green", "<b>علاقة مفيدة:</b> <span class='mono'>GT</span> و<span class='mono'>LT</span> متناظران؛ إذا بدّلت أدوار المتغيرين حصلت على الآخر. هذه طريقة تحقق سريعة من الخريطة.", "تناظر"),
                ("note", "amber", "<b>تمرين تحقق:</b> جرّب <span class='mono'>AB=11, CD=10</span>: الخانة <span class='mono'>m14</span> يجب أن تكون 1. وإذا جرّبت <span class='mono'>AB=01, CD=10</span> فالناتج 0 لأن <span class='mono'>01 &lt; 10</span>.", "تحقق من GT"),
                ("drill", {"title": "تدريب سريع — GT", "items": [
                    ("مواقع آحاد GT", "<span class='mono'>4,8,9,12,13,14</span>"),
                    ("الدائرة الرباعية", "<span class='mono'>AC'</span>"),
                    ("عدد حدود GT", "<span class='mono'>3</span>"),
                    ("هل GT=1 عند 11>10؟", "نعم")]}),
            ],
            "traps": [
                "خلط مواقع <span class='mono'>LT</span> و<span class='mono'>GT</span> عند نسخ الخريطة.",
                "كتابة <span class='mono'>AC</span> بدل <span class='mono'>AC'</span> للدائرة الرباعية.",
                "اعتبار <span class='mono'>m14</span> صفراً رغم أن <span class='mono'>11 &gt; 10</span>.",
            ],
            "memory": [
                "<span class='mono'>GT = BC'D' + AC' + ABD'</span>.",
                "آحاد GT: <span class='mono'>4,8,9,12,13,14</span>.",
                "LT وGT متناظران حول القطر.",
            ],
        },
        {
            "title_ar": "الخطوات العملية للتنفيذ",
            "title_en": "Physical Implementation — Table → Map → SOP → Gates · slide 5",
            "blocks": [
                ("p", "التصميم العملي أربع خطوات متتالية: جدول الحقيقة، ثم الخريطة، ثم أبسط صيغة <span class='en'>SOP</span>، وأخيراً التنفيذ بالبوابات. نطبّقها هنا على دالة المساواة <span class='mono'>EQ</span>."),
                ("ol", [
                    "اكتب جدول الحقيقة لكل تركيبات <span class='mono'>A,B,C,D</span> وحدد قيمة <span class='mono'>EQ</span>.",
                    "انقل قيم 1 إلى الخريطة؛ تظهر عند <span class='mono'>m0,m5,m10,m15</span>.",
                    "حاول التجميع؛ لا يوجد تجاور، فالصيغة تبقى أربعة حدود من أربعة حروف.",
                    "نفّذ كل حد ببوابة <span class='en'>AND</span> رباعية المداخل، ثم اجمع بالبوابة <span class='en'>OR</span>.",
                ]),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["1", "0", "0", "0"]),
                             ("01", ["0", "1", "0", "0"]),
                             ("11", ["0", "0", "1", "0"]),
                             ("10", ["0", "0", "0", "1"])],
                            corner="AB\\CD")),
                ("example", {"title": "من الصيغة إلى البوابات", "en": "EQ circuit", "steps": [
                    "الحد <span class='mono'>A'B'C'D'</span> ⇒ بوابة <span class='en'>AND</span> مدخلاتها <span class='mono'>A',B',C',D'</span>.",
                    "الحد <span class='mono'>A'BC'D</span> ⇒ بوابة ثانية، والحد <span class='mono'>AB'CD'</span> ⇒ ثالثة.",
                    "الحد <span class='mono'>ABCD</span> ⇒ بوابة رابعة كل مداخلها غير متمّمة.",
                    "مخارج البوابات الأربع تدخل بوابة <span class='en'>OR</span> واحدة ⇒ <span class='mono'>EQ</span>.",
                ], "answer": "4 بوابات <span class='en'>AND</span> رباعية + بوابة <span class='en'>OR</span>"}),
                ("formula", "EQ = A'B'C'D' + A'BC'D + ABCD + AB'CD'"),
                ("table", {"head": ["الخطوة", "الناتج", "أداة التنفيذ"], "rows": [
                    ["1", "جدول 16 صفاً", "ورقة / برنامج"],
                    ["2", "خريطة فيها 4 آحاد", "<span class='en'>K-map</span>"],
                    ["3", "4 حدود", "بوابات <span class='en'>AND</span>"],
                    ["4", "مخرج واحد", "بوابة <span class='en'>OR</span>"]],
                    "cls": "compact", "widths": ["14%", "44%", "42%"]}),
                ("note", "green", "<b>لماذا أربع بوابات؟</b> لأن الدالة <span class='mono'>EQ</span> ليس لها تصغير؛ عدد الحدود في الصيغة يساوي عدد بوابات <span class='en'>AND</span> قبل بوابة الجمع.", "ربط الصيغة بالدائرة"),
                ("drill", {"title": "تدريب سريع — خطوات التنفيذ", "items": [
                    ("الخطوة الأولى", "جدول الحقيقة"),
                    ("الخطوة الثالثة", "أبسط صيغة <span class='en'>SOP</span>"),
                    ("عدد بوابات <span class='en'>AND</span> لـ <span class='mono'>EQ</span>", "<span class='mono'>4</span>"),
                    ("ما يجمع الحدود؟", "بوابة <span class='en'>OR</span>")]}),
            ],
            "traps": [
                "القفز إلى البوابات قبل كتابة الصيغة المُصغّرة.",
                "نسيان متمّمات المتغيرات في بوابات <span class='en'>AND</span>.",
                "ظن أن السلايد يطلب دائرة <span class='en'>NAND</span> فقط؛ السلايد ذكر إمكانية <span class='en'>NAND/NOR</span> كخيار.",
            ],
            "memory": [
                "جدول → خريطة → <span class='en'>SOP</span> → بوابات.",
                "EQ: أربع بوابات <span class='en'>AND</span> ثم <span class='en'>OR</span>.",
                "التنفيذ يعكس الصيغة حداً بحد.",
            ],
        },
        {
            "title_ar": "مثال تصغير رباعي المتغيرات",
            "title_en": "Four-variable Reduction Example · slides 7–9, 13",
            "blocks": [
                ("p", "هذا مثال السلايد الذي يختبر تغطية كل الآحاد مع تقليل عدد المستطيلات. الخريطة فيها إحدى عشرة خانة <span class='mono'>1</span>، والصيغة المعطاة تضم ستة حدود؛ المهم أن يتحقق الطالب من أن كل حد يغطي آحاداً فعلية."),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["0", "0", "0", "1"]),
                             ("01", ["1", "1", "0", "1"]),
                             ("11", ["1", "1", "1", "1"]),
                             ("10", ["1", "0", "1", "1"])],
                            corner="AB\\CD", groups=[[0, 0, 0, 3], [1, 1, 0, 4], [1, 1, 2, 2], [1, 0, 2, 2]])),
                ("example", {"title": "التحقق من حدود الصيغة", "en": "Check every product term", "steps": [
                    "الصف <span class='mono'>AB=11</span> كامل ⇒ الحد <span class='mono'>AB</span> يغطي أربع خانات.",
                    "الصفان <span class='mono'>B=1</span> مع العمودين <span class='mono'>00,01</span> ⇒ <span class='mono'>BC'</span>.",
                    "الأعمدة <span class='mono'>10</span> حيث <span class='mono'>C=1,D=0</span> ⇒ <span class='mono'>CD'</span>.",
                    "الصف <span class='mono'>A=1</span> مع العمودين <span class='mono'>11,10</span> ⇒ <span class='mono'>AC</span>.",
                    "أما <span class='mono'>AD'</span> و<span class='mono'>BD'</span> فيغطيان خانات إضافية عند <span class='mono'>D=0</span>.",
                    "القاعدة الحاكمة: كل خانة 1 يجب أن تكون داخل مستطيل واحد على الأقل.",
                ], "answer": "<span class='mono'>F = AB + BC' + CD' + AC + AD' + BD'</span>"}),
                ("formula", "F = AB + BC' + CD' + AC + AD' + BD'"),
                ("table", {"head": ["الحد", "الخانات التي يغطيها", "الحروف"], "rows": [
                    ["<span class='mono'>AB</span>", "صف كامل", "<span class='mono'>2</span>"],
                    ["<span class='mono'>BC'</span>", "أربع خانات", "<span class='mono'>2</span>"],
                    ["<span class='mono'>CD'</span>", "عمود كامل", "<span class='mono'>2</span>"],
                    ["<span class='mono'>AC + AD' + BD'</span>", "خانات إضافية", "<span class='mono'>2</span> لكل حد"]],
                    "cls": "compact", "widths": ["32%", "46%", "22%"]}),
                ("note", "sky", "<b>تنفيذ بديل:</b> السلايد يذكر أن التصميم يمكن تنفيذه ببوابات <span class='en'>NAND</span> أو <span class='en'>NOR</span> أيضاً، بعد تحويل الصيغة إلى صيغة مناسبة.", "تنفيذ بديل"),
                ("drill", {"title": "تدريب سريع — مثال التصغير", "items": [
                    ("عدد الآحاد في الخريطة", "<span class='mono'>11</span>"),
                    ("الصف الكامل يعطي", "<span class='mono'>AB</span>"),
                    ("العمود <span class='mono'>10</span> يعطي", "<span class='mono'>CD'</span>"),
                    ("الشرط الأساسي", "تغطية كل 1")]}),
            ],
            "traps": [
                "الاكتفاء بتغطية معظم الآحاد وترك خانة بلا دائرة.",
                "ظن أن كل حد في الصيغة يجب أن يكون ضرورياً؛ بعضه بديل عن غيره.",
                "رسم مستطيل <span class='mono'>3×2</span> لتغطية ثلاث خانات.",
            ],
            "memory": [
                "<span class='mono'>AB + BC' + CD' + AC + AD' + BD'</span>.",
                "كل 1 داخل مستطيل قوة 2.",
                "NAND/NOR بدائل ممكنة للتنفيذ.",
            ],
        },
        {
            "title_ar": "المبسّطات الأولية والجوهرية",
            "title_en": "Prime & Essential Prime Implicants · slides 7–9, 13",
            "blocks": [
                ("p", "أي خانة <span class='mono'>1</span> أو مجموعة خانات تمثل حداً من حدود الدالة تُسمى مبسّطاً <span class='en'>implicant</span>. إذا كان المبسّط <b>أكبر ما يمكن</b> بحيث لا يمكن دمج معه متغير آخر فهو <b>أولي</b> <span class='en'>prime</span>. وإذا كان يغطي خانة لا يغطيها غيره فهو <b>جوهري</b> <span class='en'>essential</span>."),
                ("cols", [
                    [("note", "sky", "<b>مبسّط أولي:</b> مستطيل أقصى لا يمكن تكبيره. خانة مفردة تكون أولية إذا لم تكن لها جارة؛ وزوج متجاور يكون أولياً إن لم يكن داخل مجموعة أربع.", "أولي")],
                    [("note", "green", "<b>جوهري:</b> إذا كانت خانة 1 لا يغطيها إلا مبسّط واحد، فهذا المبسّط إلزامي في كل صيغة صغرى.", "جوهري")],
                ], "1fr 1fr"),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["1", "1", "0", "1"]),
                             ("01", ["0", "1", "1", "0"]),
                             ("11", ["0", "1", "1", "0"]),
                             ("10", ["0", "0", "0", "1"])],
                            corner="AB\\CD", groups=[[1, 1, 0, 2], [0, 3, 3, 0], [0, 3, 3, 0], [0, 0, 0, 2]])),
                ("example", {"title": "إيجاد المبسّطات الجوهرية", "en": "Three essentials", "steps": [
                    "المجموعة <span class='mono'>g1</span> تضم <span class='mono'>m0,m1</span> ⇒ <span class='mono'>A'B'C'</span>؛ الخانة <span class='mono'>m1</span> لا يغطيها غيرها فهي جوهرية.",
                    "المجموعة <span class='mono'>g2</span> تضم <span class='mono'>m2,m10</span> عبر الالتفاف ⇒ <span class='mono'>B'CD'</span>؛ الخانة <span class='mono'>m10</span> لا يغطيها غيرها فهي جوهرية.",
                    "المجموعة <span class='mono'>g3</span> هي مستطيل <span class='mono'>2×2</span> يضم <span class='mono'>m5,m7,m13,m15</span> ⇒ <span class='mono'>BD</span>؛ كل هذه الخانات تعتمد عليه فهي جوهرية.",
                    "المبسّط <span class='mono'>A'B'D'</span> (يغطي <span class='mono'>m0,m2</span>) أولي لكنه <b>ليس</b> جوهرياً لأن <span class='mono'>m0</span> و<span class='mono'>m2</span> مغطاتان أصلاً.",
                ], "answer": "<span class='mono'>F = A'B'C' + B'CD' + BD</span>"}),
                ("table", {"head": ["المبسّط", "أولي؟", "جوهري؟"], "rows": [
                    ["<span class='mono'>A'B'C'</span>", "نعم", "نعم — يغطي m1"],
                    ["<span class='mono'>B'CD'</span>", "نعم", "نعم — يغطي m10"],
                    ["<span class='mono'>BD</span>", "نعم", "نعم — يغطي أربع خانات"],
                    ["<span class='mono'>A'B'D'</span>", "نعم", "لا — تغطية بديلة"]],
                    "cls": "compact", "widths": ["36%", "22%", "42%"]}),
                ("note", "sky", "<b>اختبار سريع للجوهري:</b> أزل المبسّط المرشّح، ثم انظر: هل بقيت خانة 1 بلا غطاء؟ إن بقيت فهذا المبسّط جوهري. طبّق هذا على <span class='mono'>m1</span> و<span class='mono'>m10</span> في المثال.", "اختبار التفرد"),
                ("drill", {"title": "تدريب سريع — المبسّطات", "items": [
                    ("كل دائرة تمثل؟", "مبسّطاً"),
                    ("أكبر مبسّط يُسمى", "أولياً"),
                    ("الجوهري إلزامي؟", "نعم"),
                    ("عدد الجوهريات في المثال", "<span class='mono'>3</span>")]}),
            ],
            "traps": [
                "اعتبار كل مبسّط أولي جوهرياً.",
                "نسيان أن المستطيل <span class='mono'>2×2</span> مبسّط واحد بحرفين لا أربعة حدود.",
                "حذف مبسّط جوهري بدعوى وجود تغطية أخرى.",
            ],
            "memory": [
                "مبسّط ⊆ أولي ⊆ جوهري (بشرط التفرد).",
                "الجوهري يُؤخذ دائماً في الصيغة الصغرى.",
                "الأولي غير الجوهري يؤخذ عند الحاجة فقط.",
            ],
        },
        {
            "title_ar": "إجراء التغطية واختيار الحدود",
            "title_en": "Covering Procedure · slides 13–14",
            "blocks": [
                ("p", "الهدف مزدوج: تكبير كل مبسّط حتى يصبح أولياً لتقليل <b>حروف</b> الحد، ثم تغطية الخريطة بأقل عدد من المبسّطات لتقليل <b>عدد الحدود</b>. نبدأ دائماً بالمبسّطات الجوهرية."),
                ("ol", [
                    "ارسم كل المستطيلات القصوى التي تحتوي آحاداً فقط (المبسّطات الأولية).",
                    "حدّد المبسّطات الجوهرية: كل خانة 1 لها مبسّط وحيد يغطيها.",
                    "ضع كل الجوهريات في الصيغة، ثم احذف الخانات التي غطّتها.",
                    "غطّ الخانات المتبقية بأقل عدد من الأوليات غير الجوهرية.",
                ]),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["1", "1", "0", "1"]),
                             ("01", ["0", "1", "1", "0"]),
                             ("11", ["0", "1", "1", "0"]),
                             ("10", ["0", "0", "0", "1"])],
                            corner="AB\\CD", groups=[[1, 1, 0, 4], [0, 3, 3, 0], [0, 3, 3, 0], [0, 0, 0, 2]])),
                ("example", {"title": "اختيار التغطية النهائية", "en": "Essentials first", "steps": [
                    "الجوهريات: <span class='mono'>A'B'C'</span> و<span class='mono'>B'CD'</span> و<span class='mono'>BD</span> — تؤخذ مباشرة.",
                    "بعدها كل الآحاد مغطاة، فلا حاجة إلى <span class='mono'>A'B'D'</span>.",
                    "لو أخذنا <span class='mono'>A'B'D'</span> بدل اثنين منهما لاحتجنا حدّين إضافيين لتغطية <span class='mono'>m1</span> و<span class='mono'>m10</span>.",
                    "الصيغة النهائية ثلاثة حدود فقط.",
                ], "answer": "<span class='mono'>F = A'B'C' + B'CD' + BD</span>"}),
                ("table", {"head": ["المرحلة", "العملية", "النتيجة"], "rows": [
                    ["1", "رسم كل المستطيلات القصوى", "4 مبسّطات أولية"],
                    ["2", "فحص التفرد", "3 جوهريات"],
                    ["3", "إضافة غير الجوهري", "غير مطلوب هنا"],
                    ["4", "الصيغة", "3 حدود"]],
                    "cls": "compact", "widths": ["14%", "52%", "34%"]}),
                ("note", "amber", "<b>قاعدة ذهبية:</b> تكبير المجموعة يقلل الحروف، وتقليل عدد المجموعات يقلل الحدود. التصغير الجيد يحقق الاثنين معاً دون إخلال بتغطية أي 1.", "الهدف المزدوج"),
                ("drill", {"title": "تدريب سريع — التغطية", "items": [
                    ("ما يُؤخذ أولاً؟", "المبسّطات الجوهرية"),
                    ("متى نضيف غير الجوهري؟", "عند بقاء خانة غير مغطاة"),
                    ("عدد حدود المثال", "<span class='mono'>3</span>"),
                    ("هل A'B'D' مطلوب؟", "لا")]}),
            ],
            "traps": [
                "أخذ كل الأوليات في الصيغة دون تمييز.",
                "تجاهل مبسّط جوهري واستخدام بديل غير كامل.",
                "تكرار إضافة غير الجوهري بعد تغطية كل الخانات.",
            ],
            "memory": [
                "أولي = أكبر مستطيل؛ جوهري = يغطي خانة وحده.",
                "الجوهريات أولاً ثم الباقي.",
                "الهدف: حروف أقل وحدود أقل.",
            ],
        },
        {
            "title_ar": "أمثلة السلايدات 10–12 و21 — تغطيات إضافية",
            "title_en": "Extra Worked Maps — slides 10–12, 21",
            "blocks": [
                ("p", "نكمل هنا أمثلة السلايدات التي تُدرَّب على قراءة الخريطة واختيار المبسّطات الجوهرية، مع الانتباه إلى ترقيم الخانات في كل مثال."),
                ("example", {"title": "السلايد 10 — <span class='mono'>F=Σ(0,2,3,5,7,8,9,10,11,13,15)</span>", "en": "Eleven minterms", "steps": [
                    "نضع آحاداً في الخانات المذكورة ونبحث عن أكبر المستطيلات.",
                    "المبسّطات الجوهرية: <span class='mono'>BD</span> و<span class='mono'>B'D'</span> — كل منهما يغطي خانة لا يغطيها غيره.",
                    "صيغة أولى: <span class='mono'>F=BD+B'D'+CD+AD</span>.",
                    "صيغة مكافئة: <span class='mono'>F=BD+B'D'+B'C+AD=BD+B'D'+B'C+AB'</span>.",
                ], "answer": "<span class='mono'>F=BD+B'D'+B'C+AD</span> — الجوهريات BD وB'D'"}),
                ("example", {"title": "السلايد 11 — زاوية <span class='mono'>CD\\AB</span>", "en": "Corner convention", "steps": [
                    "الصفوف <span class='mono'>CD</span> والأعمدة <span class='mono'>AB</span> بترتيب غراي.",
                    "المبسّطات الأولية: <span class='mono'>B'D · A'CD · BC' · ABC · ABD</span>.",
                    "الجوهريات: <span class='mono'>B'D</span> و<span class='mono'>A'CD</span> و<span class='mono'>BC'</span>.",
                    "الصيغة النهائية: <span class='mono'>F=B'D+A'CD+BC'+ABC</span>.",
                ], "answer": "<span class='mono'>F=B'D+A'CD+BC'+ABC</span>"}),
                ("example", {"title": "السلايد 12 — خريطة <span class='mono'>D1:0</span> و<span class='mono'>D3:2</span>", "en": "Different row/column labels", "steps": [
                    "الصفوف تحمل <span class='mono'>D1</span> (ثابت 0) والأعمدة <span class='mono'>D3</span> (ثابت 2).",
                    "نقرأ الحدود مباشرة من ثوابت الصف والعمود بعد حذف المتغيرات المتغيرة.",
                    "الناتج: <span class='mono'>S_a = D̄₃D₁ + D̄₃D₂D̄₀ + D₃D̄₂D̄₁ + D₃D̄₂D̄₀</span>.",
                ], "answer": "<span class='mono'>S_a = D̄₃D₁ + D̄₃D₂D̄₀ + D₃D̄₂D̄₁ + D₃D̄₂D̄₀</span>"}),
                ("example", {"title": "السلايد 21 — مثالا <span class='mono'>S_a</span> و<span class='mono'>S_b</span>", "en": "Two outputs from one map", "steps": [
                    "نفس ترقيم الصفوف <span class='mono'>D1:0</span> والأعمدة <span class='mono'>D3:2</span>.",
                    "المخرج الأول: <span class='mono'>S_a = D₃ + D₂D₀ + D̄₂D̄₀ + D₁</span>.",
                    "المخرج الثاني: <span class='mono'>S_b = D̄₂ + D₁D₀ + D̄₁D̄₀</span>.",
                    "التحقق: كل حد يغطي مجموعة خانات متجاورة بقوة 2.",
                ], "answer": "<span class='mono'>S_a=D₃+D₂D₀+D̄₂D̄₀+D₁ · S_b=D̄₂+D₁D₀+D̄₁D̄₀</span>"}),
                ("drill", {"title": "تدريب سريع — أمثلة إضافية", "items": [
                    ("الجوهريات في مثال السلايد 10", "<span class='mono'>BD · B'D'</span>"),
                    ("صيغة السلايد 11", "<span class='mono'>B'D+A'CD+BC'+ABC</span>"),
                    ("المخرج S في السلايد 14", "<span class='mono'>Σm(1,2,4,7)</span>"),
                    ("المخرج C في السلايد 14", "<span class='mono'>Σm(3,5,6,7)</span>")]}),
            ],
            "traps": [
                "خلط ترتيب <span class='mono'>ABCD</span> مع ترتيب <span class='mono'>CDAB</span> أو <span class='mono'>D3D2D1D0</span> داخل المثال نفسه.",
                "اعتبار كل مبسّط أولي جوهرياً دون فحص الخانة وحيدة التغطية.",
            ],
            "memory": [
                "الجوهريات تؤخذ قبل غير الجوهريات.",
                "ترتيب الترقيم يُكتب فوق الخريطة قبل قراءة أي حد.",
            ],
        },
        {
            "title_ar": "الحالات غير المحددة X",
            "title_en": "Don't-care Conditions · slides 15–19",
            "blocks": [
                ("p", "بعض تركيبات المتغيرات لا تحدث عملياً، أو لا يهمّ أن يكون المخرج فيها 0 أو 1. نضع فيها العلامة <span class='mono'>X</span> بدل 0 أو 1، ونسميها حالة غير محددة <span class='en'>don't care</span>. يجوز اعتبار <span class='mono'>X</span> واحداً إذا كان في مصلحة التصغير، وصفراً إذا تُرِك خارج الدائرة."),
                ("cols", [
                    [("note", "sky", "<b>متى تظهر X؟</b><ul class='clean'><li>تركيب مستحيل عملياً.</li><li>قيمة المخرج غير مهمة عنده.</li></ul>", "السبب")],
                    [("note", "green", "<b>قاعدة الاستخدام:</b> داخلة في دائرة ⇒ تُعامل كـ 1؛ خارج الدائرة ⇒ تُعامل كـ 0. لا إلزام بتغطيتها كلها.", "القاعدة")],
                ], "1fr 1fr"),
                ("html", km(["00", "01", "11", "10"],
                            [("00", ["0", "1", "0", "0"]),
                             ("01", ["X", "X", "X", "1"]),
                             ("11", ["1", "1", "1", "X"]),
                             ("10", ["X", "0", "1", "1"])],
                            corner="AB\\CD", groups=[[0, 3, 0, 0], [1, 1, 1, 2], [1, 1, 1, 2], [0, 0, 2, 2]])),
                ("example", {"title": "تصغير دالة فيها X", "en": "Use X to enlarge", "steps": [
                    "الصفان <span class='mono'>AB=01</span> و<span class='mono'>11</span> مملوآن بآحاد أو X ⇒ مستطيل <span class='mono'>2×4</span> يعطي <span class='mono'>B</span>.",
                    "الصفان <span class='mono'>A=1</span> مع العمودين <span class='mono'>11,10</span> يعطيان <span class='mono'>AC</span>، ويستفيدان من X في الزاوية.",
                    "الخانة <span class='mono'>m1</span> تُغطى بمستطيل صغير مع X المجاور ⇒ <span class='mono'>A'C'D</span>.",
                    "النتيجة ثلاثة حدود؛ بعض X بقي خارج الدوائر وهذا مقبول.",
                ], "answer": "<span class='mono'>F = A'C'D + B + AC</span>"}),
                ("formula", "F = A'C'D + B + AC"),
                ("note", "amber", "<b>تنبيه:</b> لا تكتب حداً يغطي X فقط دون أن يغطي أي 1 حقيقي؛ مثل هذا الحد يزيد الدائرة بلا فائدة.", "حد بلا فائدة"),
                ("note", "sky", "<b>مثال توضيحي:</b> في الخريطة المعروضة، أدخلنا <span class='mono'>X</span> عند طرفي الصف الأوسط لتحويل الدائرة من خانتين إلى أربع؛ هذا هو الاستخدام الصحيح للحالات غير المحددة.", "تكبير مفيد"),
                ("drill", {"title": "تدريب سريع — X", "items": [
                    ("ماذا تعني X؟", "قيمة غير مهمة"),
                    ("داخل الدائرة تُعامل كـ", "1"),
                    ("يجب تغطية كل X؟", "لا"),
                    ("هل تقلل X عدد الحدود؟", "نعم غالباً")]}),
            ],
            "traps": [
                "اعتبار X إلزامياً في الدالة كأنه 1 دائماً.",
                "كتابة حد يغطي X وحده دون أي 1.",
                "تجاهل X الذي يسمح بتحويل مستطيل 2 خانات إلى 4 خانات.",
            ],
            "memory": [
                "X = لا يهمّ قيمتها.",
                "داخل الدائرة 1، خارجها 0.",
                "X أداة لتكبير المجموعات.",
            ],
        },
        {
            "title_ar": "تصغير f مع وبدون حالات X",
            "title_en": "Main Example — With and Without Don't Cares · slides 17, 20",
            "blocks": [
                ("p", "المثال الأساسي: <span class='mono'>f(A,B,C,D) = Σm(4,5,6,12,13) + d(3,7,9)</span>. الخريطة هنا مرسومة بصفوف <span class='mono'>CD</span> وأعمدة <span class='mono'>AB</span> كما في السلايد، أي أن ترقيم الخانات هو <span class='mono'>m = 8C + 4D + 2A + B</span> و<span class='mono'>C</span> هو البت الأعلى — وليس الترتيب <span class='mono'>ABCD</span> المستخدم في صفحات المقارنة. الآحاد عند <span class='mono'>m4,m5,m6,m12,m13</span> وغير المحددات عند <span class='mono'>m3,m7,m9</span>."),
                ("html", '<div style="display:flex;gap:2mm;justify-content:space-around">'
                 '<div><div style="font-size:7pt;font-weight:800;text-align:center">بدون X</div>'
                 + km(["00", "01", "11", "10"],
                      [("00", ["0", "0", "X", "0"]), ("01", ["1", "1", "X", "1"]),
                       ("11", ["1", "1", "0", "0"]), ("10", ["0", "X", "0", "0"])],
                      corner="CD\\AB", groups=[[0, 0, 0, 0], [1, 1, 0, 3], [1, 1, 0, 0], [0, 0, 0, 0]]) + '</div>'
                 '<div><div style="font-size:7pt;font-weight:800;text-align:center">مع X</div>'
                 + km(["00", "01", "11", "10"],
                      [("00", ["0", "0", "X", "0"]), ("01", ["1", "1", "X", "1"]),
                       ("11", ["1", "1", "0", "0"]), ("10", ["0", "X", "0", "0"])],
                      corner="CD\\AB", groups=[[0, 0, 0, 0], [2, 2, 2, 2], [2, 2, 0, 0], [0, 0, 0, 0]]) + '</div></div>'),
                ("example", {"title": "الخطوات الكاملة قبل وبعد استخدام X", "en": "A'D + B'C'D → A'D + C'D", "steps": [
                    "بدون X: نأخذ المستطيل <span class='mono'>2×2</span> عند <span class='mono'>D=1, A=0</span> ⇒ <span class='mono'>A'D</span>، ويغطي أربعة آحاد.",
                    "يبقى <span class='mono'>m6</span>؛ نضمه مع الخانة <span class='mono'>A=0</span> في نفس الصف ⇒ <span class='mono'>B'C'D</span>. النتيجة <span class='mono'>A'D + B'C'D</span>.",
                    "مع X: نستخدم <span class='mono'>X</span> عند <span class='mono'>m7</span> لتصبح الخانات الأربع في الصف <span class='mono'>C=0, D=1</span> مستطيلاً كاملاً ⇒ <span class='mono'>C'D</span>.",
                    "الخانة <span class='mono'>X</span> عند <span class='mono'>m9</span> تُترك خارج الدائرة، أي تُعامل كصفر.",
                    "النتيجة النهائية حدان فقط: <span class='mono'>A'D + C'D</span> — اختفى المتغير <span class='mono'>B</span>.",
                ], "answer": "بدون X: <span class='mono'>A'D + B'C'D</span> · مع X: <span class='mono'>A'D + C'D</span>"}),
                ("formula", "f = A'D + B'C'D &nbsp;→&nbsp; f = A'D + C'D"),
                ("table", {"head": ["الحالة", "القيمة", "كيف عولجت؟"], "rows": [
                    ["<span class='mono'>m6</span>", "<span class='mono'>1</span>", "دخل الحدين البديلين"],
                    ["<span class='mono'>m7</span>", "<span class='mono'>X</span>", "استُخدم كـ 1 لتكوين <span class='mono'>C'D</span>"],
                    ["<span class='mono'>m9</span>", "<span class='mono'>X</span>", "تُرك كـ 0"],
                    ["<span class='mono'>m3</span>", "<span class='mono'>X</span>", "تُرك كـ 0"]],
                    "cls": "compact", "widths": ["20%", "20%", "60%"]}),
                ("note", "green", "<b>الدرس:</b> استخدام <span class='mono'>X</span> وفّر حرفاً واحداً في أحد الحدود؛ لم يتغير عدد الحدود لكن الدائرة أصغر.", "أثر التصغير"),
                ("drill", {"title": "تدريب سريع — المثال الأساسي", "items": [
                    ("f بدون X", "<span class='mono'>A'D + B'C'D</span>"),
                    ("f مع X", "<span class='mono'>A'D + C'D</span>"),
                    ("أي X استُخدم؟", "<span class='mono'>m7</span>"),
                    ("أي X ترك؟", "<span class='mono'>m3, m9</span>")]}),
            ],
            "traps": [
                "إدخال <span class='mono'>m9</span> في الدائرة حداً وإفساد التبسيط.",
                "كتابة <span class='mono'>A'D + B'C'D</span> كإجابة نهائية بعد استخدام X.",
                "ظن أن <span class='mono'>C'D</span> يغطي صفاً كاملاً دون X.",
            ],
            "memory": [
                "بدون X: <span class='mono'>A'D + B'C'D</span>.",
                "مع X: <span class='mono'>A'D + C'D</span>.",
                "X يُستخدم حيث يكبر المستطيل فقط.",
            ],
        },
        {
            "title_ar": "تغطيات بديلة وخلاصة المحاضرة",
            "title_en": "Alternative Covers & Lecture Summary · slides 19, 21–22",
            "blocks": [
                ("p", "عند وجود حالات <span class='mono'>X</span> قد توجد أكثر من تغطية صحيحة للدالة نفسها؛ كلها مقبولة إذا غطّت كل الآحاد ولم تضع حداً يخص X وحده. نختم بمقارنة تغطيتين وردتا في السلايد."),
                ("html", '<div style="display:flex;gap:2mm;justify-content:space-around">'
                 '<div><div style="font-size:7pt;font-weight:800;text-align:center">التغطية الأولى</div>'
                 + km(["00", "01", "11", "10"],
                      [("00", ["0", "1", "0", "0"]), ("01", ["X", "X", "X", "1"]),
                       ("11", ["1", "1", "1", "X"]), ("10", ["X", "0", "1", "1"])],
                      corner="AB\\CD", groups=[[0, 3, 0, 0], [1, 1, 1, 2], [1, 1, 1, 2], [0, 0, 2, 2]]) + '</div>'
                 '<div><div style="font-size:7pt;font-weight:800;text-align:center">التغطية البديلة</div>'
                 + km(["00", "01", "11", "10"],
                      [("00", ["0", "1", "0", "0"]), ("01", ["X", "X", "X", "1"]),
                       ("11", ["1", "1", "1", "X"]), ("10", ["X", "0", "1", "1"])],
                      corner="AB\\CD", groups=[[0, 1, 0, 0], [0, 0, 3, 2], [2, 2, 3, 2], [0, 0, 2, 2]]) + '</div></div>'),
                ("example", {"title": "تغطيتان صحيحتان", "en": "Both are valid", "steps": [
                    "الأولى: <span class='mono'>A'C'D</span> يغطي <span class='mono'>m1</span> مع X، و<span class='mono'>B</span> يغطي الصفين الأوسطين، و<span class='mono'>AC</span> يغطي الجزء السفلي ⇒ <span class='mono'>A'C'D + B + AC</span>.",
                    "الثانية: <span class='mono'>A'B'C'D</span> يغطي <span class='mono'>m1</span> وحده، و<span class='mono'>ABC'</span> يغطي جزءاً من الصف <span class='mono'>AB=11</span>.",
                    "ثم <span class='mono'>BC</span> يغطي العمودين <span class='mono'>11,10</span> في الصفين <span class='mono'>01,11</span>، و<span class='mono'>AC</span> كما هو.",
                    "الناتج <span class='mono'>A'B'C'D + ABC' + BC + AC</span>؛ أطول لكنه صحيح وظيفياً.",
                ], "answer": "كلتا الصيغتين تنفّذ الدالة نفسها؛ الأولى أقصر"}),
                ("formula", "A'C'D + B + AC &nbsp;≡&nbsp; A'B'C'D + ABC' + BC + AC"),
                ("table", {"head": ["البند", "التغطية الأولى", "التغطية البديلة"], "rows": [
                    ["عدد الحدود", "<span class='mono'>3</span>", "<span class='mono'>4</span>"],
                    ["أطول حد", "3 حروف", "4 حروف"],
                    ["تغطية كل 1", "نعم", "نعم"],
                    ["الحكم", "أفضل", "مقبول"]],
                    "cls": "compact", "widths": ["30%", "36%", "34%"]}),
                ("note", "sky", "<b>خلاصة المحاضرة:</b> الجبر والخرائط طريقتان للتصغير؛ الهدف دائماً تنفيذ أرخص للدالة. الخريطة تعطي صورة بصرية تساعد على اختيار أقل بوابات وأقل مداخل.", "الخلاصة"),
                ("note", "amber", "<b>قبل الاختبار:</b> اسأل دائماً: هل غطّيت كل 1؟ هل أخذت كل جوهري؟ هل استفدت من X دون إضافة حد زائد؟ الأسئلة الثلاثة تكفي لمراجعة أي خريطة.", "قائمة المراجعة"),
                ("drill", {"title": "تدريب سريع — الخلاصة", "items": [
                    ("هل توجد تغطيات متعددة؟", "نعم"),
                    ("أي تغطية نختار؟", "الأقل حدوداً وحروفاً"),
                    ("المبسّط الجوهري إلزامي؟", "نعم"),
                    ("هدف التصغير", "دائرة أقل تكلفة")]}),
            ],
            "traps": [
                "ظن أن التغطية البديلة خاطئة لمجرد أنها أطول.",
                "اعتبار كل تغطية تستخدم X مقبولة حتى لو تركت 1 غير مغطى.",
                "نسيان أن المقارنة النهائية تكون بعدد البوابات لا بعدد الأسطر.",
            ],
            "memory": [
                "تغطيات متعددة ⇒ اختر الأقل.",
                "الجوهريات إلزامية دائماً.",
                "الهدف: تنفيذ منخفض التكلفة." ,
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "عدد الخانات في خريطة كارنوف لدالة لها أربعة مدخلات هو:",
         "options": ["<span class='mono'>8</span>", "<span class='mono'>16</span>", "<span class='mono'>32</span>", "<span class='mono'>4</span>"], "answer": 1,
         "sol": "عدد الخانات = <span class='mono'>2⁴ = 16</span>؛ الصفوف <span class='mono'>AB</span> والأعمدة <span class='mono'>CD</span> وكلاهما بترتيب رمادي."},
        {"cat": "MCQ", "q": "المبسّط الجوهري <span class='en'>essential prime implicant</span> هو:",
         "options": ["أكبر مستطيل ممكن", "مبسّط يغطي خانة لا يغطيها غيره", "أصغر مبسّط في الخريطة", "مبسّط يحتوي على X"], "answer": 1,
         "sol": "الجوهري هو الأولي الذي يغطي خانة 1 وحيدة التغطية؛ لذلك يجب أن يظهر في كل صيغة صغرى."},
        {"cat": "MCQ", "q": "الصيغة الصحيحة لـ <span class='mono'>f = Σm(4,5,6,12,13) + d(3,7,9)</span> دون استخدام <span class='mono'>X</span> هي:",
         "options": ["<span class='mono'>A'D + B'C'D</span>", "<span class='mono'>A'D + C'D</span>", "<span class='mono'>AD + BC'D</span>", "<span class='mono'>A'C' + BD</span>"], "answer": 0,
         "sol": "بدون X نحتاج <span class='mono'>A'D</span> للأربع خانات و<span class='mono'>B'C'D</span> للخانة <span class='mono'>m6</span>."},
        {"cat": "MCQ", "q": "نفس الدالة بعد استخدام حالات <span class='mono'>X</span> تصبح:",
         "options": ["<span class='mono'>A'D + B'C'D</span>", "<span class='mono'>A'D + C'D</span>", "<span class='mono'>A'C + BD'</span>", "<span class='mono'>B + AC</span>"], "answer": 1,
         "sol": "باستخدام <span class='mono'>X</span> عند <span class='mono'>m7</span> يكبر المستطيل إلى <span class='mono'>C'D</span>، فتصبح <span class='mono'>A'D + C'D</span>."},

        {"cat": "TF", "q": "يجب دائماً اعتبار كل خانة <span class='mono'>X</span> يساوي 1 عند التصغير.",
         "answer": False,
         "sol": "خطأ. تُعامل X كـ 1 فقط إذا دخلت دائرة التجميع، وتُعامل كـ 0 إذا تُركت خارجها؛ لا إلزام بتغطية كل X."},
        {"cat": "TF", "q": "يجب أن تتضمن أبسط صيغة <span class='en'>SOP</span> كل المبسّطات الجوهرية.",
         "answer": True,
         "sol": "صح. الجوهري يغطي خانة لا يغطيها أي مبسّط آخر، فحذفه يفقد الدالة قيمة 1 عند تلك الخانة."},
        {"cat": "TF", "q": "قد يكون المبسّط الأولي غير جوهري.",
         "answer": True,
         "sol": "صح. في مثال التغطية كان <span class='mono'>A'B'D'</span> أولياً لكنه غير جوهري لأن خاناته مغطاة بمبسّطات أخرى."},
        {"cat": "TF", "q": "في مثال المقارنة، دالة <span class='mono'>EQ</span> تتحقق عند <span class='mono'>AB = CD</span> ولها أربعة حدود.",
         "answer": True,
         "sol": "صح. الآحاد عند <span class='mono'>0,5,10,15</span> وهي معزولة، لذلك أربعة حدود من أربعة حروف دون تصغير."},

        {"cat": "CALC", "q": "كم حرفاً في حد ناتج عن دائرة تضم 8 خانات في خريطة أربعة متغيرات؟", "answers": ["1", "حرف واحد"], "ph": "عدد الحروف",
         "sol": "القاعدة <span class='mono'>4 − log2(8) = 4 − 3 = 1</span>؛ يُحذف ثلاثة متغيرات ويبقى متغير واحد."},
        {"cat": "CALC", "q": "في مثال المبسّطات، كم مبسّطاً جوهرياً توجد؟", "answers": ["3", "ثلاثة"], "ph": "عدد الجوهريات",
         "sol": "الجوهريات: <span class='mono'>A'B'C'</span> و<span class='mono'>B'CD'</span> و<span class='mono'>BD</span>؛ أما <span class='mono'>A'B'D'</span> فأولي غير جوهري."},
        {"cat": "CALC", "q": "أكمل: في خريطة بصفوف <span class='mono'>CD</span> وأعمدة <span class='mono'>AB</span>، ما الحد الناتج عن الدمج بين الصفين <span class='mono'>01</span> و<span class='mono'>11</span> في العمودين <span class='mono'>AB=00</span> و<span class='mono'>01</span>؟", "answers": ["A'D"],
         "ph": "مثال: A'D",
         "sol": "الصفان لهما <span class='mono'>D=1</span> ويتغير <span class='mono'>C</span>، والعمودان لهما <span class='mono'>A=0</span> ويتغير <span class='mono'>B</span> ⇒ <span class='mono'>A'D</span>."},
        {"cat": "CALC", "q": "بعد استخدام <span class='mono'>X</span> عند <span class='mono'>m7</span>، اكتب الحدّين النهائيين للدالة f.", "answers": ["A'D+C'D", "A'D + C'D"], "ph": "A'D + ...",
         "sol": "يصبح الصف <span class='mono'>C=0,D=1</span> مستطيلاً كاملاً ⇒ <span class='mono'>C'D</span>، ومع <span class='mono'>A'D</span> الناتج <span class='mono'>A'D + C'D</span>."},

        {"cat": "ANALYSIS", "q": "لدالة <span class='mono'>LT</span> في مثال المقارنة: اكتب مواقع الآحاد والصيغة المُصغّرة.",
         "fields": [{"label": "مواقع الآحاد", "answers": ["1,2,3,6,7,11", "1236711"], "ph": "..."},
                    {"label": "الصيغة", "answers": ["A'B'D+A'C+B'CD"], "ph": "..."}],
         "sol": "الآحاد <span class='mono'>1,2,3,6,7,11</span>؛ التغطية تعطي <span class='mono'>A'B'D + A'C + B'CD</span>."},
        {"cat": "ANALYSIS", "q": "في مثال المبسّطات: اكتب عدد المبسّطات الأولية وعدد الجوهرية.",
         "fields": [{"label": "أولية", "answers": ["4", "أربعة"], "ph": "..."},
                    {"label": "جوهرية", "answers": ["3", "ثلاثة"], "ph": "..."}],
         "sol": "الأولية أربعة: <span class='mono'>A'B'C'</span> و<span class='mono'>B'CD'</span> و<span class='mono'>BD</span> و<span class='mono'>A'B'D'</span>؛ الجوهرية ثلاثة فقط."},
        {"cat": "ANALYSIS", "q": "قارن الصيغتين: <span class='mono'>A'C'D+B+AC</span> و<span class='mono'>A'B'C'D+ABC'+BC+AC</span>. أيهما أفضل ولماذا؟",
         "fields": [{"label": "الأفضل", "answers": ["الأولى", "first"], "ph": "..."},
                    {"label": "السبب", "answers": ["أقل حدود", "3 حدود"], "ph": "..."}],
         "sol": "الأولى ثلاثة حدود من حروف أقل؛ الثانية أربعة حدود. كلتاهما تنفّذ الدالة، لكن الأولى أرخص في البوابات."},

        {"cat": "DESIGN", "q": "اكتب الصيغة المُصغّرة لدالة المساواة <span class='mono'>EQ</span> من أربعة متغيرات.", "answers": ["A'B'C'D'+A'BC'D+ABCD+AB'CD'", "A'B'C'D'+A'BC'D+AB'CD'+ABCD"], "ph": "أربعة حدود",
         "sol": "الآحاد عند <span class='mono'>0,5,10,15</span> ولا تتجاور؛ لذا أربعة حدود من أربعة حروف."},
        {"cat": "DESIGN", "q": "صمّم أبسط صيغة لـ <span class='mono'>f = Σm(4,5,6,12,13) + d(3,7,9)</span> مستفيداً من حالات <span class='mono'>X</span>.", "answers": ["A'D+C'D"], "ph": "A'D + ...",
         "sol": "نستخدم <span class='mono'>X</span> عند <span class='mono'>m7</span> لتكوين <span class='mono'>C'D</span>، فتصبح <span class='mono'>A'D + C'D</span>."},
        {"cat": "DESIGN", "q": "اكتب خطوات أخذ المبسّطات الجوهرية في المثال ثم النتيجة النهائية.", "answers": ["A'B'C'+B'CD'+BD"], "ph": "ثلاثة حدود",
         "sol": "نرسم الأوليات، نحدد الجوهريات الثلاثة، ثم نجد أن تغطية الآحاد كاملة فلا نضيف <span class='mono'>A'B'D'</span>."},

        {"cat": "TRAP", "q": "طالب كتب <span class='mono'>f = A'D + B'C'D</span> كإجابة نهائية رغم وجود <span class='mono'>d(3,7,9)</span>. صحّح له.", "answers": ["A'D+C'D"], "ph": "الصيغة الصحيحة",
         "sol": "لم يستخدم <span class='mono'>X</span> عند <span class='mono'>m7</span>؛ باستخدامه يتحول الحد إلى <span class='mono'>C'D</span> والنتيجة <span class='mono'>A'D + C'D</span>."},
        {"cat": "TRAP", "q": "طالب قال: «كل مبسّط أولي يجب أن يظهر في الصيغة النهائية». صحّح له.", "answers": ["خطأ؛ الجوهري فقط إلزامي", "الجوهري إلزامي"], "ph": "التصحيح",
         "sol": "الصحيح: الجوهري إلزامي. الأولي غير الجوهري يُضاف فقط إذا بقيت خانات غير مغطاة؛ في المثال <span class='mono'>A'B'D'</span> لم يُستخدم."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["الحجم", "الحروف"], "rows": [
                    ["<span class='mono'>1</span>", "<span class='mono'>4</span>"], ["<span class='mono'>2</span>", "<span class='mono'>3</span>"],
                    ["<span class='mono'>4</span>", "<span class='mono'>2</span>"], ["<span class='mono'>8</span>", "<span class='mono'>1</span>"],
                    ["<span class='mono'>16</span>", "<span class='mono'>0</span>"]], "cls": "compact"})],
                [("table", {"head": ["الدالة", "الصيغة"], "rows": [
                    ["<span class='mono'>LT</span>", "<span class='mono'>A'B'D+A'C+B'CD</span>"],
                    ["<span class='mono'>EQ</span>", "<span class='mono'>A'B'C'D'+A'BC'D+ABCD+AB'CD'</span>"],
                    ["<span class='mono'>GT</span>", "<span class='mono'>BC'D'+AC'+ABD'</span>"],
                    ["f مع X", "<span class='mono'>A'D+C'D</span>"]], "cls": "compact"})],
            ], "1fr 1.3fr"),
            ("note", "green", "<b>التعريفات الثلاثة:</b> مبسّط = حد من حدود الدالة؛ أولي = أكبر مستطيل لا يُكبّر؛ جوهري = يغطي خانة وحده. الجوهريات تُؤخذ أولاً.", "تعريفات"),
            ("note", "red", "<b>أخطر الأخطاء:</b><ol class='clean'><li>ترتيب غير رمادي للصفوف أو الأعمدة.</li><li>جعل كل X يساوي 1 دائماً.</li><li>حذف مبسّط جوهري.</li><li>الكتابة بـ <span class='mono'>A'D+B'C'D</span> بعد استخدام X.</li></ol>", "أخطر الأخطاء"),
            ("note", "sky", "<b>طريقة التحقق:</b> بعد كل صيغة عوّض بأربع قيم اختبار، وتأكد أن كل خانة 1 مغطاة، وأن أي X داخل دائرة ساعد في تكبير مستطيل موجود فعلاً.", "حيلة التحقق"),
        ]
    },
    "lab": {
        "title": "🧪 معمل التجميع والمبسّطات — <span class='en'>Group Size & Prime Implicant Lab</span>",
        "note": "اختر عدد المتغيرات وحجم المجموعة والثوابت، وقرر وجود حالات X؛ يعرض المعمل عدد الحروف والحد الناتج وحكم الجوهري.",
        "controls": """<div class="lab-field"><label>عدد المتغيرات <span class='en'>Variables</span></label><select id="kmVars"><option value="2">2</option><option value="3">3</option><option value="4" selected>4</option></select></div>
<div class="lab-field"><label>حجم المجموعة <span class='en'>Group size</span></label><select id="kmSize"><option value="1">1</option><option value="2">2</option><option value="4" selected>4</option><option value="8">8</option><option value="16">16</option></select></div>
<div class="lab-field"><label>المتغيرات الثابتة <span class='en'>Fixed literals</span></label><input id="kmFixed" value="A" placeholder="مثال: A C'"></div>
<div class="lab-field"><label>حالات <span class='mono'>X</span> <span class='en'>Don't cares</span></label><select id="kmDC"><option value="0">لا توجد</option><option value="1">تساعد في التكبير</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, v=D.getElementById('kmVars'), s=D.getElementById('kmSize'),
        f=D.getElementById('kmFixed'), dc=D.getElementById('kmDC'), out=D.getElementById('labOut');
  function run(){
    const n=+v.value, size=+s.value, fixed=f.value.trim();
    const k=Math.log2(size), letters=Math.max(0,n-k);
    const names='ABCD'.slice(0,n).split('');
    let txt=' عدد المتغيرات = '+n+'   |   حجم المجموعة = '+size+'\n';
    txt+=' المجموعة = 2^'+k+'  ⇒  يُحذف '+k+' متغير من '+names.join('')+'\n';
    txt+=' عدد الحروف في الحد = '+n+' - '+k+' = '+letters+'\n\n';
    const parts=fixed.split(/\s+/).filter(Boolean);
    const term=parts.slice(0,letters).join('');
    txt+=' الثوابت المدخلة: '+(fixed||'—')+'\n';
    txt+=' الحد الناتج = '+(size===(1<<n)?'1':(term||'(أدخل الثوابت)'))+'\n';
    if(parts.length>letters) txt+=' تنبيه: ثوابت أكثر من عدد الحروف!\n';
    txt+='\n الحكم: '+(size===1
      ? 'مفردة — أولية فقط إن لم تكن لها جارة 1.'
      : (size<(1<<n)? 'مستطيل قوة 2؛ كبّره إلى أقصى حد ليصبح أولياً.':'الخريطة كلها ⇒ الدالة = 1.'))+'\n';
    if(dc.value==='1') txt+=' مع X: يمكن ضم خانات X لتكبير المجموعة وتقليل الحروف.\n';
    else txt+=' بدون X: لا تُضم خانات غير محددة.\n';
    txt+=' جوهري؟ '+(parts.length===letters && letters>0?'نعم إن كانت هناك خانة وحيدة التغطية.':'افحص تفرد التغطية أولاً.')+'\n';
    out.textContent=txt;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{
    v.value='4'; s.value='4'; f.value='A'; dc.value='0'; out.textContent='—';
  });
  run();
})();
""",
}
