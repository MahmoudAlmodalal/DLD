# -*- coding: utf-8 -*-
"""Lecture 05 — Boolean Algebra, Canonical Forms & Two-Level Circuits (slides 1–34)."""

LECTURE = {
    "num": 5,
    "title_ar": "الجبر المنطقي والدوال البوليانية",
    "title_en": "Boolean Algebra, Minterms, Maxterms & Two-Level Circuits",
    "slides": 34,
    "topics": ["Boolean Functions", "SOP", "Simplification", "Literals", "Minterms", "Maxterms", "Canonical Forms", "DeMorgan", "POS", "Two-Level Circuits"],
    "objectives": [
        "الانتقال بين المعادلة البوليانية والرموز الدائرية وجدول الحقيقة دون فقدان المعلومة.",
        "اشتقاق صيغة حاصل المجاميع <span class='en'>SOP</span> من صفوف جدول الحقيقة التي ناتجها 1.",
        "تبسيط التعابير بقواعد الجبر البولياني وحساب عدد الحدود والرموز <span class='en'>literals</span>.",
        "بناء المينترمات والماكسترمات وصيغ <span class='mono'>Σ</span> و<span class='mono'>Π</span> القياسية.",
        "أخذ مكمل الدالة بطريقة دي مورغان وتحويل <span class='en'>SOP</span> إلى <span class='en'>POS</span>.",
        "تمييز دائرتي <span class='en'>AND-OR</span> و<span class='en'>OR-AND</span> ذواتي المستويين وتكلفتهما.",
    ],
    "pages": [
        {
            "title_ar": "الدالة البوليانية وتمثيلاتها الثلاثة",
            "title_en": "Boolean Functions & Representation Conversion — slides 1–5",
            "blocks": [
                ("p", "يتعامل الجبر البولياني مع متغيرات ثنائية وعمليات منطقية، وناتج الدالة دائماً إما <span class='mono'>0</span> أو <span class='mono'>1</span>. لكل دالة ثلاث صور متكافئة: <b>معادلة</b> و<b>دائرة رمزية</b> و<b>جدول حقيقة</b>، ونحتاج أن ننتقل بينها بسرعة في الاختبار والتصميم."),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<rect x="28" y="42" width="150" height="52" rx="8" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="103" y="72" fill="#0B2545" font-size="12" font-weight="700" text-anchor="middle">Circuit</text>
<rect x="255" y="20" width="160" height="46" rx="8" fill="#E8F8EE" stroke="#19A93E"/>
<text x="335" y="48" fill="#14532D" font-size="12" font-weight="700" text-anchor="middle">Boolean Expression</text>
<text x="335" y="61" fill="#138530" font-size="9" text-anchor="middle">F = x(y+z')</text>
<rect x="482" y="42" width="150" height="52" rx="8" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="557" y="72" fill="#5B21B6" font-size="12" font-weight="700" text-anchor="middle">Truth Table</text>
<line x1="180" y1="52" x2="252" y2="42" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05a)"/>
<line x1="252" y1="65" x2="180" y2="78" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05a)"/>
<line x1="417" y1="42" x2="480" y2="52" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05a)"/>
<line x1="480" y1="78" x2="417" y2="65" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05a)"/>
<text x="330" y="122" fill="#475569" font-size="10" text-anchor="middle" font-family="Inter">Same function, three equivalent views — convert in both directions</text>
<text x="330" y="140" fill="#B45309" font-size="9" text-anchor="middle" font-family="Inter">Rule: the F column decides the product terms; the inputs decide their literals</text>
</svg>""", "مثلث التمثيلات الثلاثة للدالة"),
                ("table", {"head": ["x", "y", "z", "F", "سبب الناتج"], "rows": [
                    ["0", "0", "0", "0", "<span class='mono'>x=0</span> يلغي الحاصل"],
                    ["0", "0", "1", "0", "<span class='mono'>x=0</span> يلغي الحاصل"],
                    ["0", "1", "0", "0", "<span class='mono'>x=0</span> يلغي الحاصل"],
                    ["0", "1", "1", "0", "<span class='mono'>x=0</span> يلغي الحاصل"],
                    ["1", "0", "0", "1", "<span class='mono'>y+z'=1</span>"],
                    ["1", "0", "1", "0", "<span class='mono'>y+z'=0</span>"],
                    ["1", "1", "0", "1", "<span class='mono'>y+z'=1</span>"],
                    ["1", "1", "1", "1", "<span class='mono'>y+z'=1</span>"],
                ], "cls": "compact", "widths": ["10%", "10%", "10%", "10%", "60%"]}),
                ("example", {"title": "مثال السلايد 3 — احسب <span class='mono'>F=x(y+z')</span>", "en": "Evaluate", "steps": [
                    "الصف <span class='mono'>100</span>: <span class='mono'>x=1</span> و<span class='mono'>z'=1</span> ⇒ <span class='mono'>F=1·(0+1)=1</span>.",
                    "الصف <span class='mono'>101</span>: <span class='mono'>z'=0</span> و<span class='mono'>y=0</span> ⇒ <span class='mono'>F=1·(0+0)=0</span>.",
                    "الصف <span class='mono'>111</span>: <span class='mono'>y=1</span> ⇒ <span class='mono'>F=1·(1+0)=1</span>.",
                    "بقية الصفوف <span class='mono'>x=0</span> ⇒ <span class='mono'>F=0</span> مباشرة.",
                ], "answer": "عمود الناتج: <span class='mono'>0,0,0,0,1,0,1,1</span>"}),
                ("note", "sky", "<b>قاعدة الانتقال:</b> من الدائرة نقرأ المعادلة باتباع الأسلاك من الداخل إلى الخارج، ومن المعادلة نملأ الجدول صفاً صفاً، ومن الجدول نستخرج المعادلة من الصفوف التي ناتجها 1. الثلاثة تمثل <b>نفس الدالة</b> دائماً.", "Conversion direction"),
                ("drill", {"title": "تدريب سريع — Representations", "en": "Quick Drill — answers in green", "items": [
                    ("ناتج الدالة البوليانية؟", "<span class='mono'>0</span> أو <span class='mono'>1</span>"),
                    ("كم صورة للدالة في هذه المحاضرة؟", "3 صور"),
                    ("قيمة <span class='mono'>F=x(y+z')</span> عند <span class='mono'>100</span>؟", "<span class='mono'>1</span>"),
                    ("ماذا يقرأ عمود <span class='mono'>F</span> في الصف ذي الناتج 1؟", "حدث مطلوب للدالة")]}),
            ],
            "traps": [
                "حساب <span class='mono'>y+z'</span> قبل تحديد قيمة <span class='mono'>x</span> ثم نسيان ضربه في <span class='mono'>x</span>.",
                "ظن أن الصف <span class='mono'>101</span> يعطي 1 لأن <span class='mono'>x=1</span> وحده كافٍ.",
                "خلط ترتيب الصفوف في جدول الحقيقة، فينسب الناتج لقيمة إدخال خاطئة.",
            ],
            "memory": [
                "المعادلة ⇄ الدائرة ⇄ جدول الحقيقة — نفس الدالة.",
                "في <span class='mono'>F=x(y+z')</span> الشرط <span class='mono'>x=1</span> ضروري.",
                "عمود الناتج: <span class='mono'>00001011</span> (من الصف 0 إلى 7).",
            ],
        },
        {
            "title_ar": "من جدول الحقيقة إلى حاصل المجاميع",
            "title_en": "Truth Table to SOP Expression — slides 6–8",
            "blocks": [
                ("p", "القاعدة الذهبية: <b>كل صف ناتجه 1 يتحول إلى حد حاصل</b> <span class='en'>(product term)</span>، ثم نجمع هذه الحدود بـ <span class='mono'>OR</span>، فنحصل على صيغة حاصل المجاميع <span class='en'>SOP</span>. المتغير الذي قيمته 0 في ذلك الصف يُكتب مكمّلاً، والذي قيمته 1 يُكتب كما هو."),
                ("formula", "Row with F=1 ⇒ product term &nbsp;·&nbsp; F = OR of all such terms"),
                ("table", {"head": ["x", "y", "z", "G", "الحد الناتج"], "rows": [
                    ["0", "0", "0", "0", "—"], ["0", "0", "1", "0", "—"],
                    ["0", "1", "0", "0", "—"], ["0", "1", "1", "1", "<span class='mono'>x'yz</span>"],
                    ["1", "0", "0", "0", "—"], ["1", "0", "1", "0", "—"],
                    ["1", "1", "0", "1", "<span class='mono'>xyz'</span>"], ["1", "1", "1", "1", "<span class='mono'>xyz</span>"],
                ], "cls": "compact", "widths": ["10%", "10%", "10%", "10%", "60%"]}),
                ("example", {"title": "مثال السلايد 7 — اشتقاق <span class='mono'>G</span>", "en": "Derive SOP", "steps": [
                    "الصف <span class='mono'>011</span> ⇒ <span class='mono'>x=0,y=1,z=1</span> ⇒ الحد <span class='mono'>x'yz</span>.",
                    "الصف <span class='mono'>110</span> ⇒ <span class='mono'>x=1,y=1,z=0</span> ⇒ الحد <span class='mono'>xyz'</span>.",
                    "الصف <span class='mono'>111</span> ⇒ <span class='mono'>x=1,y=1,z=1</span> ⇒ الحد <span class='mono'>xyz</span>.",
                    "نجمع الحدود: <span class='mono'>G=xyz+xyz'+x'yz</span>.",
                ], "answer": "<span class='mono'>G=xyz+xyz'+x'yz</span> — ثلاثة حدود بعدد الآحاد في عمود <span class='mono'>G</span>"}),
                ("svg", """<svg viewBox="0 0 660 214" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05b" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="16" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Three product terms feed one OR gate (level 1 AND → level 2 OR)</text>
<g fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.2">
<path d="M70,44 h18 a20,20 0 0 1 0,40 h-18 z"/><path d="M70,104 h18 a20,20 0 0 1 0,40 h-18 z"/><path d="M70,164 h18 a20,20 0 0 1 0,40 h-18 z"/>
</g>
<g font-size="9" fill="#0B2545"><text x="92" y="68">xyz</text><text x="92" y="128">xyz'</text><text x="92" y="188">x'yz</text></g>
<path d="M300,86 q26,34 0,68 h18 q36,-34 0,-68 z" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.2"/>
<text x="320" y="124" fill="#14532D" font-size="11" text-anchor="middle">OR</text>
<line x1="140" y1="64" x2="300" y2="100" stroke="#19A93E" marker-end="url(#l05b)"/>
<line x1="140" y1="124" x2="300" y2="124" stroke="#19A93E" marker-end="url(#l05b)"/>
<line x1="140" y1="184" x2="300" y2="148" stroke="#19A93E" marker-end="url(#l05b)"/>
<line x1="336" y1="120" x2="396" y2="120" stroke="#19A93E" marker-end="url(#l05b)"/>
<text x="404" y="124" fill="#14532D" font-size="12" font-weight="700">G = xyz + xyz' + x'yz</text>
<text x="405" y="152" fill="#B45309" font-size="9.5" font-family="Inter">Number of 1s in G column = number of AND terms</text>
</svg>""", "من الصفوف ذات الناتج 1 إلى بوابات AND ثم OR"),
                ("note", "green", "<b>خاصية مهمة:</b> أي تعبير منطقي يمكن كتابته بصيغة حاصل المجاميع. هذه هي الصيغة الأكثر شيوعاً في الصناعة <span class='en'>(most common in industry)</span> لأنها تقابل دائرة من مستويين.", "Any function has an SOP"),
                ("drill", {"title": "تدريب سريع — Table to SOP", "en": "Quick Drill — answers in green", "items": [
                    ("صف ناتجه 1 ⇒ ماذا نكتب؟", "حد حاصل <span class='mono'>product term</span>"),
                    ("البت 0 في الحد يعني؟", "المتغير مكمّل <span class='mono'>'</span>"),
                    ("ثالثة آحاد في عمود الناتج ⇒ عدد الحدود؟", "3 حدود"),
                    ("ما بوابة المستوى الثاني في <span class='en'>SOP</span>؟", "<span class='mono'>OR</span>")]}),
            ],
            "traps": [
                "كتابة المتغير مكمّلاً حين قيمته 1 في الصف (العكس صحيح).",
                "إضافة حد للصفوف التي ناتجها 0 — هذه صفوف المكمل.",
                "نسيان أحد الصفوف التي ناتجها 1 فتختلف الدائرة عن الجدول.",
            ],
            "memory": [
                "صف بـ 1 ⇒ حد؛ اجمع الحدود بـ <span class='mono'>OR</span>.",
                "0 في الصف ⇒ المتغير مكمّل؛ 1 ⇒ المتغير كما هو.",
                "عدد الآحاد = عدد بوابات <span class='mono'>AND</span> في <span class='en'>SOP</span>.",
            ],
        },
        {
            "title_ar": "تبسيط التعابير بقواعد الجبر البولياني",
            "title_en": "Reducing Boolean Expressions — slides 6, 9–10",
            "blocks": [
                ("p", "قد لا يكون أول تعبير نحصل عليه هو الأصغر. التبسيط <span class='en'>(simplification)</span> يقلّل عدد البوابات وعدد مداخلها، فيقلّ السلك والطاقة ويرتفع الأداء — مع الحفاظ على جدول الحقيقة نفسه تماماً."),
                ("formula", "a+a=a &nbsp;·&nbsp; a(b+c)=ab+ac &nbsp;·&nbsp; a+a'=1 &nbsp;·&nbsp; a·1=a"),
                ("table", {"head": ["القاعدة", "الاسم", "الفائدة في التبسيط"], "rows": [
                    ["<span class='mono'>a+a=a</span>", "Theorem 1", "تكرار حد لا يغيّر الدالة"],
                    ["<span class='mono'>a(b+c)=ab+ac</span>", "Distributive", "تجميع حدود متشابهة"],
                    ["<span class='mono'>a+a'=1</span>", "Postulate 3", "إلغاء متغير ومكمّله"],
                    ["<span class='mono'>a·1=a</span>", "Postulate 2", "حذف العامل 1"],
                ], "cls": "compact", "widths": ["34%", "30%", "36%"]}),
                ("example", {"title": "مثال السلايد 9 — تبسيط <span class='mono'>G</span> خطوة بخطوة", "en": "Worked reduction", "steps": [
                    "نبدأ بـ <span class='mono'>G=xyz+xyz'+x'yz</span> ونضيف نسخة من <span class='mono'>xyz</span> لأن <span class='mono'>a+a=a</span>.",
                    "نصبح لدينا <span class='mono'>xyz+xyz+xyz'+x'yz</span>، ثم نجمع: <span class='mono'>xy(z+z')+yz(x+x')</span>.",
                    "بما أن <span class='mono'>z+z'=1</span> و<span class='mono'>x+x'=1</span> ⇒ <span class='mono'>xy·1+yz·1</span>.",
                    "بما أن <span class='mono'>a·1=a</span> ⇒ <span class='mono'>G=xy+yz</span>.",
                ], "answer": "<span class='mono'>xyz+xyz'+x'yz = xy+yz</span>", "warn": "لا تحذف <span class='mono'>xyz</span> من البداية؛ نحتاجه نسختين ليُجمَع مع كل من الحدّين الآخرين."}),
                ("svg", """<svg viewBox="0 0 730 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Same truth table, fewer gates: 3 AND + 1 OR becomes 2 AND + 1 OR</text>
<text x="18" y="42" fill="#B45309" font-size="10" font-weight="700">BEFORE: xyz + xyz' + x'yz</text>
<g fill="#FEF2F2" stroke="#DC2626"><rect x="22" y="54" width="54" height="22" rx="4"/><rect x="22" y="82" width="54" height="22" rx="4"/><rect x="22" y="110" width="54" height="22" rx="4"/><rect x="120" y="80" width="48" height="24" rx="4"/></g>
<g font-size="9" fill="#991B1B" text-anchor="middle"><text x="49" y="69">AND</text><text x="49" y="97">AND</text><text x="49" y="125">AND</text><text x="144" y="96">OR</text></g>
<g stroke="#DC2626" stroke-width="1"><line x1="76" y1="65" x2="120" y2="88"/><line x1="76" y1="93" x2="120" y2="92"/><line x1="76" y1="121" x2="120" y2="96"/></g>
<text x="196" y="92" fill="#475569" font-size="22" font-family="Inter">→</text>
<text x="258" y="42" fill="#138530" font-size="10" font-weight="700">AFTER: xy + yz</text>
<g fill="#E8F8EE" stroke="#19A93E"><rect x="262" y="62" width="60" height="24" rx="4"/><rect x="262" y="100" width="60" height="24" rx="4"/><rect x="378" y="80" width="54" height="26" rx="4"/></g>
<g font-size="9" fill="#14532D" text-anchor="middle"><text x="292" y="78">AND</text><text x="292" y="116">AND</text><text x="405" y="97">OR</text></g>
<g stroke="#19A93E" stroke-width="1"><line x1="322" y1="74" x2="378" y2="88"/><line x1="322" y1="112" x2="378" y2="98"/></g>
<text x="462" y="84" fill="#14532D" font-size="10" font-weight="700">one AND gate and two inputs saved</text>
<text x="462" y="106" fill="#475569" font-size="9" font-family="Inter">Fewer components ⇒ less cost &amp; power, higher performance</text>
</svg>""", "الدائرة قبل التبسيط وبعده"),
                ("note", "amber", "<b>تعريف التكافؤ:</b> إذا أنتج تعبيران <b>نفس جدول الحقيقة</b> فهما متكافئان <span class='en'>(equivalent)</span>، حتى لو اختلف شكلهما أو عدد بواباتهما. التبسيط يبحث عن تمثيلات أقل تكلفة.", "Equivalence"),
                ("drill", {"title": "تدريب سريع — Simplification", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>a+a=?</span>", "<span class='mono'>a</span>"),
                    ("<span class='mono'>a+a'=?</span>", "<span class='mono'>1</span>"),
                    ("<span class='mono'>xyz+xyz'+x'yz=?</span>", "<span class='mono'>xy+yz</span>"),
                    ("لماذا نبسّط؟", "بوابات أقل ⇒ تكلفة أقل")]}),
            ],
            "traps": [
                "حذف <span class='mono'>xyz</span> المكرر قبل تهيئة التجميع فيخطئ التبسيط.",
                "اعتبار <span class='mono'>z+z'=0</span> بدل <span class='mono'>1</span>.",
                "ظن أن التعبيرين المختلفين لا يمكن أن يكونا متكافئين.",
            ],
            "memory": [
                "<span class='mono'>a+a=a · a+a'=1 · a·1=a</span>.",
                "التبسيط يحافظ على جدول الحقيقة.",
                "<span class='mono'>xyz+xyz'+x'yz=xy+yz</span>.",
            ],
        },
        {
            "title_ar": "مثال امتحاني: تبسيط الدالة <span class='mono'>F₂</span>",
            "title_en": "Worked Example — Equivalent Functions — slides 11–13",
            "blocks": [
                ("p", "المثال التالي من السلايدات يوضح الفكرة كاملة: نبدأ بدائرة بثلاثة حدود، ثم نطبّق قواعد الجبر فنحصل على دالة متكافئة بدائرتين فقط. نتحقق دائماً بأن جدول الحقيقة لم يتغير."),
                ("example", {"title": "مثال السلايدات 11–12 — تبسيط <span class='mono'>F₂</span>", "en": "Full worked", "steps": [
                    "المعطى: <span class='mono'>F₂=x'y'z+x'yz+xy'</span> (ثلاثة حدود).",
                    "نجمع أول حدّين بعامل مشترك <span class='mono'>x'z</span>: <span class='mono'>x'z(y'+y)+xy'</span>.",
                    "بما أن <span class='mono'>y'+y=1</span> ⇒ <span class='mono'>x'z·1+xy'</span>.",
                    "الناتج <span class='mono'>F₂=x'z+xy'</span> — حدّان فقط.",
                    "التحقق: عند <span class='mono'>011</span> و<span class='mono'>111</span> يعطي <span class='mono'>x'z=1</span>، وعند <span class='mono'>100</span> يعطي <span class='mono'>xy'=1</span> ✓.",
                ], "answer": "<span class='mono'>x'y'z+x'yz+xy' = x'z+xy'</span>"}),
                ("svg", """<svg viewBox="0 0 660 168" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05c" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#991B1B" font-size="10" font-weight="700" font-family="Inter">Before: x'y'z + x'yz + xy' — three ANDs into one OR</text>
<g fill="#FEF2F2" stroke="#DC2626"><rect x="24" y="34" width="60" height="24" rx="4"/><rect x="24" y="68" width="60" height="24" rx="4"/><rect x="24" y="102" width="60" height="24" rx="4"/><rect x="160" y="66" width="52" height="26" rx="4"/></g>
<g font-size="9" fill="#991B1B" text-anchor="middle"><text x="54" y="50">x'y'z</text><text x="54" y="84">x'yz</text><text x="54" y="118">xy'</text><text x="186" y="83">OR</text></g>
<g stroke="#DC2626"><line x1="84" y1="46" x2="160" y2="74"/><line x1="84" y1="80" x2="160" y2="80"/><line x1="84" y1="114" x2="160" y2="86"/></g>
<text x="242" y="88" fill="#475569" font-size="24" font-family="Inter">→</text>
<text x="300" y="18" fill="#138530" font-size="10" font-weight="700" font-family="Inter">After: x'z + xy' — two ANDs into one OR</text>
<g fill="#E8F8EE" stroke="#19A93E"><rect x="308" y="48" width="62" height="26" rx="4"/><rect x="308" y="100" width="62" height="26" rx="4"/><rect x="448" y="72" width="52" height="28" rx="4"/></g>
<g font-size="9" fill="#14532D" text-anchor="middle"><text x="339" y="65">x'z</text><text x="339" y="117">xy'</text><text x="474" y="90">OR</text></g>
<g stroke="#19A93E"><line x1="370" y1="61" x2="448" y2="80"/><line x1="370" y1="113" x2="448" y2="92"/></g>
<line x1="212" y1="80" x2="276" y2="80" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05c)"/>
<line x1="500" y1="86" x2="566" y2="86" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05c)"/>
<text x="572" y="90" fill="#14532D" font-size="12" font-weight="700">F₂</text>
<text x="330" y="150" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">Same truth table ⇒ equivalent functions, less hardware</text>
</svg>""", "الدائرة قبل التبسيط وبعده لـ <span class='mono'>F₂</span>"),
                ("table", {"head": ["الصف <span class='mono'>xyz</span>", "قبل: <span class='mono'>F₂</span>", "بعد: <span class='mono'>x'z+xy'</span>"], "rows": [
                    ["<span class='mono'>001</span>", "1", "1"], ["<span class='mono'>011</span>", "1", "1"],
                    ["<span class='mono'>100</span>", "1", "1"], ["<span class='mono'>110</span>", "0", "0"],
                    ["<span class='mono'>111</span>", "0", "0"],
                ], "cls": "compact", "widths": ["38%", "31%", "31%"]}),
                ("note", "green", "<b>الدرس المستفاد:</b> الدائرة الثانية أبسط ظاهرياً، ومع ذلك تنفّذ الوظيفة ذاتها. المعيار هو <b>جدول الحقيقة</b> لا شكل المعادلة.", "Equivalent circuits"),
                ("note", "red", "<b>فخ شائع:</b> إيقاف التبسيط عند <span class='mono'>x'z(y'+y)+xy'</span> وإعلان أنه الناتج النهائي؛ يجب استخدام <span class='mono'>y'+y=1</span> لإزالة العامل.", "Where students stop"),
                ("drill", {"title": "تدريب سريع — Equivalent Functions", "en": "Quick Drill — answers in green", "items": [
                    ("العامل المشترك في أول حدّين؟", "<span class='mono'>x'z</span>"),
                    ("<span class='mono'>y'+y=?</span>", "<span class='mono'>1</span>"),
                    ("الصيغة المبسّطة؟", "<span class='mono'>x'z+xy'</span>"),
                    ("متى يعتبر تعبيران متكافئين؟", "نفس جدول الحقيقة")]}),
            ],
            "traps": [
                "إيقاف التبسيط عند <span class='mono'>x'z(y'+y)+xy'</span>.",
                "اعتبار <span class='mono'>y'+y=0</span> أو نسيان ضرب <span class='mono'>x'z</span> في 1.",
                "الحكم بالتكافؤ من شكل المعادلة بدل مقارنة جدول الحقيقة.",
            ],
            "memory": [
                "<span class='mono'>x'y'z+x'yz+xy'=x'z+xy'</span>.",
                "التكافؤ = نفس عمود الناتج بالكامل.",
                "الدائرة الأبسط تفوز دائماً عند تكافؤ الدوال.",
            ],
        },
        {
            "title_ar": "الحدود والرموز وتكلفة الدائرة",
            "title_en": "Terms, Literals & Hardware Cost — slides 14–15",
            "blocks": [
                ("p", "ال<b>رمز</b> <span class='en'>(literal)</span> هو متغير مفرد داخل حد، سواء ظل كما هو أو مكمّلاً. و<b>الحد</b> <span class='en'>(term)</span> هو حاصل عدة رموز. كل حد يحتاج بوابة، وكل رمز داخل الحد يحتاج مدخلاً لتلك البوابة؛ لذلك عدد الحدود والرموز هو مقياس تكلفة الدائرة."),
                ("formula", "Cost ≈ number of gates + number of gate inputs"),
                ("table", {"head": ["التعبير", "عدد الحدود", "عدد الرموز", "البوابات في <span class='en'>SOP</span>"], "rows": [
                    ["<span class='mono'>x'y'z+x'yz+xy'</span>", "3", "8", "3 AND + 1 OR"],
                    ["<span class='mono'>x'z+xy'</span>", "2", "4", "2 AND + 1 OR"],
                ], "cls": "compact", "widths": ["46%", "18%", "18%", "18%"]}),
                ("example", {"title": "عدّ الرموز في <span class='mono'>F₂</span>", "en": "Counting", "steps": [
                    "الحد <span class='mono'>x'y'z</span> يحتوي 3 رموز، والحد <span class='mono'>x'yz</span> 3 رموز، والحد <span class='mono'>xy'</span> رمزان.",
                    "المجموع <span class='mono'>3+3+2=8</span> رموز في 3 حدود.",
                    "بعد التبسيط: <span class='mono'>x'z</span> رمزان و<span class='mono'>xy'</span> رمزان ⇒ 4 رموز في حدّين.",
                ], "answer": "قبل: 3 حدود و8 رموز · بعد: 2 حدّان و4 رموز"}),
                ("example", {"title": "مثال إضافي امتحاني — <span class='mono'>abc+ab'c+a'bc</span>", "en": "Extra worked", "steps": [
                    "نجمع <span class='mono'>abc+ab'c=ac(b+b')=ac</span>.",
                    "يصبح <span class='mono'>F=ac+a'bc=c(a+a'b)</span>.",
                    "بما أن <span class='mono'>a+a'b=a+b</span> ⇒ <span class='mono'>F=c(a+b)=ac+bc</span>.",
                    "قبل: 3 حدود و8 رموز؛ بعد: 2 حدّان و4 رموز.",
                ], "answer": "<span class='mono'>abc+ab'c+a'bc = ac+bc</span>"}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Each product term = one AND gate; each literal = one input pin</text>
<g fill="#EAF3FC" stroke="#1D4E89"><rect x="40" y="46" width="100" height="36" rx="5"/></g>
<text x="90" y="69" fill="#0B2545" font-size="11" text-anchor="middle">x' y' z</text>
<text x="34" y="42" fill="#B45309" font-size="9" font-family="Inter">3 literals → 3 inputs</text>
<text x="164" y="70" fill="#475569" font-size="20" font-family="Inter">→</text>
<g fill="#E8F8EE" stroke="#19A93E"><rect x="220" y="46" width="82" height="36" rx="5"/></g>
<text x="261" y="69" fill="#14532D" font-size="11" text-anchor="middle">AND gate</text>
<text x="322" y="70" fill="#475569" font-size="20" font-family="Inter">→</text>
<g fill="#F5F3FF" stroke="#6D28D9"><rect x="376" y="46" width="82" height="36" rx="5"/></g>
<text x="417" y="69" fill="#5B21B6" font-size="11" text-anchor="middle">product term</text>
<text x="330" y="118" fill="#475569" font-size="10" text-anchor="middle" font-family="Inter">Reduce terms and literals → cheaper chip, less wiring, less power</text>
<text x="330" y="138" fill="#138530" font-size="10" font-weight="700" text-anchor="middle" font-family="Inter">8 literals / 3 terms → 4 literals / 2 terms</text>
</svg>""", "الرمز والبوابة وعلاقتهما بالتكلفة"),
                ("note", "sky", "<b>قاعدة ذهبية للامتحان:</b> إذا طُلب «أقل تنفيذ» فاحسب دائماً <span class='mono'>terms</span> و<span class='mono'>literals</span> بعد التبسيط، واذكر عدد البوابات ومداخلها في إجابتك.", "Exam tip"),
                ("drill", {"title": "تدريب سريع — Literals", "en": "Quick Drill — answers in green", "items": [
                    ("الرمز هو؟", "متغير مفرد مكمّل أو لا"),
                    ("عدد رموز <span class='mono'>x'z+xy'</span>؟", "4"),
                    ("عدد حدود <span class='mono'>x'y'z+x'yz+xy'</span>؟", "3"),
                    ("كل حد يحتاج؟", "بوابة <span class='mono'>AND</span>")]}),
            ],
            "traps": [
                "عدّ المتغيرات المختلفة بدل عدّ الرموز المتكررة.",
                "نسيان أن المتغير المكمّل رمز أيضاً.",
                "اعتبار عدد البوابات مساوياً لعدد الرموز.",
            ],
            "memory": [
                "<span class='en'>Literal</span> = متغير مفرد (مكمّل أو لا).",
                "<span class='en'>Term</span> = حاصل رموز ⇒ بوابة <span class='mono'>AND</span>.",
                "8 رموز/3 حدود ⇒ 4 رموز/حدّان بعد التبسيط.",
            ],
        },
        {
            "title_ar": "المينترمات — حواصل قياسية",
            "title_en": "Minterms & Standard Products — slides 16–17",
            "blocks": [
                ("p", "المتغير يظهر إما صورة طبيعية <span class='mono'>x</span> أو مكمّلة <span class='mono'>x'</span>. إذا جُمعت متغيرات بـ <span class='mono'>AND</span> فكل تركيبة هي <b>مينترم</b> <span class='en'>(minterm)</span> أو حاصل قياسي. من <span class='mono'>n</span> متغيرات نحصل على <span class='mono'>2ⁿ</span> مينترماً، رمزها <span class='mono'>mⱼ</span>."),
                ("formula", "Bit 0 ⇒ variable primed &nbsp;·&nbsp; Bit 1 ⇒ variable unprimed &nbsp;·&nbsp; count = 2ⁿ"),
                ("table", {"head": ["الصف", "xyz", "المينترم", "الرمز"], "rows": [
                    ["0", "<span class='mono'>000</span>", "<span class='mono'>x'y'z'</span>", "<span class='mono'>m0</span>"],
                    ["1", "<span class='mono'>001</span>", "<span class='mono'>x'y'z</span>", "<span class='mono'>m1</span>"],
                    ["2", "<span class='mono'>010</span>", "<span class='mono'>x'yz'</span>", "<span class='mono'>m2</span>"],
                    ["3", "<span class='mono'>011</span>", "<span class='mono'>x'yz</span>", "<span class='mono'>m3</span>"],
                    ["4", "<span class='mono'>100</span>", "<span class='mono'>xy'z'</span>", "<span class='mono'>m4</span>"],
                    ["5", "<span class='mono'>101</span>", "<span class='mono'>xy'z</span>", "<span class='mono'>m5</span>"],
                    ["6", "<span class='mono'>110</span>", "<span class='mono'>xyz'</span>", "<span class='mono'>m6</span>"],
                    ["7", "<span class='mono'>111</span>", "<span class='mono'>xyz</span>", "<span class='mono'>m7</span>"],
                ], "cls": "compact", "widths": ["14%", "22%", "44%", "20%"]}),
                ("svg", """<svg viewBox="0 0 660 148" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05d" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#6D28D9"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Binary count 0…7 → one standard product per row</text>
<g font-size="11" fill="#0B2545"><text x="40" y="52">101</text><text x="40" y="90">1 → x</text><text x="40" y="110">0 → y'</text><text x="40" y="130">1 → z</text></g>
<line x1="130" y1="78" x2="230" y2="78" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#l05d)"/>
<rect x="238" y="56" width="150" height="46" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="313" y="85" fill="#5B21B6" font-size="14" text-anchor="middle">m5 = xy'z</text>
<text x="415" y="84" fill="#475569" font-size="20" font-family="Inter">⇔</text>
<rect x="470" y="56" width="160" height="46" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="550" y="85" fill="#14532D" font-size="12" text-anchor="middle">row number = 5</text>
<text x="330" y="145" fill="#B45309" font-size="9" text-anchor="middle" font-family="Inter">Minterm index always equals the row's binary number read as decimal</text>
</svg>""", "بناء المينترم من رقم الصف"),
                ("example", {"title": "مثال — المينترم <span class='mono'>m₅</span> و<span class='mono'>m₂</span>", "en": "Worked", "steps": [
                    "الرقم 5 بالثنائي <span class='mono'>101</span> ⇒ <span class='mono'>x</span> (بت 1)، <span class='mono'>y'</span> (بت 0)، <span class='mono'>z</span> (بت 1) ⇒ <span class='mono'>m₅=xy'z</span>.",
                    "الرقم 2 بالثنائي <span class='mono'>010</span> ⇒ <span class='mono'>x'</span>، <span class='mono'>y</span>، <span class='mono'>z'</span> ⇒ <span class='mono'>m₂=x'yz'</span>.",
                    "إذا <span class='mono'>F=1</span> عند هذين الصفين فقط ⇒ <span class='mono'>F=m₂+m₅=Σ(2,5)</span>.",
                ], "answer": "<span class='mono'>m₅=xy'z · m₂=x'yz' · F=Σ(2,5)</span>"}),
                ("note", "green", "<b>لماذا يهم رقم المينترم؟</b> لأنه يساوي موضع الصف في جدول الحقيقة بدءاً من 0، وهذا يسمح بكتابة الدالة اختصاراً بأرقام الصفوف بدل كتابة الحواصل كاملة.", "Index = row number"),
                ("drill", {"title": "تدريب سريع — Minterms", "en": "Quick Drill — answers in green", "items": [
                    ("عدد المينترمات لـ 3 متغيرات؟", "<span class='mono'>2³=8</span>"),
                    ("<span class='mono'>m₀</span> لـ <span class='mono'>xyz</span>؟", "<span class='mono'>x'y'z'</span>"),
                    ("<span class='mono'>m₇</span> لـ <span class='mono'>xyz</span>؟", "<span class='mono'>xyz</span>"),
                    ("البت 0 في المينترم يعني؟", "المتغير مكمّل")]}),
            ],
            "traps": [
                "جعل البت 0 يعطي متغيراً غير مكمّل (العكس صحيح).",
                "اعتبار <span class='mono'>m₅</span> هو الصف الخامس بترقيم يبدأ من 1 (الصحيح الصف 5 بترقيم يبدأ من 0).",
                "ظن أن عدد المينترمات يساوي <span class='mono'>2n</span> بدل <span class='mono'>2ⁿ</span>.",
            ],
            "memory": [
                "مينترم = حاصل قياسي <span class='en'>(standard product)</span>.",
                "0 ⇒ مكمّل · 1 ⇒ كما هو.",
                "عدد المينترمات = <span class='mono'>2ⁿ</span> والرمز <span class='mono'>mⱼ</span>.",
            ],
        },
        {
            "title_ar": "الماكسترمات — مجاميع قياسية",
            "title_en": "Maxterms & Standard Sums — slides 18–19",
            "blocks": [
                ("p", "إذا جُمعت المتغيرات بـ <span class='mono'>OR</span> بدل <span class='mono'>AND</span> حصلنا على <b>ماكسترم</b> <span class='en'>(maxterm)</span> أو مجاميع قياسية، رمزه <span class='mono'>Mⱼ</span>. القاعدة هنا <b>معكوسة</b>: البت 0 ⇒ المتغير غير مكمّل، والبت 1 ⇒ المتغير مكمّل."),
                ("formula", "Mⱼ = (mⱼ)′ &nbsp;·&nbsp; mⱼ = (Mⱼ)′"),
                ("table", {"head": ["الصف", "xyz", "الماكسترم", "الرمز"], "rows": [
                    ["0", "<span class='mono'>000</span>", "<span class='mono'>x+y+z</span>", "<span class='mono'>M0</span>"],
                    ["1", "<span class='mono'>001</span>", "<span class='mono'>x+y+z'</span>", "<span class='mono'>M1</span>"],
                    ["4", "<span class='mono'>100</span>", "<span class='mono'>x'+y+z</span>", "<span class='mono'>M4</span>"],
                    ["5", "<span class='mono'>101</span>", "<span class='mono'>x'+y+z'</span>", "<span class='mono'>M5</span>"],
                    ["7", "<span class='mono'>111</span>", "<span class='mono'>x'+y'+z'</span>", "<span class='mono'>M7</span>"],
                ], "cls": "compact", "widths": ["14%", "22%", "44%", "20%"]}),
                ("svg", """<svg viewBox="0 0 660 148" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Each maxterm is the complement of the minterm with the same index</text>
<rect x="40" y="48" width="176" height="48" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="128" y="67" fill="#5B21B6" font-size="11" text-anchor="middle">MINTERM m5 = xy'z</text>
<text x="128" y="86" fill="#475569" font-size="9" text-anchor="middle">bit 0 → primed variable</text>
<text x="252" y="78" fill="#B45309" font-size="24" font-family="Inter">⇄</text>
<rect x="310" y="48" width="200" height="48" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="410" y="67" fill="#0B2545" font-size="11" text-anchor="middle">MAXTERM M5 = x'+y+z'</text>
<text x="410" y="86" fill="#475569" font-size="9" text-anchor="middle">bit 0 → unprimed variable</text>
<text x="546" y="66" fill="#138530" font-size="10" font-weight="700" font-family="Inter">DeMorgan:</text>
<text x="546" y="86" fill="#138530" font-size="10" font-family="Inter">(xy'z)' = x'+y+z'</text>
<text x="330" y="131" fill="#475569" font-size="10" text-anchor="middle" font-family="Inter">Complement twice and you return to the original term</text>
</svg>""", "المينترم والماكسترم مكمّلان"),
                ("example", {"title": "مثال — <span class='mono'>M₅</span> و<span class='mono'>M₂</span>", "en": "Worked", "steps": [
                    "الرقم 5 ⇒ <span class='mono'>101</span> ⇒ <span class='mono'>x'</span> (بت 1)، <span class='mono'>y</span> (بت 0)، <span class='mono'>z'</span> (بت 1) ⇒ <span class='mono'>M₅=x'+y+z'</span>.",
                    "الرقم 2 ⇒ <span class='mono'>010</span> ⇒ <span class='mono'>M₂=x+y'+z</span>.",
                    "التحقق بدي مورغان: <span class='mono'>(m₅)'=(xy'z)'=x'+y+z'</span> ✓.",
                ], "answer": "<span class='mono'>M₅=x'+y+z' · M₂=x+y'+z</span>"}),
                ("note", "red", "<b>أخطر فخ:</b> تطبيق قاعدة المينترم على الماكسترم. تذكّر: في الماكسترم <b>البت 0 يعطي متغيراً غير مكمّل</b>، والبت 1 يعطي متغيراً مكمّلاً — لأن الماكسترم مكمّل المينترم.", "Reversed rule"),
                ("drill", {"title": "تدريب سريع — Maxterms", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>M₀</span> لـ <span class='mono'>xyz</span>؟", "<span class='mono'>x+y+z</span>"),
                    ("<span class='mono'>M₇</span> لـ <span class='mono'>xyz</span>؟", "<span class='mono'>x'+y'+z'</span>"),
                    ("البت 1 في الماكسترم يعني؟", "المتغير مكمّل"),
                    ("العلاقة بين <span class='mono'>Mⱼ</span> و<span class='mono'>mⱼ</span>؟", "كل منهما مكمّل الآخر")]}),
            ],
            "traps": [
                "تطبيق قاعدة المينترم على الماكسترم فتُعكس الفروق.",
                "نسيان أن الماكسترم مجاميع <span class='mono'>OR</span> لا حواصل <span class='mono'>AND</span>.",
                "ظن أن <span class='mono'>Mⱼ=mⱼ</span> بدل <span class='mono'>Mⱼ=(mⱼ)'</span>.",
            ],
            "memory": [
                "ماكسترم = مجاميع قياسية <span class='en'>(standard sum)</span>.",
                "0 ⇒ غير مكمّل · 1 ⇒ مكمّل (معكوس المينترم).",
                "<span class='mono'>Mⱼ=(mⱼ)'</span> دائماً.",
            ],
        },
        {
            "title_ar": "تمثيل الدوال بالمينترمات",
            "title_en": "Representing Functions with Minterms — slides 20–22",
            "blocks": [
                ("p", "لأن رقم المينترم يساوي رقم الصف، نستطيع كتابة أي دالة كجمع للمينترمات التي ناتجها 1. نرمز لذلك بعلامة <span class='mono'>Σ</span> <span class='en'>(sum of minterms)</span>. هذه طريقة اختصارية لا تغيّر المعادلة نفسها."),
                ("formula", "F(x,y,z) = Σ(indices of rows where F=1)"),
                ("table", {"head": ["x", "y", "z", "<span class='mono'>f₁</span>", "المينترم"], "rows": [
                    ["0", "0", "0", "0", "—"], ["0", "0", "1", "1", "<span class='mono'>m1</span>"],
                    ["0", "1", "0", "0", "—"], ["0", "1", "1", "0", "—"],
                    ["1", "0", "0", "1", "<span class='mono'>m4</span>"], ["1", "0", "1", "0", "—"],
                    ["1", "1", "0", "0", "—"], ["1", "1", "1", "1", "<span class='mono'>m7</span>"],
                ], "cls": "compact", "widths": ["10%", "10%", "10%", "20%", "50%"]}),
                ("example", {"title": "مثال السلايد 21 — الدالة <span class='mono'>f₁</span>", "en": "Worked", "steps": [
                    "الصفوف ذات الناتج 1 هي <span class='mono'>001</span> و<span class='mono'>100</span> و<span class='mono'>111</span>.",
                    "نكتب حواصلها: <span class='mono'>x'y'z</span> و<span class='mono'>xy'z'</span> و<span class='mono'>xyz</span>.",
                    "نجمعها: <span class='mono'>f₁=x'y'z+xy'z'+xyz=m₁+m₄+m₇</span>.",
                    "بالاختصار: <span class='mono'>f₁(x,y,z)=Σ(1,4,7)</span>.",
                ], "answer": "<span class='mono'>f₁ = Σ(1,4,7)</span>"}),
                ("example", {"title": "مثال السلايد 22 — الدالة <span class='mono'>f₂</span>", "en": "Extra worked", "steps": [
                    "الصفوف ذات الناتج 1: <span class='mono'>011</span>، <span class='mono'>101</span>، <span class='mono'>110</span>، <span class='mono'>111</span>.",
                    "حواصلها: <span class='mono'>x'yz</span>، <span class='mono'>xy'z</span>، <span class='mono'>xyz'</span>، <span class='mono'>xyz</span>.",
                    "إذن <span class='mono'>f₂=x'yz+xy'z+xyz'+xyz=m₃+m₅+m₆+m₇</span>.",
                    "بالاختصار: <span class='mono'>f₂(x,y,z)=Σ(3,5,6,7)</span>.",
                ], "answer": "<span class='mono'>f₂ = Σ(3,5,6,7)</span>"}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05e" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Truth table rows 1, 4, 7 → three minterms → one SOP expression</text>
<g font-size="10" fill="#0B2545"><text x="24" y="48">001 → 1</text><text x="24" y="76">100 → 1</text><text x="24" y="104">111 → 1</text></g>
<g stroke="#19A93E" stroke-width="1.2"><line x1="110" y1="44" x2="210" y2="60" marker-end="url(#l05e)"/><line x1="110" y1="72" x2="210" y2="84" marker-end="url(#l05e)"/><line x1="110" y1="100" x2="210" y2="108" marker-end="url(#l05e)"/></g>
<g font-size="11" fill="#5B21B6"><text x="220" y="64">x'y'z</text><text x="220" y="88">xy'z'</text><text x="220" y="112">xyz</text></g>
<g stroke="#6D28D9" stroke-width="1.2"><line x1="300" y1="60" x2="390" y2="86" marker-end="url(#l05e)"/><line x1="300" y1="84" x2="390" y2="86" marker-end="url(#l05e)"/><line x1="300" y1="108" x2="390" y2="88" marker-end="url(#l05e)"/></g>
<rect x="398" y="64" width="230" height="44" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="513" y="84" fill="#14532D" font-size="12" text-anchor="middle">f₁ = x'y'z+xy'z'+xyz</text>
<text x="513" y="100" fill="#138530" font-size="10" text-anchor="middle">= Σ(1,4,7)</text>
<text x="330" y="140" fill="#B45309" font-size="9" text-anchor="middle" font-family="Inter">Sum means OR-ing the minterms, not ordinary arithmetic</text>
</svg>""", "من صفوف الناتج 1 إلى صيغة <span class='mono'>Σ</span>"),
                ("note", "sky", "<b>حقيقة أساسية:</b> أي دالة بوليانية يمكن التعبير عنها كمجموع مينترمات. كلمة «مجموع» تعني هنا <span class='mono'>OR</span> للحواصل، لا الجمع الحسابي.", "Any function as Σ"),
                ("drill", {"title": "تدريب سريع — Σ Form", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>Σ(1,4,7)</span> تعني؟", "جمع المينترمات 1، 4، 7"),
                    ("مينترم الصف 4 لـ <span class='mono'>xyz</span>؟", "<span class='mono'>xy'z'</span>"),
                    ("كم حدّاً في <span class='mono'>Σ(3,5,6,7)</span>؟", "4"),
                    ("هل <span class='mono'>Σ</span> تعني الجمع العددي؟", "لا، تعني <span class='mono'>OR</span>")]}),
            ],
            "traps": [
                "ترقيم الصفوف من 1 بدل 0 فتزلّ الأرقام كلها.",
                "قراءة <span class='mono'>Σ</span> كجمع عددي بدل <span class='mono'>OR</span>.",
                "كتابة مينترم الصف 4 كـ <span class='mono'>x'yz'</span> بدل <span class='mono'>xy'z'</span>.",
            ],
            "memory": [
                "<span class='mono'>f₁=Σ(1,4,7)=x'y'z+xy'z'+xyz</span>.",
                "<span class='mono'>f₂=Σ(3,5,6,7)</span>.",
                "رقم المينترم = رقم الصف (من 0).",
            ],
        },
        {
            "title_ar": "أخذ مكمل الدالة بقاعدة دي مورغان",
            "title_en": "Complementing Functions — slides 23–24",
            "blocks": [
                ("p", "مكمل الدالة <span class='mono'>F'</span> يعطي 1 في الصفوف التي تعطي فيها <span class='mono'>F</span> صفراً. عملياً نأخذ مكمل التعبير بتطبيق قاعدة دي مورغان: <b>نقلب كل عملية</b> (<span class='mono'>AND</span> ↔ <span class='mono'>OR</span>) و<b>نقلب كل رمز</b>."),
                ("formula", "(a+b)′ = a′b′ &nbsp;·&nbsp; (ab)′ = a′+b′ &nbsp;·&nbsp; (a″)=a"),
                ("example", {"title": "مثال السلايد 24 — مكمل <span class='mono'>G=a+b+c</span>", "en": "Five steps", "steps": [
                    "نضع اسماً مؤقتاً: <span class='mono'>b+c=z</span> ⇒ <span class='mono'>G=a+z</span> ⇒ <span class='mono'>G'=(a+z)'</span>.",
                    "دي مورغان: <span class='mono'>(a+z)'=a'z'</span>.",
                    "نعيد التعويض: <span class='mono'>a'z'=a'(b+c)'</span>.",
                    "دي مورغان مرة ثانية: <span class='mono'>a'(b+c)'=a'(b'c')</span>.",
                    "قاعدة التجميع: <span class='mono'>G'=a'b'c'</span>.",
                ], "answer": "<span class='mono'>(a+b+c)'=a'b'c'</span>"}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05f" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Push the output bubble left: OR becomes AND and every input is complemented</text>
<g font-size="10" fill="#0B2545"><text x="20" y="58">a</text><text x="20" y="82">b</text><text x="20" y="106">c</text></g>
<g stroke="#1D4E89"><line x1="34" y1="54" x2="110" y2="80"/><line x1="34" y1="78" x2="110" y2="82"/><line x1="34" y1="102" x2="110" y2="84"/></g>
<path d="M110,60 q26,22 0,44 h16 q34,-22 0,-44 z" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="142" cy="82" r="4" fill="#fff" stroke="#DC2626" stroke-width="1.5"/>
<text x="156" y="86" fill="#0B2545" font-size="11">(a+b+c)'</text>
<text x="248" y="86" fill="#475569" font-size="24" font-family="Inter">⇔</text>
<g font-size="10" fill="#14532D"><text x="330" y="58">a'</text><text x="330" y="82">b'</text><text x="330" y="106">c'</text></g>
<g stroke="#19A93E"><line x1="348" y1="54" x2="410" y2="76"/><line x1="348" y1="78" x2="410" y2="82"/><line x1="348" y1="102" x2="410" y2="88"/></g>
<path d="M410,64 h18 a18,18 0 0 1 0,36 h-18 z" fill="#E8F8EE" stroke="#19A93E"/>
<text x="452" y="86" fill="#14532D" font-size="11">a'b'c'</text>
<line x1="196" y1="82" x2="232" y2="82" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05f)"/>
<text x="330" y="138" fill="#B45309" font-size="9.5" text-anchor="middle" font-family="Inter">Same output column: the complemented circuit marks the zeros of F</text>
</svg>""", "دفق الفقاعة عبر بوابة OR"),
                ("table", {"head": ["<span class='mono'>xyz</span>", "<span class='mono'>G=Σ(3,6,7)</span>", "<span class='mono'>G'</span>"], "rows": [
                    ["<span class='mono'>000</span>", "0", "1"], ["<span class='mono'>001</span>", "0", "1"], ["<span class='mono'>010</span>", "0", "1"],
                    ["<span class='mono'>011</span>", "1", "0"], ["<span class='mono'>100</span>", "0", "1"],
                    ["<span class='mono'>101</span>", "0", "1"], ["<span class='mono'>110</span>", "1", "0"], ["<span class='mono'>111</span>", "1", "0"],
                ], "cls": "compact", "widths": ["34%", "33%", "33%"]}),
                ("note", "green", "<b>نتيجة سريعة:</b> إذا كان <span class='mono'>G=Σ(3,6,7)</span> فإن <span class='mono'>G'=Σ(0,1,2,4,5)</span>. أي أن مكمل الدالة يأخذ <b>الأرقام الغائبة</b> من قائمتها.", "Complement by indices"),
                ("drill", {"title": "تدريب سريع — Complements", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>(a+b)'</span>؟", "<span class='mono'>a'b'</span>"),
                    ("<span class='mono'>(ab)'</span>؟", "<span class='mono'>a'+b'</span>"),
                    ("<span class='mono'>(a+b+c)'</span>؟", "<span class='mono'>a'b'c'</span>"),
                    ("إن <span class='mono'>G=Σ(3,6,7)</span> فإن <span class='mono'>G'=Σ</span>؟", "<span class='mono'>(0,1,2,4,5)</span>")]}),
            ],
            "traps": [
                "قلب العملية فقط دون قلب المتغيرات (أو العكس).",
                "نسيان أن <span class='mono'>(a')'=a</span> فتبقى الفروق مزدوجة.",
                "اعتبار <span class='mono'>G'</span> يأخذ نفس صفوف <span class='mono'>G</span>.",
            ],
            "memory": [
                "<span class='mono'>(a+b)'=a'b' · (ab)'=a'+b'</span>.",
                "<span class='mono'>(a')'=a</span>.",
                "<span class='mono'>Σ(3,6,7)' = Σ(0,1,2,4,5)</span>.",
            ],
        },
        {
            "title_ar": "مثال التكملة وتحويل SOP إلى POS",
            "title_en": "Complementation Example & Product of Sums — slide 25",
            "blocks": [
                ("p", "عندما نأخذ مكمل تعبير مكتوب بصيغة <span class='en'>SOP</span> نحصل على صيغة <span class='en'>POS</span> <span class='en'>(product of sums)</span>: حواصل <span class='mono'>AND</span> تتحول إلى مجاميع <span class='mono'>OR</span>، ثم تُضرب هذه المجاميع بـ <span class='mono'>AND</span>. هذه نقطة امتحانية متكررة."),
                ("example", {"title": "مثال السلايد 25 — مكمل <span class='mono'>F=x'z+yz</span>", "en": "SOP → POS", "steps": [
                    "نكتب <span class='mono'>F'=(x'z+yz)'</span>.",
                    "دي مورغان على الجمع: <span class='mono'>F'=(x'z)'(yz)'</span>.",
                    "دي مورغان على كل حاصل: <span class='mono'>F'=(x''+z')(y'+z')</span>.",
                    "نلغي النفي المزدوج: <span class='mono'>F'=(x+z')(y'+z')</span> — حاصل مجاميع.",
                ], "answer": "<span class='mono'>(x'z+yz)'=(x+z')(y'+z')</span>"}),
                ("svg", """<svg viewBox="0 0 660 152" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05g" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Complementing an SOP gives a POS: AND terms → OR sums → AND of sums</text>
<g fill="#EAF3FC" stroke="#1D4E89"><rect x="30" y="44" width="82" height="24" rx="4"/><rect x="30" y="80" width="82" height="24" rx="4"/><rect x="158" y="60" width="54" height="26" rx="4"/></g>
<g font-size="9" fill="#0B2545" text-anchor="middle"><text x="71" y="60">x'z</text><text x="71" y="96">yz</text><text x="185" y="77">OR</text></g>
<g stroke="#1D4E89"><line x1="112" y1="56" x2="158" y2="70"/><line x1="112" y1="92" x2="158" y2="76"/></g>
<text x="240" y="84" fill="#B45309" font-size="24" font-family="Inter">'</text>
<line x1="220" y1="74" x2="262" y2="74" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l05g)"/>
<g fill="#E8F8EE" stroke="#19A93E"><rect x="282" y="40" width="90" height="24" rx="4"/><rect x="282" y="84" width="90" height="24" rx="4"/><rect x="424" y="60" width="56" height="28" rx="4"/></g>
<g font-size="9" fill="#14532D" text-anchor="middle"><text x="327" y="56">x+z'</text><text x="327" y="100">y'+z'</text><text x="452" y="78">AND</text></g>
<g stroke="#19A93E"><line x1="372" y1="52" x2="424" y2="70"/><line x1="372" y1="96" x2="424" y2="80"/></g>
<text x="506" y="76" fill="#14532D" font-size="11" font-weight="700">F' = (x+z')(y'+z')</text>
<text x="330" y="140" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">POS: OR gates first (sum terms), then one AND gate</text>
</svg>""", "من SOP إلى POS بأخذ المكمل"),
                ("example", {"title": "مثال إضافي — مكمل صيغة POS", "en": "POS → SOP", "steps": [
                    "المعطى <span class='mono'>H=(a+b')(a'+c)</span> ونريد <span class='mono'>H'</span>.",
                    "دي مورغان على الحاصل: <span class='mono'>H'=(a+b')'+(a'+c)'</span>.",
                    "على كل مجموعة: <span class='mono'>H'=a'b+ac'</span> — صيغة حاصل المجاميع.",
                    "التحقق: مكمل المكمل يعيد <span class='mono'>H</span> ✓.",
                ], "answer": "<span class='mono'>[(a+b')(a'+c)]' = a'b+ac'</span>"}),
                ("table", {"head": ["الصيغة", "شكلها", "بوابة المستوى 1", "بوابة المستوى 2"], "rows": [
                    ["<span class='en'>SOP</span>", "جمع حواصل", "<span class='mono'>AND</span>", "<span class='mono'>OR</span>"],
                    ["<span class='en'>POS</span>", "حاصل مجاميع", "<span class='mono'>OR</span>", "<span class='mono'>AND</span>"],
                ], "cls": "compact", "widths": ["20%", "30%", "25%", "25%"]}),
                ("note", "sky", "<b>قاعدة الحفظ:</b> أخذ مكمل <span class='en'>SOP</span> يعطي <span class='en'>POS</span>، ومكمل <span class='en'>POS</span> يعطي <span class='en'>SOP</span> — لأن دي مورغان تبدّل <span class='mono'>AND</span> و<span class='mono'>OR</span> وتكمّل كل رمز.", "SOP ↔ POS by complement"),
                ("drill", {"title": "تدريب سريع — POS", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>(x'z+yz)'</span>؟", "<span class='mono'>(x+z')(y'+z')</span>"),
                    ("<span class='mono'>(a+b')'</span>؟", "<span class='mono'>a'b</span>"),
                    ("<span class='mono'>POS</span> تعني؟", "حاصل مجاميع"),
                    ("مكمل <span class='mono'>POS</span> يعطي؟", "<span class='en'>SOP</span>")]}),
            ],
            "traps": [
                "نسيان قلب <span class='mono'>x''</span> إلى <span class='mono'>x</span>.",
                "تطبيق دي مورغان على حد واحد فقط وترك الآخر.",
                "ظن أن مكمل <span class='en'>SOP</span> يبقى <span class='en'>SOP</span>.",
            ],
            "memory": [
                "<span class='mono'>(x'z+yz)'=(x+z')(y'+z')</span>.",
                "<span class='mono'>[(a+b')(a'+c)]'=a'b+ac'</span>.",
                "مكمل SOP = POS والعكس.",
            ],
        },
        {
            "title_ar": "الصيغ القياسية والتحويل بين Σ وΠ",
            "title_en": "Canonical Forms & Σ↔Π Conversion — slides 26–28",
            "blocks": [
                ("p", "الدالة المكتوبة كمجموع مينترمات أو كحاصل ماكسترمات تُسمى <b>صيغة قياسية</b> <span class='en'>(canonical form)</span>. والجدول يحدد الصيغتين معاً: صفوف 1 تعطي <span class='mono'>Σ</span>، وصفوف 0 تعطي <span class='mono'>Π</span>."),
                ("formula", "F = Σ(rows with 1) = Π(rows with 0)"),
                ("table", {"head": ["x", "y", "z", "<span class='mono'>F=xy+x'z</span>", "النوع"], "rows": [
                    ["0", "0", "0", "0", "<span class='mono'>M0</span>"], ["0", "0", "1", "1", "<span class='mono'>m1</span>"],
                    ["0", "1", "0", "0", "<span class='mono'>M2</span>"], ["0", "1", "1", "1", "<span class='mono'>m3</span>"],
                    ["1", "0", "0", "0", "<span class='mono'>M4</span>"], ["1", "0", "1", "0", "<span class='mono'>M5</span>"],
                    ["1", "1", "0", "1", "<span class='mono'>m6</span>"], ["1", "1", "1", "1", "<span class='mono'>m7</span>"],
                ], "cls": "compact", "widths": ["10%", "10%", "10%", "44%", "26%"]}),
                ("example", {"title": "مثال السلايد 28 —<span class='mono'>F=xy+x'z</span>", "en": "Both canonical forms", "steps": [
                    "نملأ الجدول: <span class='mono'>F=1</span> عند الصفوف <span class='mono'>1,3,6,7</span> ⇒ <span class='mono'>F=Σ(1,3,6,7)</span>.",
                    "الصفوف ذات الناتج 0 هي <span class='mono'>0,2,4,5</span> ⇒ نكتب ماكسترماتها.",
                    "نضربها: <span class='mono'>F=M0M2M4M5</span>.",
                    "التفصيل: <span class='mono'>(x+y+z)(x+y'+z)(x'+y+z)(x'+y+z')</span>.",
                    "قاعدة التحويل: نبدّل <span class='mono'>Σ</span> بـ <span class='mono'>Π</span> ونكتب <b>الأرقام الغائبة</b>.",
                ], "answer": "<span class='mono'>F=Σ(1,3,6,7)=Π(0,2,4,5)</span>"}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05h" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#6D28D9"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">The two index sets are complements: together they cover 0…2ⁿ−1</text>
<rect x="40" y="44" width="220" height="48" rx="7" fill="#E8F8EE" stroke="#19A93E"/>
<text x="150" y="64" fill="#14532D" font-size="12" text-anchor="middle">Σ(1,3,6,7)</text>
<text x="150" y="82" fill="#138530" font-size="9" text-anchor="middle">rows where F = 1</text>
<text x="300" y="76" fill="#6D28D9" font-size="20" font-family="Inter">⇄</text>
<rect x="360" y="44" width="240" height="48" rx="7" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="480" y="64" fill="#0B2545" font-size="12" text-anchor="middle">Π(0,2,4,5)</text>
<text x="480" y="82" fill="#475569" font-size="9" text-anchor="middle">missing indices = rows where F = 0</text>
<line x1="262" y1="66" x2="350" y2="66" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#l05h)"/>
<text x="330" y="128" fill="#B45309" font-size="10" text-anchor="middle" font-family="Inter">Swap Σ with Π and list the numbers missing from the original form</text>
</svg>""", "قاعدة التحويل بين الصيغتين القياسيتين"),
                ("note", "amber", "<b>تحذير من فخ:</b> الأرقام في <span class='mono'>Π</span> هي <b>الغائبة</b> من <span class='mono'>Σ</span> وليست نفسها. إذا كان <span class='mono'>Σ(1,3,6,7)</span> فإن <span class='mono'>Π</span> تأخذ <span class='mono'>0,2,4,5</span>.", "Missing indices"),
                ("drill", {"title": "تدريب سريع — Canonical", "en": "Quick Drill — answers in green", "items": [
                    ("الصيغة القياسية هي؟", "Σ مينترمات أو Π ماكسترمات"),
                    ("إن <span class='mono'>F=Σ(1,4,7)</span> فإن <span class='mono'>Π</span>؟", "<span class='mono'>(0,2,3,5,6)</span>"),
                    ("صفوف 0 تعطي؟", "ماكسترمات"),
                    ("<span class='mono'>F=xy+x'z</span> عند <span class='mono'>001</span>؟", "<span class='mono'>1</span>")]}),
            ],
            "traps": [
                "كتابة نفس الأرقام في <span class='mono'>Π</span> كما في <span class='mono'>Σ</span>.",
                "نسيان أحد الصفوف ذات الناتج صفر عند تكوين الماكسترمات.",
                "اعتبار <span class='mono'>Π</span> تعني <span class='mono'>OR</span> للماكسترمات (الصحيح <span class='mono'>AND</span>).",
            ],
            "memory": [
                "<span class='mono'>F=xy+x'z=Σ(1,3,6,7)=Π(0,2,4,5)</span>.",
                "Σ تجمع صفوف 1 · Π تضرب صفوف 0.",
                "مجموعة الأرقام تكمل بعضها من 0 إلى <span class='mono'>2ⁿ−1</span>.",
            ],
        },
        {
            "title_ar": "الدوائر ذات المستويين: SOP وPOS",
            "title_en": "Two-Level SOP & POS Circuits — slides 29–33",
            "blocks": [
                ("p", "لكل تعبير منطقي تمثيل من مستويين <span class='en'>(2-level format)</span>. في <span class='en'>SOP</span> تظهر بوابات <span class='mono'>AND</span> في المستوى الأول ثم بوابة <span class='mono'>OR</span> واحدة في المستوى الثاني. وفي <span class='en'>POS</span> ينعكس الترتيب: بوابات <span class='mono'>OR</span> ثم بوابة <span class='mono'>AND</span> واحدة."),
                ("svg", """<svg viewBox="0 0 660 160" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05i" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#138530" font-size="10" font-weight="700" font-family="Inter">(a) SOP: AND terms → one OR</text>
<text x="350" y="18" fill="#1D4E89" font-size="10" font-weight="700" font-family="Inter">(b) POS: OR sums → one AND</text>
<g fill="#E8F8EE" stroke="#19A93E"><rect x="26" y="44" width="60" height="24" rx="4"/><rect x="26" y="88" width="60" height="24" rx="4"/><rect x="146" y="64" width="50" height="26" rx="4"/></g>
<g font-size="9" fill="#14532D" text-anchor="middle"><text x="56" y="60">AND</text><text x="56" y="104">AND</text><text x="171" y="81">OR</text></g>
<g stroke="#19A93E"><line x1="86" y1="56" x2="146" y2="74"/><line x1="86" y1="100" x2="146" y2="80"/></g>
<line x1="196" y1="77" x2="250" y2="77" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l05i)"/>
<text x="256" y="81" fill="#14532D" font-size="10">F₁ = y' + x'y'z + xy</text>
<g fill="#EAF3FC" stroke="#1D4E89"><rect x="380" y="44" width="60" height="24" rx="4"/><rect x="380" y="88" width="60" height="24" rx="4"/><rect x="500" y="64" width="52" height="26" rx="4"/></g>
<g font-size="9" fill="#0B2545" text-anchor="middle"><text x="410" y="60">OR</text><text x="410" y="104">OR</text><text x="526" y="81">AND</text></g>
<g stroke="#1D4E89"><line x1="440" y1="56" x2="500" y2="74"/><line x1="440" y1="100" x2="500" y2="80"/></g>
<line x1="552" y1="77" x2="600" y2="77" stroke="#1D4E89" stroke-width="1.4" marker-end="url(#l05i)"/>
<text x="380" y="138" fill="#1D4E89" font-size="10" font-family="Inter">F₂ = (x+y')(x'+z) — OR gates then a single AND gate</text>
<text x="26" y="138" fill="#138530" font-size="10" font-family="Inter">Single literals enter the OR gate directly</text>
</svg>""", "بنية SOP وPOS من مستويين"),
                ("table", {"head": ["الخاصية", "<span class='en'>SOP</span>", "<span class='en'>POS</span>"], "rows": [
                    ["وحدة المستوى الأول", "حد حاصل ⇒ <span class='mono'>AND</span>", "حد جمع ⇒ <span class='mono'>OR</span>"],
                    ["بوابة المستوى الثاني", "<span class='mono'>OR</span> واحدة", "<span class='mono'>AND</span> واحدة"],
                    ["مثال", "<span class='mono'>xy+x'z</span>", "<span class='mono'>(x+y')(x'+z)</span>"],
                    ["الاستخدام الصناعي", "الأكثر شيوعاً", "أقل شيوعاً"],
                ], "cls": "compact", "widths": ["30%", "35%", "35%"]}),
                ("example", {"title": "مثال إضافي — تحويل POS إلى SOP", "en": "Two-level", "steps": [
                    "المعطى <span class='mono'>F=(x+y')(x'+z)</span>.",
                    "نفك التوزيع: <span class='mono'>F=xx'+xz+x'y'+y'z</span>.",
                    "نحذف <span class='mono'>xx'=0</span> ⇒ <span class='mono'>F=xz+x'y'+y'z</span>.",
                    "حد <span class='mono'>y'z</span> هو حدّ <span class='en'>consensus</span> زائد ⇒ <span class='mono'>F=xz+x'y'</span> (حدّان).",
                ], "answer": "<span class='mono'>(x+y')(x'+z)=xz+x'y'</span>", "warn": "لا تنسَ إلغاء حدّ الـ <span class='en'>consensus</span> عند أبسط صيغة."}),
                ("note", "green", "<b>حقيقة ختامية:</b> كل التعابير المنطقية قابلة للتمثيل بصيغة مستويين، ويمكن تصغيرها إلى تمثيل مستويين أقل ما يمكن. لكن صيغة <span class='en'>SOP</span> هي الأكثر استخداماً في الصناعة.", "Two-level facts"),
                ("drill", {"title": "تدريب سريع — Two-Level", "en": "Quick Drill — answers in green", "items": [
                    ("بوابة المستوى الثاني في SOP؟", "<span class='mono'>OR</span> واحدة"),
                    ("بوابة المستوى الثاني في POS؟", "<span class='mono'>AND</span> واحدة"),
                    ("<span class='mono'>(x+y')(x'+z)=?</span>", "<span class='mono'>xz+x'y'</span>"),
                    ("أي صيغة الأكثر صناعياً؟", "<span class='en'>SOP</span>")]}),
            ],
            "traps": [
                "عكس ترتيب البوابات بين <span class='en'>SOP</span> و<span class='en'>POS</span>.",
                "نسيان أن الحد ذو الرمز الواحد يدخل البوابة النهائية مباشرة.",
                "الإبقاء على حدّ الـ <span class='en'>consensus</span> في الناتج المبسّط.",
            ],
            "memory": [
                "<span class='en'>SOP</span>: AND ثم OR · <span class='en'>POS</span>: OR ثم AND.",
                "كل تعبير له تمثيل من مستويين.",
                "<span class='mono'>(x+y')(x'+z)=xz+x'y'</span>.",
            ],
        },
        {
            "title_ar": "مسائل جامعة شاملة — من الجدول إلى الدائرة",
            "title_en": "Comprehensive Worked Problems — slides 9, 28 & Exam Level",
            "blocks": [
                ("p", "هذه الصفحة تجمع سلسلة العمل كاملة في مسألة واحدة: من جدول الحقيقة إلى <span class='en'>SOP</span>، ثم إلى الصيغة القياسية، ثم التبسيط، ثم <span class='en'>POS</span>، ثم الدائرة. تمرّن عليها كاملة قبل الاختبار."),
                ("example", {"title": "المسألة 1 — الدالة <span class='mono'>G=xyz+xyz'+x'yz</span>", "en": "Full chain", "steps": [
                    "الصفوف ذات الناتج 1: <span class='mono'>011,110,111</span> ⇒ <span class='mono'>G=Σ(3,6,7)</span>.",
                    "الصفوف ذات الناتج 0: <span class='mono'>0,1,2,4,5</span> ⇒ <span class='mono'>G=Π(0,1,2,4,5)</span>.",
                    "التبسيط الجبري: <span class='mono'>G=xy+yz</span> (3 حدود و8 رموز ⇒ 2 حدّان و4 رموز).",
                    "المكمل: <span class='mono'>G'=Σ(0,1,2,4,5)=(x+y+z)(x+y+z')(x+y'+z)(x'+y+z)(x'+y+z')</span>.",
                ], "answer": "<span class='mono'>Σ(3,6,7) = Π(0,1,2,4,5) = xy+yz</span> بعد التبسيط"}),
                ("example", {"title": "المسألة 2 — <span class='mono'>F=x(y+z')</span> حتى النهاية", "en": "Extra worked", "steps": [
                    "من الجدول: <span class='mono'>F=1</span> عند <span class='mono'>100,110,111</span> ⇒ <span class='mono'>F=Σ(4,6,7)</span>.",
                    "التفصيل: <span class='mono'>F=xy'z'+xyz'+xyz</span>.",
                    "التبسيط: <span class='mono'>xy'z'+xyz'=xz'(y'+y)=xz'</span>، ثم <span class='mono'>xz'+xyz=xz'+xy</span> ⇒ <span class='mono'>F=xy+xz'</span>.",
                    "تحقق: عند <span class='mono'>111</span> ⇒ <span class='mono'>xy+xz'=1</span> ✓؛ عند <span class='mono'>101</span> ⇒ <span class='mono'>xy+xz'=0</span> ✓.",
                ], "answer": "<span class='mono'>x(y+z') = Σ(4,6,7) = xy+xz'</span>", "warn": "انتبه: <span class='mono'>xyz</span> ممتصّ في <span class='mono'>xy+xz'</span> بعد التبسيط، فلا يبقى حدّ ثالث."}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l05j" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">The full exam chain</text>
<g font-size="9.5" fill="#0B2545" text-anchor="middle"><text x="60" y="70">Truth table</text><text x="60" y="86">F column</text></g>
<rect x="14" y="104" width="92" height="28" rx="5" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="60" y="122" fill="#5B21B6" font-size="10" text-anchor="middle">rows 4,6,7</text>
<line x1="108" y1="116" x2="158" y2="116" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l05j)"/>
<rect x="164" y="104" width="108" height="28" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="218" y="122" fill="#0B2545" font-size="10" text-anchor="middle">SOP + Σ(4,6,7)</text>
<line x1="274" y1="116" x2="324" y2="116" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l05j)"/>
<rect x="330" y="104" width="104" height="28" rx="5" fill="#E8F8EE" stroke="#19A93E"/>
<text x="382" y="122" fill="#14532D" font-size="10" text-anchor="middle">simplify → xy+xz'</text>
<line x1="436" y1="116" x2="486" y2="116" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l05j)"/>
<rect x="492" y="104" width="150" height="28" rx="5" fill="#FFFBEB" stroke="#B45309"/>
<text x="567" y="122" fill="#B45309" font-size="10" text-anchor="middle">Π(0,1,2,3,5) + circuit</text>
<text x="330" y="70" fill="#475569" font-size="10" text-anchor="middle" font-family="Inter">Every arrow must preserve the output column — verify at each step</text>
</svg>""", "سلسلة العمل الكاملة في المسألة"),
                ("table", {"head": ["المفهوم", "القاعدة السريعة"], "rows": [
                    ["<span class='en'>SOP</span>", "صفوف 1 ⇒ حواصل ⇒ <span class='mono'>OR</span>"],
                    ["<span class='en'>POS</span>", "صفوف 0 ⇒ مجاميع ⇒ <span class='mono'>AND</span>"],
                    ["<span class='mono'>Σ ↔ Π</span>", "بدّل الرمز واكتب الأرقام الغائبة"],
                    ["التكلفة", "عدد الحدود + عدد الرموز"],
                ], "cls": "compact", "widths": ["32%", "68%"]}),
                ("note", "red", "<b>أخطاء قاتلة:</b> اعتبار <span class='mono'>x(y+z')</span> يساوي <span class='mono'>xy+z'</span> (لا — <span class='mono'>x</span> يضرب كلا الحدّين)، وظن أن <span class='mono'>Σ(4,6,7)</span> يبقى ثلاثة حدود بعد التبسيط (الصحيح حدّان <span class='mono'>xy+xz′</span>).", "Final traps"),
                ("drill", {"title": "تدريب سريع — Comprehensive", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>Σ(4,6,7)</span> يبسّط إلى؟", "<span class='mono'>xy+xz'</span>"),
                    ("<span class='mono'>Π</span> المقابل لـ <span class='mono'>Σ(4,6,7)</span>؟", "<span class='mono'>(0,1,2,3,5)</span>"),
                    ("<span class='mono'>G=Σ(3,6,7)</span> يبسّط إلى؟", "<span class='mono'>xy+yz</span>"),
                    ("مقياس تكلفة الدائرة؟", "الحدود + الرموز")]}),
            ],
            "traps": [
                "توزيع <span class='mono'>x(y+z')</span> بشكل خاطئ إلى <span class='mono'>xy+z'</span>.",
                "الظن أن كل صفّ 1 يعطي حداً نهائياً بعد التبسيط.",
                "اعتبار <span class='mono'>Π</span> و<span class='mono'>Σ</span> نفس مجموعة الأرقام.",
            ],
            "memory": [
                "<span class='mono'>x(y+z')=Σ(4,6,7)=xy+xz'</span>.",
                "<span class='mono'>G=Σ(3,6,7)=xy+yz</span>.",
                "تحقق دائماً من عمود الناتج بعد كل خطوة.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "كم عدد المينترمات لدالة من ثلاثة متغيرات؟",
         "options": ["<span class='mono'>3</span>", "<span class='mono'>6</span>", "<span class='mono'>8</span>", "<span class='mono'>9</span>"], "answer": 2,
         "sol": "عدد المينترمات = <span class='mono'>2ⁿ</span> حيث <span class='mono'>n=3</span>، إذن <span class='mono'>2³=8</span> مينترماً من <span class='mono'>m0</span> إلى <span class='mono'>m7</span>."},
        {"cat": "MCQ", "q": "الصيغة المبسّطة للتعبير <span class='mono'>xyz+xyz'+x'yz</span> هي:",
         "options": ["<span class='mono'>xy+x'z</span>", "<span class='mono'>xy+yz</span>", "<span class='mono'>xz+yz</span>", "<span class='mono'>x'y+xz</span>"], "answer": 1,
         "sol": "نكرّر <span class='mono'>xyz</span> ثم نجمع: <span class='mono'>xy(z+z')+yz(x+x')=xy·1+yz·1=xy+yz</span>."},
        {"cat": "MCQ", "q": "إذا كان <span class='mono'>F=Σ(1,3,6,7)</span> فإن صيغة الماكسترمات هي:",
         "options": ["<span class='mono'>Π(0,2,4,5)</span>", "<span class='mono'>Π(0,1,2,4)</span>", "<span class='mono'>Π(2,4,5,6)</span>", "<span class='mono'>Π(0,2,4,6)</span>"], "answer": 0,
         "sol": "نبدّل <span class='mono'>Σ</span> بـ <span class='mono'>Π</span> ونكتب الأرقام الغائبة من المجموعة <span class='mono'>0…7</span>، وهي <span class='mono'>0,2,4,5</span>."},
        {"cat": "MCQ", "q": "تركيب دائرة <span class='en'>SOP</span> من مستويين هو:",
         "options": ["<span class='mono'>OR</span> ثم <span class='mono'>AND</span>", "<span class='mono'>AND</span> ثم <span class='mono'>OR</span>", "<span class='mono'>NOT</span> ثم <span class='mono'>AND</span>", "<span class='mono'>XOR</span> ثم <span class='mono'>OR</span>"], "answer": 1,
         "sol": "كل حدّ حاصل يُنفَّذ ببوابة <span class='mono'>AND</span> في المستوى الأول، ثم تُجمع المخارج ببوابة <span class='mono'>OR</span> واحدة في المستوى الثاني."},

        {"cat": "TF", "q": "في المينترم، البت <span class='mono'>0</span> يعني أن المتغير يكتب غير مكمّل.",
         "answer": False,
         "sol": "خطأ. في المينترم البت <span class='mono'>0</span> يعني المتغير مكمّلاً: الصف <span class='mono'>001</span> يعطي <span class='mono'>x'y'z</span>. أما غير المكمّل فيقابل البت <span class='mono'>1</span>."},
        {"cat": "TF", "q": "كل ماكسترم هو مكمّل المينترم الذي يحمل الرقم نفسه.",
         "answer": True,
         "sol": "صح. بتطبيق دي مورغان: <span class='mono'>(xy'z)'=x'+y+z'</span>، ولذلك <span class='mono'>M₅=(m₅)'</span> و<span class='mono'>m₅=(M₅)'</span>."},
        {"cat": "TF", "q": "التعبير <span class='mono'>(x+z')(y'+z')</span> مكتوب بصيغة حاصل المجاميع <span class='en'>POS</span>.",
         "answer": True,
         "sol": "صح. هو حاصل (<span class='mono'>AND</span>) لمجاميع (<span class='mono'>OR</span>)، وهو مكمل الدالة <span class='mono'>x'z+yz</span> بعد تطبيق دي مورغان مرتين."},
        {"cat": "TF", "q": "دائرة <span class='en'>SOP</span> من مستويين تبدأ ببوابات <span class='mono'>OR</span> وتنتهي ببوابة <span class='mono'>AND</span>.",
         "answer": False,
         "sol": "خطأ. هذا وصف دائرة <span class='en'>POS</span>. دائرة <span class='en'>SOP</span> تبدأ ببوابات <span class='mono'>AND</span> للحواصل وتنتهي ببوابة <span class='mono'>OR</span> واحدة."},

        {"cat": "CALC", "q": "بسّط التعبير <span class='mono'>xyz+xyz'+x'yz</span>.",
         "answers": ["xy+yz", "yz+xy", "xy+yz"], "ph": "مثال: xy+yz",
         "sol": "الخطوة 1: نضيف نسخة من <span class='mono'>xyz</span> لأن <span class='mono'>a+a=a</span>. الخطوة 2: <span class='mono'>xy(z+z')+yz(x+x')</span>. الخطوة 3: <span class='mono'>z+z'=1</span> و<span class='mono'>x+x'=1</span>. الخطوة 4: <span class='mono'>xy·1+yz·1=xy+yz</span>."},
        {"cat": "CALC", "q": "أوجد مكمل الدالة <span class='mono'>F=x'z+yz</span>.",
         "answers": ["(x+z')(y'+z')", "(x+z')(y'+z')"], "ph": "صيغة POS",
         "sol": "الخطوة 1: <span class='mono'>F'=(x'z+yz)'</span>. الخطوة 2: دي مورغان ⇒ <span class='mono'>(x'z)'(yz)'</span>. الخطوة 3: مرة أخرى ⇒ <span class='mono'>(x''+z')(y'+z')</span>. الخطوة 4: <span class='mono'>x''=x</span> ⇒ <span class='mono'>F'=(x+z')(y'+z')</span>."},
        {"cat": "CALC", "q": "اكتب الماكسترم <span class='mono'>M₅</span> للمتغيرات <span class='mono'>x,y,z</span>.",
         "answers": ["x'+y+z'", "x'+y+z'"], "ph": "مثال: x'+y+z'",
         "sol": "الرقم 5 بالثنائي <span class='mono'>101</span>. في الماكسترم البت 1 يعطي متغيراً مكمّلاً والبت 0 يعطي متغيراً غير مكمّل: <span class='mono'>x'+y+z'</span>. التحقق: <span class='mono'>(m₅)'=(xy'z)'=x'+y+z'</span>."},
        {"cat": "CALC", "q": "كم بوابة <span class='mono'>AND</span> وكم بوابة <span class='mono'>OR</span> نحتاج لتنفيذ <span class='mono'>F=xy+yz</span> بصيغة <span class='en'>SOP</span>؟ اكتب: عدد AND ثم فاصلة ثم عدد OR.",
         "answers": ["2,1"], "ph": "مثال: 2,1",
         "sol": "التعبير حدّان: <span class='mono'>xy</span> و<span class='mono'>yz</span>، لذا نحتاج بوابتَي <span class='mono'>AND</span>، ثم بوابة <span class='mono'>OR</span> واحدة لجمع مخرجهما. المجموع 3 بوابات."},

        {"cat": "ANALYSIS", "q": "لدالة <span class='mono'>G</span> ثلاثة متغيرات ناتجها 1 عند الصفوف <span class='mono'>011,110,111</span>. أكمل التحليل.",
         "fields": [
             {"label": "<span class='mono'>SOP</span>", "answers": ["xyz+xyz'+x'yz", "x'yz+xyz'+xyz"], "ph": "اكتب الحدود"},
             {"label": "<span class='mono'>Σ</span>", "answers": ["3,6,7", "367"], "ph": "3,6,7"},
             {"label": "<span class='mono'>Π</span>", "answers": ["0,1,2,4,5", "01245"], "ph": "0,1,2,4,5"}],
         "sol": "الصف <span class='mono'>011</span> ⇒ <span class='mono'>x'yz</span>، و<span class='mono'>110</span> ⇒ <span class='mono'>xyz'</span>، و<span class='mono'>111</span> ⇒ <span class='mono'>xyz</span>. إذن <span class='mono'>G=Σ(3,6,7)</span>. الأرقام الغائبة من 0 إلى 7 هي <span class='mono'>0,1,2,4,5</span> فهي تُكتب في <span class='mono'>Π</span>."},
        {"cat": "ANALYSIS", "q": "بالنسبة إلى <span class='mono'>F=xy+x'z</span> حدد الصيغتين القياسيتين وعدد الرموز في الصيغة المبسّطة.",
         "fields": [
             {"label": "<span class='mono'>Σ</span>", "answers": ["1,3,6,7", "1367"], "ph": "1,3,6,7"},
             {"label": "<span class='mono'>Π</span>", "answers": ["0,2,4,5", "0245"], "ph": "0,2,4,5"},
             {"label": "عدد الرموز", "answers": ["4", "four"], "ph": "عدد"}],
         "sol": "نملأ الجدول: <span class='mono'>F=1</span> عند <span class='mono'>001,011,110,111</span> ⇒ <span class='mono'>Σ(1,3,6,7)</span>، والباقي <span class='mono'>0,2,4,5</span> ⇒ <span class='mono'>Π(0,2,4,5)</span>. التعبير <span class='mono'>xy+x'z</span> فيه حدّان و4 رموز."},
        {"cat": "ANALYSIS", "q": "للدالة <span class='mono'>F=x(y+z')</span> احسب قيمتها عند الصفوف <span class='mono'>101</span> و<span class='mono'>110</span> و<span class='mono'>111</span> بالترتيب.",
         "fields": [
             {"label": "عند 101", "answers": ["0"], "ph": "0 أو 1"},
             {"label": "عند 110", "answers": ["1"], "ph": "0 أو 1"},
             {"label": "عند 111", "answers": ["1"], "ph": "0 أو 1"}],
         "sol": "عند <span class='mono'>101</span>: <span class='mono'>y=0</span> و<span class='mono'>z'=0</span> ⇒ <span class='mono'>F=1·0=0</span>. عند <span class='mono'>110</span>: <span class='mono'>z'=1</span> ⇒ <span class='mono'>F=1·1=1</span>. عند <span class='mono'>111</span>: <span class='mono'>y=1</span> ⇒ <span class='mono'>F=1·1=1</span>."},

        {"cat": "DESIGN", "q": "صمّم دائرة <span class='en'>SOP</span> من مستويين للدالة <span class='mono'>F=xy+yz</span> واكتب التعبير المنفَّذ.",
         "answers": ["xy+yz", "yz+xy"], "ph": "التعبير",
         "sol": "ننفّذ <span class='mono'>xy</span> ببوابة <span class='mono'>AND</span> و<span class='mono'>yz</span> ببوابة <span class='mono'>AND</span> أخرى، ثم نجمع المخرجين ببوابة <span class='mono'>OR</span> واحدة. التعبير: <span class='mono'>F=xy+yz</span> — مستويان فقط."},
        {"cat": "DESIGN", "q": "حوّل الدالة <span class='mono'>F=x'z+yz</span> إلى صيغة <span class='en'>POS</span> لكتابتها بدائرة <span class='en'>OR-AND</span>.",
         "answers": ["(x+z')(y'+z')", "(y'+z')(x+z')"], "ph": "صيغة POS",
         "sol": "نأخذ المكمل: <span class='mono'>(x'z+yz)'=(x+z')(y'+z')</span>. بما أن مكمل المكمل يعيد الدالة، فإن <span class='mono'>F=(x+z')(y'+z')</span> هي صيغة <span class='en'>POS</span> المطلوبة."},
        {"cat": "DESIGN", "q": "اكتب أدنى صيغة <span class='en'>SOP</span> للدالة <span class='mono'>F=(x+y')(x'+z)</span>.",
         "answers": ["xz+x'y'", "x'y'+xz"], "ph": "SOP",
         "sol": "نفك التوزيع: <span class='mono'>F=xx'+xz+x'y'+y'z=xz+x'y'+y'z</span>. حد <span class='mono'>y'z</span> هو حدّ <span class='en'>consensus</span> زائد فيُحذف ⇒ <span class='mono'>F=xz+x'y'</span> (حدّان، 4 رموز)."},

        {"cat": "TRAP", "q": "طالب كتب: <span class='mono'>xyz+xyz'+x'yz=xy+xz</span>. حدّد الخطأ والناتج الصحيح.",
         "answers": ["xy+yz", "yz+xy", "الصحيح xy+yz"], "ph": "التصحيح",
         "sol": "الخطأ في الحد الثاني: تجميع <span class='mono'>xyz+x'yz=yz(x+x')=yz</span> وليس <span class='mono'>xz</span>. الإضافة الصحيحة: <span class='mono'>xy(z+z')+yz(x+x')=xy+yz</span>."},
        {"cat": "TRAP", "q": "طالب كتب مكمل الدالة <span class='mono'>x'z+yz</span> هكذا: <span class='mono'>(x'+z)(y+z')</span>. صحّح له.",
         "answers": ["(x+z')(y'+z')", "(y'+z')(x+z')"], "ph": "التصحيح",
         "sol": "الطالب لم يكمّل الرموز. الصحيح: <span class='mono'>(x'z+yz)'=(x''+z')(y'+z')=(x+z')(y'+z')</span>. التحقق: عند <span class='mono'>001</span> الدالة الأصلية 1 فمكملها يجب أن يكون 0، والتعبير الصحيح يعطي <span class='mono'>(0+0)(1+0)=0</span> ✓."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["الصيغة", "القاعدة", "الدائرة"], "rows": [
                    ["<span class='en'>SOP</span>", "صفوف 1 ⇒ <span class='mono'>Σ</span>", "AND ثم OR"],
                    ["<span class='en'>POS</span>", "صفوف 0 ⇒ <span class='mono'>Π</span>", "OR ثم AND"],
                    ["التحويل", "بدّل الرمز + الأرقام الغائبة", "<span class='mono'>Σ(a) ⇄ Π(not a)</span>"],
                    ["المكمل", "بدّل العملية وكمّل الرمز", "دي مورغان"],
                ], "cls": "compact"})],
                [("table", {"head": ["دالة", "Σ", "Π", "المبسّطة"], "rows": [
                    ["<span class='mono'>G</span>", "<span class='mono'>3,6,7</span>", "<span class='mono'>0,1,2,4,5</span>", "<span class='mono'>xy+yz</span>"],
                    ["<span class='mono'>F₁</span>", "<span class='mono'>1,4,7</span>", "<span class='mono'>0,2,3,5,6</span>", "<span class='mono'>—</span>"],
                    ["<span class='mono'>F₂</span>", "<span class='mono'>3,5,6,7</span>", "<span class='mono'>0,1,2,4</span>", "<span class='mono'>—</span>"],
                    ["<span class='mono'>xy+x'z</span>", "<span class='mono'>1,3,6,7</span>", "<span class='mono'>0,2,4,5</span>", "<span class='mono'>xy+x'z</span>"],
                ], "cls": "compact"})]
            ], "1.2fr 1fr"),
            ("formula", "2ⁿ minterms &nbsp;·&nbsp; Mⱼ=(mⱼ)' &nbsp;·&nbsp; (a+b)'=a'b' &nbsp;·&nbsp; (ab)'=a'+b'"),
            ("note", "green", "<b>حقائق للحفظ:</b> مينترم = حاصل قياسي، ماكسترم = مجاميع قياسية. رقم كل منهما = رقم الصف في جدول الحقيقة. أي دالة = مجموع مينترماتها = حاصل ماكسترماتها.", "Core facts"),
            ("note", "red", "<b>أخطر الأخطاء:</b><ol class='clean'><li>عكس قاعدة النفي بين المينترم والماكسترم.</li><li>كتابة نفس الأرقام في <span class='mono'>Σ</span> و<span class='mono'>Π</span>.</li><li>نسيان <span class='mono'>a+a'=1</span> في التبسيط.</li><li>توزيع <span class='mono'>x(y+z')</span> خطأً.</li><li>اعتبار <span class='mono'>SOP</span> يبدأ بـ <span class='mono'>OR</span>.</li></ol>", "Top 5 traps"),
            ("note", "amber", "<b>طريقة التحقق الذهبية:</b> بعد كل تحويل أو تبسيط، عوّض بصفّين على الأقل من جدول الحقيقة وقارن الناتج القديم بالجديد. أي اختلاف يعني خطوة خاطئة.", "Golden check"),
        ]
    },
    "lab": {
        "title": "🧪 معمل المينترمات والصيغ القياسية — Minterm / Maxterm / SOP–POS Lab",
        "note": "أدخل أرقام الصفوف التي ناتجها 1 واختر عدد المتغيرات. يعرض المعمل المينترمات والماكسترمات، والصيغتين <span class='en'>SOP</span> و<span class='en'>POS</span>، وجدول الحقيقة كاملاً، وقيمة الدالة عند الصف الذي تختاره.",
        "controls": """<div class="lab-field"><label>One-indices / أرقام الآحاد</label><input id="lmIdx" value="1,3,6,7"></div>
<div class="lab-field"><label>Variables / عدد المتغيرات</label><select id="lmN"><option value="2">2 (x,y)</option><option value="3" selected>3 (x,y,z)</option><option value="4">4 (x,y,z,w)</option></select></div>
<div class="lab-field"><label>Form / الشكل المطلوب</label><select id="lmForm"><option value="both">SOP and POS</option><option value="sop">SOP only</option><option value="pos">POS only</option></select></div>
<div class="lab-field"><label>Check row / صف للتحقق (bins)</label><input id="lmRow" value="110"></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, idxI=D.getElementById('lmIdx'), nI=D.getElementById('lmN'),
        fI=D.getElementById('lmForm'), rI=D.getElementById('lmRow'), out=D.getElementById('labOut');
  const names=['x','y','z','w'];
  function constMin(k,v){let s='';for(let i=0;i<v;i++){const bit=(k>>(v-1-i))&1;s+=bit?names[i]:names[i]+"'";}return s;}
  function constMax(k,v){let s='';for(let i=0;i<v;i++){const bit=(k>>(v-1-i))&1;s+=bit?names[i]+"'":names[i];}return s;}
  function bits(k,v){let s='';for(let i=v-1;i>=0;i--)s+=((k>>i)&1);return s;}
  function run(){
    const v=+nI.value, N=1<<v;
    const ones=(idxI.value.match(/\d+/g)||[]).map(Number).filter(k=>k>=0&&k<N);
    const set=new Set(ones), zeros=[];
    for(let k=0;k<N;k++) if(!set.has(k)) zeros.push(k);
    let t='Variables: '+names.slice(0,v).join(', ')+'   rows: '+N+'\n';
    t+='Σ indices: ['+ones.join(', ')+']\nΠ indices: ['+zeros.join(', ')+']\n\n';
    if(fI.value==='both'||fI.value==='sop'){
      t+='SOP (sum of minterms) =\n  '+ones.map(k=>'m'+k+'='+constMin(k,v)).join(' + ')+'\n';
      t+='  F = Σ('+ones.join(',')+')\n\n';
    }
    if(fI.value==='both'||fI.value==='pos'){
      t+='POS (product of maxterms) =\n  '+zeros.map(k=>'M'+k+'='+constMax(k,v)).join(' · ')+'\n';
      t+='  F = Π('+zeros.join(',')+')\n\n';
    }
    t+='Truth table (x ... → F):\n';
    for(let k=0;k<N;k++) t+='  '+bits(k,v)+'   '+(set.has(k)?1:0)+'\n';
    const rb=(rI.value.trim().match(/[01]+/)||[''])[0];
    if(rb && rb.length===v){const k=parseInt(rb,2);t+='\nRow '+rb+' = index '+k+' → F = '+(set.has(k)?1:0);}
    else t+='\nEnter a '+v+'-bit binary row to check its value.';
    out.textContent=t;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{idxI.value='1,3,6,7';nI.value='3';fI.value='both';rI.value='110';out.textContent='—';run();});
  run();
})();
""",
}
