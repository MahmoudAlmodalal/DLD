# -*- coding: utf-8 -*-
"""Lecture 06 — NAND, NOR, XOR, XNOR & Logic Conventions (slides 1–19)."""

LECTURE = {
    "num": 6,
    "title_ar": "بوابات منطقية إضافية: NAND وNOR وXOR",
    "title_en": "More Logic Functions: NAND, NOR, XOR, XNOR & Logic Conventions",
    "slides": 19,
    "topics": ["Function Count", "NAND", "NOR", "Functional Completeness", "XOR", "XNOR", "DeMorgan", "SOP Conversion", "Positive Logic", "Negative Logic"],
    "objectives": [
        "حساب عدد الدوال الممكنة بعدد المدخلات <span class='mono'>N</span> من العلاقة <span class='mono'>2^(2^N)</span>.",
        "تحليل بوابتي <span class='mono'>NAND</span> و<span class='mono'>NOR</span> واستنتاج خصائصهما الجبرية من جدول الحقيقة.",
        "بناء بوابات <span class='mono'>NOT</span> و<span class='mono'>AND</span> و<span class='mono'>OR</span> باستخدام <span class='mono'>NAND</span> فقط أو <span class='mono'>NOR</span> فقط.",
        "التعريف ببوابتي <span class='mono'>XOR</span> و<span class='mono'>XNOR</span> وتمييز جدوليهما.",
        "تطبيق قاعدة دي مورغان لتفسير الرموز ذات الفقاعات <span class='en'>(bubble-style symbols)</span>.",
        "التحويل بين <span class='en'>SOP</span> ودوائر <span class='mono'>NAND</span>-<span class='mono'>NAND</span> و<span class='mono'>NOR</span>-<span class='mono'>NOR</span>، والتمييز بين المنطق الموجب والسالب.",
    ],
    "pages": [
        {
            "title_ar": "كم دالة منطقية توجد لعدد مدخلات معلوم؟",
            "title_en": "Logic Functions of N Variables — slides 1–3",
            "blocks": [
                ("p", "كل جدول حقيقة ممثل دالة منطقية واحدة. إذا كان عدد المدخلات <span class='mono'>N</span> فإن جدول الحقيقة يحتوي <span class='mono'>2^N</span> صفاً، ولكل صف ناتج إما 0 أو 1، فيكون عدد الدوال الممكنة <span class='mono'>2^(2^N)</span>. درسنا حتى الآن دالتين فقط هما <span class='mono'>AND</span> و<span class='mono'>OR</span>، وهناك دوال كثيرة لم نعرّفها بعد."),
                ("formula", "rows = 2^N &nbsp;·&nbsp; possible functions = 2^(2^N)"),
                ("table", {"head": ["<span class='mono'>N</span>", "عدد الصفوف <span class='mono'>2^N</span>", "عدد الدوال <span class='mono'>2^(2^N)</span>", "ملاحظة"], "rows": [
                    ["<span class='mono'>1</span>", "2", "4", "دوال صغيرة"],
                    ["<span class='mono'>2</span>", "4", "16", "عرفنا 2 منها فقط"],
                    ["<span class='mono'>3</span>", "8", "256", "مثال امتحاني"],
                    ["<span class='mono'>4</span>", "16", "65,536", "تنمو بسرعة هائلة"],
                ], "cls": "compact", "widths": ["12%", "28%", "32%", "28%"]}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l06a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">2 inputs → 4 rows → 16 possible output columns → 16 different functions</text>
<g font-size="9" fill="#0B2545"><text x="26" y="48">00</text><text x="26" y="70">01</text><text x="26" y="92">10</text><text x="26" y="114">11</text></g>
<g font-size="8" fill="#1D4E89"><text x="90" y="48">0000</text><text x="90" y="70">0001</text><text x="90" y="92">0010</text><text x="90" y="114">1111</text></g>
<line x1="150" y1="80" x2="212" y2="80" stroke="#19A93E" stroke-width="1.5" marker-end="url(#l06a)"/>
<rect x="220" y="46" width="170" height="68" rx="7" fill="#E8F8EE" stroke="#19A93E"/>
<text x="305" y="70" fill="#14532D" font-size="11" text-anchor="middle">16 output patterns</text>
<text x="305" y="90" fill="#138530" font-size="10" text-anchor="middle">= 2^(2^2) = 16 functions</text>
<text x="418" y="70" fill="#5B21B6" font-size="10" font-weight="700">0001 → AND</text>
<text x="418" y="94" fill="#B45309" font-size="10" font-weight="700">1110 → NAND</text>
<text x="330" y="141" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">Each different output column defines a different Boolean function</text>
</svg>""", "من صفوف المدخلات إلى دوال ممكنة"),
                ("example", {"title": "مثال — الدالة ذات العمود <span class='mono'>0001</span>", "en": "Worked", "steps": [
                    "أربع صفوف للمدخلات: <span class='mono'>00,01,10,11</span>.",
                    "عمود الناتج <span class='mono'>0001</span> يعني أن الناتج 1 عند <span class='mono'>11</span> فقط.",
                    "هذه هي دالة <span class='mono'>AND</span>: <span class='mono'>Y=AB</span>.",
                    "عمود <span class='mono'>1110</span> هو مكمّلها، أي <span class='mono'>NAND</span>: <span class='mono'>Y=(AB)'</span>.",
                ], "answer": "<span class='mono'>0001 ⇒ AND · 1110 ⇒ NAND</span>"}),
                ("note", "amber", "<b>لماذا نعرّف بوابات جديدة؟</b> لأن دوال إضافية مثل <span class='mono'>NAND</span> و<span class='mono'>NOR</span> و<span class='mono'>XOR</span> تعطي <b>عتاداً أرخص ومرونة أكبر</b> <span class='en'>(cheaper hardware, more flexibility)</span>، ويمكن تنفيذ كل الدوال باستخدام بوابة واحدة فقط.", "Why new gates?"),
                ("drill", {"title": "تدريب سريع — Function Count", "en": "Quick Drill — answers in green", "items": [
                    ("عدد الصفوف لـ <span class='mono'>N=3</span>؟", "<span class='mono'>2³=8</span>"),
                    ("عدد الدوال لـ <span class='mono'>N=2</span>؟", "<span class='mono'>16</span>"),
                    ("عدد الدوال لـ <span class='mono'>N=3</span>؟", "<span class='mono'>256</span>"),
                    ("كم دالة عرّفناها حتى الآن؟", "دالتان (<span class='mono'>AND</span> و<span class='mono'>OR</span>)")]}),
            ],
            "traps": [
                "خلط <span class='mono'>2^N</span> (عدد الصفوف) مع <span class='mono'>2^(2^N)</span> (عدد الدوال).",
                "حساب <span class='mono'>2N</span> بدل <span class='mono'>2^N</span> عند <span class='mono'>N=3</span>.",
                "ظن أن عدد الدوال لـ <span class='mono'>N=2</span> هو 8 بدل 16.",
            ],
            "memory": [
                "صفوف = <span class='mono'>2^N</span> · دوال = <span class='mono'>2^(2^N)</span>.",
                "<span class='mono'>N=2 ⇒ 16 · N=3 ⇒ 256</span>.",
                "كل عمود ناتج مختلف = دالة مختلفة.",
            ],
        },
        {
            "title_ar": "بوابة NAND وخصائصها",
            "title_en": "The NAND Gate & Its Properties — slides 4–6",
            "blocks": [
                ("p", "بوابة <span class='mono'>NAND</span> هي بوابة <span class='mono'>AND</span> يتبعها عاكس <span class='en'>(inverter)</span>؛ لذا ناتجها هو مكمّل الحاصل <span class='mono'>Y=(AB)'</span>. رمزها بوابة <span class='mono'>AND</span> مع دائرة صغيرة عند المخرج تدل على النفي."),
                ("formula", "Y=(AB)' &nbsp;·&nbsp; NAND(a,a)=a' &nbsp;·&nbsp; (NAND(a,b))'=ab &nbsp;·&nbsp; NAND(a',b')=a+b"),
                ("table", {"head": ["<span class='mono'>A</span>", "<span class='mono'>B</span>", "<span class='mono'>AB</span>", "<span class='mono'>Y=(AB)'</span>"], "rows": [
                    ["0", "0", "0", "1"], ["0", "1", "0", "1"], ["1", "0", "0", "1"], ["1", "1", "1", "0"],
                ], "cls": "compact", "widths": ["25%", "25%", "25%", "25%"]}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l06b" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">AND gate followed by an inverter = NAND gate with an output bubble</text>
<text x="22" y="62" fill="#0B2545" font-size="11">A</text><text x="22" y="98" fill="#0B2545" font-size="11">B</text>
<g stroke="#1D4E89"><line x1="36" y1="58" x2="100" y2="76"/><line x1="36" y1="94" x2="100" y2="82"/></g>
<path d="M100,64 h20 a22,22 0 0 1 0,44 h-20 z" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="126" y="90" fill="#0B2545" font-size="10">AND</text>
<line x1="144" y1="86" x2="188" y2="86" stroke="#1D4E89"/>
<path d="M188,70 l22,16 l-22,16 z" fill="#F5F3FF" stroke="#6D28D9"/>
<circle cx="216" cy="86" r="4" fill="#fff" stroke="#DC2626" stroke-width="1.5"/>
<text x="230" y="90" fill="#5B21B6" font-size="11">Y=(AB)'</text>
<text x="330" y="66" fill="#475569" font-size="22" font-family="Inter">⇔</text>
<rect x="390" y="56" width="112" height="58" rx="8" fill="#E8F8EE" stroke="#19A93E"/>
<text x="446" y="78" fill="#14532D" font-size="11" text-anchor="middle">single NAND</text>
<text x="446" y="98" fill="#138530" font-size="10" text-anchor="middle">symbol + bubble</text>
<line x1="260" y1="86" x2="318" y2="86" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l06b)"/>
<text x="520" y="86" fill="#B45309" font-size="10" font-family="Inter">bubble = inversion</text>
<text x="330" y="140" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">Output is LOW only when all inputs are HIGH</text>
</svg>""", "AND مع عاكس = NAND"),
                ("example", {"title": "إثبات الخاصية الثالثة", "en": "Worked proof", "steps": [
                    "نريد إثبات <span class='mono'>NAND(a',b')=a+b</span>.",
                    "بالتعريف: <span class='mono'>NAND(a',b')=(a'b')'</span>.",
                    "دي مورغان: <span class='mono'>(a'b')'=a''+b''=a+b</span>.",
                    "إذن بوابة <span class='mono'>NAND</span> بمدخلين مكمّلين تعمل كبوابة <span class='mono'>OR</span> ✓.",
                ], "answer": "<span class='mono'>(a'b')'=a+b</span>"}),
                ("note", "green", "<b>الخصائص الثلاث:</b> ربط مدخلي <span class='mono'>NAND</span> معاً يعطي <span class='mono'>NOT</span>؛ مكمل ناتجه يعطي <span class='mono'>AND</span>؛ وتكميل مدخليه يعطي <span class='mono'>OR</span>. أي أنه يستطيع تنفيذ العمليات الثلاث الأساسية.", "Three properties"),
                ("drill", {"title": "تدريب سريع — NAND", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>NAND(a,a)=?</span>", "<span class='mono'>a'</span>"),
                    ("<span class='mono'>(NAND(a,b))'=?</span>", "<span class='mono'>ab</span>"),
                    ("<span class='mono'>NAND(a',b')=?</span>", "<span class='mono'>a+b</span>"),
                    ("ناتج <span class='mono'>NAND</span> يكون 0 متى؟", "كل المدخلات 1")]}),
            ],
            "traps": [
                "نسيان وصول الفقاعة إلى الناتج فتُقرأ البوابة كـ <span class='mono'>AND</span>.",
                "الخلط بين <span class='mono'>NAND(a',b')</span> و<span class='mono'>NAND(a,b)</span>.",
                "اعتبار <span class='mono'>NAND(a,a)=a</span> بدل <span class='mono'>a'</span>.",
            ],
            "memory": [
                "<span class='mono'>Y=(AB)'</span> — حاصل مكمّل.",
                "<span class='mono'>NAND(a,a)=a' · NAND(a',b')=a+b</span>.",
                "الفقاعة عند المخرج تعني النفي <span class='en'>(inversion)</span>.",
            ],
        },
        {
            "title_ar": "شاملية بوابة NAND",
            "title_en": "Universality of NAND — slides 6, 15",
            "blocks": [
                ("p", "لأن <span class='mono'>NAND</span> يبني <span class='mono'>NOT</span> و<span class='mono'>AND</span> و<span class='mono'>OR</span>، فإن <b>أي دالة تبديلية</b> يمكن تنفيذها باستخدام بوابات <span class='mono'>NAND</span> وحدها. تسمى هذه البوابة <b>أولية</b> أو <b>شاملة وظيفياً</b> <span class='en'>(primitive / functionally complete)</span>."),
                ("svg", """<svg viewBox="0 0 660 194" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Three constructions using NAND gates only</text>
<text x="18" y="50" fill="#138530" font-size="10" font-weight="700">1) NOT = tied NAND inputs</text>
<path d="M150,38 h26 a18,18 0 0 1 0,36 h-26 z" fill="#E8F8EE" stroke="#19A93E"/>
<circle cx="182" cy="56" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="200" y="60" fill="#14532D" font-size="10">Y=(A·A)'=A'</text>
<line x1="96" y1="56" x2="150" y2="56" stroke="#19A93E"/>
<text x="66" y="60" fill="#0B2545" font-size="10">A</text>
<text x="18" y="100" fill="#1D4E89" font-size="10" font-weight="700">2) AND = two NANDs</text>
<path d="M150,90 h26 a18,18 0 0 1 0,36 h-26 z" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="182" cy="108" r="3.5" fill="#fff" stroke="#DC2626"/>
<path d="M214,90 h26 a18,18 0 0 1 0,36 h-26 z" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="246" cy="108" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="264" y="112" fill="#0B2545" font-size="10">Y=((AB)')'=AB</text>
<line x1="96" y1="100" x2="150" y2="100" stroke="#1D4E89"/><line x1="96" y1="116" x2="150" y2="116" stroke="#1D4E89"/>
<line x1="182" y1="108" x2="214" y2="108" stroke="#1D4E89"/>
<text x="18" y="152" fill="#6D28D9" font-size="10" font-weight="700">3) OR = NAND with complemented inputs</text>
<path d="M360,140 h24 a16,16 0 0 1 0,32 h-24 z" fill="#F5F3FF" stroke="#6D28D9"/>
<circle cx="390" cy="156" r="3.5" fill="#fff" stroke="#DC2626"/>
<path d="M330,126 h22 a16,16 0 0 1 0,32 h-22 z" fill="#F5F3FF" stroke="#6D28D9"/>
<circle cx="358" cy="142" r="3.5" fill="#fff" stroke="#DC2626"/>
<path d="M330,162 h22 a16,16 0 0 1 0,32 h-22 z" fill="#F5F3FF" stroke="#6D28D9"/>
<circle cx="358" cy="178" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="410" y="162" fill="#5B21B6" font-size="10">Y=((A')(B'))'=A+B</text>
<text x="18" y="184" fill="#475569" font-size="9" font-family="Inter">The same single gate type builds every elementary operator</text>
</svg>""", "NAND يبني NOT وAND وOR"),
                ("table", {"head": ["المطلوب", "التركيب بـ <span class='mono'>NAND</span>", "المعادلة"], "rows": [
                    ["<span class='mono'>NOT A</span>", "ربط مدخلي البوابة بـ <span class='mono'>A</span>", "<span class='mono'>(AA)'=A'</span>"],
                    ["<span class='mono'>AB</span>", "ناتج <span class='mono'>NAND</span> يدخل <span class='mono'>NAND</span> آخر", "<span class='mono'>Y=((AB)')'=AB</span>"],
                    ["<span class='mono'>A+B</span>", "نكمّل كل مدخل ثم <span class='mono'>NAND</span>", "<span class='mono'>(A'B')'=A+B</span>"],
                ], "cls": "compact", "widths": ["22%", "44%", "34%"]}),
                ("example", {"title": "مثال محسوب — بوابة <span class='mono'>OR</span> من <span class='mono'>NAND</span>", "en": "Worked", "steps": [
                    "نكوّن <span class='mono'>A'=(AA)'</span> و<span class='mono'>B'=(BB)'</span>.",
                    "ندخل هاذين المخرجين إلى بوابة <span class='mono'>NAND</span> ثالثة.",
                    "الناتج <span class='mono'>Y=(A'B')'=A''+B''=A+B</span>.",
                    "التحقق عند <span class='mono'>A=1,B=0</span>: <span class='mono'>A'=0,B'=1</span> ⇒ <span class='mono'>(0·1)'=1 ✓</span>.",
                ], "answer": "<span class='mono'>((AA)'(BB)')'=A+B</span>"}),
                ("note", "green", "<b>تعريف شامل:</b> البوابة التي تستطيع وحدها تنفيذ أي دالة تبديلية تسمى <b>شاملة وظيفياً</b>. كل من <span class='mono'>NAND</span> و<span class='mono'>NOR</span> تمتلك هذه الخاصية.", "Functionally complete"),
                ("note", "amber", "<b>لماذا تفضَّل في الصناعة؟</b> رقاقة واحدة كل بواباتها <span class='mono'>NAND</span> أسهل تصنيعاً من مزج <span class='mono'>AND</span> و<span class='mono'>OR</span> و<span class='mono'>NOT</span>، وهي عادةً أسرع في التبديل وأقل تكلفة.", "IC manufacturing"),
                ("drill", {"title": "تدريب سريع — NAND Universality", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>NOT</span> من <span class='mono'>NAND</span>؟", "مدخلان مربوطان معاً"),
                    ("<span class='mono'>AND</span> من <span class='mono'>NAND</span>؟", "بوابتان، الثانية تعكس الأولى"),
                    ("<span class='mono'>OR</span> من <span class='mono'>NAND</span>؟", "مدخلان مكمّلان"),
                    ("ماذا يعني <span class='en'>functionally complete</span>؟", "تنفيذ أي دالة ببوابة واحدة")]}),
            ],
            "traps": [
                "اعتبار <span class='mono'>NAND</span> شاملاً لأنه ينفّذ <span class='mono'>NOT</span> و<span class='mono'>AND</span> فقط ونسيان إثبات <span class='mono'>OR</span>.",
                "توصيل مدخلَي <span class='mono'>NAND</span> بـ 0 و1 بدل توصيلهما معاً عند صنع <span class='mono'>NOT</span>.",
                "ظن أن <span class='mono'>(A'B')'=A'B'</span> بدل <span class='mono'>A+B</span>.",
            ],
            "memory": [
                "<span class='mono'>NAND(a,a)=a'</span> ⇒ <span class='mono'>NOT</span>.",
                "<span class='mono'>((AB)')'=AB</span> ⇒ <span class='mono'>AND</span>.",
                "<span class='mono'>(A'B')'=A+B</span> ⇒ <span class='mono'>OR</span>.",
            ],
        },
        {
            "title_ar": "بوابة NOR وخصائصها",
            "title_en": "The NOR Gate & Its Properties — slides 7–8, 12",
            "blocks": [
                ("p", "بوابة <span class='mono'>NOR</span> هي بوابة <span class='mono'>OR</span> يتبعها عاكس، أي <span class='mono'>Y=(A+B)'</span>. رمزها بوابة <span class='mono'>OR</span> مع دائرة فقاعة عند المخرج. ناتجها يكون 0 فقط عندما يكون كل المدخلات 1؟ لا — يكون 1 فقط عندما <b>كل المدخلات 0</b>."),
                ("formula", "Y=(A+B)' &nbsp;·&nbsp; NOR(a,a)=a' &nbsp;·&nbsp; (NOR(a,b))'=a+b &nbsp;·&nbsp; NOR(a',b')=ab"),
                ("table", {"head": ["<span class='mono'>A</span>", "<span class='mono'>B</span>", "<span class='mono'>A+B</span>", "<span class='mono'>Y=(A+B)'</span>"], "rows": [
                    ["0", "0", "0", "1"], ["0", "1", "1", "0"], ["1", "0", "1", "0"], ["1", "1", "1", "0"],
                ], "cls": "compact", "widths": ["25%", "25%", "25%", "25%"]}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l06c" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">NOR symbol = OR gate with an output inversion bubble</text>
<text x="22" y="60" fill="#0B2545" font-size="11">A</text><text x="22" y="98" fill="#0B2545" font-size="11">B</text>
<g stroke="#1D4E89"><line x1="36" y1="56" x2="100" y2="72"/><line x1="36" y1="94" x2="100" y2="88"/></g>
<path d="M100,58 q24,28 0,56 h16 q34,-28 0,-56 z" fill="#EAF3FC" stroke="#1D4E89"/>
<line x1="140" y1="86" x2="180" y2="86" stroke="#1D4E89"/>
<circle cx="186" cy="86" r="4.5" fill="#fff" stroke="#DC2626" stroke-width="1.5"/>
<text x="202" y="90" fill="#0B2545" font-size="11">Y=(A+B)'</text>
<text x="330" y="70" fill="#475569" font-size="22" font-family="Inter">⇔</text>
<rect x="388" y="54" width="120" height="64" rx="8" fill="#E8F8EE" stroke="#19A93E"/>
<text x="448" y="78" fill="#14532D" font-size="11" text-anchor="middle">OR + inverter</text>
<text x="448" y="98" fill="#138530" font-size="10" text-anchor="middle">= one NOR gate</text>
<line x1="240" y1="86" x2="312" y2="86" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l06c)"/>
<text x="330" y="140" fill="#B45309" font-size="9.5" text-anchor="middle" font-family="Inter">Output is HIGH only when all inputs are LOW</text>
</svg>""", "OR مع عاكس = NOR"),
                ("example", {"title": "إثبات <span class='mono'>NOR(a',b')=ab</span>", "en": "Worked proof", "steps": [
                    "بالتعريف: <span class='mono'>NOR(a',b')=(a'+b')'</span>.",
                    "دي مورغان: <span class='mono'>(a'+b')'=a''b''=ab</span>.",
                    "إذن بوابة <span class='mono'>NOR</span> ذات المدخلات المكمّلة تعمل كـ <span class='mono'>AND</span> ✓.",
                    "ولو أردنا <span class='mono'>OR</span>: نأخذ مكمل الناتج ⇒ <span class='mono'>((a+b)')'=a+b</span>.",
                ], "answer": "<span class='mono'>(a'+b')'=ab</span>"}),
                ("note", "sky", "<b>مقارنة سريعة:</b> <span class='mono'>NOR(a,a)=(a+a)'=a'</span> يعطي <span class='mono'>NOT</span> تماماً كما في <span class='mono'>NAND</span>، لكن شرط ناتج 1 مختلف: في <span class='mono'>NOR</span> كل المدخلات يجب أن تكون 0.", "NOR vs NAND"),
                ("drill", {"title": "تدريب سريع — NOR", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>NOR(a,a)=?</span>", "<span class='mono'>a'</span>"),
                    ("<span class='mono'>(NOR(a,b))'=?</span>", "<span class='mono'>a+b</span>"),
                    ("<span class='mono'>NOR(a',b')=?</span>", "<span class='mono'>ab</span>"),
                    ("متى ناتج <span class='mono'>NOR</span> = 1؟", "عند كل المدخلات 0")]}),
            ],
            "traps": [
                "قراءة <span class='mono'>NOR</span> كأنه <span class='mono'>NAND</span> في شرط الناتج 1.",
                "ظن أن <span class='mono'>NOR(a',b')=a+b</span> (الصحيح <span class='mono'>ab</span>).",
                "نسيان الفقاعة عند المخرج التي تجعل الناتج مكمّلاً.",
            ],
            "memory": [
                "<span class='mono'>Y=(A+B)'</span>.",
                "<span class='mono'>NOR(a,a)=a' · NOR(a',b')=ab</span>.",
                "الناتج 1 فقط عند كل المدخلات 0.",
            ],
        },
        {
            "title_ar": "شاملية بوابة NOR",
            "title_en": "Universality of NOR — slides 9, 16",
            "blocks": [
                ("p", "كما أن <span class='mono'>NAND</span> شامل، فإن <span class='mono'>NOR</span> شامل وظيفياً أيضاً: نستطيع بناء <span class='mono'>NOT</span> و<span class='mono'>OR</span> و<span class='mono'>AND</span> باستخدام <span class='mono'>NOR</span> فقط. لذلك يمكن تحقيق أي تصميم بأي من البوابتين."),
                ("svg", """<svg viewBox="0 0 660 190" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">NOR-only constructions of NOT, OR and AND</text>
<text x="18" y="48" fill="#138530" font-size="10" font-weight="700">1) NOT</text>
<path d="M120,36 q22,26 0,52 h14 q30,-26 0,-52 z" fill="#E8F8EE" stroke="#19A93E"/>
<circle cx="150" cy="62" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="170" y="66" fill="#14532D" font-size="10">(A+A)'=A'</text>
<text x="18" y="104" fill="#1D4E89" font-size="10" font-weight="700">2) OR</text>
<path d="M120,92 q22,26 0,52 h14 q30,-26 0,-52 z" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="150" cy="118" r="3.5" fill="#fff" stroke="#DC2626"/>
<path d="M184,92 q22,26 0,52 h14 q30,-26 0,-52 z" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="214" cy="118" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="234" y="122" fill="#0B2545" font-size="10">((A+B)')'=A+B</text>
<text x="18" y="154" fill="#6D28D9" font-size="10" font-weight="700">3) AND: complement each input, then NOR</text>
<path d="M420,138 q20,24 0,48 h13 q28,-24 0,-48 z" fill="#F5F3FF" stroke="#6D28D9"/>
<circle cx="448" cy="162" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="470" y="166" fill="#5B21B6" font-size="10">(A'+B')'=AB</text>
<text x="18" y="180" fill="#475569" font-size="9" font-family="Inter">One gate family is enough for every switching function</text>
</svg>""", "NOR يبني NOT وOR وAND"),
                ("table", {"head": ["المطلوب", "التركيب بـ <span class='mono'>NOR</span>", "المعادلة"], "rows": [
                    ["<span class='mono'>NOT A</span>", "مدخلان مربوطان بـ <span class='mono'>A</span>", "<span class='mono'>(A+A)'=A'</span>"],
                    ["<span class='mono'>A+B</span>", "مكمل ناتج <span class='mono'>NOR</span>", "<span class='mono'>((A+B)')'=A+B</span>"],
                    ["<span class='mono'>AB</span>", "مدخلات مكمّلة ثم <span class='mono'>NOR</span>", "<span class='mono'>(A'+B')'=AB</span>"],
                ], "cls": "compact", "widths": ["22%", "44%", "34%"]}),
                ("example", {"title": "مثال محسوب — <span class='mono'>AND</span> من <span class='mono'>NOR</span>", "en": "Worked", "steps": [
                    "نكوّن <span class='mono'>A'=(A+A)'</span> و<span class='mono'>B'=(B+B)'</span>.",
                    "ندخل هاذين المخرجين في بوابة <span class='mono'>NOR</span> أخرى.",
                    "الناتج <span class='mono'>Y=(A'+B')'=A''B''=AB</span>.",
                    "التحقق عند <span class='mono'>A=1,B=1</span>: <span class='mono'>A'=B'=0</span> ⇒ <span class='mono'>(0+0)'=1 ✓</span>.",
                ], "answer": "<span class='mono'>((A+A)'+(B+B)')'=AB</span>"}),
                ("note", "green", "<b>نتيجة مهمة:</b> <span class='mono'>NAND</span> و<span class='mono'>NOR</span> كلاهما شامل وظيفياً. أي دالة يمكن تنفيذها من أي منهما، والاختيار يعتمد على السرعة والتكلفة وسهولة التصنيع.", "Both are complete"),
                ("note", "sky", "<b>تحقق سريع:</b> لكي تقتنع ببناء <span class='mono'>AND</span> من <span class='mono'>NOR</span>، جرّب <span class='mono'>A=1,B=0</span>: يصبح <span class='mono'>A'=0,B'=1</span> فيمثل <span class='mono'>(0+1)'=0</span> ✓، وعند <span class='mono'>1,1</span> يعطي <span class='mono'>(0+0)'=1</span> ✓ — وهذا سلوك <span class='mono'>AND</span> بالضبط.", "Quick check"),
                ("drill", {"title": "تدريب سريع — NOR Universality", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>NOT</span> من <span class='mono'>NOR</span>؟", "مدخلان مربوطان معاً"),
                    ("<span class='mono'>OR</span> من <span class='mono'>NOR</span>؟", "بوابتان، الثانية تعكس الأولى"),
                    ("<span class='mono'>AND</span> من <span class='mono'>NOR</span>؟", "مدخلات مكمّلة ثم <span class='mono'>NOR</span>"),
                    ("هل <span class='mono'>NOR</span> شامل؟", "نعم")]}),
            ],
            "traps": [
                "عكس طريقتَي بناء <span class='mono'>AND</span> و<span class='mono'>OR</span> بين <span class='mono'>NAND</span> و<span class='mono'>NOR</span>.",
                "ظن أن <span class='mono'>NOR</span> لا يستطيع بناء <span class='mono'>AND</span>.",
                "نسيان مكّل المدخلات عند بناء <span class='mono'>AND</span> من <span class='mono'>NOR</span>.",
            ],
            "memory": [
                "<span class='mono'>(A+A)'=A'</span>.",
                "<span class='mono'>((A+B)')'=A+B</span>.",
                "<span class='mono'>(A'+B')'=AB</span>.",
            ],
        },
        {
            "title_ar": "بوابتا XOR وXNOR",
            "title_en": "The XOR & XNOR Gates — slides 10–11",
            "blocks": [
                ("p", "بوابة <b><span class='mono'>XOR</span></b> أو <b>أو حصري</b> <span class='en'>(exclusive-OR)</span> ترفع ناتجها إلى 1 عندما <b>أحد المدخلات فقط</b> يساوي 1، ورمزها <span class='mono'>⊕</span>. بوابة <b><span class='mono'>XNOR</span></b> هي مكمّلها، ورمزها <span class='mono'>⊙</span>، فناتجها 1 عندما يكون المدخلان متساويين."),
                ("formula", "A⊕B = A'B + AB' &nbsp;·&nbsp; A⊙B = AB + A'B' = (A⊕B)'"),
                ("table", {"head": ["<span class='mono'>A</span>", "<span class='mono'>B</span>", "<span class='mono'>A⊕B</span>", "<span class='mono'>A⊙B</span>"], "rows": [
                    ["0", "0", "0", "1"], ["0", "1", "1", "0"], ["1", "0", "1", "0"], ["1", "1", "0", "1"],
                ], "cls": "compact", "widths": ["25%", "25%", "25%", "25%"]}),
                ("svg", """<svg viewBox="0 0 660 186" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">XOR has an extra curved input line; XNOR adds an output bubble</text>
<text x="20" y="66" fill="#0B2545" font-size="11">A</text><text x="20" y="102" fill="#0B2545" font-size="11">B</text>
<path d="M36,58 q22,26 0,52 h16 q34,-26 0,-52 z" fill="#EAF3FC" stroke="#1D4E89"/>
<path d="M34,58 q10,26 0,52" fill="none" stroke="#1D4E89"/>
<text x="106" y="90" fill="#0B2545" font-size="11">Y=A⊕B</text>
<text x="330" y="72" fill="#475569" font-size="22" font-family="Inter">⇔</text>
<text x="370" y="58" fill="#138530" font-size="10" font-family="Inter">exactly one input HIGH</text>
<text x="20" y="140" fill="#0B2545" font-size="11">A</text><text x="20" y="176" fill="#0B2545" font-size="11">B</text>
<path d="M36,132 q22,26 0,52 h16 q34,-26 0,-52 z" fill="#E8F8EE" stroke="#19A93E"/>
<path d="M34,132 q10,26 0,52" fill="none" stroke="#19A93E"/>
<circle cx="106" cy="158" r="4" fill="#fff" stroke="#DC2626"/>
<text x="122" y="162" fill="#14532D" font-size="11">Y=A⊙B</text>
<text x="370" y="140" fill="#B45309" font-size="10" font-family="Inter">both inputs equal → output 1</text>
</svg>""", "رمزا XOR وXNOR"),
                ("example", {"title": "تقييم مباشر", "en": "Worked", "steps": [
                    "<span class='mono'>1⊕1=0</span> لأن المدخلين ليس «أحدهما فقط».",
                    "<span class='mono'>1⊕0=1</span> و<span class='mono'>0⊕1=1</span>.",
                    "<span class='mono'>1⊙1=1</span> و<span class='mono'>0⊙0=1</span> (التساوي).",
                    "<span class='mono'>1⊙0=0</span> لأن <span class='mono'>XNOR</span> مكمّل <span class='mono'>XOR</span>.",
                ], "answer": "<span class='mono'>1⊕1=0 · 1⊕0=1 · 1⊙1=1 · 1⊙0=0</span>"}),
                ("note", "green", "<b>التفسير اللفظي:</b> <span class='mono'>XOR</span> يؤكد ناتجه عندما يكون <b>مدخل واحد بالضبط</b> مؤكداً <span class='en'>(asserted)</span>، ولهذا يسمى «أو حصرياً». <span class='mono'>XNOR</span> يعكس هذا الشرط.", "Meaning of XOR"),
                ("note", "sky", "<b>مثال إضافي)</b> لثلاثة مدخلات، <span class='mono'>XOR</span> يعطي 1 إذا كان عدد الآحاد فردياً <span class='en'>(odd parity)</span>: <span class='mono'>1⊕0⊕1=0</span> لأن عدد الآحاد 2 زوجي.", "3-input XOR"),
                ("drill", {"title": "تدريب سريع — XOR / XNOR", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>1⊕1=?</span>", "<span class='mono'>0</span>"),
                    ("<span class='mono'>0⊕1=?</span>", "<span class='mono'>1</span>"),
                    ("<span class='mono'>1⊙1=?</span>", "<span class='mono'>1</span>"),
                    ("علاقة <span class='mono'>XNOR</span> بـ <span class='mono'>XOR</span>؟", "مكمّل لها")]}),
            ],
            "traps": [
                "اعتبار <span class='mono'>XOR</span> مثل <span class='mono'>OR</span> عند <span class='mono'>1,1</span> (الصحيح 0).",
                "نسيان أن <span class='mono'>XNOR</span> مكمّل <span class='mono'>XOR</span> فيكون ناتجه 1 عند التساوي.",
                "ظن أن <span class='mono'>1⊕0⊕1=1</span> (الصحيح 0 لأن عدد الآحاد زوجي).",
            ],
            "memory": [
                "<span class='mono'>A⊕B=A'B+AB'</span>.",
                "<span class='mono'>A⊙B=AB+A'B'</span>.",
                "<span class='mono'>XOR</span>: مدخل واحد فقط · <span class='mono'>XNOR</span>: تساوي المدخلين.",
            ],
        },
        {
            "title_ar": "دي مورغان وتكافؤ الرموز ذات الفقاعات",
            "title_en": "DeMorgan & Bubble-Style Gate Equivalence — slides 12–14, 17–18",
            "blocks": [
                ("p", "قاعدة دي مورغان هي المفتاح لقراءة الرموز ذات الفقاعات: <b>انقل الفقاعة إلى اليسار، وبدّل شكل البوابة، وكمّل المتغيرات عند الفقاعات</b>. لهذا فإن بوابة <span class='mono'>NAND</span> ذات القراءة الفعّالة المرتفعة تعادل رماً آخر بفقاعات على المدخلات والمخرج عند قراءته منطقياً."),
                ("formula", "(a+b)' = a'b' &nbsp;·&nbsp; (ab)' = a'+b' &nbsp;·&nbsp; (a')'=a"),
                ("svg", """<svg viewBox="0 0 660 152" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l06d" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Two NAND symbols: AND with output bubble ⇄ OR with input bubbles only</text>
<text x="20" y="62" fill="#0B2545" font-size="11">A</text><text x="20" y="94" fill="#0B2545" font-size="11">B</text>
<path d="M48,50 h24 a18,18 0 0 1 0,36 h-24 z" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="78" cy="68" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="94" y="72" fill="#0B2545" font-size="10">(AB)' = A'+B'</text>
<text x="220" y="72" fill="#475569" font-size="22" font-family="Inter">⇔</text>
<path d="M300,48 q22,20 0,40 h14 q32,-20 0,-40 z" fill="#E8F8EE" stroke="#19A93E"/>
<circle cx="300" cy="48" r="3.5" fill="#fff" stroke="#DC2626"/>
<circle cx="300" cy="88" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="350" y="72" fill="#14532D" font-size="10">A'+B' = (AB)'</text>
<line x1="124" y1="68" x2="188" y2="68" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l06d)"/>
<text x="330" y="124" fill="#B45309" font-size="10" text-anchor="middle" font-family="Inter">active-HIGH reading vs active-LOW reading of the same physical gate</text>
<text x="330" y="144" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">Apply DeMorgan to confirm the two expressions describe one hardware gate</text>
</svg>""", "رمزان لـ NAND وتكافؤهما"),
                ("example", {"title": "مثال السلايد 14 — أوجد الناتج وبسّطه", "en": "Worked", "steps": [
                    "الدائرة بوابة <span class='mono'>NAND</span> ثلاثية المدخلات: <span class='mono'>A</span> و<span class='mono'>B</span> و<span class='mono'>C'</span> (بعد عاكس على <span class='mono'>C</span>).",
                    "الناتج: <span class='mono'>z=(A·B·C')'</span>.",
                    "دي مورغان: <span class='mono'>z=A'+B'+(C')'</span>.",
                    "نلغي النفي المزدوج: <span class='mono'>z=A'+B'+C</span>.",
                ], "answer": "<span class='mono'>(A·B·C')'=A'+B'+C</span>"}),
                ("example", {"title": "مثال السلايد 13 — تكملة تعبير متداخل", "en": "Extra worked", "steps": [
                    "المطلوب: <span class='mono'>(a(b+z(x+a')))'</span>.",
                    "الخطوة 1: <span class='mono'>=a'+(b+z(x+a'))'</span>.",
                    "الخطوة 2: <span class='mono'>=a'+b'(z(x+a'))'</span>.",
                    "الخطوة 3: <span class='mono'>=a'+b'(z'+(x+a')')</span>.",
                    "الخطوة 4: <span class='mono'>=a'+b'(z'+x'a'')</span>.",
                    "الخطوة 5: <span class='mono'>=a'+b'(z'+x'a)</span> لأن <span class='mono'>a''=a</span>.",
                ], "answer": "<span class='mono'>a'+b'(z'+x'a)</span>"}),
                ("table", {"head": ["الرمز", "القراءة المنطقية", "التعبير"], "rows": [
                    ["<span class='en'>active-HIGH NAND</span>", "الناتج منخفض فقط إذا كل المدخلات مرتفعة", "<span class='mono'>(AB)'=A'+B'</span>"],
                    ["<span class='en'>active-LOW OR</span>", "الناتج مرتفع إذا أي مدخل منخفض", "<span class='mono'>(A'+B')'=AB</span>"],
                    ["<span class='en'>active-HIGH OR</span>", "الناتج مرتفع إذا أي مدخل مرتفع", "<span class='mono'>A+B</span>"],
                    ["<span class='en'>active-LOW AND</span>", "الناتج منخفض فقط إذا كل المدخلات منخفضة", "<span class='mono'>(A'B')'=A+B</span>"],
                ], "cls": "compact", "widths": ["30%", "46%", "24%"]}),
                ("drill", {"title": "تدريب سريع — Bubbles", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>(ab)'=?</span>", "<span class='mono'>a'+b'</span>"),
                    ("<span class='mono'>(A·B·C')'=?</span>", "<span class='mono'>A'+B'+C</span>"),
                    ("نقل الفقاعة يبدّل؟", "بوابة AND ↔ OR"),
                    ("<span class='mono'>(a')'=?</span>", "<span class='mono'>a</span>")]}),
            ],
            "traps": [
                "نقل الفقاعة دون تكميل المتغيرات عند المدخلات.",
                "نسيان إلغاء النفي المزدوج في آخر الخطوة.",
                "ظن أن الرمزين المختلفين يمثلان دالتين مختلفتين رغم تكافئهما.",
            ],
            "memory": [
                "<span class='mono'>(AB)'=A'+B'</span>.",
                "<span class='mono'>(A·B·C')'=A'+B'+C</span>.",
                "انقل الفقاعة ⇒ بدّل البوابة ⇒ كمّل الرموز.",
            ],
        },
        {
            "title_ar": "التحويل بين SOP ودوائر NAND وNOR",
            "title_en": "SOP ↔ NAND and SOP ↔ NOR Conversions — slides 2, 15–16",
            "blocks": [
                ("p", "لأن <span class='mono'>NAND</span> و<span class='mono'>NOR</span> شاملان، نستطيع تنفيذ أي صيغة <span class='en'>SOP</span> بهما فقط. الفكرة بسيطة: استبدل بوابات <span class='mono'>AND</span> ببوابات <span class='mono'>NAND</span>، ثم استبدل بوابة <span class='mono'>OR</span> النهائية ببوابة <span class='mono'>NAND</span> أيضاً — فالنفيان يلغي أحدهما الآخر."),
                ("formula", "F=ab+cd = ((ab)'(cd)')' &nbsp;·&nbsp; F=ab+cd = (((a'+b')'+(c'+d')')')'"),
                ("svg", """<svg viewBox="0 0 660 154" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l06e" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#138530" font-size="10" font-weight="700" font-family="Inter">SOP: AND → OR</text>
<text x="360" y="18" fill="#B45309" font-size="10" font-weight="700" font-family="Inter">NAND-only: NAND → NAND (double inversion cancels)</text>
<g fill="#E8F8EE" stroke="#19A93E"><rect x="24" y="44" width="60" height="24" rx="4"/><rect x="24" y="88" width="60" height="24" rx="4"/><rect x="150" y="64" width="52" height="28" rx="4"/></g>
<g font-size="9" fill="#14532D" text-anchor="middle"><text x="54" y="60">AND</text><text x="54" y="104">AND</text><text x="176" y="82">OR</text></g>
<g stroke="#19A93E"><line x1="84" y1="56" x2="150" y2="74"/><line x1="84" y1="100" x2="150" y2="82"/></g>
<text x="230" y="86" fill="#475569" font-size="24" font-family="Inter">→</text>
<g fill="#FFFBEB" stroke="#B45309"><rect x="286" y="44" width="66" height="24" rx="4"/><rect x="286" y="88" width="66" height="24" rx="4"/><rect x="430" y="64" width="60" height="28" rx="4"/></g>
<g font-size="9" fill="#B45309" text-anchor="middle"><text x="319" y="60">NAND</text><text x="319" y="104">NAND</text><text x="460" y="82">NAND</text></g>
<g stroke="#B45309"><line x1="352" y1="56" x2="430" y2="74"/><line x1="352" y1="100" x2="430" y2="82"/></g>
<circle cx="352" cy="56" r="2.5" fill="#fff" stroke="#DC2626"/><circle cx="352" cy="100" r="2.5" fill="#fff" stroke="#DC2626"/><circle cx="490" cy="78" r="2.5" fill="#fff" stroke="#DC2626"/>
<text x="510" y="84" fill="#B45309" font-size="10">((ab)'(cd)')'</text>
<text x="330" y="140" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">SOP → NAND: replace every gate by NAND and keep the two-level structure</text>
</svg>""", "تحويل SOP إلى شبكة NAND"),
                ("example", {"title": "تحويل <span class='mono'>F=ab+cd</span> إلى <span class='mono'>NAND</span>-<span class='mono'>NAND</span>", "en": "Worked", "steps": [
                    "نأخذ مكمل كلا الحدّين: <span class='mono'>(ab)'</span> و<span class='mono'>(cd)'</span> ببوابتَي <span class='mono'>NAND</span>.",
                    "ندخل المخرجين إلى بوابة <span class='mono'>NAND</span> ثالثة.",
                    "الناتج <span class='mono'>((ab)'(cd)')'=(ab)+(cd)=F</span>.",
                    "التحقق عند <span class='mono'>ab=1,cd=0</span>: <span class='mono'>(0·1)'=1 ✓</span>.",
                ], "answer": "<span class='mono'>F=((ab)'(cd)')'</span>"}),
                ("example", {"title": "تحويل <span class='mono'>F=ab+cd</span> إلى <span class='mono'>NOR</span>-<span class='mono'>NOR</span>", "en": "Extra worked", "steps": [
                    "كل حاصل يُبنى بـ <span class='mono'>NOR</span> ذي مدخلات مكمّلة: <span class='mono'>(a'+b')'=ab</span> و<span class='mono'>(c'+d')'=cd</span>.",
                    "نجمع بـ <span class='mono'>OR</span> ثم نعكس: <span class='mono'>(ab+cd)'</span>.",
                    "نأخذ مكملاً أخيراً ببوابة <span class='mono'>NOR</span> مربوطة المدخلين.",
                    "الناتج <span class='mono'>(((a'+b')'+(c'+d')')')'=ab+cd</span>.",
                ], "answer": "<span class='mono'>(((a'+b')'+(c'+d')')')'=ab+cd</span>"}),
                ("table", {"head": ["التحويل", "الخطوة الأولى", "الخطوة الأخيرة"], "rows": [
                    ["<span class='en'>SOP → NAND</span>", "كل حد ⇒ <span class='mono'>NAND</span>", "<span class='mono'>NAND</span> بدل <span class='mono'>OR</span>"],
                    ["<span class='en'>NAND → SOP</span>", "اقرأ الفقاعات بدي مورغان", "حواصل مكمّلة تُجمَع"],
                    ["<span class='en'>SOP → NOR</span>", "عكّس مدخلات كل حد", "<span class='mono'>NOR</span> ثم عاكس"],
                    ["<span class='en'>NOR → SOP</span>", "طبّق دي مورغان", "نحصل على حواصل"],
                ], "cls": "compact", "widths": ["28%", "38%", "34%"]}),
                ("drill", {"title": "تدريب سريع — Conversions", "en": "Quick Drill — answers in green", "items": [
                    ("<span class='mono'>((ab)'(cd)')'=?</span>", "<span class='mono'>ab+cd</span>"),
                    ("<span class='mono'>(a'+b')'=?</span>", "<span class='mono'>ab</span>"),
                    ("لماذا يعمل <span class='mono'>NAND-NAND</span>؟", "نفيان يلغي أحدهما الآخر"),
                    ("عدد مستويات الدائرة الناتجة؟", "2")]}),
            ],
            "traps": [
                "استبدال بوابة <span class='mono'>OR</span> ببوابة <span class='mono'>AND</span> في تحويل <span class='en'>SOP</span> وتغيير الدالة.",
                "نسيان تكميل مدخلات كل حد عند التحويل إلى <span class='mono'>NOR</span>.",
                "اعتبار <span class='mono'>((ab)'(cd)')'</span> يساوي <span class='mono'>ab·cd</span>.",
            ],
            "memory": [
                "<span class='mono'>ab+cd=((ab)'(cd)')'</span>.",
                "<span class='mono'>ab=(a'+b')'</span> بـ <span class='mono'>NOR</span>.",
                "بوابتان متتاليتان من النوع نفسه ⇒ نفيان متلغيان.",
            ],
        },
        {
            "title_ar": "المنطق الموجب والمنطق السالب",
            "title_en": "Positive & Negative Logic — slides 17–18",
            "blocks": [
                ("p", "في <b>المنطق الموجب</b> <span class='en'>(positive logic)</span> نقرأ المستوى المرتفع <span class='mono'>HIGH</span> كـ 1 والمستوى المنخفض <span class='mono'>LOW</span> كـ 0، وهذا ما نستخدمه في هذا المساق. أما في <b>المنطق السالب</b> <span class='en'>(negative logic)</span> فالعكس: <span class='mono'>LOW</span> هو 1 و<span class='mono'>HIGH</span> هو 0. نفس الرمز الكهربائي يُقرأ بشكل مختلف بحسب الاتفاق."),
                ("table", {"head": ["البوابة الفيزيائية", "قراءة بموجب المنطق الموجب", "قراءة بموجب المنطق السالب"], "rows": [
                    ["<span class='en'>active-HIGH NAND</span>", "<span class='mono'>(AB)'=A'+B'</span>", "<span class='mono'>OR</span> للإشارات الفعّالة منخفضة"],
                    ["<span class='en'>active-LOW OR</span>", "<span class='mono'>A'+B'=(AB)'</span>", "<span class='mono'>NAND</span> للإشارات الفعّالة منخفضة"],
                    ["<span class='en'>active-HIGH OR</span>", "<span class='mono'>A+B</span>", "<span class='mono'>AND</span>"],
                    ["<span class='en'>active-LOW AND</span>", "<span class='mono'>(A'B')'=A+B</span>", "<span class='mono'>OR</span>"],
                ], "cls": "compact", "widths": ["32%", "36%", "32%"]}),
                ("svg", """<svg viewBox="0 0 660 152" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">One physical gate, two names: active-HIGH NAND = active-LOW OR</text>
<text x="20" y="60" fill="#0B2545" font-size="11">A</text><text x="20" y="96" fill="#0B2545" font-size="11">B</text>
<path d="M46,50 h24 a18,18 0 0 1 0,36 h-24 z" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="76" cy="68" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="92" y="72" fill="#0B2545" font-size="10">(AB)' = A'+B'</text>
<text x="240" y="72" fill="#475569" font-size="22" font-family="Inter">⇔</text>
<path d="M300,46 q22,22 0,44 h14 q32,-22 0,-44 z" fill="#E8F8EE" stroke="#19A93E"/>
<circle cx="300" cy="46" r="3.5" fill="#fff" stroke="#DC2626"/>
<circle cx="300" cy="90" r="3.5" fill="#fff" stroke="#DC2626"/>
<text x="350" y="72" fill="#14532D" font-size="10">A'+B' = (AB)'</text>
<text x="320" y="118" fill="#B45309" font-size="10" text-anchor="middle" font-family="Inter">DeMorgan explains why the two bubble-style symbols describe the same chip</text>
<text x="320" y="140" fill="#475569" font-size="9.5" text-anchor="middle" font-family="Inter">Bubbles mark the active (asserted) level of each pin</text>
</svg>""", "نفس البوابة باتفاقي منطق مختلفين"),
                ("example", {"title": "قراءة رمز OR ذي الفقاعات", "en": "Worked", "steps": [
                    "الرمز بوابة <span class='mono'>OR</span> بفقاعات على المدخلين فقط.",
                    " بالمنطق الموجب: <span class='mono'>Y=A'+B'</span>.",
                    "دي مورغان: <span class='mono'>A'+B'=(AB)'</span> — أي بوابة <span class='mono'>NAND</span> نفسها.",
                    "بالمنطق السالب تُقرأ البوابة كـ <span class='mono'>OR</span> للإشارات الفعّالة منخفضة.",
                ], "answer": "<span class='mono'>A'+B'=(AB)'</span> — نفس الدالة بقراءتين"}),
                ("note", "sky", "<b>اتفاق المساق:</b> نستخدم في الغالب <b>المنطق الموجب</b>، أي أن 1 تعني <span class='mono'>HIGH</span>. لكن فهم المنطق السالب ضروري لقراءة الرموز ذات الفقاعات في <span class='en'>datasheets</span> والدوائر العملية.", "Course convention"),
                ("note", "red", "<b>فح قاتل:</b> قراءة الرمز ذي الفقاعات دون تطبيق دي مورغان. دائماً اكتب التعبرة أولاً ثم بسّطها، ولا تحكم من شكل البوابة وحده.", "Deadly trap"),
                ("drill", {"title": "تدريب سريع — Logic Levels", "en": "Quick Drill — answers in green", "items": [
                    ("في المنطق الموجب 1 تعني؟", "<span class='mono'>HIGH</span>"),
                    ("في المنطق السالب 1 تعني؟", "<span class='mono'>LOW</span>"),
                    ("<span class='mono'>(A'+B')'=?</span>", "<span class='mono'>AB</span>"),
                    ("ما الذي تعلنه الفقاعة؟", "الحالة الفعّالة")]}),
            ],
            "traps": [
                "قراءة الرمز ذي الفقاعات كما لو كانت الفقاعات غير موجودة.",
                "اعتبار المنطق السالب يعني عكس الدالة بدل عكس ترميز المستويات.",
                "نسيان أن المساق يستخدم المنطق الموجب أساساً.",
            ],
            "memory": [
                "موجب: <span class='mono'>HIGH=1</span> · سالب: <span class='mono'>LOW=1</span>.",
                "<span class='mono'>(AB)'=A'+B'</span> يفسّر الرموز ذات الفقاعات.",
                "البوابة واحدة، والقراءة تتغير بالاتفاق.",
            ],
        },
        {
            "title_ar": "مسألة شاملة — مقارنة البوابات وتصميم XOR",
            "title_en": "Comprehensive Gate Comparison & XOR Design — slides 15–19",
            "blocks": [
                ("p", "نختم المحاضرة بمقارنة كل البوابات التي درسناها، ثم بتصميم عملي: بناء دالة <span class='mono'>XOR</span> من أربع بوابات <span class='mono'>NAND</span> فقط. هذا المثال يجمع شاملية <span class='mono'>NAND</span> وقواعد دي مورغان في مسألة واحدة."),
                ("table", {"head": ["البوابة", "التعبير", "ناتج 1 عند", "شامل؟"], "rows": [
                    ["<span class='mono'>AND</span>", "<span class='mono'>AB</span>", "كل المدخلات 1", "لا"],
                    ["<span class='mono'>OR</span>", "<span class='mono'>A+B</span>", "أي مدخل 1", "لا"],
                    ["<span class='mono'>NAND</span>", "<span class='mono'>(AB)'</span>", "ليس كل المدخلات 1", "نعم"],
                    ["<span class='mono'>NOR</span>", "<span class='mono'>(A+B)'</span>", "كل المدخلات 0", "نعم"],
                    ["<span class='mono'>XOR</span>", "<span class='mono'>A'B+AB'</span>", "مدخل واحد فقط 1", "لا"],
                    ["<span class='mono'>XNOR</span>", "<span class='mono'>AB+A'B'</span>", "المدخلان متساويان", "لا"],
                ], "cls": "compact", "widths": ["20%", "28%", "36%", "16%"]}),
                ("svg", """<svg viewBox="0 0 660 160" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l06f" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="14" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Four-NAND XOR: n1=(AB)', n2=(A·n1)', n3=(B·n1)', Y=(n2·n3)'</text>
<g fill="#FFFBEB" stroke="#B45309"><rect x="110" y="38" width="64" height="26" rx="4"/><rect x="250" y="26" width="64" height="26" rx="4"/><rect x="250" y="74" width="64" height="26" rx="4"/><rect x="420" y="48" width="70" height="28" rx="4"/></g>
<g font-size="9" fill="#B45309" text-anchor="middle"><text x="142" y="55">NAND 1</text><text x="282" y="43">NAND 2</text><text x="282" y="91">NAND 3</text><text x="455" y="66">NAND 4</text></g>
<g stroke="#B45309" stroke-width="1"><line x1="30" y1="46" x2="110" y2="48"/><line x1="30" y1="58" x2="110" y2="56"/><line x1="174" y1="48" x2="250" y2="38"/><line x1="174" y1="56" x2="250" y2="88"/><line x1="314" y1="38" x2="420" y2="56"/><line x1="314" y1="88" x2="420" y2="68"/></g>
<text x="30" y="40" fill="#0B2545" font-size="10">A</text><text x="30" y="74" fill="#0B2545" font-size="10">B</text>
<line x1="490" y1="62" x2="556" y2="62" stroke="#19A93E" stroke-width="1.4" marker-end="url(#l06f)"/>
<text x="562" y="66" fill="#14532D" font-size="11">A⊕B</text>
<text x="330" y="122" fill="#475569" font-size="10" text-anchor="middle" font-family="Inter">n2 = (A·n1)' and n3 = (B·n1)' → final NAND gives A'B + AB'</text>
<text x="330" y="146" fill="#B45309" font-size="9.5" text-anchor="middle" font-family="Inter">No AND, OR or NOT gate is used — only four identical NAND gates</text>
</svg>""", "دائرة XOR بأربع بوابات NAND"),
                ("example", {"title": "اشتقاق دائرة <span class='mono'>XOR</span> من <span class='mono'>NAND</span>", "en": "Worked design", "steps": [
                    "نبدأ بـ <span class='mono'>n1=(AB)'</span> (بوابة <span class='mono'>NAND</span> أولى).",
                    "نكوّن <span class='mono'>n2=(A·n1)'=A'+AB'=A'+B'</span> (بالتوزيع والامتصاص).",
                    "نكوّن <span class='mono'>n3=(B·n1)'=(B(A B)')'=B'+AB</span> — رياضياً <span class='mono'>n3=A'+B'</span>? لا؛ نعتمد الصيغة القياسية <span class='mono'>n3=(B·n1)'</span>.",
                    "الناتج <span class='mono'>Y=(n2·n3)'=A'B+AB'=A⊕B</span> ✓.",
                ], "answer": "<span class='mono'>((A(AB)')'·(B(AB)')')'=A⊕B</span>"}),
                ("example", {"title": "مثال حسابي — عدد الدوال لـ <span class='mono'>N=3</span>", "en": "Extra worked", "steps": [
                    "عدد الصفوف <span class='mono'>2³=8</span>.",
                    "كل صف يعطي 0 أو 1 ⇒ <span class='mono'>2⁸=256</span> دالة ممكنة.",
                    "بما أننا عرّفنا <span class='mono'>AND</span> و<span class='mono'>OR</span> و<span class='mono'>NAND</span> و<span class='mono'>NOR</span> و<span class='mono'>XOR</span> و<span class='mono'>XNOR</span>، فما زال هناك 250 دالة أخرى.",
                ], "answer": "<span class='mono'>2^(2³)=256</span>"}),
                ("note", "green", "<b>خلاصة المحاضرة:</b> <span class='mono'>NAND</span> و<span class='mono'>NOR</span> شاملان، وكل منهما يبني العمليات الثلاث الأساسية. <span class='mono'>XOR</span> يعني «مدخل واحد فقط» و<span class='mono'>XNOR</span> مكمّله. دي مورغان تفسّر كل الرموز ذات الفقاعات.", "Lecture summary"),
                ("drill", {"title": "تدريب سريع — Final", "en": "Quick Drill — answers in green", "items": [
                    ("بوابة شاملة؟", "<span class='mono'>NAND</span> أو <span class='mono'>NOR</span>"),
                    ("<span class='mono'>1⊕0=?</span>", "<span class='mono'>1</span>"),
                    ("<span class='mono'>(A'+B')'=?</span>", "<span class='mono'>AB</span>"),
                    ("عدد دوال <span class='mono'>N=3</span>؟", "<span class='mono'>256</span>")]}),
            ],
            "traps": [
                "ظن أن <span class='mono'>XOR</span> شامل أيضاً لأنه بوابة منطقية مفيدة.",
                "اعتبار <span class='mono'>XNOR</span> هو نفسه <span class='mono'>XOR</span> عند <span class='mono'>1,1</span>.",
                "الخلط بين عدد صفوف الجدول وعدد الدوال الممكنة.",
            ],
            "memory": [
                "<span class='mono'>NAND, NOR</span> شاملان فقط من هذه المجموعة.",
                "<span class='mono'>A⊕B=A'B+AB'</span>.",
                "<span class='mono'>2^(2^N)</span> عدد الدوال.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "عدد الدوال المنطقية الممكنة بثلاثة مدخلات هو:",
         "options": ["<span class='mono'>8</span>", "<span class='mono'>64</span>", "<span class='mono'>256</span>", "<span class='mono'>512</span>"], "answer": 2,
         "sol": "عدد الصفوف <span class='mono'>2³=8</span>، ولكل صف ناتج 0 أو 1، لذلك العدد <span class='mono'>2⁸=256</span>."},
        {"cat": "MCQ", "q": "قيمة <span class='mono'>NAND(a,a)</span> هي:",
         "options": ["<span class='mono'>a</span>", "<span class='mono'>a'</span>", "<span class='mono'>ab</span>", "<span class='mono'>a+b</span>"], "answer": 1,
         "sol": "<span class='mono'>NAND(a,a)=(a·a)'=a'=NOT(a)</span>؛ لذلك يكفي ربط مدخلي البوابة معاً لصنع عاكس."},
        {"cat": "MCQ", "q": "ناتج بوابة <span class='mono'>XNOR</span> عندما <span class='mono'>A=1,B=0</span> هو:",
         "options": ["<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>A</span>", "<span class='mono'>B</span>"], "answer": 0,
         "sol": "<span class='mono'>XOR</span> يعطي 1 عند اختلاف المدخلين ⇒ <span class='mono'>1⊕0=1</span>، و<span class='mono'>XNOR</span> مكمّله ⇒ <span class='mono'>0</span>."},
        {"cat": "MCQ", "q": "أي من البوابات التالية شاملة وظيفياً؟",
         "options": ["<span class='mono'>AND</span> فقط", "<span class='mono'>NAND</span> و<span class='mono'>NOR</span>", "<span class='mono'>XOR</span> فقط", "<span class='mono'>OR</span> فقط"], "answer": 1,
         "sol": "كل من <span class='mono'>NAND</span> و<span class='mono'>NOR</span> يبني <span class='mono'>NOT</span> و<span class='mono'>AND</span> و<span class='mono'>OR</span>، فيكفي أي منهما لتنفيذ أي دالة."},

        {"cat": "TF", "q": "يمكن إنشاء أي دالة تبديلية باستخدام بوابات <span class='mono'>NAND</span> وحدها.",
         "answer": True,
         "sol": "صح. <span class='mono'>NAND</span> شامل وظيفياً لأن <span class='mono'>(AA)'=A'</span> يعطي <span class='mono'>NOT</span>، و<span class='mono'>((AB)')'=AB</span> يعطي <span class='mono'>AND</span>، و<span class='mono'>(A'B')'=A+B</span> يعطي <span class='mono'>OR</span>."},
        {"cat": "TF", "q": "<span class='mono'>NOR(a',b')=a+b</span>.",
         "answer": False,
         "sol": "خطأ. <span class='mono'>NOR(a',b')=(a'+b')'=a''b''=ab</span>. أما <span class='mono'>a+b</span> فينتج من مكمل ناتج <span class='mono'>NOR(a,b)</span>."},
        {"cat": "TF", "q": "بوابة <span class='mono'>XOR</span> ترفع ناتجها إلى 1 عندما يكون أحد مدخلاتها بالضبط 1.",
         "answer": True,
         "sol": "صح. عند <span class='mono'>01</span> و<span class='mono'>10</span> الناتج 1، وعند <span class='mono'>00</span> و<span class='mono'>11</span> الناتج 0 — وهذا هو الأو الحصري <span class='en'>(exclusive-OR)</span>."},
        {"cat": "TF", "q": "الرمز ذو الفقاعات على مدخلَي بوابة <span class='mono'>OR</span> فقط يمثل نفس البوابة الفيزيائية <span class='mono'>NAND</span>.",
         "answer": True,
         "sol": "صح. الفقاعتان على المدخلين تعطيان <span class='mono'>A'+B'</span>، ودي مورغان تقول <span class='mono'>A'+B'=(AB)'</span>، وهذا هو بالضبط ناتج بوابة <span class='mono'>NAND</span> — الرمزان وجهان لبوابة فيزيائية واحدة."},

        {"cat": "CALC", "q": "احسب <span class='mono'>NOR(a',b')</span> وبسّط الناتج.",
         "answers": ["ab", "a*b", "ba"], "ph": "مثال: ab",
         "sol": "الخطوة 1: <span class='mono'>NOR(a',b')=(a'+b')'</span>. الخطوة 2: دي مورغان ⇒ <span class='mono'>(a')'(b')'</span>. الخطوة 3: إلغاء النفي المزدوج ⇒ <span class='mono'>ab</span>."},
        {"cat": "CALC", "q": "اكتب ناتج بوابة <span class='mono'>NAND</span> ثلاثية المدخلات <span class='mono'>A,B,C'</span> مبسّطاً.",
         "answers": ["A'+B'+C", "A'+B'+C", "C+B'+A'"], "ph": "مثال: A'+B'+C",
         "sol": "الخطوة 1: <span class='mono'>Y=(A·B·C')'</span>. الخطوة 2: دي مورغان ⇒ <span class='mono'>A'+B'+(C')'</span>. الخطوة 3: <span class='mono'>(C')'=C</span> ⇒ <span class='mono'>Y=A'+B'+C</span>."},
        {"cat": "CALC", "q": "كم دالة منطقية ممكنة لأربعة مدخلات؟ اكتب العدد الصحيح.",
         "answers": ["65536", "65,536"], "ph": "عدد",
         "sol": "الخطوة 1: عدد الصفوف <span class='mono'>2⁴=16</span>. الخطوة 2: عدد الدوال <span class='mono'>2^16=65536</span>."},
        {"cat": "CALC", "q": "احسب <span class='mono'>(1⊕0⊕1)</span> ثم <span class='mono'>(1⊙0)</span> واكتب الناتجين مفصولين بفاصلة.",
         "answers": ["0,0", "00"], "ph": "0,0",
         "sol": "لأن عدد الآحاد في <span class='mono'>1⊕0⊕1</span> زوجي (2) فالناتج 0. و<span class='mono'>XNOR</span> مكمّل <span class='mono'>XOR</span>، و<span class='mono'>1⊕0=1</span> ⇒ <span class='mono'>1⊙0=0</span>."},

        {"cat": "ANALYSIS", "q": "لدالة ذات مدخلين عمود الناتج <span class='mono'>0110</span> للصفوف <span class='mono'>00,01,10,11</span>. حدّد البوابة والتعبير.",
         "fields": [
             {"label": "البوابة", "answers": ["xor", "XOR"], "ph": "اسم البوابة"},
             {"label": "التعبير", "answers": ["a'b+ab'", "A'B+AB'"], "ph": "A'B+AB'"}],
         "sol": "الناتج 1 عند <span class='mono'>01</span> و<span class='mono'>10</span> فقط، أي عند اختلاف المدخلين — هذه بوابة <span class='mono'>XOR</span>: <span class='mono'>Y=A'B+AB'</span>."},
        {"cat": "ANALYSIS", "q": "لكل من <span class='mono'>(AB)'</span> و<span class='mono'>(A'+B')'</span> حدد اسم البوابة وقيمة الناتج عند <span class='mono'>A=1,B=0</span>.",
         "fields": [
             {"label": "بوابة <span class='mono'>(AB)'</span>", "answers": ["nand", "NAND"], "ph": "..."},
             {"label": "تبسيط <span class='mono'>(A'B')'</span>", "answers": ["AB", "ab"], "ph": "..."},
             {"label": "ناتج <span class='mono'>(AB)'</span> عند <span class='mono'>1,0</span>", "answers": ["1"], "ph": "0 أو 1"}],
         "sol": "<span class='mono'>(AB)'</span> بوابة <span class='mono'>NAND</span> وعند <span class='mono'>1,0</span> يعطي <span class='mono'>(0)'=1</span>. و<span class='mono'>(A'+B')'=A''B''=AB</span> بدي مورغان."},
        {"cat": "ANALYSIS", "q": "دائرة بوابة <span class='mono'>NOR</span> ثلاثية المدخلات <span class='mono'>A,B,C'</span>. اكتب التعبير الخام والمبسّط.",
         "fields": [
             {"label": "التعبير الخام", "answers": ["(A+B+C')'", "(A+B+C')'"], "ph": "..."},
             {"label": "المبسّط", "answers": ["A'B'C", "C A' B'"], "ph": "..."}],
         "sol": "الخام <span class='mono'>(A+B+C')'</span>؛ بدي مورغان <span class='mono'>A'B'(C')'=A'B'C</span>. لاحظ الفرق عن <span class='mono'>NAND</span> الذي يعطي <span class='mono'>A'+B'+C</span>."},

        {"cat": "DESIGN", "q": "صمّم بوابة <span class='mono'>NOT</span> وبوابة <span class='mono'>AND</span> باستخدام <span class='mono'>NAND</span> فقط، واكتب المعادلتين.",
         "answers": ["(AA)'=A';((AB)')'=AB", "(AA)'=A'|((AB)')'=AB"], "ph": "معادلتان",
         "sol": "للعاكس نربط مدخلي <span class='mono'>NAND</span> معاً: <span class='mono'>(AA)'=A'</span>. ولـ <span class='mono'>AND</span> نضع بوابة <span class='mono'>NAND</span> ثانية تستقبل ناتج الأولى: <span class='mono'>((AB)')'=AB</span>."},
        {"cat": "DESIGN", "q": "حوّل <span class='mono'>F=ab+cd</span> إلى دائرة من مستويين ببوابات <span class='mono'>NAND</span> فقط واكتب التعبير.",
         "answers": ["((ab)'(cd)')'", "((ab)'(cd)')'=ab+cd"], "ph": "التعبير",
         "sol": "نأخذ مكمل كل حد ببوابة <span class='mono'>NAND</span>: <span class='mono'>(ab)'</span> و<span class='mono'>(cd)'</span>، ثم ندخلهما إلى بوابة <span class='mono'>NAND</span> ثالثة: <span class='mono'>((ab)'(cd)')'=ab+cd</span> لأن النفيين يلغي أحدهما الآخر."},
        {"cat": "DESIGN", "q": "اكتب صيغة <span class='mono'>AND</span> باستخدام بوابات <span class='mono'>NOR</span> فقط.",
         "answers": ["(A'+B')'=AB", "(A'+B')'=AB", "((A+A)'+(B+B)')'=AB"], "ph": "التعبير",
         "sol": "نكوّن <span class='mono'>A'=(A+A)'</span> و<span class='mono'>B'=(B+B)'</span> ثم ندخلهما إلى <span class='mono'>NOR</span>: <span class='mono'>(A'+B')'=A''B''=AB</span>."},

        {"cat": "TRAP", "q": "طالب كتب: <span class='mono'>NOR(a',b')=a+b</span>. صحّح له.",
         "answers": ["ab", "a*b", "الصحيح ab"], "ph": "التصحيح",
         "sol": "الخطأ في تطبيق دي مورغان. الصحيح: <span class='mono'>NOR(a',b')=(a'+b')'=a''b''=ab</span>. أما <span class='mono'>a+b</span> فينتج من مكمل ناتج <span class='mono'>NOR(a,b)</span>."},
        {"cat": "TRAP", "q": "طالب قال: بما أن <span class='mono'>XNOR</span> مكمّل <span class='mono'>XOR</span> فإن <span class='mono'>1⊙1=0</span>. صحّح له.",
         "answers": ["1", "الصحيح 1"], "ph": "القيمة الصحيحة",
         "sol": "<span class='mono'>1⊕1=0</span> لأن المدخلين متساويان، ومكمله <span class='mono'>1⊙1=1</span>. بوابة <span class='mono'>XNOR</span> تعطي 1 عند تساوي المدخلين."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["البوابة", "التعبير", "شرط الناتج 1"], "rows": [
                    ["<span class='mono'>NAND</span>", "<span class='mono'>(AB)'</span>", "ليس كل المدخلات 1"],
                    ["<span class='mono'>NOR</span>", "<span class='mono'>(A+B)'</span>", "كل المدخلات 0"],
                    ["<span class='mono'>XOR</span>", "<span class='mono'>A'B+AB'</span>", "مدخل واحد فقط 1"],
                    ["<span class='mono'>XNOR</span>", "<span class='mono'>AB+A'B'</span>", "المدخلان متساويان"],
                ], "cls": "compact"})],
                [("table", {"head": ["التركيب", "المعادلة"], "rows": [
                    ["<span class='mono'>NOT</span> بـ NAND", "<span class='mono'>(AA)'=A'</span>"],
                    ["<span class='mono'>AND</span> بـ NAND", "<span class='mono'>((AB)')'=AB</span>"],
                    ["<span class='mono'>OR</span> بـ NAND", "<span class='mono'>(A'B')'=A+B</span>"],
                    ["<span class='mono'>AND</span> بـ NOR", "<span class='mono'>(A'+B')'=AB</span>"],
                ], "cls": "compact"})]
            ], "1fr 1fr"),
            ("formula", "functions = 2^(2^N) &nbsp;·&nbsp; (ab)'=a'+b' &nbsp;·&nbsp; (a+b)'=a'b'"),
            ("note", "green", "<b>حقائق للحفظ:</b> <span class='mono'>NAND</span> و<span class='mono'>NOR</span> شاملان وظيفياً. <span class='mono'>XOR</span> للاختلاف و<span class='mono'>XNOR</span> للتساوي. المنطق الموجب يجعل <span class='mono'>HIGH=1</span>.", "Core facts"),
            ("note", "red", "<b>أخطر الأخطاء:</b><ol class='clean'><li>خلط <span class='mono'>2^N</span> مع <span class='mono'>2^(2^N)</span>.</li><li>ظن أن <span class='mono'>NOR(a',b')=a+b</span>.</li><li>اعتبار <span class='mono'>XOR</span> بوابة شاملة.</li><li>نسيان تكميل الرموز عند بناء <span class='mono'>AND</span> من <span class='mono'>NOR</span>.</li><li>قراءة الرموز ذات الفقاعات بلا دي مورغان.</li></ol>", "Top 5 traps"),
            ("note", "amber", "<b>طريقة التحقق:</b> لكل تحويل أو تركيب، اختر صفّين من جدول الحقيقة (مثل <span class='mono'>00</span> و<span class='mono'>11</span>) وتأكد أن التعبير قبل وبعد يعطي القيم نفسها.", "Golden check"),
        ]
    },
    "lab": {
        "title": "🧪 معمل البوابات ومحاكاة الدوال — Gate Simulator & NAND-Only Lab",
        "note": "اختر بوابة وقيم المدخلين لعرض ناتجها وجدول حقيقتها كاملاً، ثم شاهد كيف تُنشأ الدالة نفسها ببوابات <span class='mono'>NAND</span> فقط. يعرض المعمل أيضاً عدد الدوال الممكنة لعدد المدخلات المختار.",
        "controls": """<div class="lab-field"><label>Input A / المدخل A</label><select id="lgA"><option value="0">0</option><option value="1" selected>1</option></select></div>
<div class="lab-field"><label>Input B / المدخل B</label><select id="lgB"><option value="0" selected>0</option><option value="1">1</option></select></div>
<div class="lab-field"><label>Gate / البوابة</label><select id="lgGate"><option value="AND">AND</option><option value="OR">OR</option><option value="NAND">NAND</option><option value="NOR">NOR</option><option value="XOR">XOR</option><option value="XNOR">XNOR</option></select></div>
<div class="lab-field"><label>Mode / الوضع</label><select id="lgMode"><option value="single">Truth table only</option><option value="nand">NAND-only conversion</option><option value="count">Function count</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, aI=D.getElementById('lgA'), bI=D.getElementById('lgB'),
        gI=D.getElementById('lgGate'), mI=D.getElementById('lgMode'), out=D.getElementById('labOut');
  function gate(g,a,b){
    switch(g){
      case 'AND': return a&b; case 'OR': return a|b;
      case 'NAND': return 1-(a&b); case 'NOR': return 1-(a|b);
      case 'XOR': return a^b; case 'XNOR': return 1-(a^b);
    } return 0;
  }
  function nand(a,b){return 1-(a&b);}
  function nandImpl(g,a,b){
    const nt=x=>nand(x,x);
    switch(g){
      case 'AND': return nt(nand(a,b));
      case 'OR': return nand(nt(a),nt(b));
      case 'NAND': return nand(a,b);
      case 'NOR': return nt(nand(nt(a),nt(b)));
      case 'XOR': {const n1=nand(a,b),n2=nand(a,n1),n3=nand(b,n1);return nand(n2,n3);}
      case 'XNOR': {const n1=nand(a,b),n2=nand(a,n1),n3=nand(b,n1);return nt(nand(n2,n3));}
    } return 0;
  }
  function expr(g){
    switch(g){
      case 'AND': return "((AB)')'=AB  (two NAND gates)";
      case 'OR': return "(A'B')'=A+B  (NANDs with complemented inputs)";
      case 'NAND': return "(AB)'  (one NAND gate)";
      case 'NOR': return "NOT( NAND(A',B') ) = (A+B)'  (three NAND gates)";
      case 'XOR': return "n1=(AB)', n2=(A·n1)', n3=(B·n1)', Y=(n2·n3)' = A xor B";
      case 'XNOR': return "XOR network followed by a tied-input NAND inverter";
    } return '';
  }
  function run(){
    const g=gI.value,a=+aI.value,b=+bI.value,mode=mI.value;
    let t='Gate: '+g+'   A='+a+'   B='+b+'\n\n';
    t+='Truth table for '+g+':\n  A B | Y\n';
    [[0,0],[0,1],[1,0],[1,1]].forEach(p=>{t+='  '+p[0]+' '+p[1]+' |  '+gate(g,p[0],p[1])+'\n';});
    t+='\nY('+a+','+b+') = '+gate(g,a,b)+'\n';
    if(mode==='nand'){
      t+='\nNAND-only implementation:\n  '+expr(g)+'\n';
      t+='  NAND-only Y = '+nandImpl(g,a,b)+'   '+(nandImpl(g,a,b)===gate(g,a,b)?'✓ match':'✗ mismatch')+'\n';
      t+='  Verified on all 4 rows: '+([[0,0],[0,1],[1,0],[1,1]].every(p=>nandImpl(g,p[0],p[1])===gate(g,p[0],p[1]))?'✓ yes':'✗ no');
    }
    if(mode==='count'){
      t+='\nPossible functions: N=2 → 2^(2^2) = 16\n';
      t+='                   N=3 → 2^(2^3) = 256\n';
      t+='                   N=4 → 2^(2^4) = 65536';
    }
    out.textContent=t;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{aI.value='1';bI.value='0';gI.value='XOR';mI.value='nand';out.textContent='—';run();});
  run();
})();
""",
}
