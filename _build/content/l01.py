# -*- coding: utf-8 -*-
"""Lecture 01 — Number Systems & Binary Arithmetic (slides 1–37)."""

LECTURE = {
    "num": 1,
    "title_ar": "أنظمة الأعداد والعمليات الثنائية",
    "title_en": "Number Systems, Base Conversions & Binary Arithmetic",
    "slides": 37,
    "topics": ["Decimal", "Binary", "Octal", "Hexadecimal", "Base Conversion", "Binary + − ×"],
    "objectives": [
        "التمييز بين الأنظمة الموضعية (positional) وشرح معنى الوزن <span class='en'>weight</span> لكل خانة.",
        "التحويل الكامل بين عشري/ثنائي/ثماني/ست عشري للأعداد الصحيحة والكسور بخطوات قسمة/ضرب كاملة.",
        "إتقان التجميع السريع 3-bit و4-bit والتحويل المباشر 16↔2↔8.",
        "إجراء الجمع والطرح والضرب الثنائي مع الحمل/الاستلاف والتحقق العشري.",
        "تفادي فخاخ الاختبار: اتجاه قراءة الباقي، الكسور غير المنتهية، والأعداد غير الصالحة في أساس معين.",
    ],
    "pages": [
        {
            "title_ar": "ما النظام الرقمي؟ ولماذا ثنائي؟",
            "title_en": "Digital Systems & Why Binary — slides 1–4",
            "blocks": [
                ("p", "النظام الرقمي (digital system) يتعامل مع <b>كميات منفصلة</b> (discrete amounts) وليس متصلة. كل قيمة تُرمَّز بسلسلة محدودة من الرموز، والرمز الواحد في الثنائي يسمى <b>بت</b> <span class='en'>(bit = binary digit)</span>."),
                ("cols", [
                    [("note", "sky", "<b>أمثلة على كميات منفصلة:</b><ul class='clean'><li>الأرقام 0–9.</li><li>الحروف A–Z.</li><li>عدد 23975.32.</li><li>تعليمات الحاسوب (instructions).</li></ul>", "Discrete quantities")],
                    [("note", "green", "<b>لماذا 0 و1 فقط؟</b><ul class='clean'><li>سهل تمثيله كهربائياً: جهد عالٍ/منخفض.</li><li>مفتاح مفتوح/مغلق (switch).</li><li>تيار موجود/غير موجود.</li><li>دائرة تعمل/لا تعمل.</li></ul>", "Physical mapping")]
                ], "1fr 1fr"),
                ("p", "الحاسوب الرقمي يبني كل شيء من هذه القيم المنفصلة: الأعداد، الحروف، التعليمات، وحتى الصور والصوت بعد الترميز. لذلك فإن <b>فهم الأعداد</b> هو أول خطوة لفهم الدوائر (circuits) وبناء الآلات الحاسبة (computing machines)."),
                ("svg", """<svg viewBox="0 0 660 132" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="ar1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="6" y="18" width="150" height="42" rx="7" fill="#0B2545"/>
<text x="81" y="36" fill="#86EFAC" font-size="11" font-weight="700" text-anchor="middle">REAL WORLD</text>
<text x="81" y="50" fill="#fff" font-size="9" text-anchor="middle">voltage, switch, light</text>
<rect x="196" y="18" width="150" height="42" rx="7" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="271" y="36" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">SAMPLING</text>
<text x="271" y="50" fill="#334155" font-size="9" text-anchor="middle">discrete levels</text>
<rect x="386" y="18" width="150" height="42" rx="7" fill="#E8F8EE" stroke="#19A93E"/>
<text x="461" y="36" fill="#138530" font-size="11" font-weight="700" text-anchor="middle">ENCODING</text>
<text x="461" y="50" fill="#14532D" font-size="9" text-anchor="middle">0 / 1 bits</text>
<rect x="576" y="18" width="78" height="42" rx="7" fill="#0B2545"/>
<text x="615" y="44" fill="#fff" font-size="12" font-weight="700" text-anchor="middle">1101</text>
<line x1="158" y1="39" x2="192" y2="39" stroke="#0B2545" stroke-width="1.5" marker-end="url(#ar1)"/>
<line x1="348" y1="39" x2="382" y2="39" stroke="#0B2545" stroke-width="1.5" marker-end="url(#ar1)"/>
<line x1="538" y1="39" x2="572" y2="39" stroke="#0B2545" stroke-width="1.5" marker-end="url(#ar1)"/>
<text x="330" y="92" fill="#475569" font-size="9.5" text-anchor="middle">A digital system stores and processes only a finite set of symbols — in binary, exactly two: 0 and 1.</text>
<text x="330" y="112" fill="#138530" font-size="9.5" font-weight="700" text-anchor="middle">8 bits = 1 byte · 4 bits = 1 nibble · 1 bit = one binary digit</text>
</svg>""", "من العالم المتصل إلى التمثيل الرقمي المنفصل"),
                ("note", "amber", "<b>مصطلحات لا تُنسى:</b> <span class='en'>bit</span> = رقم ثنائي واحد؛ <span class='en'>nibble</span> = 4 بت؛ <span class='en'>byte</span> = 8 بت؛ <span class='en'>word</span> = حجم كلمة المعالج (8/16/32/64 بت).", "Terminology"),
                ("table", {"head": ["الوجه", "Analog", "Digital"], "rows": [
                    ["القيمة", "متصلة، لا نهائية الاحتمالات", "منفصلة، عدد محدود من القيم"],
                    ["المثال", "جهد الميكروفون، درجة الحرارة", "ساعة رقمية، حاسبة، CPU"],
                    ["الدقة", "تتأثر بالضوضاء (noise)", "محصّنة نسبياً بالترميز"],
                    ["التخزين", "صعب ويفقد جودته", "نسخ مطابق بلا فقد"],
                ], "cls": "compact"}),
                ("drill", {"title": "تدريب سريع — Digital Basics", "items": [("كم قيمة مختلفة يمثلها 3 بت؟","8 = 2³"), ("4 بت تُسمّى؟","nibble"), ("8 بت تُسمّى؟","byte = 256 قيمة"), ("هل الجهد الكهربائي كمية منفصلة؟","لا — متصلة، نُكمّمها لتصبح رقمية")]})],
            "traps": [
                "الخلط بين «الرقم» (digit) و«العدد» (number): 1101 عدد مكوّن من 4 أرقام ثنائية.",
                "قول «الحاسوب يفهم العشري» — الحاسوب يخزّن ويعالج ثنائياً فقط، والعشري للعرض.",
            ],
            "memory": [
                "كل شيء رقمي = 0/1؛ 8 بت = بايت، 4 بت = نايبل.",
                "النظام الرقمي = كميات منفصلة، لا قيم متصلة.",
            ],
        },
        {
            "title_ar": "الأنظمة الموضعية: العشري والثماني والثنائي",
            "title_en": "Positional Number Systems — slides 6–8",
            "blocks": [
                ("p", "في النظام الموضعي (positional system) لكل خانة <b>وزن</b> يساوي الأساس مرفوعاً لرقم الخانة. القيمة الكلية = مجموع (الرقم × الوزن). الأساس (base/radix) يحدد عدد الرموز المسموحة: عشري 10، ثماني 8، ثنائي 2."),
                ("cols", [
                    [("note", "sky", "<b>Decimal (base 10)</b><br>الرموز: 0–9. العدد 9533 يعني:<br><span class='mono'>9×10³ + 5×10² + 3×10¹ + 3×10⁰</span><br>= 9000 + 500 + 30 + 3.", "العشري")],
                    [("note", "green", "<b>Octal (base 8)</b><br>الرموز: 0–7 فقط. العدد 4534 يعني:<br><span class='mono'>4×8³ + 5×8² + 3×8¹ + 4×8⁰</span><br>= 2048 + 320 + 24 + 4 = 2396.", "الثماني")],
                    [("note", "violet", "<b>Binary (base 2)</b><br>الرموز: 0 و1 فقط. العدد 10010 يعني:<br><span class='mono'>1×2⁴ + 0×2³ + 0×2² + 1×2¹ + 0×2⁰</span><br>= 16 + 0 + 0 + 2 + 0 = 18.", "الثنائي")]
                ], "1fr 1fr 1fr"),
                ("p", "الكسر يُوزن بأسس سالبة: <span class='mono'>0.6734₁₀ = 6×10⁻¹ + 7×10⁻² + 3×10⁻³ + 4×10⁻⁴</span>. وفي الثنائي <span class='mono'>11010.11₂ = 16+8+0+2+0 + 0.5+0.25 = 26.75₁₀</span>."),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<rect x="20" y="20" width="620" height="52" rx="6" fill="#F8FAFC" stroke="#94A3B8"/>
<text x="330" y="40" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">positional weights for (1 1 0 1 . 1 0 1)₂</text>
<g font-size="12" font-weight="700" text-anchor="middle">
<text x="150" y="62" fill="#0B2545">1</text><text x="190" y="62" fill="#0B2545">1</text><text x="230" y="62" fill="#0B2545">0</text><text x="270" y="62" fill="#0B2545">1</text><text x="310" y="62" fill="#DC2626">.</text><text x="350" y="62" fill="#0B2545">1</text><text x="390" y="62" fill="#0B2545">0</text><text x="430" y="62" fill="#0B2545">1</text>
</g>
<g font-size="8.5" fill="#138530" text-anchor="middle" font-weight="700">
<text x="150" y="86">2³=8</text><text x="190" y="86">2²=4</text><text x="230" y="86">2¹=2</text><text x="270" y="86">2⁰=1</text><text x="310" y="86">point</text><text x="350" y="86">2⁻¹=.5</text><text x="390" y="86">2⁻²=.25</text><text x="430" y="86">2⁻³=.125</text>
</g>
<text x="330" y="112" fill="#0B2545" font-size="10" text-anchor="middle" font-family="Inter">8 + 4 + 0 + 1 + 0.5 + 0 + 0.125 = 13.625</text>
<text x="330" y="132" fill="#475569" font-size="8.5" text-anchor="middle" font-family="Inter">Same digits, different base ⇒ completely different value. Always write the base as a subscript.</text>
</svg>""", "الأوزان: كل خانة إلى اليسار تضرب ×2"),
                ("table", {"head": ["النظام", "Base", "الرموز المسموحة", "أكبر رقم", "مثال صالح", "مثال غير صالح"], "rows": [
                    ["Decimal", "10", "0–9", "9", "9533.6734", "—"],
                    ["Octal", "8", "0–7", "7", "4534.21", "<span class='mono'>4589</span> (8 و9 ممنوعان)"],
                    ["Binary", "2", "0,1", "1", "11010.11", "<span class='mono'>1021</span>"],
                    ["Hexadecimal", "16", "0–9, A–F", "F", "2A6F", "<span class='mono'>2G6F</span>"],
                ], "cls": "compact"}),
                ("example", {"title": "نظام أساسه 4 — (231.2)₄", "en": "Any base works the same way", "steps": [
                    "الأوزان: 4²=16, 4¹=4, 4⁰=1, 4⁻¹=0.25.",
                    "2×16 = 32؛ 3×4 = 12؛ 1×1 = 1؛ 2×0.25 = 0.5.",
                    "اجمع: 32 + 12 + 1 + 0.5 = 45.5.",
                ], "answer": "(231.2)₄ = (45.5)₁₀ — الرموز المسموحة 0–3 فقط"}),
                ("drill", {"title": "تدريب سريع — Positional Systems", "items": [("(4534)₈ = ؟","2396"), ("أكبر رقم في أساس 7؟","6"), ("(0.11)₂ = ؟","0.75"), ("(10010)₂ = ؟","18")]})],
            "traps": [
                "كتابة 4589 كعدد ثماني — الرقم 8 و9 غير موجودين في الأساس 8.",
                "نسيان أن الأساس مكتوب كعدد عشري: 10₈ تعني ثمانية وليس عشرة.",
                "حساب الكسر بأسس موجبة بدل سالبة.",
            ],
            "memory": [
                "القيمة = Σ (digit × base^position).",
                "Octal: 0–7 · Hex: 0–9 ثم A–F · Binary: 0/1.",
            ],
        },
        {
            "title_ar": "قوى الاثنين والوحدات والتمارين الأساسية",
            "title_en": "Powers of Two, Bit Groups & Slide Exercises — slides 9–11",
            "blocks": [
                ("p", "حفظ قوى الاثنين يسرّع كل تحويل ثنائي. القيم حتى 2²³ تغطي معظم أسئلة الاختبار، مع تسميات 1K و4K و1M."),
                ("table", {"head": ["2ⁿ", "Value", "2ⁿ", "Value", "2ⁿ", "Value"], "rows": [
                    ["2⁰", "1", "2⁴", "16", "2⁸", "256"],
                    ["2¹", "2", "2⁵", "32", "2⁹", "512"],
                    ["2²", "4", "2⁶", "64", "2¹⁰", "1024"],
                    ["2³", "8", "2⁷", "128", "2¹¹", "2048"],
                    ["2¹²", "4096 (4K)", "2¹³", "8192", "2¹⁴", "16,384"],
                    ["2¹⁵", "32,768", "2¹⁶", "65,536", "2¹⁷", "131,072"],
                    ["2¹⁸", "262,144", "2¹⁹", "524,288", "2²⁰", "1,048,576 (1M)"],
                    ["2²¹", "2,097,152", "2²²", "4,194,304", "2²³", "8,388,608"],
                ], "cls": "compact", "widths": ["12%", "21%", "12%", "21%", "12%", "22%"]}),
                ("p", "<b>تمرين السلايد 11 —</b> أوجد القيمة العشرية لكل عدد مع إظهار الأوزان:"),
                ("example", {"title": "Exercise 1 — (11010.11)₂", "en": "Binary → Decimal", "steps": [
                    "اكتب الأوزان من اليمين: 16, 8, 4, 2, 1.",
                    "اضرب كل بت في وزنه: 1×16 + 1×8 + 0×4 + 1×2 + 0×1.",
                    "الوزنان 2⁻¹=0.5 و2⁻²=0.25 ⇒ 0.5+0.25=0.75.",
                    "اجمع: 16 + 8 + 0 + 2 + 0 + 0.5 + 0.25 = 26.75.",
                ], "answer": "(11010.11)₂ = (26.75)₁₀"}),
                ("example", {"title": "Exercise 2 — (4021.2)₅", "en": "Base 5 → Decimal", "steps": [
                    "الأوزان: 5³=125, 5²=25, 5¹=5, 5⁰=1, 5⁻¹=0.2.",
                    "4×125 = 500؛ 0×25 = 0؛ 2×5 = 10؛ 1×1 = 1؛ 2×0.2 = 0.4.",
                    "اجمع: 500 + 0 + 10 + 1 + 0.4 = 511.4.",
                ], "answer": "(4021.2)₅ = (511.4)₁₀"}),
                ("example", {"title": "Exercise 3 — (127.4)₈", "en": "Octal → Decimal", "steps": [
                    "الأوزان: 8²=64, 8¹=8, 8⁰=1, 8⁻¹=0.125.",
                    "1×64 = 64؛ 2×8 = 16؛ 7×1 = 7؛ 4×0.125 = 0.5.",
                    "اجمع: 64 + 16 + 7 + 0.5 = 87.5.",
                ], "answer": "(127.4)₈ = (87.5)₁₀"}),
                ("note", "amber", "<b>لماذا 5⁻¹ = 0.2؟</b> لأن <span class='mono'>5⁻¹ = 1/5 = 0.2</span>. وبالمثل <span class='mono'>8⁻¹ = 0.125</span> و<span class='mono'>2⁻¹ = 0.5</span>. لا تحفظ الكسر كرقم عشري عشوائي — اشتقه من 1/base.", "Weight of a fraction"),
                ("drill", {"title": "تدريب سريع — Weights", "items": [("(4534)₈ = ؟","2396"), ("أكبر رقم في أساس 7؟","6"), ("(0.11)₂ = ؟","0.75"), ("(10010)₂ = ؟","18")]})],
            "traps": [
                "نسيان أن الأساس 5 يسمح بالأرقام 0–4 فقط؛ وجود 5 أو 6 يعني خطأ في السؤال نفسه.",
                "جمع أوزان الكسر كأعداد صحيحة (4×0.125 ليست 0.5 إلا بعد الضرب).",
            ],
            "memory": [
                "احفظ: 2¹⁰=1024، 2⁸=256، 2¹⁶=65536.",
                "وزن الكسر = 1/base لكل خانة إلى اليمين.",
            ],
        },
        {
            "title_ar": "تحويل الأعداد الصحيحة: القسمة المتكررة",
            "title_en": "Decimal Integer → Any Base (Repeated Division) — slides 14–15, 17, 19–20",
            "blocks": [
                ("p", "لتحويل عدد صحيح من العشري إلى أي أساس: <b>اقسم على الأساس، خذ الباقي (remainder) كأقل خانة، وكرر حتى يصبح الناتج صفراً، ثم اقرأ البواقي من الأسفل إلى الأعلى</b>. الباقي الأول هو <span class='en'>a₀</span> (least significant), والأخير هو <span class='en'>aₙ</span> (most significant)."),
                ("svg", """<svg viewBox="0 0 660 118" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="ar2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<rect x="20" y="16" width="180" height="36" rx="6" fill="#0B2545"/><text x="110" y="39" fill="#fff" font-size="11" text-anchor="middle" font-weight="700">Divide by base</text>
<rect x="240" y="16" width="180" height="36" rx="6" fill="#EAF3FC" stroke="#1D4E89"/><text x="330" y="39" fill="#0B2545" font-size="11" text-anchor="middle" font-weight="700">Remainder = digit</text>
<rect x="460" y="16" width="180" height="36" rx="6" fill="#E8F8EE" stroke="#19A93E"/><text x="550" y="39" fill="#138530" font-size="11" text-anchor="middle" font-weight="700">Quotient = 0 ?</text>
<line x1="202" y1="34" x2="236" y2="34" stroke="#19A93E" stroke-width="1.6" marker-end="url(#ar2)"/>
<line x1="422" y1="34" x2="456" y2="34" stroke="#19A93E" stroke-width="1.6" marker-end="url(#ar2)"/>
<path d="M550,54 L550,78 L110,78 L110,56" fill="none" stroke="#B45309" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ar2)"/>
<text x="330" y="74" fill="#B45309" font-size="8.5" text-anchor="middle">No → divide the quotient again</text>
<text x="330" y="102" fill="#475569" font-size="9" text-anchor="middle">Yes → stop, then read remainders BOTTOM-UP (last remainder is the most significant digit).</text>
</svg>""", "حلقة القسمة المتكررة — الباقي الأول هو أقل خانة"),
                ("example", {"title": "Slide 14 — (13)₁₀ → Binary", "en": "Repeated division by 2", "steps": [
                    "13 ÷ 2 = 6 والباقي 1 → a₀ = 1.",
                    "6 ÷ 2 = 3 والباقي 0 → a₁ = 0.",
                    "3 ÷ 2 = 1 والباقي 1 → a₂ = 1.",
                    "1 ÷ 2 = 0 والباقي 1 → a₃ = 1.",
                    "توقف عند خارج قسمة = 0. اقرأ من الأسفل: a₃a₂a₁a₀ = 1101.",
                ], "answer": "(13)₁₀ = (1101)₂", "warn": "لو قرأت البواقي من الأعلى إلى الأسفل ستحصل على 1011 وهي إجابة خاطئة."}),
                ("example", {"title": "Slide 16 — (175)₁₀ → Octal", "en": "Repeated division by 8", "steps": [
                    "175 ÷ 8 = 21 والباقي 7 → a₀ = 7.",
                    "21 ÷ 8 = 2 والباقي 5 → a₁ = 5.",
                    "2 ÷ 8 = 0 والباقي 2 → a₂ = 2.",
                    "اقرأ من الأسفل: 2 5 7.",
                ], "answer": "(175)₁₀ = (257)₈"}),
                ("cols", [
                    [("example", {"title": "Slide 18 — (41)₁₀ → Binary", "en": "Exercise", "steps": [
                        "41÷2=20 r1", "20÷2=10 r0", "10÷2=5 r0", "5÷2=2 r1", "2÷2=1 r0", "1÷2=0 r1",
                        "اقرأ ↑: 101001"
                    ], "answer": "(41)₁₀ = (101001)₂"})],
                    [("example", {"title": "Slide 19 — (153)₁₀ → Octal", "en": "Exercise", "steps": [
                        "153÷8=19 r1", "19÷8=2 r3", "2÷8=0 r2",
                        "اقرأ ↑: 231"
                    ], "answer": "(153)₁₀ = (231)₈"})]
                ], "1fr 1fr"),
                ("note", "green", "<b>تحقق سريع:</b> 231₈ = 2×64 + 3×8 + 1 = 128+24+1 = 153 ✓. و101001₂ = 32+8+1 = 41 ✓. دائماً أعد التحويل للتحقق.", "Verification"),
                ("drill", {"title": "تدريب سريع — Division", "items": [("(41)₁₀ → binary","101001"), ("(153)₁₀ → octal","231"), ("(13)₁₀ → binary","1101"), ("(175)₁₀ → octal","257")]})],
            "traps": [
                "قراءة البواقي بالاتجاه الخاطئ (من الأعلى للأسفل).",
                "الاستمرار بعد أن يصبح الخارج 0 (يضيف أصفاراً زائدة).",
                "نسيان أن 153÷8 = 19 وليس 18 (خطأ قسمة يفسد كل البواقي).",
            ],
            "memory": [
                "اقسم → خذ الباقي → توقف عند 0 → اقرأ من الأسفل للأعلى.",
                "الباقي الأول = LSB، الأخير = MSB.",
            ],
        },
        {
            "title_ar": "تحويل الكسور: الضرب المتكرر",
            "title_en": "Decimal Fraction → Any Base (Repeated Multiplication) — slides 16, 18, 21–22",
            "blocks": [
                ("p", "لتحويل الكسر: <b>اضرب في الأساس، خذ الجزء الصحيح (integer part) كخانة كسرية، واحتفظ بالجزء الكسري، وكرر</b>. تُقرأ الخانات من الأعلى إلى الأسفل. قد لا ينتهي الكسر أبداً (non-terminating)، عندها تتوقف عند عدد الخانات المطلوب وتقرّب."),
                ("example", {"title": "Slide 15 — (0.625)₁₀ → Binary", "en": "Repeated multiplication by 2", "steps": [
                    "0.625 × 2 = 1.25 → integer 1 = a₋₁، fraction 0.25.",
                    "0.25 × 2 = 0.50 → integer 0 = a₋₂، fraction 0.50.",
                    "0.50 × 2 = 1.00 → integer 1 = a₋₃، fraction 0.00.",
                    "توقف عند 0. اقرأ من الأعلى: 0.101.",
                ], "answer": "(0.625)₁₀ = (0.101)₂"}),
                ("example", {"title": "Slide 17 — (0.3125)₁₀ → Octal", "en": "Repeated multiplication by 8", "steps": [
                    "0.3125 × 8 = 2.5000 → integer 2 = a₋₁، fraction 0.5.",
                    "0.5000 × 8 = 4.0000 → integer 4 = a₋₂، fraction 0.",
                ], "answer": "(0.3125)₁₀ = (0.24)₈"}),
                ("cols", [
                    [("example", {"title": "Slide 20 — (0.6875)₁₀ → Binary", "en": "Exercise", "steps": [
                        "0.6875×2 = 1.375 → 1", "0.375×2 = 0.75 → 0", "0.75×2 = 1.5 → 1", "0.5×2 = 1.0 → 1",
                        "اقرأ ↓: 1011"
                    ], "answer": "(0.6875)₁₀ = (0.1011)₂"})],
                    [("example", {"title": "Slide 21 — (0.513)₁₀ → Octal", "en": "7 significant figures", "steps": [
                        "0.513×8 = 4.104 → 4", "0.104×8 = 0.832 → 0", "0.832×8 = 6.656 → 6", "0.656×8 = 5.248 → 5",
                        "0.248×8 = 1.984 → 1", "0.984×8 = 7.872 → 7", "0.872×8 = 6.976 → 6",
                        "الكسر لا ينتهي؛ توقف عند 7 خانات."
                    ], "answer": "(0.513)₁₀ ≈ (0.4065176…)₈"})]
                ], "1fr 1fr"),
                ("note", "amber", "<b>لماذا لا ينتهي الكسر؟</b> لأن 0.513 عدد نسبي مقامه ليس قوة للعدد 8. في الثنائي تنتهي الكسور فقط إذا كان المقام (بعد اختصار الكسر) قوة للعدد 2. هذا فخ اختباري شائع: السؤال يقول «إلى 6 خانات» وليس «حتى الصفر».", "Non-terminating fractions"),
                ("note", "sky", "<b>طريقة التحقق:</b> حوّل الناتج مرة أخرى: 0.1011₂ = 0.5+0.125+0.0625 = 0.6875 ✓. و0.24₈ = 2/8 + 4/64 = 0.25+0.0625 = 0.3125 ✓.", "Check by reverse conversion"),
                ("drill", {"title": "تدريب سريع — Fractions", "items": [("(0.625)₁₀ → binary","0.101"), ("(0.3125)₁₀ → octal","0.24"), ("(0.6875)₁₀ → binary","0.1011"), ("(0.1)₁₀ → binary","متكرر لا ينتهي")]})],
            "traps": [
                "قراءة الخانات من الأسفل للأعلى في الكسور (عكس الأعداد الصحيحة تماماً).",
                "الخلط بين الجزء الصحيح والجزء الكسري عند الضرب.",
                "التوقف عند 0.999 بدل 1.000 أو العكس بسبب التقريب.",
            ],
            "memory": [
                "كسر: اضرب → خذ الصحيح → اقرأ من الأعلى للأسفل.",
                "صحيح: اقسم → خذ الباقي → اقرأ من الأسفل للأعلى.",
            ],
        },
        {
            "title_ar": "الست عشري وجدول الرموز 0–15",
            "title_en": "Hexadecimal & the 16-Symbol Table — slides 24–27",
            "blocks": [
                ("p", "الست عشري (hex) أساسه 16، ويستخدم 0–9 ثم A=10, B=11, C=12, D=13, E=14, F=15. كل خانة ست عشرية تقابل <b>4 بتات</b> بالضبط، وكل خانة ثمانية تقابل <b>3 بتات</b>. لذلك التحويل 16↔2 و8↔2 مباشر بالتجميع."),
                ("cols", [
                    [("example", {"title": "Slide 23 — (2A6F)₁₆ → Decimal", "en": "Hexadecimal expansion", "steps": [
                        "2×16³ = 2×4096 = 8192",
                        "A×16² = 10×256 = 2560",
                        "6×16¹ = 6×16 = 96",
                        "F×16⁰ = 15×1 = 15",
                        "اجمع: 8192+2560+96+15 = 10863",
                    ], "answer": "(2A6F)₁₆ = (10863)₁₀"})],
                    [("note", "green", "<b>لماذا Hex؟</b><ul class='clean'><li>كل 4 بتات = رمز واحد؛ 8 بت = رمزان.</li><li>أقصر وأسهل في القراءة من 32 بت.</li><li>التمثيل متكافئ تماماً (equivalent representation).</li><li>2¹⁶ = 65536 قيمة مختلفة لأربع بتات.</li></ul>", "Why hexadecimal?")]
                ], "1.15fr 1fr"),
                ("table", {"head": ["Dec", "Bin (4-bit)", "Oct", "Hex", "Dec", "Bin (4-bit)", "Oct", "Hex"], "rows": [
                    ["0", "0000", "0", "0", "8", "1000", "10", "8"],
                    ["1", "0001", "1", "1", "9", "1001", "11", "9"],
                    ["2", "0010", "2", "2", "10", "1010", "12", "A"],
                    ["3", "0011", "3", "3", "11", "1011", "13", "B"],
                    ["4", "0100", "4", "4", "12", "1100", "14", "C"],
                    ["5", "0101", "5", "5", "13", "1101", "15", "D"],
                    ["6", "0110", "6", "6", "14", "1110", "16", "E"],
                    ["7", "0111", "7", "7", "15", "1111", "17", "F"],
                ], "cls": "compact", "widths": ["9%", "16%", "9%", "9%", "9%", "16%", "9%", "9%"]}),
                ("p", "لاحظ أن الأعداد من 0 إلى 15 هي «الجسر» بين الأنظمة الأربعة. حفظ هذا الجدول يعني حل نصف أسئلة التحويل ذهنياً."),
                ("cols", [
                    [("table", {"head": ["16ⁿ", "Value", "16ⁿ", "Value"], "rows": [
                        ["16⁰", "1", "16⁴", "65,536"],
                        ["16¹", "16", "16⁵", "1,048,576"],
                        ["16²", "256", "16⁶", "16,777,216"],
                        ["16³", "4096", "16⁷", "268,435,456"],
                    ], "cls": "compact", "widths": ["18%", "32%", "18%", "32%"]})],
                    [("note", "sky", "<b>قيم البايت:</b> بايت واحد = خانتان hex = من 00 إلى FF. أمثلة شائعة: <span class='mono'>7F=127</span>، <span class='mono'>80=128</span>، <span class='mono'>FF=255</span>. لذلك عنوان ذاكرة 32-بت يُكتب بثماني خانات hex مثل <span class='mono'>0x0040_1F2A</span>.", "Bytes & addresses")]
                ], "1fr 1fr"),
                ("example", {"title": "مثال السلايد 25 — (2D3.5)₁₆ → Decimal", "en": "Hex with a fraction", "steps": [
                    "نفكّ الأوزان: 2×16² + D×16¹ + 3×16⁰ + 5×16⁻¹.",
                    "2×256 = 512؛ D=13 ⇒ 13×16 = 208؛ 3×1 = 3؛ 5/16 = 0.3125.",
                    "المجموع: 512 + 208 + 3 + 0.3125 = 723.3125.",
                ], "answer": "(2D3.5)₁₆ = (723.3125)₁₀"}),
                ("example", {"title": "Slide-style — (1F.8)₁₆ → Decimal", "en": "Hex with a fraction", "steps": [
                    "1×16 = 16؛ F×1 = 15 ⇒ الجزء الصحيح 31.",
                    "8×16⁻¹ = 8/16 = 0.5.",
                    "اجمع: 31 + 0.5 = 31.5.",
                ], "answer": "(1F.8)₁₆ = (31.5)₁₀ = (11111.1)₂"}),
                ("drill", {"title": "تدريب سريع — Hexadecimal", "items": [("(2A6F)₁₆ = ؟","10863"), ("F₁₆ = ؟ binary","1111"), ("أكبر قيمة في بايت واحد؟","FF₁₆ = 255"), ("16⁰ = ؟","1")]})],
            "traps": [
                "استخدام A=11 أو F=16 — القيم الصحيحة A=10 … F=15.",
                "كتابة 10 في خانة hex على أنها «10» بدل A.",
                "نسيان أن 16⁰ = 1 وليس 16.",
            ],
            "memory": [
                "A=10 B=11 C=12 D=13 E=14 F=15.",
                "Hex digit = 4 bits · Octal digit = 3 bits.",
            ],
        },
        {
            "title_ar": "التجميع السريع: 16↔2 و8↔2",
            "title_en": "Fast Grouping: Hex ↔ Binary ↔ Octal — slides 28–29",
            "blocks": [
                ("p", "بما أن <span class='mono'>2³ = 8</span> و<span class='mono'>2⁴ = 16</span>، فإن كل خانة ثمانية = 3 بتات، وكل خانة ست عشرية = 4 بتات. التحويل يتم بكتابة كل رمز إلى مجموعته الثنائية ثم إعادة التجميع — دون أي حساب أوزان."),
                ("svg", """<svg viewBox="0 0 660 186" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="20" y="22" fill="#0B2545" font-size="11" font-weight="700" font-family="Inter">Hex → Binary (4 bits per digit)</text>
<g font-size="13" font-weight="700" text-anchor="middle">
<text x="120" y="48" fill="#138530">3</text><text x="200" y="48" fill="#138530">A</text><text x="280" y="48" fill="#138530">9</text><text x="360" y="48" fill="#138530">F</text>
<text x="120" y="80" fill="#0B2545">0011</text><text x="200" y="80" fill="#0B2545">1010</text><text x="280" y="80" fill="#0B2545">1001</text><text x="360" y="80" fill="#0B2545">1111</text>
</g>
<rect x="70" y="34" width="360" height="58" rx="4" fill="none" stroke="#19A93E" stroke-dasharray="3 3"/>
<text x="450" y="66" fill="#475569" font-size="9" font-family="Inter">= 0011 1010 1001 1111₂</text>

<text x="20" y="112" fill="#0B2545" font-size="11" font-weight="700" font-family="Inter">Octal → Binary (3 bits per digit, regroup from the RIGHT)</text>
<g font-size="12" font-weight="700" text-anchor="middle">
<text x="120" y="138" fill="#B45309">3</text><text x="190" y="138" fill="#B45309">5</text><text x="260" y="138" fill="#B45309">2</text><text x="330" y="138" fill="#B45309">3</text><text x="400" y="138" fill="#B45309">7</text>
<text x="120" y="166" fill="#0B2545">011</text><text x="190" y="166" fill="#0B2545">101</text><text x="260" y="166" fill="#0B2545">010</text><text x="330" y="166" fill="#0B2545">011</text><text x="400" y="166" fill="#0B2545">111</text>
</g>
<rect x="88" y="124" width="336" height="56" rx="4" fill="none" stroke="#B45309" stroke-dasharray="3 3"/>
<text x="450" y="156" fill="#475569" font-size="9" font-family="Inter">= 011 101 010 011 111₂</text>
</svg>""", "قاعدة التجميع: 4 بتات للست عشري، 3 بتات للثماني"),
                ("example", {"title": "Slide 27 — 3A9F₁₆ → Binary", "en": "Expand each hex digit", "steps": [
                    "3 → 0011", "A (10) → 1010", "9 → 1001", "F (15) → 1111",
                    "اجمع المجموعات: 0011 1010 1001 1111",
                ], "answer": "3A9F₁₆ = 0011 1010 1001 1111₂"}),
                ("example", {"title": "Slide 28 — 35237₈ → Binary", "en": "Expand each octal digit", "steps": [
                    "3 → 011", "5 → 101", "2 → 010", "3 → 011", "7 → 111",
                    "اجمع: 011 101 010 011 111",
                    "احذف الأصفار البادئة فقط: 11101010011111",
                ], "answer": "35237₈ = 011 101 010 011 111₂"}),
                ("cols", [
                    [("note", "green", "<b>16 → 8 عبر الثنائي:</b><ol class='clean'><li>حوّل كل خانة hex إلى 4 بتات.</li><li>أعد التجميع 3 بتات من اليمين.</li><li>احذف الأصفار البادئة.</li></ol>", "Hex → Octal")],
                    [("note", "sky", "<b>8 → 16 عبر الثنائي:</b><ol class='clean'><li>حوّل كل خانة octal إلى 3 بتات.</li><li>أعد التجميع 4 بتات من اليمين.</li><li>أضف أصفاراً بادئة عند الحاجة.</li></ol>", "Octal → Hex")]
                ], "1fr 1fr"),
                ("note", "amber", "<b>اتجاه التجميع:</b> ابدأ من <b>اليمين</b> دائماً. إذا بقيت أقل من 3 أو 4 بتات في أقصى اليسار، أضف أصفاراً بادئة. لا تحذف صفراً في المنتصف أبداً.", "Padding rule"),
                ("drill", {"title": "تدريب سريع — Grouping", "items": [("3A9F₁₆ → binary","0011 1010 1001 1111"), ("35237₈ → binary","111 101 010 011 111"), ("1111 0000₂ → hex","F0"), ("(777)₈ = ؟","511")]})],
            "traps": [
                "التجميع من اليسار بدل اليمين فينتج رمز خاطئ.",
                "حذف صفر داخلي (مثل 0011 0000 → 11 0000) فيتغير العدد.",
                "نسيان أن A=1010 وليس 1011.",
            ],
            "memory": [
                "Hex: كل رمز = 4 بت. Octal: كل رمز = 3 بت.",
                "أعد التجميع من اليمين، وأضف أصفاراً بادئة فقط.",
            ],
        },
        {
            "title_ar": "عدد البتات ومدى التمثيل",
            "title_en": "Bit Width, Range & How Many Bits? — exam favourite",
            "blocks": [
                ("p", "كل سؤال «كم بت نحتاج؟» أو «ما أكبر قيمة؟» يُحل بقانونين فقط. مع <span class='mono'>n</span> بت نحصل على <span class='mono'>2ⁿ</span> تركيبة مختلفة، والمدى غير المؤشَّر (unsigned) هو <span class='mono'>0 … 2ⁿ−1</span>."),
                ("formula", "Number of values = 2ⁿ &nbsp;·&nbsp; Max value = 2ⁿ − 1 &nbsp;·&nbsp; Bits needed = ⌈log₂(N + 1)⌉"),
                ("table", {"head": ["n bits", "Values 2ⁿ", "Max value 2ⁿ−1", "n bits", "Values 2ⁿ", "Max value"], "rows": [
                    ["4", "16", "15", "12", "4096", "4095"],
                    ["8", "256", "255", "16", "65,536", "65,535"],
                    ["10", "1024", "1023", "20", "1,048,576", "1,048,575"],
                    ["11", "2048", "2047", "32", "4.29×10⁹", "4,294,967,295"],
                ], "cls": "compact", "widths": ["10%", "15%", "18%", "10%", "15%", "18%"]}),
                ("cols", [
                    [("example", {"title": "كم بتاً لتمثيل 200؟", "en": "Bits needed", "steps": [
                        "نبحث عن أصغر n بحيث 2ⁿ ≥ 201 (لأننا نحتاج القيمة 200 نفسها).",
                        "2⁷ = 128 < 201 ⇒ لا يكفي.",
                        "2⁸ = 256 ≥ 201 ⇒ يكفي.",
                    ], "answer": "نحتاج 8 بتات (المدى 0–255)"})],
                    [("example", {"title": "أكبر عدد بثلاث خانات hex", "en": "FFF₁₆", "steps": [
                        "أكبر قيمة = FFF = 4095.",
                        "وهي 16³ − 1 = 4096 − 1.",
                        "وبالثنائي = 12 بت كلها 1 = 1111 1111 1111.",
                    ], "answer": "FFF₁₆ = 4095₁₀ = 2¹² − 1"})]
                ], "1fr 1fr"),
                ("note", "sky", "<b>علاقة ذهبية:</b> عدد البتات = عدد خانات hex × 4 = عدد خانات octal × 3 (تقريباً، مع أصفار بادئة). لذلك 4 خانات hex = 16 بت بالضبط، و3 خانات hex = 12 بت.", "Hex ↔ bit width"),
                ("note", "amber", "<b>لماذا <span class='mono'>⌈log₂(N+1)⌉</span> وليس <span class='mono'>⌈log₂N⌉</span>؟</b> لأننا نعدّ الصفر أيضاً: لتمثيل 0–200 نحتاج 201 قيمة. استخدام log₂200 يعطي 7.64 → 8 بالتقريب لأعلى، وهو نفس الناتج هنا، لكن عند N = 2ⁿ بالضبط (مثل 256) يختلف الجواب: نحتاج 9 بتات لأن 2⁸ = 256 قيمة فقط (0–255).", "Off-by-one"),
                ("cols", [
                    [("example", {"title": "مدى 12 بت", "en": "Range check", "steps": [
                        "عدد القيم = 2¹² = 4096.",
                        "أكبر قيمة = 4096 − 1 = 4095 = FFF₁₆.",
                        "أصغر قيمة = 0.",
                    ], "answer": "المدى 0 … 4095 (4096 قيمة)"})],
                    [("example", {"title": "كم بتاً لتمثيل 1000؟", "en": "Bits for 1000", "steps": [
                        "2⁹ = 512 < 1001 ⇒ لا يكفي.",
                        "2¹⁰ = 1024 ≥ 1001 ⇒ يكفي.",
                        "التحقق: 1000₁₀ = 1111101000₂ (10 بت).",
                    ], "answer": "10 بتات (المدى 0–1023)"})]
                ], "1fr 1fr"),
                ("drill", {"title": "تدريب سريع — Bit Width", "items": [
                    ("كم قيمة يمثلها 5 بت؟", "32"),
                    ("أكبر قيمة ب10 بت؟", "1023"),
                    ("كم بتاً لتمثيل 300؟", "9 (2⁹=512)"),
                    ("3 خانات hex = كم بت؟", "12")]}),
            ],
            "traps": [
                "الخلط بين عدد القيم (2ⁿ) وأكبر قيمة (2ⁿ−1).",
                "نسيان الصفر عند حساب عدد البتات اللازمة لعدد معيّن.",
                "القول إن 3 خانات hex = 16 بت (الصحيح 12).",
            ],
            "memory": [
                "n بت ⇒ 2ⁿ قيمة، أكبر قيمة 2ⁿ−1.",
                "عدد البتات = ⌈log₂(N+1)⌉.",
                "hex digit = 4 بت، octal digit = 3 بت.",
            ],
        },
        {
            "title_ar": "الجمع الثنائي: الحمل Carry",
            "title_en": "Binary Addition — slides 30–32",
            "blocks": [
                ("p", "قواعد الجمع الثنائي أربع فقط. الحالة الوحيدة التي تنتج حملاً هي <span class='mono'>1+1 = 10₂</span> (أي 0 مع حمل 1). عند وجود حمل من العمود السابق يصبح الجمع ثلاثياً: <span class='mono'>A + B + Cᵢₙ</span>."),
                ("cols", [
                    [("table", {"head": ["A", "B", "Sum", "Carry"], "rows": [
                        ["0", "0", "0", "0"], ["0", "1", "1", "0"], ["1", "0", "1", "0"], ["1", "1", "0", "1"],
                    ], "cls": "compact", "widths": ["22%", "22%", "28%", "28%"]})],
                    [("note", "sky", "<b>القاعدة الذهبية:</b><br><span class='mono'>0+0=0</span><br><span class='mono'>0+1=1</span><br><span class='mono'>1+0=1</span><br><span class='mono'>1+1=10</span> (اكتب 0 واحمل 1)<br><span class='mono'>1+1+1=11</span> (اكتب 1 واحمل 1)", "Addition rules")]
                ], "1fr 1.1fr"),
                ("p", "<b>مثال السلايد 31:</b> اجمع <span class='mono'>111101₂ + 10111₂</span> عمودياً مع تتبع الحمل."),
                ("table", {"head": ["", "1", "1", "1", "1", "1", "0", "1"], "rows": [
                    ["Carries", "", "1", "1", "1", "1", "1", ""],
                    ["A", "", "1", "1", "1", "1", "0", "1"],
                    ["B", "", "", "1", "0", "1", "1", "1"],
                    ["Result", "1", "0", "1", "0", "1", "0", "0"],
                ], "cls": "compact mono", "widths": ["13%", "11%", "11%", "11%", "11%", "11%", "11%", "11%"]}),
                ("example", {"title": "Slide 31 — full column trace", "en": "111101₂ + 10111₂", "steps": [
                    "العمود 0: 1+1 = 10 → اكتب 0، حمل 1.",
                    "العمود 1: 0+1+1 = 10 → اكتب 0، حمل 1.",
                    "العمود 2: 1+1+1 = 11 → اكتب 1، حمل 1.",
                    "العمود 3: 1+0+1 = 10 → اكتب 0، حمل 1.",
                    "العمود 4: 1+1+1 = 11 → اكتب 1، حمل 1.",
                    "العمود 5: 1+0+1 = 10 → اكتب 0، حمل 1.",
                    "اكتب الحمل الأخير 1 في أقصى اليسار.",
                ], "answer": "111101₂ + 10111₂ = 1010100₂ | تحقق: 61 + 23 = 84₁₀ ✓"}),
                ("example", {"title": "Extra exam-level — 1011₂ + 1101₂", "en": "Carry chain", "steps": [
                    "1+1 = 10 → 0 carry 1.",
                    "1+0+1 = 10 → 0 carry 1.",
                    "0+1+1 = 10 → 0 carry 1.",
                    "1+1+1 = 11 → 1 carry 1.",
                    "الحمل الأخير 1.",
                ], "answer": "1011₂ + 1101₂ = 11000₂ | 11 + 13 = 24 ✓"}),
                ("note", "green", "<b>تحقق دائماً:</b> حوّل الطرفين والناتج إلى العشري. إذا لم يتحقق <span class='mono'>A+B=Sum</span> فالحمل مفقود في عمود ما.", "Verification"),
                ("drill", {"title": "تدريب سريع — Addition", "items": [("1011₂ + 1101₂","11000₂"), ("1 + 1 + 1 = ؟","11₂ (1 وحمل 1)"), ("111101₂ + 10111₂","1010100₂"), ("61 + 23 = ؟","84")]})],
            "traps": [
                "نسيان حمل العمود الأخير (ينتج عدد أقل بمرتبة كاملة).",
                "كتابة 1+1=0 بدون حمل.",
                "الخلط بين الحمل (carry) والاستلاف (borrow) — الحمل للجمع فقط.",
            ],
            "memory": [
                "1+1=10: اكتب 0 واحمل 1.",
                "1+1+1=11: اكتب 1 واحمل 1.",
                "تحقق بالعشري بعد كل جمع.",
            ],
        },
        {
            "title_ar": "الطرح الثنائي: الاستلاف Borrow",
            "title_en": "Binary Subtraction — slides 33–34",
            "blocks": [
                ("p", "الطرح يحتاج <b>استلافاً</b> (borrow) عندما يكون المطروح أكبر من المطروح منه في العمود. الاستلاف يأخذ 2 (قيمة الأساس) من العمود الأعلى، فيصبح العمود الحالي <span class='mono'>2 + A − B</span>."),
                ("cols", [
                    [("table", {"head": ["A", "B", "Difference", "Borrow"], "rows": [
                        ["0", "0", "0", "0"], ["0", "1", "1", "1"], ["1", "0", "1", "0"], ["1", "1", "0", "0"],
                    ], "cls": "compact", "widths": ["22%", "22%", "30%", "26%"]})],
                    [("note", "sky", "<b>حالات الاستلاف:</b><br><span class='mono'>0−0=0</span><br><span class='mono'>1−0=1</span><br><span class='mono'>1−1=0</span><br><span class='mono'>0−1=1</span> مع استلاف 1<br><span class='mono'>0−1−1=0</span> مع استلاف 1", "Subtraction rules")]
                ], "1fr 1.1fr"),
                ("p", "<b>مثال السلايد 33:</b> اطرح <span class='mono'>10111₂</span> من <span class='mono'>1001101₂</span> مع تتبع الاستلاف."),
                ("table", {"head": ["", "6", "5", "4", "3", "2", "1", "0", ""], "rows": [
                    ["Borrows", "", "1", "1", "", "1", "1", "", ""],
                    ["A", "1", "0", "0", "1", "1", "0", "1", ""],
                    ["B", "0", "0", "1", "0", "1", "1", "1", ""],
                    ["Result", "0", "1", "1", "0", "1", "1", "0", ""],
                ], "cls": "compact mono"}),
                ("example", {"title": "Slide 33 — full borrow trace", "en": "1001101₂ − 10111₂", "steps": [
                    "العمود 0: 1−1 = 0.",
                    "العمود 1: 0−1 → استلاف من العمود 2: 10−1 = 1.",
                    "العمود 2: بعد الاستلاف أصبح 0−1 → استلاف: 10−1 = 1.",
                    "العمود 3: بعد الاستلاف أصبح 0−0 = 0.",
                    "العمود 4: 0−1 → استلاف عبر العمود 5 من العمود 6: 10−1 = 1.",
                    "العمود 5: 1−0 = 1.",
                    "العمود 6: 0−0 = 0.",
                ], "answer": "1001101₂ − 10111₂ = 110110₂ | تحقق: 77 − 23 = 54₁₀ ✓"}),
                ("example", {"title": "Extra edge case — 1000₂ − 11₂", "en": "Borrow across zeros", "steps": [
                    "العمود 0: 0−1 → استلاف من العمود 3 عبر الأصفار.",
                    "بعد سلسلة الاستلاف: 1000 يصبح 0111 + 1 في العمود 0 → 10−1 = 1.",
                    "العمود 1: 1−1 = 0.", "العمود 2: 1−0 = 1.",
                ], "answer": "1000₂ − 11₂ = 101₂ | 8 − 3 = 5 ✓"}),
                ("note", "amber", "<b>فخ الاستلاف عبر الأصفار:</b> عند وجود 0 في العمود الأعلى، استلف من أول 1 على اليسار، وكل صفر بينهما يصبح 1 (لأنك استلفت 2 ثم أعدت استلاف 1).", "Borrow chain"),
                ("drill", {"title": "تدريب سريع — Subtraction", "items": [("1000₂ − 11₂","101₂"), ("0 − 1 = ؟","1 مع استلاف 1"), ("1001101₂ − 10111₂","110110₂"), ("77 − 23 = ؟","54")]})],
            "traps": [
                "نسيان أن الاستلاف يمر عبر عدة أصفار ويحوّلها إلى 1.",
                "طرح الأكبر من الأصغر وكتابة النتيجة موجبة (يجب التحقق من الترتيب).",
                "عدم إنقاص العمود الأعلى بعد الاستلاف.",
            ],
            "memory": [
                "0−1 = 1 مع استلاف 1.",
                "الاستلاف = 2 في الثنائي، و10 في العشري.",
                "تحقق: الناتج + المطروح = المطروح منه.",
            ],
        },
        {
            "title_ar": "الضرب الثنائي: الإزاحة والجمع",
            "title_en": "Binary Multiplication — slides 35–36",
            "blocks": [
                ("p", "الضرب الثنائي أبسط من العشري: لا توجد جداول ضرب، فقط <span class='mono'>0×0=0</span>، <span class='mono'>0×1=0</span>، <span class='mono'>1×0=0</span>، <span class='mono'>1×1=1</span>. لكل بت 1 في المضروب نكتب نسخة من المضروب مُزاحة بمقدار موضع البت، ثم نجمع."),
                ("table", {"head": ["A", "B", "Product"], "rows": [
                    ["0", "0", "0"], ["0", "1", "0"], ["1", "0", "0"], ["1", "1", "1"],
                ], "cls": "compact", "widths": ["30%", "30%", "40%"]}),
                ("p", "<b>مثال السلايد 35:</b> اضرب <span class='mono'>1011₂ × 101₂</span>."),
                ("table", {"head": ["", "", "", "", "", "", ""], "rows": [
                    ["", "", "", "1", "0", "1", "1"],
                    ["×", "", "", "", "1", "0", "1"],
                    ["partial 1", "", "", "1", "0", "1", "1"],
                    ["partial 2", "", "0", "0", "0", "0", ""],
                    ["partial 3", "1", "0", "1", "1", "", ""],
                    ["Sum", "1", "1", "0", "1", "1", "1"],
                ], "cls": "compact mono", "widths": ["15%", "14%", "14%", "14%", "14%", "14%", "15%"]}),
                ("example", {"title": "Slide 35 — shift & add", "en": "1011₂ × 101₂", "steps": [
                    "البت 0 من المضروب = 1 → partial = 1011.",
                    "البت 1 = 0 → partial = 0000 (مُزاح خانة).",
                    "البت 2 = 1 → partial = 1011 مُزاح خانتين = 101100.",
                    "اجمع الجزئيات: 1011 + 00000 + 101100 = 110111.",
                ], "answer": "1011₂ × 101₂ = 110111₂ | 11 × 5 = 55₁₀ ✓"}),
                ("example", {"title": "Extra exam-level — 1101₂ × 11₂", "en": "Two partial products", "steps": [
                    "البت 0 = 1 → 1101.",
                    "البت 1 = 1 → 11010 (إزاحة خانة).",
                    "اجمع: 01101 + 11010 = 100111.",
                ], "answer": "1101₂ × 11₂ = 100111₂ | 13 × 3 = 39₁₀ ✓"}),
                ("note", "green", "<b>الضرب = إزاحة + جمع:</b> عدد الجزئيات = عدد بتات المضروب التي قيمتها 1. الأصفار لا تضيف جزئية، لكنها تُزيح الجزئيات التالية. تحقق دائماً عشرياً.", "Shift-and-add"),
                ("drill", {"title": "تدريب سريع — Multiplication", "items": [("1011₂ × 101₂","110111₂"), ("1101₂ × 11₂","100111₂"), ("1 × 0 = ؟","0"), ("11 × 5 = ؟","55")]})],
            "traps": [
                "عدم إزاحة الجزئية بعدد الأصفار الصحيح.",
                "نسيان جمع الجزئية الأخيرة (أعلى بت).",
                "الخلط بين الضرب والقسمة على 2: الإزاحة لليسار ×2، ولليمين ÷2.",
            ],
            "memory": [
                "1×1=1 فقط؛ كل ما عداه 0.",
                "كل بت 1 → جزئية مُزاحة بموضعه.",
                "اجمع الجزئيات بالجمع الثنائي.",
            ],
        },
        {
            "title_ar": "أمثلة امتحانية مركّبة",
            "title_en": "Mixed Exam-Level Worked Examples",
            "blocks": [
                ("p", "هذه أمثلة تجمع أكثر من مهارة في سؤال واحد — وهي الشكل الشائع في الاختبار النهائي."),
                ("example", {"title": "Mixed 1 — (25.375)₁₀ → Binary", "en": "Integer + fraction", "steps": [
                    "الجزء الصحيح 25: 25÷2=12 r1 | 12÷2=6 r0 | 6÷2=3 r0 | 3÷2=1 r1 | 1÷2=0 r1 → 11001.",
                    "الجزء الكسري 0.375: ×2=0.75→0 | ×2=1.5→1 | ×2=1.0→1 → .011.",
                    "اجمع الجزأين بفاصلة واحدة.",
                ], "answer": "(25.375)₁₀ = (11001.011)₂ | تحقق: 16+8+1+0.25+0.125 = 25.375 ✓"}),
                ("example", {"title": "Mixed 2 — 35237₈ → Hexadecimal", "en": "Octal → binary → hex", "steps": [
                    "كل خانة octal إلى 3 بتات: 3=011, 5=101, 2=010, 3=011, 7=111.",
                    "السلسلة: 011 101 010 011 111.",
                    "أعد التجميع 4 بتات من اليمين: 0111 0101 0011 1111.",
                    "كل مجموعة إلى hex: 7, 5, 3, F.",
                ], "answer": "35237₈ = 753F₁₆"}),
                ("example", {"title": "Mixed 3 — (1001.11)₂ → Decimal", "en": "Binary → decimal", "steps": [
                    "الأوزان الصحيحة: 8, 4, 2, 1 → 1×8 + 0 + 0 + 1×1 = 9.",
                    "أوزان الكسر: 0.5, 0.25 → 1×0.5 + 1×0.25 = 0.75.",
                    "اجمع: 9 + 0.75.",
                ], "answer": "(1001.11)₂ = (9.75)₁₀"}),
                ("note", "red", "<b>فخ الكسر غير المنتهي:</b> (0.1)₁₀ في الثنائي = 0.0001100110011… لا ينتهي أبداً. أي سؤال يطلب «القيمة الدقيقة» لكسر عشري غير قوة للـ2 في الثنائي هو سؤال خاطئ منطقياً؛ الإجابة الصحيحة: لا تمثيل ثنائي منتهٍ.", "Non-terminating fraction"),
                ("note", "green", "<b>ترتيب العمل في أي سؤال تحويل مركّب:</b> (1) افصل الصحيح عن الكسر. (2) حوّل كل جزء بالطريقة الصحيحة. (3) أعد التجميع. (4) تحقق بالعشري.", "Workflow"),
                ("drill", {"title": "تدريب سريع — Mixed", "items": [("(25.375)₁₀ → binary","11001.011"), ("35237₈ → hex","753F"), ("(1001.11)₂ → decimal","9.75"), ("(0.1)₁₀ → binary","متكرر")]})],
            "traps": [
                "وضع فاصلة عشرية في منتصف الجزء الصحيح.",
                "تحويل الكسر بطريقة القسمة بدل الضرب.",
                "نسيان أن 0.1₁₀ لا ينتهي في الثنائي.",
            ],
            "memory": [
                "صحيح: قسمة. كسر: ضرب. ثم اجمعهما.",
                "تحقق دائماً بالعشري — أسرع كشف للخطأ.",
            ],
        },
        {
            "title_ar": "خريطة التحويل السريعة وفخاخ متقدمة",
            "title_en": "Conversion Map & Advanced Edge Cases",
            "blocks": [
                ("table", {"head": ["من \\ إلى", "Decimal", "Binary", "Octal", "Hex"], "rows": [
                    ["Decimal", "—", "÷2 (صحيح) / ×2 (كسر)", "÷8 / ×8", "÷16 / ×16"],
                    ["Binary", "Σ bit×2ⁿ", "—", "جمّع 3 بت من اليمين", "جمّع 4 بت من اليمين"],
                    ["Octal", "Σ digit×8ⁿ", "كل رمز → 3 بت", "—", "عبر الثنائي"],
                    ["Hex", "Σ digit×16ⁿ", "كل رمز → 4 بت", "عبر الثنائي", "—"],
                ], "cls": "compact"}),
                ("cols", [
                    [("note", "red", "<b>فخ 1 — الأساس المفقود:</b> 10 ليست عشرة دائماً. <span class='mono'>10₂=2</span>, <span class='mono'>10₈=8</span>, <span class='mono'>10₁₆=16</span>. اكتب الأساس في كل خطوة.", "Base ambiguity")],
                    [("note", "red", "<b>فخ 2 — أكبر رقم:</b> في الأساس b أكبر رقم هو b−1. وجود رقم ≥ b يعني عدداً غير صالح.", "Digit range")]
                ], "1fr 1fr"),
                ("example", {"title": "Edge case — largest 3-digit octal", "en": "(777)₈", "steps": [
                    "أكبر عدد بثلاث خانات octal = 777.",
                    "7×64 + 7×8 + 7 = 448 + 56 + 7 = 511.",
                    "وهو يساوي 2⁹ − 1 = 512 − 1.",
                ], "answer": "(777)₈ = (511)₁₀ = (111111111)₂"}),
                ("example", {"title": "Edge case — leading zeros", "en": "0010 1010 vs 101010", "steps": [
                    "الأصفار البادئة لا تغير القيمة: 00101010₂ = 101010₂ = 42.",
                    "لكن الأصفار الداخلية مهمة: 10000010₂ = 130 وليس 100010₂ = 34.",
                ], "answer": "احذف البادئة فقط، لا الداخلية."}),
                ("note", "amber", "<b>قاعدة الفحص النهائي:</b> بعد أي تحويل، أعد التحويل بالطريقة العكسية. إذا عدت إلى العدد الأصلي فالإجابة صحيحة؛ وإلا فابحث عن خطأ الاتجاه (باقي/خانة) أو الأساس.", "Final check"),
                ("table", {"head": ["السؤال", "الإجابة الصحيحة", "الخطأ الشائع"], "rows": [
                    ["(0.5)₁₀ → binary", "0.1", "0.101"],
                    ["(255)₁₀ → hex", "FF", "F أو 15"],
                    ["(8)₁₀ → octal", "10", "8"],
                    ["عدد خانات hex لِـ 20 بت", "5", "4"],
                    ["(1010)₂ → decimal", "10", "8"],
                ], "cls": "compact", "widths": ["34%", "33%", "33%"]}),
                ("drill", {"title": "تدريب سريع — Traps", "items": [("10₂ = ؟","2"), ("10₈ = ؟","8"), ("10₁₆ = ؟","16"), ("أكبر عدد بثلاث خانات octal","777₈ = 511")]})],
            "traps": [
                "الخلط بين 10₂ و10₈ و10₁₆.",
                "اعتبار 0 البادئ جزءاً من القيمة أو حذف 0 داخلي.",
                "استخدام أكبر رقم = الأساس بدل الأساس−1.",
            ],
            "memory": [
                "أكبر رقم في الأساس b هو b−1.",
                "الأصفار البادئة تُحذف، الداخلية لا.",
                "أعد التحويل للتحقق.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "أي الأعداد التالية عدد ثماني صالح (valid octal)?",
         "options": ["4589", "4081", "19A", "1102"], "answer": 3,
         "sol": "العدد الثماني يسمح بالأرقام 0–7 فقط. 1102 كل أرقامه ضمن 0–7. الخيار 4589 يحتوي 8 و9، و4081 يحتوي 8، و19A يحتوي 9 وA."},
        {"cat": "MCQ", "q": "ما قيمة (11010.11)₂ بالعشري؟",
         "options": ["26.5", "26.75", "27.25", "13.625"], "answer": 1,
         "sol": "16+8+0+2+0 = 26، والكسر 0.5+0.25 = 0.75 ⇒ 26.75."},
        {"cat": "MCQ", "q": "لماذا يُستخدم النظام الست عشري في تمثيل أرقام الحاسوب؟",
         "options": ["لأن الحاسوب يعالج العشري أسرع", "لأن كل خانة تقابل 4 بتات فيكون التمثيل أقصر", "لأنه يسمح بـ16 بت في الخانة", "لأنه يلغي الحاجة إلى الثنائي"], "answer": 1,
         "sol": "2⁴=16، فكل رمز hex يقابل 4 بتات بالضبط؛ لذلك 8 بت = رقمان hex بدل 8 بتات، مع تمثيل مكافئ تماماً."},
        {"cat": "MCQ", "q": "في القسمة المتكررة لتحويل عدد صحيح، الباقي الأول (first remainder) يمثل:",
         "options": ["MSB", "LSB", "Carry", "Sign bit"], "answer": 1,
         "sol": "الباقي الأول هو أقل خانة (least significant digit)، والأخير هو أعلى خانة. لذلك تُقرأ البواقي من الأسفل إلى الأعلى."},

        {"cat": "TF", "q": "في النظام الثماني يُسمح بالرقم 8 لأن 8 < 10.",
         "answer": False,
         "sol": "خطأ. الأساس 8 يسمح بـ0–7 فقط؛ الرقم 8 غير موجود في النظام الثماني. أكبر رقم هو الأساس−1 = 7."},
        {"cat": "TF", "q": "عند تحويل كسر عشري إلى ثنائي، تُقرأ الخانات من الأعلى إلى الأسفل.",
         "answer": True,
         "sol": "صح. نضرب في 2 ونأخذ الجزء الصحيح؛ أول خانة ناتجة هي a₋₁ (أعلى وزن كسري)، لذلك تُقرأ من الأعلى للأسفل، عكس الأعداد الصحيحة."},
        {"cat": "TF", "q": "الكسر (0.1)₁₀ له تمثيل ثنائي منتهٍ (terminating).",
         "answer": False,
         "sol": "خطأ. 0.1 = 1/10 ومقامه 10 ليس قوة للعدد 2، لذا تمثيله الثنائي متكرر: 0.0001100110011… ولا ينتهي."},
        {"cat": "TF", "q": "3A9F₁₆ = 0011 1010 1001 1111₂.",
         "answer": True,
         "sol": "صح. 3=0011, A=1010, 9=1001, F=1111؛ وبما أن كل خانة hex تقابل 4 بتات فالتجميع صحيح."},

        {"cat": "CALC", "q": "حوّل (4021.2)₅ إلى العشري.", "answers": ["511.4"],
         "ph": "مثال: 511.4",
         "sol": "4×125 + 0×25 + 2×5 + 1×1 + 2×0.2 = 500 + 0 + 10 + 1 + 0.4 = 511.4."},
        {"cat": "CALC", "q": "حوّل (175)₁₀ إلى الثماني بالقسمة المتكررة.", "answers": ["257", "(257)8", "0257"],
         "ph": "النتيجة الثمانية",
         "sol": "175÷8=21 r7 | 21÷8=2 r5 | 2÷8=0 r2. اقرأ من الأسفل: 257₈. تحقق: 2×64+5×8+7=175."},
        {"cat": "CALC", "q": "حوّل (0.6875)₁₀ إلى الثنائي.", "answers": ["0.1011", ".1011"],
         "ph": "مثال: 0.1011",
         "sol": "0.6875×2=1.375→1 | 0.375×2=0.75→0 | 0.75×2=1.5→1 | 0.5×2=1.0→1 ⇒ 0.1011₂. تحقق: 0.5+0.125+0.0625=0.6875."},
        {"cat": "CALC", "q": "حوّل (2A6F)₁₆ إلى العشري.", "answers": ["10863"],
         "ph": "النتيجة العشرية",
         "sol": "2×4096 + 10×256 + 6×16 + 15×1 = 8192 + 2560 + 96 + 15 = 10863."},

        {"cat": "ANALYSIS", "q": "العدد 3A9F₁₆: اكتب التمثيل الثنائي (16 بت) والقيمة العشرية.",
         "fields": [{"label": "Binary (16 bits)", "answers": ["0011101010011111"], "ph": "0011..."},
                    {"label": "Decimal", "answers": ["15007"], "ph": "..."}],
         "sol": "3A9F = 0011 1010 1001 1111₂. عشرياً: 3×4096=12288، A×256=2560، 9×16=144، F=15 ⇒ 12288+2560+144+15=15007."},
        {"cat": "ANALYSIS", "q": "العدد 35237₈: اكتب التمثيل الثنائي والست عشري.",
         "fields": [{"label": "Binary", "answers": ["011101010011111", "11101010011111"], "ph": "..."},
                    {"label": "Hex", "answers": ["753F", "753f"], "ph": "..."}],
         "sol": "كل خانة octal → 3 بت: 011 101 010 011 111. أعد التجميع 4 بت: 0111 0101 0011 1111 = 753F."},
        {"cat": "ANALYSIS", "q": "اجمع 111101₂ + 10111₂: اكتب الناتج الثنائي والقيمة العشرية للناتج.",
         "fields": [{"label": "Sum (binary)", "answers": ["1010100", "01010100"], "ph": "..."},
                    {"label": "Sum (decimal)", "answers": ["84"], "ph": "..."}],
         "sol": "الجمع العمودي مع الحمل يعطي 1010100₂. عشرياً: 61 + 23 = 84."},

        {"cat": "DESIGN", "q": "صمّم خطوات تحويل (25.375)₁₀ إلى الثنائي، ثم اكتب الناتج.", "answers": ["11001.011", "11001.0110"],
         "ph": "الناتج الثنائي",
         "sol": "الصحيح: 25÷2 → 11001. الكسر: 0.375×2=0.75→0، 0.75×2=1.5→1، 0.5×2=1→1 ⇒ .011. الناتج 11001.011₂."},
        {"cat": "DESIGN", "q": "لتمثيل عدد 16-بت بالنظام الست عشري، كم خانة hex نحتاج؟", "answers": ["4", "٤"],
         "ph": "عدد الخانات",
         "sol": "كل خانة hex = 4 بتات؛ 16÷4 = 4 خانات. مثال: FFFF₁₆ = 1111 1111 1111 1111₂."},
        {"cat": "DESIGN", "q": "حوّل 1101010111₂ إلى hex باختيار التجميع الصحيح.", "answers": ["357", "0357"],
         "ph": "مثال: 357",
         "sol": "من اليمين: 11 0101 0111. أضف صفرين بادئين: 0011 0101 0111 = 3 5 7 = 357₁₆."},

        {"cat": "TRAP", "q": "طالب كتب: (13)₁₀ = (1011)₂. ما الخطأ وما الإجابة الصحيحة؟", "answers": ["1101", "(1101)2"],
         "ph": "الإجابة الصحيحة",
         "sol": "الخطأ: قرأ البواقي من الأعلى للأسفل. البواقي هي 1,0,1,1 لكن الترتيب الصحيح من الأسفل للأعلى: 1101. تحقق: 8+4+1=13."},
        {"cat": "TRAP", "q": "اكتب أول 8 بتات كسرية للعدد (0.1)₁₀ بالثنائي (بدون تقريب).", "answers": ["0.00011001", ".00011001", "00011001"],
         "ph": "مثال: 0.00011001",
         "sol": "0.1×2=0.2→0 | 0.4→0 | 0.8→0 | 1.6→1 | 1.2→1 | 0.4→0 | 0.8→0 | 1.6→1 ⇒ 0.00011001… والتمثيل لا ينتهي."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["Conversion", "Method", "Read"], "rows": [
                    ["Dec int → base b", "÷b, keep remainder", "bottom ↑"],
                    ["Dec fraction → base b", "×b, keep integer", "top ↓"],
                    ["Base b → Dec", "Σ digit × bᵖ", "—"],
                    ["Hex ↔ Bin", "4 bits per digit", "right → left"],
                    ["Oct ↔ Bin", "3 bits per digit", "right → left"],
                ], "cls": "compact"})],
                [("table", {"head": ["Arithmetic", "Rule"], "rows": [
                    ["0+0 / 0+1 / 1+0", "0 / 1 / 1"],
                    ["1+1", "0 carry 1"],
                    ["1+1+1", "1 carry 1"],
                    ["0−1", "1 borrow 1"],
                    ["1×1", "1 (else 0)"],
                ], "cls": "compact"})]
            ], "1.2fr 1fr"),
            ("note", "green", "<b>أرقام يجب حفظها:</b><br><span class='mono' style='direction:ltr;unicode-bidi:isolate;display:inline-block'>2¹⁰ = 1024 &nbsp;·&nbsp; 2⁸ = 256 &nbsp;·&nbsp; 2¹⁶ = 65,536 &nbsp;·&nbsp; 2²⁰ = 1,048,576 &nbsp;·&nbsp; (777)₈ = 511 &nbsp;·&nbsp; 3A9F₁₆ = 15,007</span>", "Numbers"),
            ("table", {"head": ["Dec", "Bin", "Oct", "Hex", "Dec", "Bin", "Oct", "Hex"], "rows": [
                ["0", "0000", "0", "0", "8", "1000", "10", "8"],
                ["1", "0001", "1", "1", "9", "1001", "11", "9"],
                ["2", "0010", "2", "2", "10", "1010", "12", "A"],
                ["3", "0011", "3", "3", "11", "1011", "13", "B"],
                ["4", "0100", "4", "4", "12", "1100", "14", "C"],
                ["5", "0101", "5", "5", "13", "1101", "15", "D"],
                ["6", "0110", "6", "6", "14", "1110", "16", "E"],
                ["7", "0111", "7", "7", "15", "1111", "17", "F"],
            ], "cls": "compact mono", "widths": ["8%", "17%", "8%", "8%", "8%", "17%", "8%", "8%"]}),
            ("table", {"head": ["السؤال المتوقع", "الطريقة", "الجواب السريع"], "rows": [
                ["(4021.2)₅ → decimal", "Σ digit×5ᵖ", "511.4"],
                ["(175)₁₀ → octal", "÷8 ثم اقرأ ↑", "257"],
                ["(0.6875)₁₀ → binary", "×2 ثم اقرأ ↓", "0.1011"],
                ["3A9F₁₆ → decimal", "Σ digit×16ᵖ", "15007"],
                ["111101₂ + 10111₂", "جمع مع حمل", "1010100₂ = 84"],
                ["1001101₂ − 10111₂", "طرح مع استلاف", "110110₂ = 54"],
                ["1011₂ × 101₂", "إزاحة وجمع", "110111₂ = 55"],
            ], "cls": "compact", "widths": ["36%", "34%", "30%"]}),
            ("note", "sky", "<b>خطة المراجعة الأخيرة (5 دقائق):</b> (1) أعد كتابة جدول 0–15 من الذاكرة. (2) حل تحويلاً صحيحاً وتحويلاً كسرياً. (3) تحقق من جمع وطرح بتحويل عشري. (4) راجع الفخاخ الخمسة أعلاه. (5) اقرأ أسئلة بنك الأسئلة بصوت عالٍ دون حل.", "5-minute plan"),
            ("note", "red", "<b>خمسة فخاخ تكررت في الاختبارات:</b><ol class='clean'><li>اتجاه قراءة الباقي/الخانة.</li><li>الرقم 8 أو 9 في octal.</li><li>نسيان حمل العمود الأخير.</li><li>الاستلاف عبر الأصفار.</li><li>الخلط بين 10₂ و10₈ و10₁₆.</li></ol>", "Top 5 traps"),
        ]
    },
    "lab": {
        "title": "🧪 معمل التحويل بين الأنظمة — Base Converter with Steps",
        "note": "أدخل عدداً صحيحاً أو كسرياً في أي أساس (2–16)، واختر أساس الإخراج. المعمل يعرض الناتج وخطوات القسمة/الضرب كاملة.",
        "controls": """<div class="lab-field"><label>Number / العدد</label><input id="labVal" value="175" placeholder="175 or 3A9F or 0.6875"></div>
<div class="lab-field"><label>From base / من أساس</label><select id="labFrom"><option>2</option><option>5</option><option>8</option><option selected>10</option><option>16</option></select></div>
<div class="lab-field"><label>To base / إلى أساس</label><select id="labTo"><option selected>2</option><option>8</option><option>16</option><option>10</option></select></div>
<div class="lab-field"><label>Fraction digits / خانات الكسر</label><input id="labFrac" value="8" type="number" min="1" max="16"></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, val=D.getElementById('labVal'), from=D.getElementById('labFrom'),
        to=D.getElementById('labTo'), fr=D.getElementById('labFrac'), out=D.getElementById('labOut');
  const digits='0123456789ABCDEF';
  function parse(s,b){
    s=s.trim().toUpperCase().replace(/[−–]/g,'-');
    if(!/^[0-9A-F.]+$/.test(s)) throw new Error('Invalid characters');
    let [ip,fp='']=s.split('.');
    let n=0;
    for(const c of ip){const d=digits.indexOf(c); if(d<0||d>=b) throw new Error('Digit '+c+' is not valid in base '+b); n=n*b+d;}
    let f=0,p=1;
    for(const c of fp){const d=digits.indexOf(c); if(d<0||d>=b) throw new Error('Digit '+c+' is not valid in base '+b); p/=b; f+=d*p;}
    return {n,f,ip,fp};
  }
  function convInt(n,b){
    if(n===0) return {s:'0',steps:['0 ÷ '+b+' = 0  remainder 0']};
    const st=[],r=[];
    while(n>0){const q=Math.floor(n/b), rem=n%b; st.push(n+' ÷ '+b+' = '+q+'  remainder '+rem+'  → '+digits[rem]); r.push(digits[rem]); n=q;}
    return {s:r.reverse().join(''),steps:st};
  }
  function convFrac(f,b,k){
    const st=[],r=[];
    for(let i=0;i<k && f>1e-12;i++){const x=f*b; const d=Math.floor(x+1e-12); st.push(f.toFixed(6)+' × '+b+' = '+x.toFixed(6)+'  → digit '+digits[d]); r.push(digits[d]); f=x-d;}
    return {s:r.join(''),steps:st};
  }
  function run(){
    try{
      const b1=+from.value,b2=+to.value;
      const {n,f}=parse(val.value,b1);
      const I=convInt(Math.floor(n),b2), F=convFrac(f,b2,+fr.value);
      const res=I.s+(F.s?'.'+F.s:'');
      out.textContent='RESULT: ('+val.value+')_'+b1+' = ('+res+')_'+b2+'\n\nINTEGER PART (divide by '+b2+'):\n'+I.steps.join('\n')+
        (F.steps.length?'\n\nFRACTION PART (multiply by '+b2+'):\n'+F.steps.join('\n'):'\n\nFRACTION PART: zero — terminates.');
    }catch(e){out.textContent='ERROR: '+e.message;}
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{val.value='175';from.value='10';to.value='2';fr.value='8';out.textContent='—';});
  run();
})();
""",
}

