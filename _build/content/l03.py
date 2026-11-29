# -*- coding: utf-8 -*-
"""Lecture 03 — Number Codes and Registers (slides 1–15)."""

LECTURE = {
    "num": 3,
    "title_ar": "رموز الأعداد والسجلات",
    "title_en": "Number Codes & Registers — BCD, Gray, ASCII, Parity, Storage",
    "slides": 15,
    "topics": ["BCD", "Gray Code", "ASCII", "Parity Bit", "Binary Cell", "Register", "Data Transfer"],
    "objectives": [
        "تمثيل كل رقم عشري بأربع بتات باستخدام <span class='en'>BCD</span> والتمييز بينه وبين التمثيل الثنائي الكامل.",
        "توليد رمز <span class='en'>Gray</span> من الثنائي والعكس، وتفسير سبب تغيّر بت واحد فقط بين خطوتين متتاليتين.",
        "قراءة رموز <span class='en'>ASCII</span> بالثنائي والست عشري والعشري والثماني، وفهم دور البت الثامن.",
        "حساب بت التكافؤ <span class='en'>parity bit</span> للتكافؤ الفردي والزوجي والتحقق من خطأ البت الواحد.",
        "شرح دور الخلية الثنائية <span class='en'>binary cell</span> والسجل <span class='en'>register</span> في التخزين والنقل والمعالجة.",
    ],
    "pages": [
        {
            "title_ar": "نظرة عامة: لماذا نحتاج رموزاً ثنائية؟",
            "title_en": "Overview & Binary Codes — slides 1–3",
            "blocks": [
                ("p", "تجيب هذه المحاضرة عن سؤالين مترابطين: كيف نُرمّز الأرقام والحروف ببتات، وكيف نُخزّن هذه الرموز وننقلها داخل العتاد <span class='en'>(hardware)</span>؟ الموضوعات الأربعة: <b>الترميز العشري الثنائي</b> <span class='en'>BCD</span>، و<b>رمز غراي</b> <span class='en'>Gray code</span>، و<b>رموز ASCII</b>، ثم <b>بت التكافؤ</b> <span class='en'>parity bit</span>. بعدها ننتقل إلى التخزين: خلايا ثنائية وسجلات ومعالجة بيانات."),
                ("cols", [
                    [("note", "sky", "<b>ما الذي ستنجزه في هذه المحاضرة؟</b><ul class='clean'><li>قراءة رمز <span class='en'>BCD</span> وكتابته.</li><li>التحويل بين الثنائي ورمز غراي.</li><li>فك رموز <span class='en'>ASCII</span>.</li><li>إضافة بت التكافؤ والتحقق منه.</li></ul>", "Learning goals")],
                    [("note", "green", "<b>القاعدة الذهبية:</b> كل ما يدخل الحاسوب يتحول في النهاية إلى بتات 0 و1. الرمز <span class='en'>(code)</span> هو الاتفاق الذي يربط هذه البتات بمعنى بشري: رقم، حرف، أو حالة.", "Golden rule")]
                ], "1fr 1fr"),
                ("svg", """<svg viewBox="0 0 660 142" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1D4E89"/></marker></defs>
<rect x="8" y="30" width="112" height="44" rx="6" fill="#0B2545"/>
<text x="64" y="49" fill="#86EFAC" font-size="10" font-weight="700" text-anchor="middle">HUMAN</text>
<text x="64" y="63" fill="#fff" font-size="8.5" text-anchor="middle">digits / letters</text>
<rect x="150" y="18" width="110" height="30" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="205" y="37" fill="#0B2545" font-size="10" font-weight="700" text-anchor="middle">BCD</text>
<rect x="150" y="55" width="110" height="30" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="205" y="74" fill="#0B2545" font-size="10" font-weight="700" text-anchor="middle">Gray</text>
<rect x="150" y="92" width="110" height="30" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="205" y="111" fill="#0B2545" font-size="10" font-weight="700" text-anchor="middle">ASCII</text>
<rect x="300" y="46" width="112" height="44" rx="6" fill="#FFFBEB" stroke="#B45309"/>
<text x="356" y="65" fill="#B45309" font-size="10" font-weight="700" text-anchor="middle">PARITY BIT</text>
<text x="356" y="79" fill="#92400E" font-size="8.5" text-anchor="middle">error detection</text>
<rect x="450" y="46" width="96" height="44" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="498" y="65" fill="#138530" font-size="10" font-weight="700" text-anchor="middle">REGISTER</text>
<text x="498" y="79" fill="#14532D" font-size="8.5" text-anchor="middle">8-bit storage</text>
<rect x="578" y="46" width="74" height="44" rx="6" fill="#0B2545"/>
<text x="615" y="72" fill="#86EFAC" font-size="12" font-weight="700" text-anchor="middle">CPU</text>
<line x1="122" y1="52" x2="146" y2="33" stroke="#1D4E89" stroke-width="1.4" marker-end="url(#c1)"/>
<line x1="122" y1="52" x2="146" y2="70" stroke="#1D4E89" stroke-width="1.4" marker-end="url(#c1)"/>
<line x1="122" y1="54" x2="146" y2="106" stroke="#1D4E89" stroke-width="1.4" marker-end="url(#c1)"/>
<line x1="262" y1="68" x2="296" y2="68" stroke="#1D4E89" stroke-width="1.4" marker-end="url(#c1)"/>
<line x1="414" y1="68" x2="446" y2="68" stroke="#B45309" stroke-width="1.4" marker-end="url(#c1)"/>
<line x1="548" y1="68" x2="574" y2="68" stroke="#19A93E" stroke-width="1.4" marker-end="url(#c1)"/>
<text x="330" y="128" fill="#475569" font-size="9" text-anchor="middle">Codes represent information; registers hold it; logic processes it.</text>
</svg>""", "من المعنى البشري إلى البتات ثم إلى السجل والمعالج"),
                ("table", {"head": ["المفهوم", "الاسم الإنجليزي", "الوحدة", "الغرض"], "rows": [
                    ["ترميز عشري ثنائي", "<span class='en'>BCD</span>", "4 بت / رقم", "تمثيل أرقام العرض"],
                    ["رمز غراي", "<span class='en'>Gray code</span>", "4 بت فأكثر", "تقليل أخطاء الانتقال"],
                    ["رموز ASCII", "<span class='en'>ASCII</span>", "7 بت (+بت)", "تمثيل الحروف"],
                    ["التكافؤ", "<span class='en'>Parity</span>", "بت واحد", "كشف خطأ البت الواحد"],
                    ["السجل", "<span class='en'>Register</span>", "خلايا متعددة", "تخزين وتحويل البيانات"],
                ], "cls": "compact", "widths": ["28%", "27%", "20%", "25%"]}),
                ("note", "amber", "<b>فخ التسمية:</b> كلمة «رمز» <span class='en'>(code)</span> تعني اتفاقاً على معنى البتات، وليست نظام عدّ جديداً بالضرورة. رمز غراي تحديداً <b>ليس نظاماً عدداً</b>، بل طريقة بديلة لتمثيل البيانات الثنائية.", "Terminology"),
                ("drill", {"title": "تدريب سريع — Overview", "items": [
                    ("كم بتاً يمثل رقمًا واحدًا في <span class='mono'>BCD</span>؟", "<span class='mono'>4</span> بتات"),
                    ("ما اسم الطريقة التي يتغير فيها بت واحد فقط؟", "رمز غراي <span class='en'>Gray</span>"),
                    ("كم بتاً في رمز <span class='en'>ASCII</span> الأصلي؟", "<span class='mono'>7</span> بتات"),
                    ("أين تُخزَّن البتات مؤقتاً؟", "في السجل <span class='en'>register</span>")]}),
            ],
            "traps": [
                "اعتبار رمز غراي نظام عدّ له أوزان كالثنائي العادي.",
                "نسيان أن البت الثامن في <span class='en'>ASCII</span> يُضاف غالباً للتحقق من الخطأ.",
            ],
            "memory": [
                "<span class='en'>BCD</span> = 4 بتات لكل رقم عشري.",
                "الرموز تُخزَّن في سجلات، والمعالجة تتم بدوائر منطقية.",
            ],
        },
        {
            "title_ar": "الترميز العشري الثنائي BCD",
            "title_en": "Binary Coded Decimal — slides 4–5",
            "blocks": [
                ("p", "يمثّل <span class='en'>Binary Coded Decimal</span> كل <b>رقم عشري</b> بأربع بتات مستقلة. فالعدد <span class='mono'>329₁₀</span> يُكتب <span class='mono'>0011 0010 1001</span>؛ لأن 3⇒<span class='mono'>0011</span> و2⇒<span class='mono'>0010</span> و9⇒<span class='mono'>1001</span>. هذا <b>ليس</b> نفسه <span class='mono'>001100101001₂</span> — نفس نمط البتات إذا قرئ كعدد ثنائي يعطي <span class='mono'>809₁₀</span>؛ أما التمثيل الثنائي الكامل لـ <span class='mono'>329₁₀</span> فهو <span class='mono'>101001001₂</span>. السبب في استخدام <span class='en'>BCD</span> هو أن الإنسان يفكر عشرياً بينما الآلة تتعامل ثنائياً."),
                ("example", {"title": "سلايد 3 — فكّ الترميز 0011 0010 1001", "en": "BCD → decimal", "steps": [
                    "قسّم السلسلة إلى مجموعات من أربع بتات من اليسار: <span class='mono'>0011 | 0010 | 1001</span>.",
                    "ترجم كل مجموعة: <span class='mono'>0011=3</span>، <span class='mono'>0010=2</span>، <span class='mono'>1001=9</span>.",
                    "اكتب الأرقام متجاورة: <span class='mono'>329₁₀</span>.",
                ], "answer": "<span class='mono'>0011 0010 1001</span> في <span class='en'>BCD</span> = <span class='mono'>329₁₀</span>", "warn": "لا تحسب المجموعة كوزن <span class='mono'>8,4,2,1</span> للعدد كله؛ كل مجموعة رقم منفصل."}),
                ("cols", [
                    [("table", {"head": ["Dec", "Bin", "Oct", "Hex", "BCD"], "rows": [
                        ["0", "0000", "0", "0", "0000"], ["1", "0001", "1", "1", "0001"],
                        ["2", "0010", "2", "2", "0010"], ["3", "0011", "3", "3", "0011"],
                        ["4", "0100", "4", "4", "0100"], ["5", "0101", "5", "5", "0101"],
                        ["6", "0110", "6", "6", "0110"], ["7", "0111", "7", "7", "0111"],
                    ], "cls": "compact", "widths": ["14%", "26%", "16%", "16%", "28%"]})],
                    [("table", {"head": ["Dec", "Bin", "Oct", "Hex", "BCD"], "rows": [
                        ["8", "1000", "10", "8", "1000"], ["9", "1001", "11", "9", "1001"],
                        ["10", "1010", "12", "A", "0001 0000"], ["11", "1011", "13", "B", "0001 0001"],
                        ["12", "1100", "14", "C", "0001 0010"], ["13", "1101", "15", "D", "0001 0011"],
                        ["14", "1110", "16", "E", "0001 0100"], ["15", "1111", "17", "F", "0001 0101"],
                    ], "cls": "compact", "widths": ["14%", "26%", "16%", "16%", "28%"]})],
                ], "1fr 1fr"),
                ("svg", """<svg viewBox="0 0 660 168" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="20" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Seven-segment display: pins A–G and GND are driven from BCD (all seven segments lit = digit 8)</text>
<polygon points="52,42 118,42 130,50 130,124 118,132 52,132 40,124 40,50" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5"/>
<g stroke="#19A93E" stroke-width="4" stroke-linecap="round" opacity="1">
<line x1="52" y1="48" x2="112" y2="48"/><line x1="122" y1="56" x2="122" y2="82"/>
<line x1="122" y1="92" x2="122" y2="118"/><line x1="52" y1="128" x2="112" y2="128"/>
<line x1="52" y1="88" x2="112" y2="88"/>
</g>
<g stroke="#19A93E" stroke-width="4" stroke-linecap="round">
<line x1="46" y1="56" x2="46" y2="82"/><line x1="46" y1="92" x2="46" y2="118"/>
</g>
<rect x="182" y="58" width="180" height="52" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="272" y="78" fill="#0B2545" font-size="14" font-weight="700" text-anchor="middle">1 0 0 0</text>
<text x="272" y="98" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">BCD input</text>
<line x1="364" y1="84" x2="404" y2="84" stroke="#19A93E" stroke-width="1.6"/>
<rect x="406" y="58" width="164" height="52" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="488" y="78" fill="#14532D" font-size="12" font-weight="700" text-anchor="middle">a b c d e f g</text>
<text x="488" y="98" fill="#138530" font-size="9" text-anchor="middle" font-family="Inter">segments ON</text>
<text x="330" y="146" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">BCD is not efficient as a number system, but it makes decimal displays easy to drive.</text>
</svg>""", "شاشة الأجزاء السبعة: لماذا يبقى <span class='en'>BCD</span> شائعاً في العرض"),
                ("example", {"title": "مثال امتحاني إضافي — 476₁₀ إلى BCD", "en": "decimal → BCD", "steps": [
                    "افكّم العدد إلى أرقامه: 4 و7 و6.",
                    "حوّل كل رقم على حدة: <span class='mono'>4=0100</span>، <span class='mono'>7=0111</span>، <span class='mono'>6=0110</span>.",
                    "الرمز النهائي: <span class='mono'>0100 0111 0110</span> — بينما الثنائي الكامل هو <span class='mono'>111011100₂</span>.",
                ], "answer": "<span class='mono'>476₁₀ = 0100 0111 0110</span> في <span class='en'>BCD</span>"}),
                ("note", "amber", "<b>كفاءة منخفضة:</b> أربع بتات تستطيع تمثيل 16 قيمة، لكن <span class='en'>BCD</span> يستخدم 10 منها فقط. ومع ذلك فهو <b>سهل القراءة</b> ويستخدم لتغذية شاشات الأجزاء السبعة <span class='en'>(seven-segment displays)</span>.", "Efficiency"),
                ("drill", {"title": "تدريب سريع — BCD", "items": [
                    ("<span class='mono'>1001</span> في <span class='en'>BCD</span> = ؟", "<span class='mono'>9</span>"),
                    ("<span class='mono'>58₁₀</span> في <span class='en'>BCD</span> = ؟", "<span class='mono'>0101 1000</span>"),
                    ("كم قيمة صالحة من أصل 16؟", "<span class='mono'>10</span> قيم"),
                    ("أين يُستخدم كثيراً؟", "شاشات الأجزاء السبعة")]}),
            ],
            "traps": [
                "خلط <span class='en'>BCD</span> بالتمثيل الثنائي الكامل للعدد نفسه.",
                "كتابة الأرقام ببتات غير ثابتة الطول؛ يجب أن تكون المجموعة <span class='mono'>4</span> بتات دائماً.",
                "اعتبار الرموز <span class='mono'>1010</span> إلى <span class='mono'>1111</span> أرقاماً صالحة في <span class='en'>BCD</span>.",
            ],
            "memory": [
                "كل رقم عشري ⇒ <span class='mono'>4</span> بتات.",
                "<span class='mono'>329₁₀ ⇒ 0011 0010 1001</span> في <span class='en'>BCD</span>.",
                "غير كفوء لكنه مناسب للعرض العشري.",
            ],
        },
        {
            "title_ar": "رمز غراي: تمثيل بديل بأربع بتات",
            "title_en": "Gray Code — slide 6",
            "blocks": [
                ("p", "<b>رمز غراي</b> <span class='en'>(Gray code)</span> <b>ليس نظام عدد</b>؛ إنه طريقة بديلة لتمثيل بيانات من أربع بتات، وميزته أن <b>بتاً واحداً فقط يتغير</b> عند الانتقال من قيمة إلى التالية. لهذا السبب يُستخدم لتقليل الأخطاء في الاتصال <span class='en'>(communication)</span>، ويمكن توسيعه إلى أعداد أكبر بكثير من أربع بتات."),
                ("formula", "G₃ = B₃ &nbsp;·&nbsp; G₂ = B₃⊕B₂ &nbsp;·&nbsp; G₁ = B₂⊕B₁ &nbsp;·&nbsp; G₀ = B₁⊕B₀"),
                ("cols", [
                    [("table", {"head": ["Dec", "Bin", "Gray"], "rows": [
                        ["0", "<span class='mono'>0000</span>", "<span class='mono'>0000</span>"],
                        ["1", "<span class='mono'>0001</span>", "<span class='mono'>0001</span>"],
                        ["2", "<span class='mono'>0010</span>", "<span class='mono'>0011</span>"],
                        ["3", "<span class='mono'>0011</span>", "<span class='mono'>0010</span>"],
                        ["4", "<span class='mono'>0100</span>", "<span class='mono'>0110</span>"],
                        ["5", "<span class='mono'>0101</span>", "<span class='mono'>0111</span>"],
                        ["6", "<span class='mono'>0110</span>", "<span class='mono'>0101</span>"],
                        ["7", "<span class='mono'>0111</span>", "<span class='mono'>0100</span>"],
                    ], "cls": "compact"})],
                    [("table", {"head": ["Dec", "Bin", "Gray"], "rows": [
                        ["8", "<span class='mono'>1000</span>", "<span class='mono'>1100</span>"],
                        ["9", "<span class='mono'>1001</span>", "<span class='mono'>1101</span>"],
                        ["10", "<span class='mono'>1010</span>", "<span class='mono'>1111</span>"],
                        ["11", "<span class='mono'>1011</span>", "<span class='mono'>1110</span>"],
                        ["12", "<span class='mono'>1100</span>", "<span class='mono'>1010</span>"],
                        ["13", "<span class='mono'>1101</span>", "<span class='mono'>1011</span>"],
                        ["14", "<span class='mono'>1110</span>", "<span class='mono'>1001</span>"],
                        ["15", "<span class='mono'>1111</span>", "<span class='mono'>1000</span>"],
                    ], "cls": "compact"})]
                ], "1fr 1fr"),
                ("example", {"title": "سلايد 5 — الثنائي 0110 إلى غراي", "en": "binary → Gray", "steps": [
                    "انقل أعلى بت: <span class='mono'>G₃ = B₃ = 0</span>.",
                    "اجمع كل بت مع الذي يليه بـ <span class='en'>XOR</span>: <span class='mono'>G₂=0⊕1=1</span>، <span class='mono'>G₁=1⊕1=0</span>، <span class='mono'>G₀=1⊕0=1</span>.",
                    "الناتج <span class='mono'>0101</span> — وهو رمز غراي للعدد 6 في الجدول.",
                ], "answer": "<span class='mono'>0110₂ ⇒ 0101</span> في رمز غراي"}),
                ("svg", """<svg viewBox="0 0 660 148" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="20" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Four consecutive Gray codes: exactly one bit flips at each step</text>
<g font-size="17" font-weight="700" text-anchor="middle">
<rect x="34" y="42" width="116" height="46" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="92" y="72" fill="#0B2545">0000</text>
<rect x="190" y="42" width="116" height="46" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="248" y="72" fill="#0B2545">0001</text>
<rect x="346" y="42" width="116" height="46" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="404" y="72" fill="#0B2545">0011</text>
<rect x="502" y="42" width="116" height="46" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="560" y="72" fill="#0B2545">0010</text>
</g>
<g stroke="#19A93E" stroke-width="1.6" font-family="Inter" font-size="8.5" fill="#138530" text-anchor="middle">
<line x1="152" y1="64" x2="186" y2="64"/><text x="169" y="58">1 bit</text>
<line x1="308" y1="64" x2="342" y2="64"/><text x="325" y="58">1 bit</text>
<line x1="464" y1="64" x2="498" y2="64"/><text x="481" y="58">1 bit</text>
</g>
<g font-family="Inter" font-size="9" fill="#B45309"><text x="248" y="106" text-anchor="middle">LSB flips</text><text x="404" y="106" text-anchor="middle">bit 1 flips</text><text x="560" y="106" text-anchor="middle">LSB flips</text></g>
<text x="330" y="132" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">A single-bit change cannot be mistaken for a jump to a distant value.</text>
</svg>""", "الانتقال ببت واحد بين أربعة رموز متتالية"),
                ("note", "green", "<b>فكّ الرمز:</b> احتفظ بأعلى بت، ثم اجمعـه تراكمياً مع كل بت غراي التالي: <span class='mono'>B₃=G₃</span>، <span class='mono'>B₂=G₃⊕G₂</span>، <span class='mono'>B₁=B₂⊕G₁</span>، <span class='mono'>B₀=B₁⊕G₀</span>.", "Decoding"),
                ("drill", {"title": "تدريب سريع — Gray Code", "items": [
                    ("هل غراي نظام عدد؟", "لا — تمثيل بديل للبتات"),
                    ("كم بتاً يتغير بين 7 و8؟", "بت واحد (<span class='mono'>0100→1100</span>)"),
                    ("غراي للعدد 2", "<span class='mono'>0011</span>"),
                    ("غراي للعدد 15", "<span class='mono'>1000</span>")]}),
            ],
            "traps": [
                "قراءة رمز غراي بالأوزان <span class='mono'>8,4,2,1</span> مباشرة.",
                "ظن أن بتين يتغيران عند الانتقال من 3 إلى 4؛ الصحيح بت واحد.",
                "نسيان أن رمز غراي 15 هو <span class='mono'>1000</span> لا <span class='mono'>1111</span>.",
            ],
            "memory": [
                "Gray ليس نظام عدّ بل تمثيل بديل.",
                "التوليد: <span class='mono'>G = B ⊕ (B ≫ 1)</span>.",
                "بت واحد يتغير في كل خطوة ⇒ أخطاء أقل.",
            ],
        },
        {
            "title_ar": "خصائص رمز غراي وتحويلاته",
            "title_en": "Gray Code Properties & Conversions — slide 6",
            "blocks": [
                ("p", "الفائدة العملية من رمز غراي تظهر عند الانتقال بين قيمتين: في الثنائي العادي قد تتغير عدة بتات في اللحظة نفسها، فيُقرأ عدد خاطئ مؤقتاً. أما في غراي فيتغير بت واحد فقط، مما <b>يقلل الأخطاء في الاتصال</b> ويجعله مناسباً للمشفّرات الميكانيكية. يمكن <b>توسيعه</b> إلى أي عدد من البتات."),
                ("table", {"head": ["الانتقال", "الثنائي", "عدد بتات التغيّر", "رمز غراي", "عدد بتات التغيّر"], "rows": [
                    ["3 → 4", "<span class='mono'>0011→0100</span>", "<span class='mono'>3</span>", "<span class='mono'>0010→0110</span>", "<span class='mono'>1</span>"],
                    ["7 → 8", "<span class='mono'>0111→1000</span>", "<span class='mono'>4</span>", "<span class='mono'>0100→1100</span>", "<span class='mono'>1</span>"],
                    ["9 → 10", "<span class='mono'>1001→1010</span>", "<span class='mono'>2</span>", "<span class='mono'>1101→1111</span>", "<span class='mono'>1</span>"],
                    ["15 → 0", "<span class='mono'>1111→0000</span>", "<span class='mono'>4</span>", "<span class='mono'>1000→0000</span>", "<span class='mono'>1</span>"],
                ], "cls": "compact", "widths": ["14%", "26%", "20%", "26%", "14%"]}),
                ("example", {"title": "مثال إضافي — 13₁₀ إلى غراي", "en": "binary → Gray", "steps": [
                    "13 في التمثيل الثنائي بأربع بتات = <span class='mono'>1101</span>.",
                    "<span class='mono'>G₃=1</span>، <span class='mono'>G₂=1⊕1=0</span>، <span class='mono'>G₁=1⊕0=1</span>، <span class='mono'>G₀=0⊕1=1</span>.",
                    "الناتج <span class='mono'>1011</span>، وهو ما يعطيه الجدول عند Decimal = 13.",
                ], "answer": "<span class='mono'>1101₂ ⇒ 1011</span> غراي"}),
                ("example", {"title": "مثال إضافي — غراي 1111 إلى ثنائي", "en": "Gray → binary", "steps": [
                    "ابدأ بالأعلى: <span class='mono'>B₃=G₃=1</span>.",
                    "تراكمياً: <span class='mono'>B₂=1⊕1=0</span>، <span class='mono'>B₁=0⊕1=1</span>، <span class='mono'>B₀=1⊕1=0</span>.",
                    "الناتج <span class='mono'>1010₂ = 10₁₀</span> — مطابق للجدول.",
                ], "answer": "<span class='mono'>1111</span> غراي ⇒ <span class='mono'>1010₂ = 10</span>"}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="19" fill="#0B2545" font-size="10.5" font-weight="700">Two encoders: binary wheel vs Gray wheel</text>
<circle cx="118" cy="92" r="52" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
<circle cx="118" cy="92" r="30" fill="#fff" stroke="#DC2626"/>
<g font-family="JetBrains Mono" font-size="10" font-weight="700" fill="#991B1B" text-anchor="middle">
<text x="118" y="52">0011</text><text x="163" y="96">0100</text><text x="118" y="140">1000</text><text x="72" y="96">0111</text>
</g>
<text x="118" y="96" fill="#DC2626" font-size="9" font-weight="700" text-anchor="middle">3 bits flip</text>
<circle cx="382" cy="92" r="52" fill="#E8F8EE" stroke="#19A93E" stroke-width="2"/>
<circle cx="382" cy="92" r="30" fill="#fff" stroke="#19A93E"/>
<g font-family="JetBrains Mono" font-size="10" font-weight="700" fill="#14532D" text-anchor="middle">
<text x="382" y="52">0010</text><text x="427" y="96">0110</text><text x="382" y="140">1100</text><text x="336" y="96">0100</text>
</g>
<text x="382" y="96" fill="#138530" font-size="9" font-weight="700" text-anchor="middle">1 bit flips</text>
<text x="540" y="78" fill="#0B2545" font-size="10" font-weight="700" text-anchor="middle" font-family="Inter">SAME POSITION</text>
<text x="540" y="96" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">different codes</text>
<text x="330" y="18" fill="#475569" font-size="8" font-family="Inter" opacity="0"></text>
</svg>""", "لماذا يفضَّل غراي في المستشعرات الميكانيكية"),
                ("note", "amber", "<b>تحذير امتحاني:</b> لا تجمع بتات رمز غراي كأوزان. إذا طُلبت القيمة العشرية، فحوّل إلى ثنائي أولاً ثم اجمع الأوزان <span class='mono'>8,4,2,1</span>.", "Exam warning"),
                ("drill", {"title": "تدريب سريع — Gray Properties", "items": [
                    ("كم بتاً يتغير في غراي دائماً؟", "بت واحد فقط"),
                    ("غراي للعدد 13", "<span class='mono'>1011</span>"),
                    ("فكّ <span class='mono'>1110</span> غراي", "<span class='mono'>1011₂ = 11</span>"),
                    ("هل يتوسع غراي لأكثر من 4 بتات؟", "نعم")]}),
            ],
            "traps": [
                "جمع أوزان رمز غراي مباشرة بدل تحويله إلى ثنائي.",
                "ظن أن أكبر رمز غراي بـ 4 بتات هو <span class='mono'>1111</span>.",
                "نسيان أن التحويل يعتمد على <span class='en'>XOR</span> وليس الجمع العادي.",
            ],
            "memory": [
                "التوليد: <span class='mono'>G = B ⊕ (B≫1)</span>.",
                "الفكّ: <span class='mono'>Bᵢ = Bᵢ₊₁ ⊕ Gᵢ</span>.",
                "بت واحد ⇒ أخطاء أقل في الاتصال.",
            ],
        },
        {
            "title_ar": "رموز ASCII لتمثيل الحروف",
            "title_en": "ASCII Character Code — slides 7",
            "blocks": [
                ("p", "<b>ASCII</b> اختصار لـ <span class='en'>American Standard Code for Information Interchange</span>. هو رمز من <span class='mono'>7</span> بتات يمثل الحروف والأرقام والرموز، وكثيراً ما يُستخدم مع <b>بت ثامن</b> لأغراض <b>كشف الخطأ</b> <span class='en'>(error detection)</span>. الجدول التالي يعطي مثالاً مألوفاً من السلايد: A وB وC وحتى Z وa والرقم 1 والفاصلة العلوية."),
                ("table", {"head": ["Character", "ASCII (bin)", "ASCII (hex)", "Decimal", "Octal"], "rows": [
                    ["A", "<span class='mono'>1000001</span>", "<span class='mono'>41</span>", "<span class='mono'>65</span>", "<span class='mono'>101</span>"],
                    ["B", "<span class='mono'>1000010</span>", "<span class='mono'>42</span>", "<span class='mono'>66</span>", "<span class='mono'>102</span>"],
                    ["C", "<span class='mono'>1000011</span>", "<span class='mono'>43</span>", "<span class='mono'>67</span>", "<span class='mono'>103</span>"],
                    ["Z", "<span class='mono'>1011010</span>", "<span class='mono'>5A</span>", "<span class='mono'>90</span>", "<span class='mono'>132</span>"],
                    ["a", "<span class='mono'>1100001</span>", "<span class='mono'>61</span>", "<span class='mono'>97</span>", "<span class='mono'>141</span>"],
                    ["1", "<span class='mono'>0110001</span>", "<span class='mono'>31</span>", "<span class='mono'>49</span>", "<span class='mono'>61</span>"],
                    ["'", "<span class='mono'>0100111</span>", "<span class='mono'>27</span>", "<span class='mono'>39</span>", "<span class='mono'>47</span>"],
                ], "cls": "compact", "widths": ["20%", "26%", "20%", "18%", "16%"]}),
                ("example", {"title": "سلايد 7 — قراءة 1000001", "en": "ASCII decode", "steps": [
                    "أضف صفراً على اليسار لتكمل بايتاً: <span class='mono'>0100 0001</span>.",
                    "كل أربعة بتات تُقرأ رقماً ست عشرياً: <span class='mono'>4</span> و<span class='mono'>1</span> ⇒ <span class='mono'>41₁₆</span>.",
                    "بالعشري: <span class='mono'>64+1=65</span>، وبالثماني <span class='mono'>101₈</span> ⇒ الحرف <span class='mono'>A</span>.",
                ], "answer": "<span class='mono'>1000001₂ = 41₁₆ = 65₁₀ = 101₈ = 'A'</span>"}),
                ("svg", """<svg viewBox="0 0 660 142" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="20" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Seven ASCII bits plus an optional eighth parity bit</text>
<g font-size="13" font-weight="700" text-anchor="middle">
<rect x="118" y="38" width="66" height="42" rx="5" fill="#FEF2F2" stroke="#DC2626"/>
<text x="151" y="65" fill="#991B1B">P</text>
<rect x="190" y="38" width="52" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="216" y="65" fill="#0B2545">1</text>
<rect x="244" y="38" width="52" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="270" y="65" fill="#0B2545">0</text>
<rect x="298" y="38" width="52" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="324" y="65" fill="#0B2545">0</text>
<rect x="352" y="38" width="52" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="378" y="65" fill="#0B2545">0</text>
<rect x="406" y="38" width="52" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="432" y="65" fill="#0B2545">0</text>
<rect x="460" y="38" width="52" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="486" y="65" fill="#0B2545">0</text>
<rect x="514" y="38" width="52" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="540" y="65" fill="#0B2545">1</text>
</g>
<text x="151" y="95" fill="#B45309" font-size="8.5" text-anchor="middle" font-family="Inter">parity bit</text>
<text x="380" y="95" fill="#1D4E89" font-size="9" text-anchor="middle" font-family="Inter" font-weight="700">7-bit ASCII code for 'A'</text>
<text x="330" y="124" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">Pad with a leading zero to read two hex nibbles: 0100 0001 = 0x41.</text>
</svg>""", "رمز ASCII من 7 بتات والبت الثامن الاختياري"),
                ("note", "green", "<b>اختصار ست عشري:</b> ضع صفراً أمام الرمز ذي السبع بتات لتحصل على 8 بتات، ثم اقرأ كل أربعة بتات كرقم <span class='en'>hex</span> واحد. مثال: <span class='mono'>1000011 → 0100 0011 = 43₁₆</span>.", "Hex shortcut"),
                ("note", "sky", "<b>ترتيب الحروف:</b> الأرقام ثم الحروف الكبيرة ثم الصغيرة في جدول ASCII. لذلك <span class='mono'>'A'=41₁₆</span> و<span class='mono'>'a'=61₁₆</span>، والفرق بينهما <span class='mono'>20₁₆</span>.", "Ordering"),
                ("drill", {"title": "تدريب سريع — ASCII", "items": [
                    ("رمز <span class='en'>ASCII</span> الأصلي = ؟", "<span class='mono'>7</span> بتات"),
                    ("<span class='mono'>41₁₆</span> يمثل أي حرف؟", "<span class='mono'>A</span>"),
                    ("القيمة العشرية لـ <span class='mono'>'C'</span>", "<span class='mono'>67</span>"),
                    ("ما وظيفة البت الثامن غالباً؟", "كشف الخطأ <span class='en'>(parity)</span>")]}),
            ],
            "traps": [
                "اعتبار رمز <span class='en'>ASCII</span> من 8 بتات في تعريفه الأصلي.",
                "خلط التمثيل الست عشري <span class='mono'>41</span> بالقيمة العشرية <span class='mono'>65</span>.",
                "نسيان أن الأرقام في <span class='en'>ASCII</span> رموز أيضاً؛ <span class='mono'>'1'</span> ليس القيمة 1.",
            ],
            "memory": [
                "<span class='en'>ASCII</span> = <span class='mono'>7</span> بتات + بت تحقق اختياري.",
                "<span class='mono'>'A' = 1000001₂ = 41₁₆ = 65₁₀</span>.",
                "أضف صفراً بادئاً لقراءة الست عشري بسهولة.",
            ],
        },
        {
            "title_ar": "رموز التكافؤ: بت التكافؤ",
            "title_en": "Parity Codes — slides 8",
            "blocks": [
                ("p", "تُكوَّن <b>رموز التكافؤ</b> <span class='en'>(parity codes)</span> بإلصاق <b>بت تكافؤ</b> <span class='en'>P</span> بكل كلمة رمز <span class='mono'>C</span>. في <b>التكافؤ الفردي</b> <span class='en'>(odd parity)</span> نختار <span class='mono'>P</span> بحيث يكون <b>مجموع الآحاد فردياً</b>، وفي <b>التكافؤ الزوجي</b> <span class='en'>(even parity)</span> بحيث يكون <b>مجموع الآحاد زوجياً</b>."),
                ("formula", "C′ = P · C &nbsp;·&nbsp; even: count(1) even &nbsp;·&nbsp; odd: count(1) odd"),
                ("table", {"head": ["كلمة الرمز C", "عدد الآحاد", "P زوجي", "الناتج الزوجي", "P فردي", "الناتج الفردي"], "rows": [
                    ["<span class='mono'>1000011</span>", "<span class='mono'>3</span>", "<span class='mono'>1</span>", "<span class='mono'>11000011</span>", "<span class='mono'>0</span>", "<span class='mono'>01000011</span>"],
                    ["<span class='mono'>0110000</span>", "<span class='mono'>2</span>", "<span class='mono'>0</span>", "<span class='mono'>00110000</span>", "<span class='mono'>1</span>", "<span class='mono'>10110000</span>"],
                    ["<span class='mono'>1011000</span>", "<span class='mono'>3</span>", "<span class='mono'>1</span>", "<span class='mono'>11011000</span>", "<span class='mono'>0</span>", "<span class='mono'>01011000</span>"],
                    ["<span class='mono'>0000000</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>00000000</span>", "<span class='mono'>1</span>", "<span class='mono'>10000000</span>"],
                ], "cls": "compact", "widths": ["24%", "15%", "13%", "19%", "13%", "16%"]}),
                ("example", {"title": "سلايد 8 — الكلمة 1000011", "en": "even / odd parity", "steps": [
                    "عدّ الآحاد في <span class='mono'>1000011</span>: يوجد <span class='mono'>3</span> آحاد.",
                    "للتكافؤ الزوجي نضيف <span class='mono'>P=1</span> ⇒ <span class='mono'>1 1000011</span> أي <span class='mono'>11000011</span> وعدد الآحاد <span class='mono'>4</span>.",
                    "للتكافؤ الفردي نضيف <span class='mono'>P=0</span> ⇒ <span class='mono'>0 1000011</span> أي <span class='mono'>01000011</span> وعدد الآحاد <span class='mono'>3</span>.",
                ], "answer": "زوجي: <span class='mono'>11000011</span> · فردي: <span class='mono'>01000011</span>"}),
                ("svg", """<svg viewBox="0 0 660 148" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="20" fill="#0B2545" font-size="10.5" font-weight="700">Concatenating P to the information bits C</text>
<rect x="40" y="44" width="150" height="44" rx="6" fill="#FFFBEB" stroke="#B45309"/>
<text x="115" y="63" fill="#B45309" font-size="12" font-weight="700" text-anchor="middle">P</text>
<text x="115" y="79" fill="#92400E" font-size="8.5" text-anchor="middle">parity bit</text>
<text x="196" y="71" fill="#0B2545" font-size="14">+</text>
<rect x="214" y="44" width="236" height="44" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="332" y="72" fill="#0B2545" font-size="14" font-weight="700" font-family="JetBrains Mono" text-anchor="middle">1000011</text>
<text x="332" y="103" fill="#475569" font-size="8.5" text-anchor="middle">information bits C</text>
<line x1="462" y1="66" x2="502" y2="66" stroke="#19A93E" stroke-width="1.6"/>
<rect x="504" y="38" width="132" height="56" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="570" y="58" fill="#14532D" font-size="10" font-weight="700" text-anchor="middle">code word C′</text>
<text x="570" y="78" fill="#138530" font-size="11" font-weight="700" font-family="JetBrains Mono" text-anchor="middle">P C</text>
<text x="330" y="130" fill="#475569" font-size="9.5" text-anchor="middle">If the received count has the wrong parity, one bit is known to be in error.</text>
</svg>""", "إلصاق بت التكافؤ بكلمة الرمز"),
                ("note", "amber", "<b>حدّ القدرة:</b> التكافؤ <b>يكشف</b> خطأ بت واحد ولا يحدّد مكانه ولا يصححه. وإذا تغير بتان فسيبقى التكافؤ كما هو ويمرّ الخطأ دون اكتشاف.", "Detection limit"),
                ("drill", {"title": "تدريب سريع — Parity", "items": [
                    ("التكافؤ الفردي يعني عدد الآحاد؟", "فردياً"),
                    ("<span class='mono'>0110000</span> فيه كم آحاد؟", "<span class='mono'>2</span>"),
                    ("بت التكافؤ الزوجي لـ <span class='mono'>1011000</span>", "<span class='mono'>1</span>"),
                    ("هل يصحّح التكافؤ الخطأ؟", "لا — يكتشفه فقط")]}),
            ],
            "traps": [
                "جعل عدد الآحاد زوجياً في التكافؤ الفردي والعكس.",
                "إضافة بت التكافؤ في نهاية الكلمة بينما السلايد يضعه في المقدمة.",
                "الظن أن التكافؤ يكتشف خطأ البتين أيضاً.",
            ],
            "memory": [
                "زوجي ⇒ عدد الآحاد زوجي؛ فردي ⇒ عدد الآحاد فردي.",
                "إذا كان العدد الموجود مطلوباً فـ <span class='mono'>P=0</span>، وإلا <span class='mono'>P=1</span>.",
                "يكشف خطأ بت واحد فقط.",
            ],
        },
        {
            "title_ar": "مثال تطبيقي: تكافؤ رموز ASCII",
            "title_en": "Parity Code Example — slides 9–10",
            "blocks": [
                ("p", "المثال المتكرر في السلايدات: نلصق <b>بت تكافؤ</b> برموز <span class='en'>ASCII</span> للحروف <span class='mono'>0</span> و<span class='mono'>X</span> و<span class='mono'>=</span> لنحصل على الترميزين <b>الفردي</b> و<b>الزوجي</b>. نطبّق القاعدة نفسها: نعدّ الآحاد ثم نختار <span class='mono'>P</span>."),
                ("table", {"head": ["Character", "ASCII", "Odd-Parity ASCII", "Even-Parity ASCII"], "rows": [
                    ["<span class='mono'>0</span>", "<span class='mono'>0110000</span>", "<span class='mono'>10110000</span>", "<span class='mono'>00110000</span>"],
                    ["<span class='mono'>X</span>", "<span class='mono'>1011000</span>", "<span class='mono'>01011000</span>", "<span class='mono'>11011000</span>"],
                    ["<span class='mono'>=</span>", "<span class='mono'>0111100</span>", "<span class='mono'>10111100</span>", "<span class='mono'>00111100</span>"],
                ], "cls": "compact", "widths": ["20%", "25%", "28%", "27%"]}),
                ("example", {"title": "سلايد 9 — الحرف 0", "en": "odd and even", "steps": [
                    "رمز <span class='mono'>'0'</span> هو <span class='mono'>0110000</span> ويحتوي <span class='mono'>2</span> آحاد.",
                    "للفردي نحتاج <span class='mono'>3</span> آحاد ⇒ <span class='mono'>P=1</span> ⇒ <span class='mono'>10110000</span>.",
                    "للزوجي نبقي <span class='mono'>2</span> ⇒ <span class='mono'>P=0</span> ⇒ <span class='mono'>00110000</span>.",
                ], "answer": "فردي <span class='mono'>10110000</span> · زوجي <span class='mono'>00110000</span>"}),
                ("example", {"title": "سلايد 10 — الحرف X", "en": "odd and even", "steps": [
                    "رمز <span class='mono'>'X'</span> هو <span class='mono'>1011000</span> ويحتوي <span class='mono'>3</span> آحاد.",
                    "الفردي جاهز ⇒ <span class='mono'>P=0</span> ⇒ <span class='mono'>01011000</span>.",
                    "الزوجي يحتاج <span class='mono'>4</span> ⇒ <span class='mono'>P=1</span> ⇒ <span class='mono'>11011000</span>.",
                ], "answer": "فردي <span class='mono'>01011000</span> · زوجي <span class='mono'>11011000</span>"}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="19" fill="#0B2545" font-size="10.5" font-weight="700">Receiver check for odd parity</text>
<rect x="26" y="40" width="180" height="46" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="116" y="60" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">10110000</text>
<text x="116" y="77" fill="#475569" font-size="8.5" text-anchor="middle">sent: 3 ones = odd</text>
<line x1="208" y1="63" x2="244" y2="63" stroke="#1D4E89" stroke-width="1.5"/>
<rect x="246" y="40" width="180" height="46" rx="6" fill="#FFFBEB" stroke="#B45309"/>
<text x="336" y="60" fill="#B45309" font-size="10" font-weight="700" text-anchor="middle">COUNT THE ONES</text>
<text x="336" y="77" fill="#92400E" font-size="8.5" text-anchor="middle">including P</text>
<rect x="464" y="30" width="176" height="32" rx="5" fill="#E8F8EE" stroke="#19A93E"/>
<text x="552" y="50" fill="#138530" font-size="9.5" font-weight="700" text-anchor="middle">odd ⇒ ACCEPT</text>
<rect x="464" y="70" width="176" height="32" rx="5" fill="#FEF2F2" stroke="#DC2626"/>
<text x="552" y="90" fill="#991B1B" font-size="9.5" font-weight="700" text-anchor="middle">even ⇒ ERROR</text>
<line x1="428" y1="56" x2="460" y2="46" stroke="#19A93E" stroke-width="1.4"/>
<line x1="428" y1="72" x2="460" y2="86" stroke="#DC2626" stroke-width="1.4"/>
<text x="330" y="127" fill="#475569" font-size="9.5" text-anchor="middle">A single flipped bit always changes odd ↔ even.</text>
</svg>""", "كيف يكتشف المستقبل خطأ البت الواحد"),
                ("note", "green", "<b>قاعدة سريعة:</b> إذا كان عدد آحاد رمز <span class='en'>ASCII</span> يطابق التكافؤ المطلوب فاجعل <span class='mono'>P=0</span>، وإلا اجعله <span class='mono'>P=1</span>. لا تحتاج إعادة عدّ الكلمة كاملة.", "Fast rule"),
                ("drill", {"title": "تدريب سريع — Parity Example", "items": [
                    ("فردي <span class='mono'>'='</span>", "<span class='mono'>10111100</span>"),
                    ("زوجي <span class='mono'>'='</span>", "<span class='mono'>00111100</span>"),
                    ("بت فردي لـ <span class='mono'>'X'</span>", "<span class='mono'>0</span>"),
                    ("بت زوجي لـ <span class='mono'>'0'</span>", "<span class='mono'>0</span>")]}),
            ],
            "traps": [
                "عكس قيم <span class='mono'>P</span> بين التكافؤ الفردي والزوجي.",
                "نسيان أن البت يُضاف على اليسار في جداول السلايد.",
                "حساب الآحاد بعد الإضافة بدل عدّ رمز <span class='en'>ASCII</span> أولاً.",
            ],
            "memory": [
                "<span class='mono'>'0' ⇒ 10110000 / 00110000</span> (فردي/زوجي).",
                "<span class='mono'>'X' ⇒ 01011000 / 11011000</span>.",
                "<span class='mono'>'=' ⇒ 10111100 / 00111100</span>.",
            ],
        },
        {
            "title_ar": "الخلية الثنائية والسجلات",
            "title_en": "Binary Storage & Registers — slides 11–12",
            "blocks": [
                ("p", "ال<b>خلية الثنائية</b> <span class='en'>(binary cell)</span> تخزّن بتاً واحداً فقط. وعند تجميع عدة خلايا معاً نحصل على <b>سجل</b> <span class='en'>(register)</span> يحفظ كلمة كاملة مثل <span class='mono'>00101011</span>. يمكن أن تنتقل البيانات <b>من سجل إلى آخر</b>، وتُستخدم الدوائر المنطقية الرقمية <b>لمعالجة</b> هذه البيانات — وهذا ما سنتعلم تصميمه."),
                ("svg", """<svg viewBox="0 0 660 156" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="c2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1D4E89"/></marker></defs>
<text x="18" y="19" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">A register = eight binary cells; data moves register-to-register</text>
<g font-size="14" font-weight="700" text-anchor="middle">
<rect x="24" y="40" width="58" height="44" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="53" y="68" fill="#0B2545">0</text>
<rect x="86" y="40" width="58" height="44" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="115" y="68" fill="#0B2545">0</text>
<rect x="148" y="40" width="58" height="44" rx="4" fill="#E8F8EE" stroke="#19A93E"/><text x="177" y="68" fill="#14532D">1</text>
<rect x="210" y="40" width="58" height="44" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="239" y="68" fill="#0B2545">0</text>
<rect x="272" y="40" width="58" height="44" rx="4" fill="#E8F8EE" stroke="#19A93E"/><text x="301" y="68" fill="#14532D">1</text>
<rect x="334" y="40" width="58" height="44" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="363" y="68" fill="#0B2545">0</text>
<rect x="396" y="40" width="58" height="44" rx="4" fill="#E8F8EE" stroke="#19A93E"/><text x="425" y="68" fill="#14532D">1</text>
<rect x="458" y="40" width="58" height="44" rx="4" fill="#E8F8EE" stroke="#19A93E"/><text x="487" y="68" fill="#14532D">1</text>
</g>
<g font-family="Inter" font-size="8" fill="#475569" text-anchor="middle"><text x="53" y="99">b7</text><text x="115" y="99">b6</text><text x="177" y="99">b5</text><text x="239" y="99">b4</text><text x="301" y="99">b3</text><text x="363" y="99">b2</text><text x="425" y="99">b1</text><text x="487" y="99">b0</text></g>
<text x="256" y="119" fill="#0B2545" font-size="9" font-family="Inter" text-anchor="middle">R1 = 00101011</text>
<line x1="520" y1="62" x2="562" y2="62" stroke="#1D4E89" stroke-width="1.6" marker-end="url(#c2)"/>
<rect x="566" y="40" width="76" height="44" rx="5" fill="#0B2545"/>
<text x="604" y="67" fill="#86EFAC" font-size="11" text-anchor="middle">R2</text>
<text x="330" y="141" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">Each box is one cell holding one bit; eight cells hold one byte.</text>
</svg>""", "ثمان خلايا ثنائية تشكّل سجلاً من 8 بتات"),
                ("table", {"head": ["المستوى", "الوحدة", "عدد البتات", "الوظيفة"], "rows": [
                    ["خلية واحدة", "<span class='en'>Binary cell</span>", "<span class='mono'>1</span>", "تخزين بت واحد"],
                    ["سجل", "<span class='en'>Register</span>", "<span class='mono'>8 / 16 / 32</span>", "تخزين كلمة ونقلها"],
                    ["ذاكرة", "<span class='en'>Memory</span>", "سجلات كثيرة", "تخزين كبير"],
                    ["منطق رقمي", "<span class='en'>Digital logic</span>", "—", "معالجة البيانات"],
                ], "cls": "compact", "widths": ["20%", "27%", "22%", "31%"]}),
                ("example", {"title": "مثال امتحاني — تخزين A في سجل 8 بت", "en": "ASCII in a register", "steps": [
                    "رمز <span class='mono'>'A'</span> في <span class='en'>ASCII</span> هو <span class='mono'>1000001</span> (7 بتات).",
                    "نضيف بت تكافؤ زوجي: عدد الآحاد <span class='mono'>2</span> ⇒ <span class='mono'>P=0</span>.",
                    "محتوى السجل <span class='mono'>01000001</span> أي <span class='mono'>41₁₆</span>.",
                ], "answer": "السجل يحفظ <span class='mono'>01000001</span> = <span class='mono'>41₁₆</span>"}),
                ("note", "sky", "<b>نقل البيانات:</b> نسخ محتوى سجل إلى سجل آخر يحافظ على البتات كما هي. ويمكن تحميلها <b>متوازياً</b> دفعة واحدة أو <b>إزاحتها</b> <span class='en'>(shift)</span> بتاً بتاً.", "Transfer"),
                ("note", "amber", "<b>فخ المفهوم:</b> الخلية لا تخزّن «رقماً»، بل تخزّن <b>قيمة ثنائية واحدة</b> 0 أو 1. الرقم أو الحرف يظهر من مجموعة الخلايا معاً.", "Concept trap"),
                ("drill", {"title": "تدريب سريع — Registers", "items": [
                    ("الخلية الثنائية تخزّن؟", "بتاً واحداً"),
                    ("8 خلايا تشكّل؟", "سجلاً من <span class='mono'>8</span> بتات"),
                    ("ماذا يعني <span class='en'>shift</span>؟", "إزاحة البتات يميناً أو يساراً"),
                    ("أين تتم معالجة البيانات؟", "في الدوائر المنطقية الرقمية")]}),
            ],
            "traps": [
                "ظن أن الخلية الواحدة تخزّن رقماً عشرياً كاملاً.",
                "نسيان أن البيانات تنتقل من سجل إلى سجل دون تغيير محتواها.",
                "خلط التخزين في السجل بالمعالجة في الدوائر المنطقية.",
            ],
            "memory": [
                "خلية = <span class='mono'>1</span> بت · سجل = عدة خلايا.",
                "التخزين في السجل، والمعالجة في الدائرة المنطقية.",
            ],
        },
        {
            "title_ar": "نقل المعلومات وبناء الحاسوب",
            "title_en": "Transfer of Information & Building a Computer — slides 13–15",
            "blocks": [
                ("p", "عند إدخال البيانات من <b>لوحة المفاتيح</b> <span class='en'>(keyboard)</span> تُحوَّل الحروف إلى رموز <span class='en'>ASCII</span>، ثم <b>تُزاح</b> إلى موضعها في السجل، ثم <b>تُخزَّن</b> في الذاكرة. ملاحظة السلايد المهمة: <b>الإدخال من لوحة المفاتيح يكون بصيغة ASCII</b>. ولناء حاسوب نحتاج ثلاثة أشياء: <b>معالجة</b> و<b>تخزين</b> و<b>اتصال</b>، وستتعلم استخدامها وتصميمها."),
                ("svg", """<svg viewBox="0 0 660 152" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1D4E89"/></marker></defs>
<rect x="12" y="40" width="108" height="52" rx="6" fill="#0B2545"/>
<text x="66" y="60" fill="#86EFAC" font-size="10" font-weight="700" text-anchor="middle">KEYBOARD</text>
<text x="66" y="77" fill="#fff" font-size="8.5" text-anchor="middle">ASCII input</text>
<rect x="146" y="40" width="108" height="52" rx="6" fill="#FFFBEB" stroke="#B45309"/>
<text x="200" y="60" fill="#B45309" font-size="10" font-weight="700" text-anchor="middle">SHIFT</text>
<text x="200" y="77" fill="#92400E" font-size="8.5" text-anchor="middle">into place</text>
<rect x="280" y="40" width="108" height="52" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="334" y="60" fill="#138530" font-size="10" font-weight="700" text-anchor="middle">MEMORY</text>
<text x="334" y="77" fill="#14532D" font-size="8.5" text-anchor="middle">store</text>
<rect x="414" y="40" width="108" height="52" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="468" y="60" fill="#0B2545" font-size="10" font-weight="700" text-anchor="middle">PROCESS</text>
<text x="468" y="77" fill="#475569" font-size="8.5" text-anchor="middle">logic circuit</text>
<rect x="548" y="40" width="100" height="52" rx="6" fill="#0B2545"/>
<text x="598" y="67" fill="#86EFAC" font-size="10" font-weight="700" text-anchor="middle">OUTPUT</text>
<g stroke-width="1.5" stroke="#1D4E89"><line x1="122" y1="66" x2="142" y2="66" marker-end="url(#c3)"/><line x1="256" y1="66" x2="276" y2="66" marker-end="url(#c3)"/><line x1="390" y1="66" x2="410" y2="66" marker-end="url(#c3)"/><line x1="524" y1="66" x2="544" y2="66" marker-end="url(#c3)"/></g>
<text x="330" y="122" fill="#475569" font-size="9.5" text-anchor="middle">Processing + storage + communication = the three needs of a computer.</text>
</svg>""", "من ضغطة المفتاح حتى الذاكرة والمعالجة"),
                ("ol", [
                    "نضغط المفتاح <span class='mono'>X</span> فيُولَّد رمزه <span class='en'>ASCII</span> <span class='mono'>1011000</span>.",
                    "نضيف بت تكافؤ فردي <span class='mono'>0</span> فتصبح الكلمة <span class='mono'>01011000</span>.",
                    "تُزاح البتات إلى مواضعها في السجل ذي الثمان خلايا.",
                    "تُنسخ الكلمة إلى الذاكرة، وتظل محفوظة حتى تُقرأ أو تُستبدل.",
                    "تأتي الدائرة المنطقية لتعالج الكلمة حسب المطلوب.",
                ]),
                ("table", {"head": ["الحاجة", "الاسم الإنجليزي", "مثال على المكوّن"], "rows": [
                    ["معالجة", "<span class='en'>Processing</span>", "بوابات ودوائر منطقية"],
                    ["تخزين", "<span class='en'>Storage</span>", "سجلات وذاكرة"],
                    ["اتصال", "<span class='en'>Communication</span>", "نقل بين السجلات"],
                    ["التصميم", "<span class='en'>Design</span>", "ستتعلم بناء هذه المكونات"],
                ], "cls": "compact", "widths": ["20%", "32%", "48%"]}),
                ("example", {"title": "مثال امتحاني — تتبّع الحرف X", "en": "keyboard to memory", "steps": [
                    "<span class='mono'>'X' = 1011000₂ = 58₁₆</span>.",
                    "عدد الآحاد <span class='mono'>3</span> ⇒ بت التكافؤ الفردي <span class='mono'>0</span>.",
                    "الكلمة المرسلة <span class='mono'>01011000</span> تُزاح ثم تُخزَّن في الذاكرة.",
                ], "answer": "<span class='mono'>01011000</span> مخزَّنة في السجل ثم الذاكرة"}),
                ("note", "green", "<b>الثلاثية الذهبية:</b> أي حاسوب رقمي = <b>معالجة + تخزين + اتصال</b>، وكلها تعمل على بتات 0 و1.", "Golden trio"),
                ("drill", {"title": "تدريب سريع — Data Transfer", "items": [
                    ("صيغة إدخال لوحة المفاتيح", "<span class='en'>ASCII</span>"),
                    ("ما يحدث قبل التخزين؟", "الإزاحة إلى الموضع <span class='en'>(shift)</span>"),
                    ("احتياجات الحاسوب الثلاثة", "معالجة، تخزين، اتصال"),
                    ("أين تُعالج البيانات؟", "في الدوائر المنطقية")]}),
            ],
            "traps": [
                "ظن أن لوحة المفاتيح ترسل أرقاماً عشرية بدل رموز <span class='en'>ASCII</span>.",
                "خلط الإزاحة <span class='en'>(shift)</span> بالتخزين النهائي في الذاكرة.",
                "حذف «الاتصال» من احتياجات الحاسوب الثلاثة.",
            ],
            "memory": [
                "الإدخال من لوحة المفاتيح يكون <span class='en'>ASCII</span>.",
                "الترتيب: إدخال ← إزاحة ← تخزين ← معالجة.",
                "معالجة + تخزين + اتصال.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "الكتابة الصحيحة للعدد 329 بترميز <span class='en'>BCD</span> هي:",
         "options": ["<span class='mono'>101001001₂</span>", "<span class='mono'>0011 0010 1001</span>", "<span class='mono'>110100101</span>", "<span class='mono'>001100101000</span>"], "answer": 1,
         "sol": "نعالج كل رقم على حدة: 3⇒<span class='mono'>0011</span>، 2⇒<span class='mono'>0010</span>، 9⇒<span class='mono'>1001</span>. الناتج <span class='mono'>0011 0010 1001</span>. أما <span class='mono'>101001001₂</span> فهو التمثيل الثنائي الكامل للعدد 329 وليس <span class='en'>BCD</span>."},
        {"cat": "MCQ", "q": "أهم خاصية لـ <span class='en'>Gray code</span> هي:",
         "options": ["يتغير بت واحد فقط بين قيمتين متتاليتين", "له أوزان <span class='mono'>8,4,2,1</span>", "يتكوّن من 7 بتات دائماً", "لا يمكن توسيعه"], "answer": 0,
         "sol": "رمز غراي ليس نظام عدد بل تمثيل بديل، وقاعدته أن بتاً واحداً فقط يتغير عند الانتقال إلى القيمة التالية؛ لذلك يقلل أخطاء الاتصال ويمكن توسيعه إلى أي عدد من البتات."},
        {"cat": "MCQ", "q": "رمز <span class='en'>ASCII</span> للحرف <span class='mono'>A</span> بالست عشري هو:",
         "options": ["<span class='mono'>41</span>", "<span class='mono'>65</span>", "<span class='mono'>101</span>", "<span class='mono'>1000001</span>"], "answer": 0,
         "sol": "الرمز الثنائي <span class='mono'>1000001</span> يُكمل بصفر بادئ فيصبح <span class='mono'>0100 0001</span>، أي <span class='mono'>41₁₆</span>. القيمة <span class='mono'>65</span> عشرية و<span class='mono'>101</span> ثمانية."},
        {"cat": "MCQ", "q": "الكلمة ذات 8 بتات بتكافؤ فردي لرمز <span class='en'>ASCII</span> للحرف <span class='mono'>0</span> (<span class='mono'>0110000</span>) هي:",
         "options": ["<span class='mono'>00110000</span>", "<span class='mono'>10110000</span>", "<span class='mono'>01100000</span>", "<span class='mono'>11110000</span>"], "answer": 1,
         "sol": "الرمز يحتوي آحاداً اثنين، والتكافؤ الفردي يريد عدداً فردياً؛ نضيف <span class='mono'>P=1</span> على اليسار فنحصل <span class='mono'>10110000</span> بعدد آحاد ثلاثة."},

        {"cat": "TF", "q": "تمثيل <span class='en'>BCD</span> للعدد 329 هو نفسه تمثيله الثنائي الكامل.", "answer": False,
         "sol": "خطأ. <span class='en'>BCD</span> يعامل كل رقم وحده فيعطي <span class='mono'>0011 0010 1001</span>، بينما الثنائي الكامل يعامل العدد ككل فيعطي <span class='mono'>101001001₂</span>. الرموز مختلفة تماماً."},
        {"cat": "TF", "q": "في رمز غراي يتغير بت واحد فقط عند الانتقال من عدد إلى الذي يليه.", "answer": True,
         "sol": "صح. هذه هي الخاصية الجوهرية لرمز غراي، وهي التي تجعله مفيداً في تقليل أخطاء الاتصال والمشفّرات الميكانيكية؛ مثلاً <span class='mono'>0010→0110</span> عند الانتقال من 3 إلى 4 يتغير بت واحد."},
        {"cat": "TF", "q": "رمز <span class='en'>ASCII</span> الأصلي من 7 بتات، وقد يُضاف إليه بت ثامن للتحقق من الخطأ.", "answer": True,
         "sol": "صح. التعريف هو <span class='mono'>7</span> بتات، والبت الثامن يُستخدم غالباً كبت تكافؤ <span class='en'>(parity)</span> لا كجزء من الرمز الأصلي."},
        {"cat": "TF", "q": "بت التكافؤ الزوجي يجعل مجموع الآحاد فردياً.", "answer": False,
         "sol": "خطأ. التكافؤ الزوجي يجعل مجموع الآحاد زوجياً، والتكافؤ الفردي يجعله فردياً. مثال: <span class='mono'>0110000</span> فيه آحادان، فيكون بت التكافؤ الزوجي <span class='mono'>0</span> والفردي <span class='mono'>1</span>."},

        {"cat": "CALC", "q": "اكتب 476₁₀ بترميز <span class='en'>BCD</span>.", "answers": ["0100 0111 0110", "010001110110"], "ph": "3 groups × 4 bits",
         "sol": "نفكّم العدد إلى 4 و7 و6، ثم نترجم كل رقم: <span class='mono'>4=0100</span>، <span class='mono'>7=0111</span>، <span class='mono'>6=0110</span>. الناتج <span class='mono'>0100 0111 0110</span>."},
        {"cat": "CALC", "q": "ما القيمة العشرية للرمز <span class='en'>BCD</span> <span class='mono'>1001 0011 0101</span>؟", "answers": ["935"], "ph": "decimal",
         "sol": "نقسّم إلى مجموعات: <span class='mono'>1001=9</span>، <span class='mono'>0011=3</span>، <span class='mono'>0101=5</span>. نكتب الأرقام متجاورة فنحصل <span class='mono'>935₁₀</span>."},
        {"cat": "CALC", "q": "حوّل الثنائي <span class='mono'>1011₂</span> إلى رمز غراي بأربع بتات.", "answers": ["1110"], "ph": "4-bit Gray",
         "sol": "<span class='mono'>G₃=1</span>، <span class='mono'>G₂=1⊕0=1</span>، <span class='mono'>G₁=0⊕1=1</span>، <span class='mono'>G₀=1⊕1=0</span> ⇒ <span class='mono'>1110</span>، وهو رمز غراي للعدد 11 في الجدول."},
        {"cat": "CALC", "q": "فكّ رمز غراي <span class='mono'>1101</span> إلى ثنائي.", "answers": ["1001"], "ph": "binary",
         "sol": "<span class='mono'>B₃=1</span>، <span class='mono'>B₂=1⊕1=0</span>، <span class='mono'>B₁=0⊕0=0</span>، <span class='mono'>B₀=0⊕1=1</span> ⇒ <span class='mono'>1001₂=9₁₀</span>."},

        {"cat": "ANALYSIS", "q": "لرمز <span class='en'>ASCII</span> <span class='mono'>1000011</span>: اكتب قيمة <span class='en'>hex</span> والقيمة العشرية والحرف المقابل.",
         "fields": [{"label": "Hex", "answers": ["43"], "ph": "مثال: 41"},
                    {"label": "Decimal", "answers": ["67"], "ph": "..."},
                    {"label": "Character", "answers": ["C"], "ph": "..."}],
         "sol": "نضيف صفراً بادئاً: <span class='mono'>0100 0011</span> ⇒ <span class='mono'>43₁₆</span>. بالعشري <span class='mono'>64+2+1=67</span>، وبجدول <span class='en'>ASCII</span> الحرف هو <span class='mono'>C</span>."},
        {"cat": "ANALYSIS", "q": "لكلٍّ من <span class='mono'>0110000</span> و<span class='mono'>1011000</span> احسب عدد الآحاد وبت التكافؤ الفردي.",
         "fields": [{"label": "Ones in 0110000", "answers": ["2"], "ph": "..."},
                    {"label": "Odd P for 0110000", "answers": ["1"], "ph": "..."},
                    {"label": "Ones in 1011000", "answers": ["3"], "ph": "..."},
                    {"label": "Odd P for 1011000", "answers": ["0"], "ph": "..."}],
         "sol": "الأول فيه آحادان فنحتاج <span class='mono'>P=1</span> ليصبح المجموع <span class='mono'>3</span> (فردي). الثاني فيه ثلاثة آحاد وهو فردي أصلاً فنضع <span class='mono'>P=0</span>."},
        {"cat": "ANALYSIS", "q": "سجل 8 بت يحفظ <span class='mono'>01000011</span>. اكتب قيمته الست عشرية وحرف <span class='en'>ASCII</span> وعدد آحاده.",
         "fields": [{"label": "Hex", "answers": ["43"], "ph": "..."},
                    {"label": "Character", "answers": ["C"], "ph": "..."},
                    {"label": "Ones", "answers": ["3"], "ph": "..."}],
         "sol": "نقرأ البتات كمجموعتين <span class='mono'>0100|0011 = 43₁₆</span>، أي الحرف <span class='mono'>C</span>. عدد الآحاد: <span class='mono'>0+1+0+0+0+0+1+1=3</span>."},

        {"cat": "DESIGN", "q": "صمّم الكلمة المكونة من 8 بتات لإرسال الحرف <span class='mono'>=</span> بتكافؤ زوجي.", "answers": ["00111100"], "ph": "8-bit code",
         "sol": "رمز <span class='mono'>'='</span> هو <span class='mono'>0111100</span> ويحتوي أربعة آحاد، وهو عدد زوجي؛ لذلك نضع <span class='mono'>P=0</span> على اليسار فتكون النتيجة <span class='mono'>00111100</span>."},
        {"cat": "DESIGN", "q": "اكتب خطوات تحويل 7 (<span class='mono'>0111₂</span>) إلى رمز غراي ثم العودة إلى الثنائي.", "answers": ["0100:0111", "0100,0111"], "ph": "Gray , Binary",
         "sol": "التحويل: <span class='mono'>G₃=0</span>، <span class='mono'>G₂=0⊕1=1</span>، <span class='mono'>G₁=1⊕1=0</span>، <span class='mono'>G₀=1⊕1=0</span> ⇒ <span class='mono'>0100</span>. الفكّ: <span class='mono'>B₃=0</span>، <span class='mono'>B₂=0⊕1=1</span>، <span class='mono'>B₁=1⊕0=1</span>، <span class='mono'>B₀=1⊕0=1</span> ⇒ <span class='mono'>0111</span>."},
        {"cat": "DESIGN", "q": "صمّم المقارنة بين تمثيل 329 في <span class='en'>BCD</span> وفي الثنائي الكامل.", "answers": ["001100101001:101001001", "0011 0010 1001 , 101001001"], "ph": "BCD : Binary",
         "sol": "في <span class='en'>BCD</span> نعالج الأرقام 3 و2 و9 منفردة فنحصل <span class='mono'>0011 0010 1001</span>. في الثنائي الكامل: <span class='mono'>329=256+64+8+1=101001001₂</span>. الأولى أطول لكنها أسهل قراءة بصرياً."},

        {"cat": "TRAP", "q": "طالب كتب: «<span class='en'>BCD</span> للعدد 329 هو 101001001». ما الخطأ؟", "answers": ["101001001 هو الثنائي الكامل؛ BCD هو 0011 0010 1001"], "ph": "التصحيح",
         "sol": "الطالب كتب التمثيل الثنائي الكامل للعدد 329. في <span class='en'>BCD</span> يجب تمثيل كل رقم بأربع بتات: <span class='mono'>3=0011</span>، <span class='mono'>2=0010</span>، <span class='mono'>9=1001</span> ⇒ <span class='mono'>0011 0010 1001</span>."},
        {"cat": "TRAP", "q": "طالب قال: «رمز غراي للعدد 6 هو 0110». صحّح له.", "answers": ["0101"], "ph": "الرمز الصحيح",
         "sol": "الصحيح <span class='mono'>0101</span>؛ لأن <span class='mono'>(6)₁₀ = 0110₂</span> في الثنائي، ورمز غراي يُحسب بـ <span class='mono'>G₂=0⊕1=1</span> و<span class='mono'>G₁=1⊕1=0</span> و<span class='mono'>G₀=1⊕0=1</span>. أما <span class='mono'>0110</span> فهو رمز غراي للعدد 4."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["Topic", "القاعدة الذهبية", "مثال"], "rows": [
                    ["<span class='en'>BCD</span>", "4 بتات لكل رقم", "<span class='mono'>329⇒0011 0010 1001</span>"],
                    ["<span class='en'>Gray</span>", "بت واحد يتغير", "<span class='mono'>6⇒0101</span>"],
                    ["<span class='en'>ASCII</span>", "7 بتات + بت تحقق", "<span class='mono'>A⇒41₁₆⇒65₁₀</span>"],
                ], "cls": "compact"})],
                [("table", {"head": ["Parity", "0", "X", "="], "rows": [
                    ["<span class='en'>Odd</span>", "<span class='mono'>10110000</span>", "<span class='mono'>01011000</span>", "<span class='mono'>10111100</span>"],
                    ["<span class='en'>Even</span>", "<span class='mono'>00110000</span>", "<span class='mono'>11011000</span>", "<span class='mono'>00111100</span>"],
                ], "cls": "compact"})]
            ], "1.15fr 1fr"),
            ("note", "green", "<b>حقائق للحفظ:</b> <span class='en'>BCD</span> يستخدم 10 من 16 تركيبة · غراي ليس نظام عدد · <span class='mono'>G = B⊕(B≫1)</span> · <span class='mono'>'A'=41₁₆</span> · الخلية = بت واحد والسجل = عدة خلايا.", "Core facts"),
            ("note", "red", "<b>أخطر خمسة أخطاء:</b><ol class='clean'><li>خلط <span class='en'>BCD</span> بالثنائي الكامل.</li><li>قراءة غراي بالأوزان <span class='mono'>8,4,2,1</span>.</li><li>اعتبار <span class='en'>ASCII</span> رمزاً من 8 بتات.</li><li>عكس التكافؤ الفردي والزوجي.</li><li>ظن أن التكافؤ يصحّح الخطأ.</li></ol>", "Top 5 traps"),
            ("note", "sky", "<b>طريقة التحقق:</b> بعد كل تحويل أعد العدّ أو التجميع. في <span class='en'>BCD</span> تحقق أن كل مجموعة لا تتجاوز <span class='mono'>1001</span>؛ وفي التكافؤ أعد عدد الآحاد كاملاً؛ وفي غراي تأكد أن بتاً واحداً فقط تغيّر.", "Check trick"),
        ]
    },
    "lab": {
        "title": "🧪 معمل الرموز والتكافؤ — Codes & Parity Lab",
        "note": "أدخل رقماً أو حرفاً واختر نوع الرمز. يعرض المعمل الترميز العشري الثنائي ورمز غراي ورموز ASCII وبت التكافؤ ومحتوى السجل، مع خطوات كل تحويل.",
        "controls": """<div class="lab-field"><label>Value / القيمة</label><input id="labVal" value="A" type="text"></div>
<div class="lab-field"><label>Operation / العملية</label><select id="labFrom"><option value="ascii">ASCII decode</option><option value="bcd">Decimal → BCD</option><option value="gray">Binary ↔ Gray</option><option value="parityE">Even parity</option><option value="parityO">Odd parity</option><option value="register">8-bit register</option></select></div>
<div class="lab-field"><label>Bits / عدد البتات</label><select id="labBits"><option>4</option><option>7</option><option selected>8</option></select></div>
<div class="lab-field"><label>Input type / نوع الإدخال</label><select id="labMode"><option value="char">Character / حرف</option><option value="dec">Decimal / عدد</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, val=D.getElementById('labVal'), from=D.getElementById('labFrom'),
        bits=D.getElementById('labBits'), mode=D.getElementById('labMode'), out=D.getElementById('labOut');
  function pad(s,w){return ('0'.repeat(w)+String(s)).slice(-w);}
  function bin7(n){return pad(n.toString(2),7);}
  function gray4(n){return pad((n^(n>>1)).toString(2),4);}
  function ungray(s){let b=0,prev=0;for(let i=0;i<s.length;i++){const g=+(s[i]);const bit=i===0?g:(prev^g);b=(b<<1)|bit;prev=bit;}return b;}
  function parity(s,wantOdd){const ones=(s.match(/1/g)||[]).length;const p=wantOdd?(ones%2?0:1):(ones%2?1:0);return {p,code:String(p)+s,total:ones+p};}
  function run(){
    const op=from.value, kind=mode.value, w=+bits.value, raw=val.value||'A';
    let txt='Input: '+raw+'  |  type: '+kind+'\n\n';
    if(op==='ascii'){
      const code=kind==='char'?raw.charCodeAt(0):(parseInt(raw,10)||65);
      txt+='7-bit ASCII : '+bin7(code)+'\nHex         : '+code.toString(16).toUpperCase()+'\n';
      txt+='Decimal     : '+code+'\nOctal       : '+code.toString(8)+'\n';
      txt+='Padded byte : '+pad(code.toString(2),8);
    } else if(op==='bcd'){
      const n=Math.abs(parseInt(raw,10)||0);
      const groups=String(n).split('').map(d=>pad((+d).toString(2),4));
      txt+='Decimal : '+n+'\nBCD     : '+groups.join(' ')+'\nBinary  : '+n.toString(2)+'\n';
      txt+='Check   : '+groups.length+' decimal digits x 4 bits';
    } else if(op==='gray'){
      const n=(parseInt(raw,10)||0)&15;
      const g=gray4(n);
      txt+='Decimal : '+n+'\nBinary  : '+pad(n.toString(2),4)+'\nGray    : '+g+'\n';
      txt+='Decode  : '+pad(ungray(g).toString(2),4)+' = '+ungray(g)+'\n';
      txt+='Bits changed from 0 : '+(g.match(/1/g)||[]).length;
    } else if(op==='parityE'||op==='parityO'){
      const code=kind==='char'?raw.charCodeAt(0):(parseInt(raw,10)||48);
      const s=bin7(code), wantOdd=(op==='parityO'), r=parity(s,wantOdd);
      txt+='ASCII 7 bits : '+s+'\nOnes in code : '+(s.match(/1/g)||[]).length+'\n';
      txt+='Parity type  : '+(wantOdd?'odd':'even')+'\nP (left)     : '+r.p+'\n';
      txt+='Code word    : '+r.code+'\nTotal ones   : '+r.total+' ('+(r.total%2?'odd':'even')+')';
    } else if(op==='register'){
      const code=kind==='char'?raw.charCodeAt(0):(parseInt(raw,10)||0);
      const s=pad(code.toString(2),w);
      txt+='Register width : '+w+' bits\nStored word    : '+s+'\n';
      txt+='Hex value      : '+code.toString(16).toUpperCase()+'\n';
      txt+='Cells          : '+s.split('').join(' | ');
    }
    out.textContent=txt;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{
    val.value='A'; from.value='ascii'; bits.value='8'; mode.value='char'; out.textContent='—'; run();
  });
  run();
})();
""",
}
