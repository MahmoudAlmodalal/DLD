# -*- coding: utf-8 -*-
"""Lecture 12 — Finite State Machines (slides 3–13)."""

LECTURE = {
    "num": 12,
    "title_ar": "آلات الحالات المنتهية",
    "title_en": "Finite State Machines — State Tables, Diagrams, Moore/Mealy & Design",
    "slides": 15,
    "topics": ["FSM", "Current State", "Next State", "State Table", "State Diagram", "Moore", "Mealy", "Datapath & Control"],
    "objectives": [
        "تعريف آلة الحالات المنتهية <span class='en'>(FSM)</span> وربط عدد الحالات بعدد بتات السجل.",
        "التمييز بين الحالة الحالية <span class='en'>(current/present state)</span> والحالة التالية <span class='en'>(next state)</span> ومخرج كل منهما.",
        "قراءة جدول الحالات ومخطط الحالات وتتبّع الانتقالات بتتابع مدخلات معطى.",
        "التفريق بين آلة <span class='en'>Moore</span> وآلة <span class='en'>Mealy</span> من حيث اعتماد المخرج.",
        "تطبيق خطوات التصميم الأربع، وربط وحدة التحكم بالمسار البياناتي <span class='en'>(datapath)</span>.",
    ],
    "pages": [
        {
            "title_ar": "ما آلة الحالات المنتهية؟",
            "title_en": "Finite State Machines — Definition & Parameters — slides 3–4",
            "blocks": [
                ("p", "الدائرة التتابعية المتزامنة تمتلك مجموعة <b>منتهية</b> من الحالات المنفصلة <span class='mono'>{S₀, S₁, …, Sₖ₋₁}</span>. تمثّل هذه الدوائر بصيغة نظامية تسمى <b>آلة الحالات المنتهية</b> <span class='en'>(finite state machine — FSM)</span>. الحافة الصاعدة للساعة تحدد اللحظات التي يحدث عندها الانتقال من الحالة الحالية إلى الحالة التالية."),
                ("formula", "k state bits ⇒ 2ᵏ unique states &nbsp;·&nbsp; FSM = M inputs + N outputs + k state bits"),
                ("svg", """<svg viewBox="0 0 660 152" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="f12a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">k flip-flops (state bits) define a FINITE set of 2ᵏ states</text>
<g stroke="#6D28D9" stroke-width="1.5" fill="#F5F3FF"><circle cx="140" cy="78" r="30"/><circle cx="250" cy="78" r="30"/><circle cx="360" cy="78" r="30"/><circle cx="470" cy="78" r="30"/></g>
<g fill="#5B21B6" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle"><text x="140" y="76">S0</text><text x="140" y="90">00</text><text x="250" y="76">S1</text><text x="250" y="90">01</text><text x="360" y="76">S2</text><text x="360" y="90">10</text><text x="470" y="76">S3</text><text x="470" y="90">11</text></g>
<line x1="172" y1="78" x2="216" y2="78" stroke="#0B2545" stroke-width="1.4" marker-end="url(#f12a)"/>
<line x1="282" y1="78" x2="326" y2="78" stroke="#0B2545" stroke-width="1.4" marker-end="url(#f12a)"/>
<line x1="392" y1="78" x2="436" y2="78" stroke="#0B2545" stroke-width="1.4" marker-end="url(#f12a)"/>
<text x="570" y="66" fill="#475569" font-size="9.5">k = 2 registers</text>
<text x="570" y="84" fill="#138530" font-size="10" font-family="JetBrains Mono,monospace">states = 2² = 4</text>
<text x="330" y="140" fill="#475569" font-size="9.5" text-anchor="middle">A circuit with k state bits can be in only one of 2ᵏ states at any time — hence “finite”.</text>
</svg>""", "عدد الحالات يساوي <span class='mono'>2ᵏ</span>"),
                ("cols", [
                    [("note", "sky", "<b>المصطلحات الأساسية:</b><ul class='clean'><li><b>الحالة الحالية</b>: قيمة السجل الآن.</li><li><b>الحالة التالية</b>: القيمة التي تُكتب عند الحافة القادمة.</li><li>الانتقال يحدث عند حافة الساعة.</li></ul>", "المصطلحات")],
                    [("note", "green", "<b>مكونات الآلة:</b><ul class='clean'><li>مدخلات <span class='mono'>M</span> ومخرجات <span class='mono'>N</span>.</li><li>بتات حالة <span class='mono'>k</span> محفوظة في سجل.</li><li>ساعة <span class='en'>clock</span> واختيارياً إعادة ضبط <span class='en'>reset</span>.</li></ul>", "المعطيات")],
                ], "1fr 1fr"),
                ("table", {"head": ["الرمز", "المعنى", "مثال في هذه المحاضرة"], "rows": [
                    ["<span class='mono'>k</span>", "عدد بتات الحالة", "<span class='mono'>2</span> قلاّبات ⇒ <span class='mono'>4</span> حالات"],
                    ["<span class='mono'>M</span>", "عدد المدخلات", "<span class='mono'>1</span> مدخل <span class='mono'>x</span>"],
                    ["<span class='mono'>N</span>", "عدد المخرجات", "<span class='mono'>1</span> مخرج <span class='mono'>y</span>"],
                    ["<span class='en'>reset</span>", "إعادة إلى حالة ابتدائية", "غالباً <span class='mono'>00</span>"],
                ], "cls": "compact", "widths": ["16%", "44%", "40%"]}),
                ("example", {"title": "مثال — حساب عدد الحالات", "en": "State count arithmetic", "steps": [
                    "المعطى: آلة تحتوي على <span class='mono'>3</span> قلاّبات لتخزين الحالة.",
                    "كل قلاّب يخزّن بتاً واحداً ⇒ <span class='mono'>k=3</span>.",
                    "عدد الحالات المميزة <span class='mono'>2ᵏ = 2³ = 8</span>.",
                    "باستخدام قلاّبين فقط يصبح العدد <span class='mono'>2² = 4</span>، وهو ما سيستخدمه مثال السلايدات القادم.",
                ], "answer": "<span class='mono'>k=3 ⇒ 8 states</span> · <span class='mono'>k=2 ⇒ 4 states</span>"}),
                ("drill", {"title": "تدريب سريع — تعريف <span class='en'>FSM</span>", "items": [
                    ("عدد الحالات بـ <span class='mono'>k</span> بت؟", "<span class='mono'>2ᵏ</span>"),
                    ("ما الذي يحدد زمن الانتقال؟", "الحافة الصاعدة للساعة"),
                    ("هل السجل إلزامي؟", "نعم، يخزّن الحالة"),
                    ("<span class='mono'>k=2</span> يعطي كم حالة؟", "4 حالات")]}),
            ],
            "traps": [
                "اعتبار عدد الحالات يساوي <span class='mono'>k</span> بدل <span class='mono'>2ᵏ</span>.",
                "ظن أن الانتقال يحدث في أي لحظة في الآلة المتزامنة.",
                "نسيان أن إشارة <span class='en'>reset</span> اختيارية وليست مدخلاً وظيفياً دائماً.",
            ],
            "memory": [
                "<span class='en'>FSM</span> = inputs + outputs + state register + clock.",
                "عدد الحالات = <span class='mono'>2ᵏ</span> حيث <span class='mono'>k</span> بتات الحالة.",
                "الحالة الحالية تُقرأ قبل الحافة؛ التالية تُكتب عندها.",
            ],
        },
        {
            "title_ar": "مخطط آلة الحالات: منطق الحالة التالية ومنطق المخرج والسجل",
            "title_en": "FSM Block Diagram — Next-State Logic, Output Logic & Register — slides 5",
            "blocks": [
                ("p", "تتكوّن الآلة من <b>كتلتين تركيبيتين</b> و<b>سجل</b> يحفظ الحالة. كتلة <b>منطق الحالة التالية</b> <span class='en'>(next-state logic)</span> تحسب قيمة الحالة القادمة من الحالة الحالية والمدخلات، وكتلة <b>منطق المخرج</b> <span class='en'>(output logic)</span> تحسب المخرجات. عند كل حافة ساعة ينتقل السجل إلى الحالة التي حُسبت مسبقاً."),
                ("svg", """<svg viewBox="0 0 660 190" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="f12b" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="18" y="72" width="76" height="38" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="56" y="96" fill="#0B2545" font-size="10" text-anchor="middle">INPUT x</text>
<rect x="142" y="38" width="164" height="50" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="224" y="60" fill="#14532D" font-size="10.5" font-weight="700" text-anchor="middle">NEXT-STATE LOGIC</text>
<text x="224" y="78" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">g(state, x)</text>
<rect x="142" y="126" width="164" height="42" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="224" y="152" fill="#5B21B6" font-size="10.5" font-weight="700" text-anchor="middle">STATE REGISTER</text>
<rect x="368" y="72" width="140" height="50" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="438" y="94" fill="#14532D" font-size="10.5" font-weight="700" text-anchor="middle">OUTPUT LOGIC</text>
<text x="438" y="112" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">f(state, x?)</text>
<rect x="562" y="78" width="76" height="38" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="600" y="102" fill="#0B2545" font-size="10" text-anchor="middle">OUTPUT y</text>
<line x1="96" y1="91" x2="138" y2="63" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12b)"/>
<line x1="96" y1="91" x2="138" y2="91" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12b)"/>
<line x1="306" y1="63" x2="196" y2="126" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#f12b)"/>
<text x="292" y="100" fill="#6D28D9" font-size="8.5">next state</text>
<path d="M142,147 Q96,147 96,130 Q96,91 138,91" fill="none" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#f12b)"/>
<text x="124" y="150" fill="#6D28D9" font-size="8">state</text>
<line x1="308" y1="147" x2="364" y2="102" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#f12b)"/>
<line x1="510" y1="97" x2="558" y2="97" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12b)"/>
<text x="224" y="184" fill="#DC2626" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">CLK + reset → register updates only on the rising edge</text>
</svg>""", "البنية الكاملة لآلة الحالات"),
                ("table", {"head": ["الكتلة", "المدخلات", "المخرجات", "التوقيت"], "rows": [
                    ["<span class='en'>Next-state logic</span>", "الحالة الحالية + <span class='mono'>x</span>", "الحالة التالية", "تُحسب قبل الحافة"],
                    ["<span class='en'>State register</span>", "الحالة التالية + <span class='mono'>CLK</span>", "الحالة الحالية", "تُكتب عند الحافة"],
                    ["<span class='en'>Output logic</span>", "الحالة (وقد <span class='mono'>x</span>)", "المخرج <span class='mono'>y</span>", "تُحسب في الدورة الحالية"],
                ], "cls": "compact", "widths": ["28%", "30%", "22%", "20%"]}),
                ("example", {"title": "مثال — تتبّع إشارة داخل الآلة", "en": "One clock cycle", "steps": [
                    "الحالة الحالية <span class='mono'>Q₁Q₀=01</span> والمدخل <span class='mono'>x=0</span>.",
                    "منطق الحالة التالية يقرأ <span class='mono'>01</span> و<span class='mono'>0</span> ⇒ ينتج <span class='mono'>10</span> (سيُكتب لاحقاً).",
                    "منطق المخرج يقرأ نفس الحالة والمدخل ⇒ يعطي <span class='mono'>y=0</span> فوراً في هذه الدورة.",
                    "عند الحافة الصاعدة يصبح السجل <span class='mono'>Q₁Q₀=10</span>، وتبدأ دورة جديدة بالحالة <span class='mono'>10</span>.",
                ], "answer": "قبل الحافة: <span class='mono'>state=01, y=0</span> · بعدها: <span class='mono'>state=10</span>"}),
                ("note", "amber", "<b>ترتيب مهم:</b> الحالة التالية تُحسب <b>قبل</b> الحافة ولا تُكتب إلا <b>عندها</b>؛ أما المخرج فيُقرأ أثناء الدورة الحالية. لذلك لا تخلط بين زمن المخرج وزمن تحديث السجل.", "ترتيب الأحداث"),
                ("drill", {"title": "تدريب سريع — مخطط <span class='en'>FSM</span>", "items": [
                    ("من يحسب الحالة التالية؟", "منطق الحالة التالية"),
                    ("من يخزّن الحالة؟", "سجل الحالة"),
                    ("متى تُكتب الحالة الجديدة؟", "عند الحافة الصاعدة"),
                    ("ما وظيفة منطق المخرج؟", "إنتاج <span class='mono'>y</span> من الحالة والمدخل")]}),
            ],
            "traps": [
                "اعتبار أن المخرج يُحسب من الحالة التالية بدل الحالية.",
                "تجاهل أن السجل وحده الذي يتغيّر عند الحافة.",
                "رسم الحالة التالية كأنها تتدفّق مباشرة إلى منطق المخرج في نفس الدورة.",
            ],
            "memory": [
                "Next-state logic + Output logic + State register.",
                "الحالة التالية تُحسب قبل الحافة وتُكتب عندها.",
                "<span class='mono'>CLK</span>/<span class='en'>reset</span> يتحكمان بالسجل فقط.",
            ],
        },
        {
            "title_ar": "جدول الحالات — الجدول المعطى في السلايد",
            "title_en": "The Given State Table — Present / Next / Output — slides 6",
            "blocks": [
                ("p", "يُعدَّد تسلسل المخرجات والمدخلات وحالات القلاّبات في <b>جدول الحالات</b> <span class='en'>(state table)</span>. عمود <b>الحالة الحالية</b> <span class='en'>(present state)</span> يعطي القيمة الحالية للقلاّبات، وأعمدة <b>الحالة التالية</b> <span class='en'>(next state)</span> تعطي القيمة بعد الحافة الصاعدة القادمة، وأعمدة <b>المخرج</b> تعطي قيمة <span class='mono'>y</span> على حافة الدورة الحالية."),
                ("table", {"head": ["Present State", "Next State x=0", "Next State x=1", "Output x=0", "Output x=1"], "rows": [
                    ["<span class='mono'>00</span>", "<span class='mono'>00</span>", "<span class='mono'>10</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>01</span>", "<span class='mono'>10</span>", "<span class='mono'>10</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>10</span>", "<span class='mono'>00</span>", "<span class='mono'>11</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>11</span>", "<span class='mono'>10</span>", "<span class='mono'>11</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>"],
                ], "cls": "compact", "widths": ["24%", "22%", "22%", "16%", "16%"]}),
                ("svg", """<svg viewBox="0 0 660 140" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="f12c" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">How to read one row of the table</text>
<rect x="30" y="46" width="140" height="44" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="100" y="65" fill="#0B2545" font-size="10" text-anchor="middle">PRESENT 11</text>
<text x="100" y="81" fill="#475569" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">Q1Q0 before edge</text>
<rect x="220" y="46" width="140" height="44" rx="6" fill="#FEF2F2" stroke="#DC2626"/>
<text x="290" y="65" fill="#991B1B" font-size="10" text-anchor="middle">INPUT x = 1</text>
<text x="290" y="81" fill="#475569" font-size="9" text-anchor="middle" font-family="JetBrains Mono,monospace">choose the x=1 column</text>
<rect x="410" y="32" width="210" height="30" rx="5" fill="#E8F8EE" stroke="#19A93E"/>
<text x="515" y="52" fill="#14532D" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">next state = 11</text>
<rect x="410" y="74" width="210" height="30" rx="5" fill="#E8F8EE" stroke="#19A93E"/>
<text x="515" y="94" fill="#14532D" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">output y = 1</text>
<line x1="172" y1="68" x2="216" y2="68" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12c)"/>
<line x1="362" y1="68" x2="406" y2="47" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12c)"/>
<line x1="362" y1="68" x2="406" y2="89" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12c)"/>
<text x="330" y="132" fill="#475569" font-size="9" text-anchor="middle">Row 11 with x=1 is the only row that produces y=1 in this table.</text>
</svg>""", "قراءة صف واحد من الجدول خطوة بخطوة"),
                ("note", "green", "<b>تحقق من الجدول:</b> لاحظ أن الصف <span class='mono'>01</span> يذهب إلى <span class='mono'>10</span> لكلا المدخلين، وأن الصف <span class='mono'>11</span> يبقى في <span class='mono'>11</span> مع <span class='mono'>x=1</span> فقط. هاتان الظاهرتان ستظهران بوضوح في مخطط الحالات القادم.", "ملاحظات على الجدول"),
                ("example", {"title": "مثال — قراءة الجدول صفاً بصف", "en": "Row-by-row interpretation", "steps": [
                    "الصف <span class='mono'>00</span>: مع <span class='mono'>x=0</span> نبقى عند <span class='mono'>00</span> والمخرج <span class='mono'>0</span>؛ ومع <span class='mono'>x=1</span> ننتقل إلى <span class='mono'>10</span> والمخرج <span class='mono'>0</span>.",
                    "الصف <span class='mono'>01</span>: كلا المدخلين يقودان إلى <span class='mono'>10</span> والمخرج <span class='mono'>0</span>.",
                    "الصف <span class='mono'>10</span>: <span class='mono'>x=0</span> ⇒ <span class='mono'>00</span>، و<span class='mono'>x=1</span> ⇒ <span class='mono'>11</span>، والمخرج في الحالتين <span class='mono'>0</span>.",
                    "الصف <span class='mono'>11</span>: <span class='mono'>x=0</span> ⇒ <span class='mono'>10</span> والمخرج <span class='mono'>0</span>؛ <span class='mono'>x=1</span> ⇒ <span class='mono'>11</span> والمخرج <span class='mono'>1</span>.",
                ], "answer": "المخرج <span class='mono'>1</span> يظهر حالة واحدة فقط: <span class='mono'>state=11, x=1</span>"}),
                ("note", "sky", "<b>تنبيه زمني:</b> عمود «المخرج» يصف قيمة المخرج <b>خلال الدورة الحالية</b>، بينما أعمدة «الحالة التالية» تصف ما سيُكتب <b>بعد</b> الحافة. لا تخلط بينهما عند رسم الموجات الزمنية.", "زمن القراءة"),
                ("drill", {"title": "تدريب سريع — قراءة الجدول", "items": [
                    ("من <span class='mono'>00</span> مع <span class='mono'>x=1</span> نذهب إلى؟", "<span class='mono'>10</span>"),
                    ("من <span class='mono'>11</span> مع <span class='mono'>x=0</span> نذهب إلى؟", "<span class='mono'>10</span>"),
                    ("متى المخرج <span class='mono'>y=1</span>؟", "عند <span class='mono'>11</span> و<span class='mono'>x=1</span>"),
                    ("من <span class='mono'>01</span> مع <span class='mono'>x=0</span>؟", "<span class='mono'>10</span>")]}),
            ],
            "traps": [
                "قراءة عمود <span class='mono'>x=1</span> عندما المدخل <span class='mono'>0</span>.",
                "اعتبار المخرج يتبع الحالة التالية بدل الحالية.",
                "نسيان أن الصف <span class='mono'>11</span> هو الوحيد الذي يعطي مخرجاً واحداً.",
            ],
            "memory": [
                "الجدول المعطى: <span class='mono'>00→00/10</span>، <span class='mono'>01→10/10</span>.",
                "<span class='mono'>10→00/11</span>، <span class='mono'>11→10/11</span>.",
                "المخرج <span class='mono'>1</span> فقط عند <span class='mono'>11</span> مع <span class='mono'>x=1</span>.",
            ],
        },
        {
            "title_ar": "تسمية الحالات <span class='mono'>s₀ … s₃</span> وتمثيلها الثنائي",
            "title_en": "Named States & Their Binary Encoding — slides 7",
            "blocks": [
                ("p", "لتبسيط القراءة نعطي كل نمط ثنائي اسماً رمزياً: <span class='mono'>s₀=00</span>، <span class='mono'>s₁=01</span>، <span class='mono'>s₂=10</span>، <span class='mono'>s₃=11</span>. الاسم لا يغيّر المنطق؛ مجرد بديل عن الكود الثنائي في الجداول والمخططات."),
                ("table", {"head": ["Present", "Next x=0", "Next x=1", "Out x=0", "Out x=1"], "rows": [
                    ["<span class='mono'>s₀ (00)</span>", "<span class='mono'>s₀ (00)</span>", "<span class='mono'>s₂ (10)</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>s₁ (01)</span>", "<span class='mono'>s₂ (10)</span>", "<span class='mono'>s₂ (10)</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>s₂ (10)</span>", "<span class='mono'>s₀ (00)</span>", "<span class='mono'>s₃ (11)</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>s₃ (11)</span>", "<span class='mono'>s₂ (10)</span>", "<span class='mono'>s₃ (11)</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>"],
                ], "cls": "compact", "widths": ["24%", "22%", "22%", "16%", "16%"]}),
                ("svg", """<svg viewBox="0 0 660 128" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">Symbolic name ↔ stored bit pattern ↔ state register content</text>
<g font-size="10"><rect x="24" y="40" width="132" height="42" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="90" y="66" fill="#5B21B6" font-family="JetBrains Mono,monospace" text-anchor="middle">s0  ↔  00</text>
<rect x="180" y="40" width="132" height="42" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="246" y="66" fill="#5B21B6" font-family="JetBrains Mono,monospace" text-anchor="middle">s1  ↔  01</text>
<rect x="336" y="40" width="132" height="42" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="402" y="66" fill="#5B21B6" font-family="JetBrains Mono,monospace" text-anchor="middle">s2  ↔  10</text>
<rect x="492" y="40" width="144" height="42" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="564" y="66" fill="#5B21B6" font-family="JetBrains Mono,monospace" text-anchor="middle">s3  ↔  11</text></g>
<text x="330" y="110" fill="#475569" font-size="9.5" text-anchor="middle">The register physically stores Q1Q0; s0…s3 are just labels used in the state diagram.</text>
</svg>""", "الاسم الرمزي مقابل الكود المخزّن"),
                ("note", "amber", "<b>تنبيه:</b> الحالة <span class='mono'>s₁=01</span> لا تظهر في مسار التتبّع الذي سندرسه لاحقاً، لكنها موجودة في الجدول ويجب أن تظل مذكورة في أي تصميم كامل.", "حالة غير مستخدمة"),
                ("example", {"title": "مثال — ترجمة انتقال بين التدوينين", "en": "Named vs binary", "steps": [
                    "المطلوب: الانتقال من <span class='mono'>s₂</span> مع <span class='mono'>x=1</span>.",
                    "نترجم <span class='mono'>s₂</span> إلى الكود <span class='mono'>10</span>، ثم نقرأ الصف <span class='mono'>10</span> عمود <span class='mono'>x=1</span>.",
                    "الجدول يعطي الحالة التالية <span class='mono'>11</span> أي <span class='mono'>s₃</span>، والمخرج <span class='mono'>0</span>.",
                    "النتيجة: <span class='mono'>s₂ —1/0→ s₃</span> (المدخل 1 والمخرج 0).",
                ], "answer": "<span class='mono'>s₂ --1/0--> s₃</span>"}),
                ("note", "green", "<b>لماذا نستخدم الأسماء؟</b> في الدوائر الكبيرة يصبح تتبّع الأكواد الثنائية صعباً؛ الأسماء الرمزية تجعل مخطط الحالات مقروءاً، ثم تُترجم في النهاية إلى أكواد لتنفيذ الجداول والمعادلات.", "فائدة التسمية"),
                ("drill", {"title": "تدريب سريع — الأسماء والأكواد", "items": [
                    ("<span class='mono'>s₀</span> يقابل أي كود؟", "<span class='mono'>00</span>"),
                    ("<span class='mono'>s₂</span> يقابل أي كود؟", "<span class='mono'>10</span>"),
                    ("من <span class='mono'>s₁</span> مع <span class='mono'>x=0</span>؟", "<span class='mono'>s₂</span>"),
                    ("من <span class='mono'>s₃</span> مع <span class='mono'>x=1</span>؟", "<span class='mono'>s₃</span> مع <span class='mono'>y=1</span>")]}),
            ],
            "traps": [
                "اعتبار <span class='mono'>s₂</span> يعني الرقم اثنين بترتيب <span class='mono'>01</span>.",
                "ترجمة الاسم إلى كود ثم قراءة عمود المدخل الخطأ.",
                "ظن أن تغيير الاسم يغيّر سلوك الدائرة.",
            ],
            "memory": [
                "<span class='mono'>s₀=00 · s₁=01 · s₂=10 · s₃=11</span>.",
                "الأسماء مجرد تسميات للكود المخزّن في السجل.",
                "الترجمة تتم قبل قراءة الجدول.",
            ],
        },
        {
            "title_ar": "مخطط الحالات وتسمية الأسهم <span class='mono'>x/y</span>",
            "title_en": "State Diagram with x/y Labels — slides 8–9",
            "blocks": [
                ("p", "في <b>مخطط الحالات</b> <span class='en'>(state diagram)</span> تمثّل <b>الدوائر</b> الحالات، وتمثّل <b>الأسهم</b> الانتقالات. كل سهم يحمل تسمية <span class='mono'>x/y</span> حيث <span class='mono'>x</span> هو <b>المدخل</b> و<span class='mono'>y</span> هو <b>المخرج</b>. من كل حالة يخرج سهمان في هذا المثال: واحد للمدخل <span class='mono'>0</span> وآخر للمدخل <span class='mono'>1</span>، بينما يمكن أن تدخل أسهم كثيرة إلى الحالة نفسها."),
                ("svg", """<svg viewBox="0 0 660 264" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="f12d" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="16" fill="#0B2545" font-size="11" font-weight="700">State diagram of the given table — each arrow is labeled input/output</text>
<g fill="#E8F8EE" stroke="#19A93E" stroke-width="1.6"><circle cx="96" cy="142" r="38"/><circle cx="252" cy="142" r="38"/><circle cx="408" cy="142" r="38"/><circle cx="564" cy="142" r="38"/></g>
<g fill="#14532D" font-size="13" font-weight="700" text-anchor="middle" font-family="JetBrains Mono,monospace"><text x="96" y="138">00</text><text x="96" y="154">s0</text><text x="252" y="138">01</text><text x="252" y="154">s1</text><text x="408" y="138">10</text><text x="408" y="154">s2</text><text x="564" y="138">11</text><text x="564" y="154">s3</text></g>
<line x1="136" y1="142" x2="210" y2="142" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12d)"/>
<text x="173" y="134" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">0/0</text>
<line x1="136" y1="156" x2="210" y2="174" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12d)" stroke-dasharray="4 2"/>
<text x="173" y="186" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">1/0 (to s2)</text>
<line x1="292" y1="142" x2="366" y2="142" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12d)"/>
<text x="329" y="134" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">1/0</text>
<text x="329" y="186" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">0/0</text>
<line x1="448" y1="142" x2="522" y2="142" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12d)"/>
<text x="485" y="134" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">1/0</text>
<text x="485" y="186" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">0/0 (to s0)</text>
<path d="M564,104 Q556,60 606,68 Q640,82 620,112" fill="none" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12d)"/>
<text x="608" y="68" fill="#DC2626" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">1/1</text>
<path d="M96,104 Q88,60 40,70 Q10,86 34,116" fill="none" stroke="#0B2545" stroke-width="1.5" marker-end="url(#f12d)"/>
<text x="52" y="64" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace">0/0 self</text>
<text x="330" y="226" fill="#475569" font-size="9.5" text-anchor="middle">s1 has two arrows to s2 (x=0 and x=1). s2 returns to s0 on x=0 and goes to s3 on x=1.</text>
<text x="330" y="250" fill="#138530" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">s0 --1/0--> s2 --1/0--> s3 --0/0--> s2 --1/0--> s3</text>
</svg>""", "مخطط الحالات الكامل للجدول المعطى"),
                ("table", {"head": ["الخطوة", "الحالة الحالية", "المدخل", "الحالة التالية", "المخرج"], "rows": [
                    ["<span class='mono'>1</span>", "<span class='mono'>s₀=00</span>", "<span class='mono'>1</span>", "<span class='mono'>s₂=10</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>2</span>", "<span class='mono'>s₂=10</span>", "<span class='mono'>1</span>", "<span class='mono'>s₃=11</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>3</span>", "<span class='mono'>s₃=11</span>", "<span class='mono'>0</span>", "<span class='mono'>s₂=10</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>4</span>", "<span class='mono'>s₂=10</span>", "<span class='mono'>1</span>", "<span class='mono'>s₃=11</span>", "<span class='mono'>0</span>"],
                ], "cls": "compact", "widths": ["12%", "24%", "14%", "26%", "14%"]}),
                ("example", {"title": "مثال — تتبّع تتابع المدخلات <span class='mono'>1,1,0,1</span>", "en": "Full state/output trace", "steps": [
                    "البداية <span class='mono'>s₀ (00)</span> مع <span class='mono'>x=1</span> ⇒ السهم <span class='mono'>1/0</span> إلى <span class='mono'>s₂</span>، والمخرج <span class='mono'>0</span>.",
                    "من <span class='mono'>s₂</span> مع <span class='mono'>x=1</span> ⇒ السهم <span class='mono'>1/0</span> إلى <span class='mono'>s₃</span>، والمخرج <span class='mono'>0</span>.",
                    "من <span class='mono'>s₃</span> مع <span class='mono'>x=0</span> ⇒ السهم <span class='mono'>0/0</span> إلى <span class='mono'>s₂</span>، والمخرج <span class='mono'>0</span>.",
                    "من <span class='mono'>s₂</span> مع <span class='mono'>x=1</span> ⇒ السهم <span class='mono'>1/0</span> إلى <span class='mono'>s₃</span>، والمخرج <span class='mono'>0</span>.",
                ], "answer": "الحالات: <span class='mono'>s₀→s₂→s₃→s₂→s₃</span> · المخرجات: <span class='mono'>0,0,0,0</span>"}),
                ("note", "amber", "<b>فحص سريع للتوقيت:</b> في الخطوة الأخيرة كنا في الحالة <span class='mono'>s₂</span> قبل الحافة، فالمخرج <span class='mono'>0</span> رغم أن المدخل <span class='mono'>1</span>؛ ثم تصبح <span class='mono'>s₃</span> هي الحالة الحالية في الدورة التالية. لو جاء مدخل <span class='mono'>1</span> إضافي في تلك الدورة لظهر <span class='mono'>y=1</span>.", "توقيت المخرج"),
                ("drill", {"title": "تدريب سريع — مخطط الحالات", "items": [
                    ("ماذا تعني التسمية <span class='mono'>1/0</span>؟", "مدخل 1 ومخرج 0"),
                    ("كم سهمًا يخرج من كل حالة؟", "سهمان"),
                    ("من <span class='mono'>s₃</span> مع <span class='mono'>0</span>؟", "<span class='mono'>s₂</span> بالمخرج <span class='mono'>0</span>"),
                    ("متى يظهر المخرج <span class='mono'>1</span>؟", "من <span class='mono'>s₃</span> مع <span class='mono'>x=1</span>")]}),
            ],
            "traps": [
                "قراءة <span class='mono'>x/y</span> بالمقلوب (اعتبار الأول مخرجاً).",
                "ظن أن عدد الأسهم الداخلة يساوي عدد الأسهم الخارجة دائماً.",
                "نسب المخرج إلى الحالة التالية بدل الحالة الحالية.",
            ],
            "memory": [
                "السهم <span class='mono'>x/y</span>: المدخل قبل الشرطة والمخرج بعدها.",
                "من كل حالة سهمان: <span class='mono'>0/y</span> و<span class='mono'>1/y</span>.",
                "المخرج يُقرأ من الحالة الحالية قبل الحافة.",
            ],
        },
        {
            "title_ar": "آلة <span class='en'>Moore</span> مقابل آلة <span class='en'>Mealy</span>",
            "title_en": "Moore vs Mealy Machines — slides 10",
            "blocks": [
                ("p", "لتصنيف الآلات بحسب وظيفة المخرج نوعان: في آلة <b><span class='en'>Moore</span></b> يعتمد المخرج <b>على الحالة الحالية فقط</b>؛ وفي آلة <b><span class='en'>Mealy</span></b> يعتمد المخرج <b>على الحالة الحالية والمدخل الحالي معاً</b>. الجدول المعطى في هذه المحاضرة من النوع الثاني لأن المخرج في الحالة <span class='mono'>11</span> يتغيّر بتغيّر <span class='mono'>x</span>."),
                ("table", {"head": [" وجه المقارنة", "Moore", "Mealy"], "rows": [
                    ["اعتماد المخرج", "الحالة الحالية فقط", "الحالة + المدخل"],
                    ["المخرج في الجدول", "ثابت لكل صف", "قد يختلف داخل الصف"],
                    ["زمن الاستجابة", "بعد الحافة", "فوراً مع المدخل"],
                    ["مثال من الجدول", "كل صف له <span class='mono'>y</span> واحد", "<span class='mono'>11, x=1 ⇒ y=1</span>"],
                ], "cls": "compact", "widths": ["26%", "36%", "38%"]}),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">Where does the output logic look?</text>
<rect x="30" y="42" width="260" height="82" rx="7" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="160" y="62" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">MOORE</text>
<rect x="72" y="76" width="80" height="30" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="112" y="96" fill="#5B21B6" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">STATE</text>
<line x1="154" y1="90" x2="210" y2="90" stroke="#0B2545" stroke-width="1.5"/>
<text x="228" y="94" fill="#138530" font-size="10" font-family="JetBrains Mono,monospace">y = f(state)</text>
<rect x="350" y="42" width="280" height="82" rx="7" fill="#FEF2F2" stroke="#DC2626"/>
<text x="490" y="62" fill="#991B1B" font-size="11" font-weight="700" text-anchor="middle">MEALY</text>
<rect x="382" y="76" width="76" height="30" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="420" y="96" fill="#5B21B6" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">STATE</text>
<rect x="476" y="76" width="60" height="30" rx="4" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="506" y="96" fill="#0B2545" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">INPUT x</text>
<line x1="460" y1="90" x2="470" y2="90" stroke="#0B2545" stroke-width="1.5"/>
<line x1="538" y1="90" x2="566" y2="90" stroke="#0B2545" stroke-width="1.5"/>
<text x="592" y="94" fill="#138530" font-size="9" font-family="JetBrains Mono,monospace">y=f(state,x)</text>
</svg>""", "منطق المخرج في النوعين"),
                ("cols", [
                    [("note", "green", "<b>كيف نعرف <span class='en'>Moore</span> من الجدول؟</b> عمودا المخرج لـ <span class='mono'>x=0</span> و<span class='mono'>x=1</span> متساويان في كل صف. في مثالنا الصف <span class='mono'>11</span> يعطي <span class='mono'>0</span> و<span class='mono'>1</span> ⇒ ليس <span class='en'>Moore</span>.", "اختبار <span class='en'>Moore</span>")],
                    [("note", "red", "<b>كيف نعرف <span class='en'>Mealy</span>؟</b> يكفي صف واحد يختلف فيه المخرج بين عمودي المدخل. الصف <span class='mono'>11</span> يشهد بذلك: <span class='mono'>x=0⇒y=0</span> و<span class='mono'>x=1⇒y=1</span>.", "اختبار <span class='en'>Mealy</span>")],
                ], "1fr 1fr"),
                ("example", {"title": "مثال — تصنيف الجدول المعطى", "en": "Classify and justify", "steps": [
                    "نفحص الصف <span class='mono'>00</span>: المخرجان <span class='mono'>0,0</span> متساويان.",
                    "نفحص الصف <span class='mono'>01</span>: <span class='mono'>0,0</span> متساويان، والصف <span class='mono'>10</span>: <span class='mono'>0,0</span> متساويان.",
                    "نفحص الصف <span class='mono'>11</span>: <span class='mono'>x=0⇒0</span> لكن <span class='mono'>x=1⇒1</span> — مختلفان.",
                    "وجود صف واحد مختلف يكفي ⇒ الآلة <span class='en'>Mealy</span>، ومعادلة مخرجها <span class='mono'>y=Q₁Q₀x</span>.",
                ], "answer": "الآلة <span class='en'>Mealy</span> لأن <span class='mono'>y</span> يعتمد على المدخل أيضاً"}),
                ("drill", {"title": "تدريب سريع — <span class='en'>Moore</span> و<span class='en'>Mealy</span>", "items": [
                    ("<span class='en'>Moore</span> يعتمد على؟", "الحالة الحالية فقط"),
                    ("<span class='en'>Mealy</span> يعتمد على؟", "الحالة + المدخل"),
                    ("تصنيف جدولنا؟", "<span class='en'>Mealy</span>"),
                    ("الدليل من الجدول؟", "<span class='mono'>11</span> مع <span class='mono'>x=1</span> يعطي <span class='mono'>1</span>")]}),
            ],
            "traps": [
                "اعتبار الآلة <span class='en'>Moore</span> لأن أغلب صفوف الجدول لها مخرجان متساويان.",
                "ظن أن <span class='en'>Mealy</span> تعني أن الحالة التالية تعتمد على المدخل.",
                "نسيان أن كلتا الآلتين تحسبان الحالة التالية من الحالة والمدخل.",
            ],
            "memory": [
                "<span class='en'>Moore</span>: <span class='mono'>y=f(state)</span>.",
                "<span class='en'>Mealy</span>: <span class='mono'>y=f(state,x)</span>.",
                "صف مختلف واحد في جدول المخرج يكفي لإثبات <span class='en'>Mealy</span>.",
            ],
        },
        {
            "title_ar": "مثال السلايد 12 — آلتا <span class='en'>Moore</span> و<span class='en'>Mealy</span>",
            "title_en": "Worked Example — S₀ / S₁ / S₂ — slide 12",
            "blocks": [
                ("p", "نطبّق الفرق بين النوعين على مثال السلايد 12: ثلاث حالات <span class='mono'>S₀,S₁,S₂</span>، مدخل واحد <span class='mono'>x</span>، ومخرج واحد <span class='mono'>y</span>. بعد إعادة الضبط تبدأ الآلة من <span class='mono'>S₀</span>."),
                ("cols", [
                    [("note", "green", "<b>آلة <span class='en'>Moore</span></b>: المخرج ثابت لكل حالة — <span class='mono'>S₀→0 · S₁→0 · S₂→1</span>. نحتاج جدول انتقال وجدول مخرج منفصلين.", "Moore — output per state"),
                     ("table", {"head": ["الحالة", "<span class='mono'>x=0</span>", "<span class='mono'>x=1</span>", "<span class='mono'>y</span>"], "rows": [
                         ["<span class='mono'>S₀</span>", "<span class='mono'>S₁</span>", "<span class='mono'>S₀</span>", "0"],
                         ["<span class='mono'>S₁</span>", "<span class='mono'>S₁</span>", "<span class='mono'>S₂</span>", "0"],
                         ["<span class='mono'>S₂</span>", "<span class='mono'>S₁</span>", "<span class='mono'>S₀</span>", "1"],
                     ], "cls": "compact", "widths": ["25%", "25%", "25%", "25%"]})],
                    [("note", "red", "<b>آلة <span class='en'>Mealy</span></b>: المخرج كتب على الأسهم بصيغة <span class='mono'>x/y</span> — يختلف داخل الحالة الواحدة حسب المدخل.", "Mealy — output on arcs"),
                     ("table", {"head": ["الحالة", "<span class='mono'>0/y</span>", "<span class='mono'>1/y</span>"], "rows": [
                         ["<span class='mono'>S₀</span>", "<span class='mono'>S₁ / 0</span>", "<span class='mono'>S₀ / 0</span>"],
                         ["<span class='mono'>S₁</span>", "<span class='mono'>S₁ / 0</span>", "<span class='mono'>S₀ / 1</span>"],
                     ], "cls": "compact", "widths": ["30%", "35%", "35%"]})],
                ], "1fr 1fr"),
                ("example", {"title": "مقارنة الجدولين خطوة بخطوة", "en": "Same machine, two styles", "steps": [
                    "نبدأ من <span class='mono'>S₀</span> بعد <span class='en'>reset</span>.",
                    "في <span class='en'>Moore</span>: حلقة <span class='mono'>S₀</span> عند <span class='mono'>x=1</span> والمخرج <span class='mono'>0</span>، والانتقال <span class='mono'>S₀→S₁</span> عند <span class='mono'>x=0</span>.",
                    "في <span class='en'>Mealy</span>: تُكتب الحلقة كـ <span class='mono'>1/0</span>، والانتقال كـ <span class='mono'>0/0</span>، ومن <span class='mono'>S₁</span> إلى <span class='mono'>S₀</span> كـ <span class='mono'>1/1</span>.",
                    "النتيجة: نفس السلوك، لكن مخرج <span class='en'>Mealy</span> يتغيّر فوراً مع المدخل بينما مخرج <span class='en'>Moore</span> يتغيّر بعد الحافة.",
                ], "answer": "Moore: جدولان · Mealy: جدول واحد بصيغة <span class='mono'>x/y</span>"}),
                ("drill", {"title": "تدريب سريع — مثال S₀/S₁/S₂", "items": [
                    ("مخرجات Moore", "<span class='mono'>S₀=0 · S₁=0 · S₂=1</span>"),
                    ("من S₀ مع x=0", "S₁ ومخرج 0"),
                    ("من S₁ مع x=1", "S₀ ومخرج 1 في Mealy"),
                    ("بعد reset نبدأ من؟", "<span class='mono'>S₀</span>")]}),
            ],
            "traps": [
                "نسبة مخرج <span class='en'>Mealy</span> إلى الحالة التالية بدل الحالة الحالية والمدخل.",
                "ظن أن <span class='mono'>S₂</span> تظهر في جدول <span class='en'>Mealy</span> المختصر؛ المثال يعرض انتقالات <span class='mono'>S₀,S₁</span> فقط.",
            ],
            "memory": [
                "Moore: <span class='mono'>S₀=0 · S₁=0 · S₂=1</span>.",
                "Mealy: <span class='mono'>1/0</span> على S0، <span class='mono'>0/0</span> S0→S1، <span class='mono'>1/1</span> S1→S0.",
            ],
        },
        {
            "title_ar": "آلة الحالات في المعالج: المسار البياناتي ووحدة التحكم",
            "title_en": "Datapath + Control — Concept of the State Machine — slide 13",
            "blocks": [
                ("p", "قاعدة تصميم المعالج: <b>العَتاد = المسار البياناتي + وحدة التحكم</b> <span class='en'>(hardware = datapath + control)</span>. المسار البياناتي يحتوي على السجلات والوحدات التركيبية مثل <span class='en'>ALU</span> والنواقل <span class='en'>(buses)</span>. وحدة التحكم هي آلة حالة تُنتج <b>تتابعاً من إشارات التحكم</b> تأمر المسار البياناتي بما يفعله تالياً، وتستقبل منه <b>مؤهّلات</b> <span class='en'>(qualifiers)</span> ومدخلات."),
                ("svg", """<svg viewBox="0 0 660 182" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="f12e" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="26" y="40" width="300" height="118" rx="8" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<text x="176" y="62" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">DATAPATH</text>
<rect x="50" y="78" width="110" height="30" rx="4" fill="#fff" stroke="#94A3B8"/><text x="105" y="98" fill="#334155" font-size="9" text-anchor="middle">REGISTERS</text>
<rect x="184" y="78" width="110" height="30" rx="4" fill="#fff" stroke="#94A3B8"/><text x="239" y="98" fill="#334155" font-size="9" text-anchor="middle">ALU / UNITS</text>
<rect x="105" y="120" width="140" height="26" rx="4" fill="#fff" stroke="#94A3B8"/><text x="175" y="138" fill="#334155" font-size="9" text-anchor="middle">BUSES + MEMORY</text>
<rect x="376" y="40" width="256" height="118" rx="8" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.5"/>
<text x="504" y="62" fill="#5B21B6" font-size="11" font-weight="700" text-anchor="middle">CONTROL (FSM)</text>
<rect x="410" y="78" width="188" height="30" rx="4" fill="#fff" stroke="#94A3B8"/><text x="504" y="98" fill="#334155" font-size="9" text-anchor="middle">CURRENT STATE + LOGIC</text>
<rect x="410" y="120" width="188" height="26" rx="4" fill="#fff" stroke="#94A3B8"/><text x="504" y="138" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">control signal outputs</text>
<line x1="328" y1="96" x2="404" y2="96" stroke="#0B2545" stroke-width="1.6" marker-end="url(#f12e)"/>
<text x="366" y="88" fill="#475569" font-size="8.5" text-anchor="middle">qualifiers</text>
<line x1="404" y1="132" x2="326" y2="132" stroke="#DC2626" stroke-width="1.6" marker-end="url(#f12e)"/>
<text x="366" y="150" fill="#DC2626" font-size="8.5" text-anchor="middle">control signals</text>
<text x="330" y="178" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">FSM tells the datapath what to do next; datapath qualifiers guide the FSM</text>
</svg>""", "تدفّق المعلومات بين التحكم والمسار البياناتي"),
                ("table", {"head": ["العنصر", "موجود في", "وظيفته"], "rows": [
                    ["<span class='en'>Registers</span>", "<span class='en'>Datapath</span>", "تخزين المعطيات المؤقتة"],
                    ["<span class='en'>ALU</span>", "<span class='en'>Datapath</span>", "تنفيذ العمليات الحسابية والمنطقية"],
                    ["<span class='en'>Buses</span>", "<span class='en'>Datapath</span>", "نقل البيانات بين الوحدات"],
                    ["<span class='en'>Control signals</span>", "<span class='en'>Control → Datapath</span>", "<span class='mono'>mux select</span> · <span class='mono'>reg enable</span> · <span class='mono'>mem write</span>"],
                    ["<span class='en'>Qualifiers</span>", "<span class='en'>Datapath → Control</span>", "معلومة من المسار تساعد التحكم على تحديد الانتقال"],
                ], "cls": "compact", "widths": ["26%", "26%", "48%"]}),
                ("example", {"title": "مثال — إشارة تحكم واحدة خطوة بخطوة", "en": "Control → datapath", "steps": [
                    "آلة التحكم في الحالة <span class='en'>FETCH</span> تستقبل مؤهّل <span class='en'>qualifier</span> من المسار البياناتي.",
                    "منطق الحالة التالية يقرر الانتقال إلى <span class='en'>DECODE</span> عند الحافة القادمة.",
                    "منطق المخرج يفعّل <span class='mono'>reg enable=1</span> ليسمح للسجل بكتابة التعليمة القادمة.",
                    "في الوقت نفسه يبقي <span class='mono'>memory write=0</span> حتى لا تُكتب بيانات خاطئة، ويضبط <span class='mono'>mux select</span> على قيمة <span class='mono'>PC</span>.",
                ], "answer": "تتابع الإشارات: <span class='mono'>reg enable=1, mem write=0, mux select=PC</span>"}),
                ("note", "sky", "<b>خلاصة:</b> المسار البياناتي هو «العضلات» ووحدة التحكم هي «العقل». الآلة الحالية تحدد الإشارات، وهذه الإشارات تحدد ما يفعله المسار البياناتي في الدورة التالية.", "تشبيه مفيد"),
                ("drill", {"title": "تدريب سريع — المسار والتحكم", "items": [
                    ("ماذا يحتوي المسار البياناتي؟", "سجلات و<span class='en'>ALU</span> ونواقل"),
                    ("من يولّد إشارات التحكم؟", "وحدة التحكم <span class='en'>(FSM)</span>"),
                    ("ما المؤهّل <span class='en'>qualifier</span>؟", "معلومة من المسار للتحكم"),
                    ("اكتب إشارة تحكم واحدة؟", "<span class='mono'>reg enable</span> أو <span class='mono'>mem write</span>")]}),
            ],
            "traps": [
                "اعتبار أن <span class='en'>ALU</span> جزءاً من وحدة التحكم.",
                "نسيان أن إشارات التحكم تخرج من الآلة وتأمر المسار البياناتي.",
                "ظن أن المؤهّلات تُولَّد من الساعة بدل المسار البياناتي.",
            ],
            "memory": [
                "Hardware = Datapath + Control.",
                "Datapath: registers · ALU · buses · memory.",
                "Control: FSM → control signals · qualifiers → FSM.",
            ],
        },
        {
            "title_ar": "خطوات تصميم آلة الحالات الأربع",
            "title_en": "Four-Step FSM Design Procedure — slide 14",
            "blocks": [
                ("p", "آلات الحالات طريقة نظامية لتصميم الدوائر التتابعية من مواصفة مكتوبة. تتلخّص الطريقة في <b>أربع خطوات</b>، وتنطبق على <span class='en'>Moore</span> و<span class='en'>Mealy</span> مع اختلاف بسيط في شكل الجدول."),
                ("ol", [
                    "<b>تحديد المدخلات والمخرجات</b> <span class='en'>(identify inputs and outputs)</span> — في مثالنا: <span class='mono'>x</span> و<span class='mono'>y</span>.",
                    "<b>رسم مخطط انتقال الحالات</b> <span class='en'>(state transition diagram)</span> — دوائر وأسهم بتسمية <span class='mono'>x/y</span>.",
                    "<b>كتابة الجداول</b>: لـ <span class='en'>Moore</span> جدول انتقال منفصل وجدول مخرج منفصل؛ ولـ <span class='en'>Mealy</span> جدول واحد يجمع الانتقال والمخرج.",
                    "<b>كتابة المعادلات <span class='en'>Boolean</span></b> للحالة التالية وللمخرج، ثم <b>رسم الدائرة</b> <span class='en'>(schematic)</span>.",
                ]),
                ("note", "violet", "<b>فرق جوهري:</b> في <span class='en'>Moore</span> نكتب جدولاً للانتقال وآخر للمخرج، لأن المخرج ثابت لكل حالة. وفي <span class='en'>Mealy</span> نجمع الاثنين في جدول واحد لأن المخرج يتغير مع المدخل داخل الصف نفسه.", "الفرق في الخطوة 3"),
                ("example", {"title": "مثال — تطبيق الخطوات الأربع على جدولنا", "en": "Design procedure worked out", "steps": [
                    "الخطوة 1: المدخل <span class='mono'>x</span> واحد، والمخرج <span class='mono'>y</span> واحد، وبتات الحالة <span class='mono'>Q₁Q₀</span> اثنان.",
                    "الخطوة 2: رسمنا المخطط في الصفحة السابقة: <span class='mono'>s₀→s₂→s₃→s₂</span> حسب المدخل.",
                    "الخطوة 3: جدول <span class='en'>Mealy</span> المشترك هو الجدول المعطي؛ نقرأ منه الصفوف الأربعة.",
                    "الخطوة 4: من الجدول نستخرج <span class='mono'>Q₁⁺ = x + Q₀</span>، و<span class='mono'>Q₀⁺ = Q₁x</span>، و<span class='mono'>y = Q₁Q₀x</span>.",
                ], "answer": "المعادلات النهائية: <span class='mono'>Q₁⁺=x+Q₀ · Q₀⁺=Q₁x · y=Q₁Q₀x</span>"}),
                ("formula", "Q₁⁺ = x + Q₀ &nbsp;·&nbsp; Q₀⁺ = Q₁·x &nbsp;·&nbsp; y = Q₁·Q₀·x"),
                ("svg", """<svg viewBox="0 0 660 148" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="f12f" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="17" fill="#0B2545" font-size="11" font-weight="700">Final schematic from the equations</text>
<rect x="26" y="44" width="184" height="62" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="118" y="64" fill="#14532D" font-size="10.5" font-weight="700" text-anchor="middle">NEXT-STATE LOGIC</text>
<text x="118" y="82" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">Q1+=x+Q0 ; Q0+=Q1x</text>
<text x="118" y="98" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">OUTPUT: y=Q1Q0x</text>
<rect x="290" y="44" width="150" height="62" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="365" y="68" fill="#5B21B6" font-size="10.5" font-weight="700" text-anchor="middle">2-BIT REGISTER</text>
<text x="365" y="88" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">Q1 , Q0</text>
<line x1="212" y1="75" x2="286" y2="75" stroke="#0B2545" stroke-width="1.6" marker-end="url(#f12f)"/>
<path d="M290,92 Q244,120 244,120 Q180,120 118,100" fill="none" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#f12f)"/>
<text x="244" y="134" fill="#6D28D9" font-size="9">feedback of present state</text>
<text x="520" y="72" fill="#475569" font-size="9.5">x input enters the logic;</text>
<text x="520" y="90" fill="#475569" font-size="9.5">y leaves it; CLK drives register.</text>
<text x="330" y="144" fill="#138530" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">spec → diagram → table → equations → circuit</text>
</svg>""", "من المواصفة إلى الدائرة النهائية"),
                ("drill", {"title": "تدريب سريع — خطوات التصميم", "items": [
                    ("الخطوة الأولى؟", "تحديد المدخلات والمخرجات"),
                    ("الخطوة الثانية؟", "رسم مخطط انتقال الحالات"),
                    ("جدول <span class='en'>Mealy</span> يجمع؟", "الانتقال والمخرج معاً"),
                    ("آخر خطوة؟", "كتابة المعادلات ثم رسم الدائرة")]}),
            ],
            "traps": [
                "القفز إلى رسم الدائرة قبل كتابة الجدول والمعادلات.",
                "كتابة جدولين منفصلين لآلة <span class='en'>Mealy</span> دون داعٍ.",
                "نسيان أن معادلة الحالة التالية تستخدم <span class='mono'>Q(t)</span> لا <span class='mono'>Q(t+1)</span> كمدخل.",
            ],
            "memory": [
                "الخطوات: <span class='en'>inputs/outputs → diagram → tables → equations → circuit</span>.",
                "<span class='en'>Moore</span>: جدولان · <span class='en'>Mealy</span>: جدول واحد مشترك.",
                "معادلاتنا: <span class='mono'>Q₁⁺=x+Q₀ · Q₀⁺=Q₁x · y=Q₁Q₀x</span>.",
            ],
        },
        {
            "title_ar": "تتبّع زمني كامل وأمثلة امتحانية إضافية",
            "title_en": "Full Timing Trace & Extra Exam Examples — slides 3–13 recap",
            "blocks": [
                ("p", "للتأكد من فهم الآلة، نكتب في كل دورة: <b>الحالة الحالية</b> قبل الحافة، وقيمة <span class='mono'>x</span>، و<b>المخرج</b> الناتج، ثم <b>الحالة التالية</b> التي تُكتب عند الحافة وتصبح حالية في الدورة التالية. تتبّعنا في هذه الصفحة تتابعاً تالياً كاملاً مع رسم موجات زمنية."),
                ("svg", """<svg viewBox="0 0 679 182" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="17" fill="#0B2545" font-size="11" font-weight="700">Waveforms: x, Q1Q0 and y across four rising edges</text>
<g fill="#0B2545" font-size="10" font-family="JetBrains Mono,monospace"><text x="16" y="54">CLK</text><text x="16" y="88">x</text><text x="16" y="122">state</text><text x="16" y="166">y</text></g>
<polyline points="70,46 120,46 120,30 170,30 170,46 220,46 220,30 270,30 270,46 320,46 320,30 370,30 370,46 420,46 420,30 470,30 470,46 520,46" fill="none" stroke="#1D4E89" stroke-width="1.7"/>
<polyline points="70,80 120,80 120,64 220,64 220,96 320,96 320,64 520,64" fill="none" stroke="#B45309" stroke-width="1.7"/>
<g font-size="9" font-family="JetBrains Mono,monospace" fill="#6D28D9"><text x="95" y="118">00</text><text x="195" y="118">10</text><text x="295" y="118">11</text><text x="395" y="118">10</text><text x="495" y="118">11</text></g>
<polyline points="70,158 420,158 420,142 520,142" fill="none" stroke="#19A93E" stroke-width="1.7"/>
<g stroke="#DC2626" stroke-width="1" stroke-dasharray="3 3"><line x1="120" y1="26" x2="120" y2="170"/><line x1="220" y1="26" x2="220" y2="170"/><line x1="320" y1="26" x2="320" y2="170"/><line x1="420" y1="26" x2="420" y2="170"/></g>
<text x="600" y="90" fill="#475569" font-size="9">y=1 only while</text>
<text x="600" y="104" fill="#475569" font-size="9">state=11 and x=1</text>
<text x="330" y="180" fill="#475569" font-size="9" text-anchor="middle">Inputs: 1, 1, 0, 1  ·  States: 00 → 10 → 11 → 10 → 11</text>
</svg>""", "الموجات الناتجة عن تتابع المدخلات"),
                ("table", {"head": ["الدورة", "الحالة الحالية", "<span class='mono'>x</span>", "<span class='mono'>y</span> (الحالي)", "الحالة التالية"], "rows": [
                    ["<span class='mono'>1</span>", "<span class='mono'>00</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>10</span>"],
                    ["<span class='mono'>2</span>", "<span class='mono'>10</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>11</span>"],
                    ["<span class='mono'>3</span>", "<span class='mono'>11</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>10</span>"],
                    ["<span class='mono'>4</span>", "<span class='mono'>10</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>11</span>"],
                    ["<span class='mono'>5</span>", "<span class='mono'>11</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>11</span>"],
                ], "cls": "compact", "widths": ["14%", "24%", "14%", "24%", "24%"]}),
                ("note", "sky", "<b>كيف تقرأ الموجة:</b> خطوط <span class='mono'>x</span> و<span class='mono'>state</span> تُقرأ قبل كل حافة، أما <span class='mono'>y</span> فيُقرأ ضمن الدورة نفسها؛ لذلك يرتفع <span class='mono'>y</span> في الدورة الخامسة لا في الرابعة.", "قراءة الموجات"),
                ("example", {"title": "مثال امتحاني — تتابع <span class='mono'>1,1,0,1</span> ثم <span class='mono'>1</span>", "en": "Extended trace with y=1", "steps": [
                    "من <span class='mono'>00</span> مع <span class='mono'>1</span>: الانتقال إلى <span class='mono'>10</span> والمخرج <span class='mono'>0</span>.",
                    "من <span class='mono'>10</span> مع <span class='mono'>1</span>: الانتقال إلى <span class='mono'>11</span> والمخرج <span class='mono'>0</span>.",
                    "من <span class='mono'>11</span> مع <span class='mono'>0</span>: الانتقال إلى <span class='mono'>10</span> والمخرج <span class='mono'>0</span>.",
                    "من <span class='mono'>10</span> مع <span class='mono'>1</span>: الانتقال إلى <span class='mono'>11</span> والمخرج <span class='mono'>0</span>.",
                    "الآن الحالة الحالية <span class='mono'>11</span> ومع <span class='mono'>x=1</span> ⇒ المخرج <span class='mono'>1</span> والبقاء في <span class='mono'>11</span>. سلسلة المخرجات: <span class='mono'>0,0,0,0,1</span>.",
                ], "answer": "الحالات: <span class='mono'>00→10→11→10→11→11</span> · المخرجات: <span class='mono'>0,0,0,0,1</span>"}),
                ("note", "green", "<b>تحقق بالمعادلات:</b> في الدورة الأخيرة <span class='mono'>Q₁Q₀x = 1·1·1 = 1</span> ⇒ <span class='mono'>y=1</span> ✓، و<span class='mono'>Q₁⁺=1+1=1</span> و<span class='mono'>Q₀⁺=1·1=1</span> ⇒ الحالة التالية <span class='mono'>11</span> ✓. المعادلات والجدول متطابقان.", "تحقق مزدوج"),
                ("drill", {"title": "تدريب سريع — التتبّع الزمني", "items": [
                    ("أول انتقال من <span class='mono'>00</span> بـ <span class='mono'>1</span>؟", "<span class='mono'>10</span> والمخرج <span class='mono'>0</span>"),
                    ("متى يظهر <span class='mono'>y=1</span>؟", "عند <span class='mono'>11</span> و<span class='mono'>x=1</span>"),
                    ("من <span class='mono'>11</span> بـ <span class='mono'>0</span>؟", "<span class='mono'>10</span> يخرج <span class='mono'>0</span>"),
                    ("كم حالة مختلفة تظهر في التتبّع؟", "ثلاث: <span class='mono'>00,10,11</span>")]}),
            ],
            "traps": [
                "إسناد المخرج <span class='mono'>1</span> إلى الدورة التي وصلت فيها إلى الحالة <span class='mono'>11</span> بدل الدورة التي كانت فيها مع <span class='mono'>x=1</span>.",
                "اعتبار أن الحالة <span class='mono'>01</span> تظهر في كل تتبّع — قد لا تُزار إطلاقاً.",
                "نسيان التحقق من المعادلات بعد قراءة الجدول.",
            ],
            "memory": [
                "الترتيب: حالة حالية + مدخل ⇒ مخرج، ثم حالة تالية عند الحافة.",
                "المخرج <span class='mono'>1</span> = <span class='mono'>Q₁Q₀x</span>.",
                "التحقق بالمعادلات يكشف أخطاء قراءة الجدول.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "آلة حالة تستخدم <span class='mono'>3</span> بتات للحالة. كم حالة مختلفة يمكن أن تكون عليها؟",
         "options": ["3", "6", "8", "16"], "answer": 2,
         "sol": "عدد الحالات = <span class='mono'>2ᵏ</span> حيث <span class='mono'>k</span> عدد بتات الحالة. بـ <span class='mono'>k=3</span> نحصل على <span class='mono'>2³=8</span> حالات مختلفة، لأن كل تركيبة من البتات الثلاثة تمثل حالة."},
        {"cat": "MCQ", "q": "في آلة <span class='en'>Moore</span> يعتمد المخرج على:",
         "options": ["المدخل فقط", "الحالة الحالية فقط", "الحالة والمدخل معاً", "الحالة التالية فقط"], "answer": 1,
         "sol": "آلة <span class='en'>Moore</span> تجعل المخرج دالة في الحالة الحالية وحدها <span class='mono'>y=f(state)</span>، لذا يكون عمودا المخرج لمختلف قيم المدخل متساويين داخل كل صف. أما اعتماد المخرج على المدخل <span class='en'>(dependence on the input)</span> فهو ما يميز آلة <span class='en'>Mealy</span>."},
        {"cat": "MCQ", "q": "التسمية <span class='mono'>1/0</span> على سهم في مخطط الحالات تعني:",
         "options": ["المخرج 1 والمدخل 0", "المدخل 1 والحالة 0", "المدخل 1 والمخرج 0", "الحالة 1 والمخرج 0"], "answer": 2,
         "sol": "التسمية تكتب <span class='mono'>x/y</span>: البت قبل الشرطة هو المدخل، والبت بعدها هو المخرج. إذاً <span class='mono'>1/0</span> يعني أن السهم يُؤخذ عند <span class='mono'>x=1</span> وينتج <span class='mono'>y=0</span>."},
        {"cat": "MCQ", "q": "أي كتلة في آلة الحالات تحفظ قيمة الحالة بين النبضات؟",
         "options": ["<span class='en'>Next-state logic</span>", "<span class='en'>Output logic</span>", "<span class='en'>State register</span>", "<span class='en'>Clock generator</span>"], "answer": 2,
         "sol": "سجل الحالة <span class='en'>(state register)</span> هو العنصر التخزيني؛ يستقبل الحالة التالية من المنطق التركيبي ويكتبها عند الحافة الصاعدة ويحفظها حتى الحافة التالية."},

        {"cat": "TF", "q": "في آلة <span class='en'>Mealy</span> يعتمد المخرج على الحالة الحالية والمدخل الحالي معاً.",
         "answer": True,
         "sol": "صح. التعريف: <span class='mono'>y=f(state,x)</span>. ويظهر ذلك في الجدول المعطى حين يعطي الصف <span class='mono'>11</span> مخرجاً <span class='mono'>0</span> مع <span class='mono'>x=0</span> ومخرجاً <span class='mono'>1</span> مع <span class='mono'>x=1</span>."},
        {"cat": "TF", "q": "لكل حالة في مخطط هذا المثال سهمان خارجان: أحدهما للمدخل <span class='mono'>0</span> والآخر للمدخل <span class='mono'>1</span>.",
         "answer": True,
         "sol": "صح. بما أن المدخل <span class='mono'>x</span> بت واحد، فهناك قيمتان ممكنتان فقط، ويجب تحديد وجهة الآلة لكل منهما. قد يخرج سهمان إلى الحالة نفسها كما في <span class='mono'>s₁</span> حيث كلا المدخلين يذهبان إلى <span class='mono'>s₂</span>."},
        {"cat": "TF", "q": "الحالة التالية تُحسب من الحالة الحالية والمدخلات، وتُكتب في السجل عند الحافة الصاعدة.",
         "answer": True,
         "sol": "صح. منطق الحالة التالية دالة في <span class='mono'>state</span> و<span class='mono'>x</span>، وناتجه يصل إلى مدخل السجل. السجل لا يحدّث محتواه إلا عند الحافة الصاعدة للساعة."},
        {"cat": "TF", "q": "عمود «المخرج» في جدول الحالات يصف القيمة بعد الحافة الصاعدة القادمة.",
         "answer": False,
         "sol": "خطأ. المخرج في الجدول هو قيمة <span class='mono'>y</span> على حافة الدورة الحالية، أي محسوبة من الحالة الحالية والمدخل. أما الحالة بعد الحافة فهي في أعمدة «الحالة التالية»."},

        {"cat": "CALC", "q": "بالبدء من <span class='mono'>s₀=00</span> ودخول المدخلات <span class='mono'>1</span> ثم <span class='mono'>0</span> ثم <span class='mono'>1</span>، ما الحالة النهائية؟",
         "answers": ["10", "s2", "s₂"], "ph": "الكود أو الاسم",
         "sol": "الخطوة 1: من <span class='mono'>00</span> مع <span class='mono'>x=1</span> ⇒ <span class='mono'>10</span>. الخطوة 2: من <span class='mono'>10</span> مع <span class='mono'>x=0</span> ⇒ <span class='mono'>00</span>. الخطوة 3: من <span class='mono'>00</span> مع <span class='mono'>x=1</span> ⇒ <span class='mono'>10</span>. النهائي <span class='mono'>s₂=10</span>."},
        {"cat": "CALC", "q": "لنفس التتابع <span class='mono'>1,0,1</span> اكتب سلسلة المخرجات <span class='mono'>y</span> لكل دورة.",
         "answers": ["000", "0,0,0", "0 0 0"], "ph": "مثال: 010",
         "sol": "الصفوف المستخدمة: <span class='mono'>00,x=1⇒y=0</span>؛ <span class='mono'>10,x=0⇒y=0</span>؛ <span class='mono'>00,x=1⇒y=0</span>. المخرج <span class='mono'>1</span> يظهر فقط عند <span class='mono'>11,x=1</span> ولم تزر هذه الحالة مع هذا المدخل ⇒ السلسلة <span class='mono'>000</span>."},
        {"cat": "CALC", "q": "آلة لديها <span class='mono'>3</span> قلاّبات حالة ومدخلان <span class='mono'>M=2</span>. كم حالة مختلفة، وكم صفاً في جدول انتقالها؟",
         "answers": ["8,8", "8 states,8 rows", "8 و 8"], "ph": "الحالات، الصفوف",
         "sol": "الخطوة 1: عدد الحالات <span class='mono'>2ᵏ=2³=8</span>. الخطوة 2: لكل حالة صف واحد في جدول الانتقال ⇒ عدد الصفوف <span class='mono'>8</span> أيضاً. الخطوة 3: مع مدخلين توجد <span class='mono'>2²=4</span> تركيبات <span class='mono'>x₁x₀</span> تُقابل بأعمدة داخل كل صف، فيكون عدد خلايا الانتقال <span class='mono'>8×4=32</span>. المطلوب: <span class='mono'>8 states</span> و<span class='mono'>8 rows</span>."},
        {"cat": "CALC", "q": "احسب قيمة <span class='mono'>y</span> و<span class='mono'>Q₁⁺Q₀⁺</span> إذا كانت الحالة <span class='mono'>11</span> والمدخل <span class='mono'>x=1</span>.",
         "answers": ["y=1,Q+=11", "1,11", "y=1 ; Q1Q0+=11"], "ph": "y ثم الحالة التالية",
         "sol": "من الجدول مباشرة: الصف <span class='mono'>11</span> عمود <span class='mono'>x=1</span> يعطي الحالة التالية <span class='mono'>11</span> والمخرج <span class='mono'>1</span>. بالمعادلات: <span class='mono'>y=1·1·1=1</span>، <span class='mono'>Q₁⁺=1+1=1</span>، <span class='mono'>Q₀⁺=1·1=1</span> ⇒ <span class='mono'>Q⁺=11</span> ✓."},

        {"cat": "ANALYSIS", "q": "تتبّع الآلة مع المدخلات <span class='mono'>1,1,0</span> بدءاً من <span class='mono'>s₀</span>. حدد الحالة النهائية وسلسلة المخرجات.",
         "fields": [
             {"label": "<span class='en'>Final state</span>", "answers": ["10", "s2", "s₂"], "ph": "الكود أو الاسم"},
             {"label": "<span class='en'>Output string</span>", "answers": ["000", "0,0,0"], "ph": "مثال: 010"},
         ],
         "sol": "الخطوة 1: <span class='mono'>s₀ --1/0--> s₂</span>. الخطوة 2: <span class='mono'>s₂ --1/0--> s₃</span>. الخطوة 3: <span class='mono'>s₃ --0/0--> s₂</span>. الحالة النهائية <span class='mono'>s₂=10</span>، والمخرجات <span class='mono'>0,0,0</span>."},
        {"cat": "ANALYSIS", "q": "صنّف الآلة المعطاة واذكر الدليل من الجدول.",
         "fields": [
             {"label": "<span class='en'>Type</span>", "answers": ["mealy", "Mealy"], "ph": "<span class='en'>Moore</span> أو <span class='en'>Mealy</span>"},
             {"label": "<span class='en'>Evidence</span>", "answers": ["y depends on x", "11,x=1 gives y=1", "المخرج يعتمد على المدخل"], "ph": "الدليل"},
         ],
         "sol": "الآلة <span class='en'>Mealy</span> لأن المخرج يعتمد على المدخل إضافة إلى الحالة. الدليل: في الصف <span class='mono'>11</span> نجد <span class='mono'>x=0⇒y=0</span> و<span class='mono'>x=1⇒y=1</span>. في آلة <span class='en'>Moore</span> كان ينبغي أن يتساوى العمودان في كل صف."},
        {"cat": "ANALYSIS", "q": "من الحالة <span class='mono'>s₃</span> جاء سهم موسوم <span class='mono'>0/0</span>. أين الوجهة وما قيمة المخرج؟",
         "fields": [
             {"label": "<span class='en'>Destination</span>", "answers": ["s2", "10", "s₂"], "ph": "الوجهة"},
             {"label": "<span class='en'>Output</span>", "answers": ["0"], "ph": "0 أو 1"},
         ],
         "sol": "نقرأ الصف <span class='mono'>s₃=11</span> عمود <span class='mono'>x=0</span>: الحالة التالية <span class='mono'>10</span> أي <span class='mono'>s₂</span>، والمخرج <span class='mono'>0</span>. التسمية على السهم تعني مدخلاً <span class='mono'>0</span> ومخرجاً <span class='mono'>0</span>."},

        {"cat": "DESIGN", "q": "اكتب معادلات الحالة التالية ومعادلة المخرج للآلة المعطاة باستخدام <span class='mono'>Q₁Q₀</span> و<span class='mono'>x</span>.",
         "answers": ["Q1+=x+Q0,Q0+=Q1x,y=Q1Q0x", "Q1+=x+Q0, Q0+=Q1x, y=Q1Q0x", "Q1+=x+Q0 ; Q0+=Q1x ; y=Q1Q0x"], "ph": "ثلاث معادلات",
         "sol": "نرسم خريطة كارنو لكل من <span class='mono'>Q₁⁺</span> و<span class='mono'>Q₀⁺</span> و<span class='mono'>y</span> من الجدول. الناتج: <span class='mono'>Q₁⁺=x+Q₀</span> (لأن <span class='mono'>x=1</span> أو <span class='mono'>Q₀=1</span> — الحالتان <span class='mono'>01</span> و<span class='mono'>11</span> — تجعل البت 1؛ أما <span class='mono'>10</span> مع <span class='mono'>x=0</span> فتعطي <span class='mono'>00</span>)، و<span class='mono'>Q₀⁺=Q₁x</span> (فقط عند الحالتين <span class='mono'>10,11</span> مع <span class='mono'>x=1</span>)، و<span class='mono'>y=Q₁Q₀x</span> (فقط عند <span class='mono'>11</span> مع <span class='mono'>x=1</span>)."},
        {"cat": "DESIGN", "q": "اكتب خطوات تصميم آلة حالة من مواصفة مكتوبة بترتيبها الصحيح.",
         "answers": ["تحديد المدخلات والمخرجات،رسم مخطط الحالات،كتابة الجداول،كتابة المعادلات،رسم الدائرة", "inputs/outputs,diagram,tables,equations,circuit"], "ph": "أربع خطوات",
         "sol": "الترتيب: (1) تحديد المدخلات والمخرجات؛ (2) رسم مخطط انتقال الحالات؛ (3) كتابة جدول الانتقال وجدول المخرج لـ <span class='en'>Moore</span> أو الجدول المشترك لـ <span class='en'>Mealy</span>؛ (4) كتابة المعادلات <span class='en'>Boolean</span> للحالة التالية والمخرج ثم رسم الدائرة. أي قفز للخطوة 4 قبل الجدول يسبب أخطاء."},
        {"cat": "DESIGN", "q": "صمّم قسم المخرج في آلة <span class='en'>Mealy</span> لدائرة تُخرج <span class='mono'>1</span> فقط عند الحالة <span class='mono'>11</span> والمدخل <span class='mono'>1</span>، واكتب المعادلة.",
         "answers": ["y=Q1Q0x", "AND of Q1,Q0,x", "y=Q1&Q0&x"], "ph": "المعادلة",
         "sol": "بما أن المخرج يعتمد على ثلاثة متغيرات نستخدم بوابة <span class='en'>AND</span> ثلاثية المداخل: <span class='mono'>y=Q₁·Q₀·x</span>. التحقق: عند <span class='mono'>11</span> و<span class='mono'>x=1</span> ⇒ <span class='mono'>1·1·1=1</span>؛ في أي حالة أخرى أو مع <span class='mono'>x=0</span> يظهر صفر ✓."},

        {"cat": "TRAP", "q": "طالب قرأ السهم <span class='mono'>1/0</span> فقال: «المخرج 1 والمدخل 0». ما الخطأ؟",
         "answers": ["المدخل 1 والمخرج 0", "x=1,y=0"], "ph": "التصحيح",
         "sol": "الخطأ في ترتيب التسمية. تكتب التسمية على شكل <span class='mono'>x/y</span>، أي أن الرقم الأول هو المدخل والثاني هو المخرج. الصحيح: المدخل <span class='mono'>x=1</span> والمخرج <span class='mono'>y=0</span>، والسهم يُؤخذ من الحالة الحالية عند <span class='mono'>x=1</span>."},
        {"cat": "TRAP", "q": "طالب قال: «الآلة التي تستخدم قلاّبين لها حالتان». صحّح له.",
         "answers": ["4 states", "4", "أربع حالات لأن 2^2=4"], "ph": "العدد الصحيح",
         "sol": "الصحيح أربع حالات. كل قلاّب يخزّن بتاً واحداً، فبقلاّبين يصبح <span class='mono'>k=2</span> وعدد الحالات المميزة <span class='mono'>2ᵏ=2²=4</span>، وهي <span class='mono'>00,01,10,11</span>. خطؤه جاء من اعتبار عدد الحالات مساوياً عدد القلاّبات."},
    ],
    "final": {
        "blocks": [
            ("table", {"head": [" العنصر", "الحكم السريع", "النتيجة في مثالنا"], "rows": [
                ["عدد الحالات", "<span class='mono'>2ᵏ</span>", "<span class='mono'>k=2 ⇒ 4</span>"],
                ["الحالة الحالية", "قبل الحافة", "<span class='mono'>Q₁Q₀</span> المخزّن"],
                ["الحالة التالية", "بعد الحافة", "من الجدول/المعادلات"],
                ["نوع الآلة", "<span class='mono'>y=f(state)</span> أو <span class='mono'>f(state,x)</span>", "<span class='en'>Mealy</span>"],
                ["المعادلات", "من الجدول", "<span class='mono'>Q₁⁺=x+Q₀ · Q₀⁺=Q₁x · y=Q₁Q₀x</span>"],
            ], "cls": "compact", "widths": ["24%", "36%", "40%"]}),
            ("note", "green", "<b>جدول الحالات كاملاً للحفظ:</b> <span class='mono'>00→00/10 (0,0)</span> · <span class='mono'>01→10/10 (0,0)</span> · <span class='mono'>10→00/11 (0,0)</span> · <span class='mono'>11→10/11 (0,1)</span>، حيث بين قوسين المخرجان عند <span class='mono'>x=0</span> و<span class='mono'>x=1</span>.", "الجدول في سطرين"),
            ("note", "amber", "<b>قاعدة زمنية لا تُنسى:</b> المخرج يُقرأ من الحالة الحالية والمدخل <b>قبل</b> الحافة، ثم تُكتب الحالة التالية <b>عند</b> الحافة وتصبح حالية في الدورة التالية. لذلك يظهر <span class='mono'>y=1</span> في الدورة التي تكون فيها الحالة <span class='mono'>11</span> والمدخل <span class='mono'>1</span>.", "التوقيت"),
            ("note", "red", "<b>الأخطاء الخمسة:</b><ol class='clean'><li>قراءة <span class='mono'>x/y</span> بالمقلوب.</li><li>نسب المخرج للحالة التالية.</li><li>ظن أن <span class='mono'>k</span> هو عدد الحالات.</li><li>تسمية الآلة <span class='en'>Moore</span> رغم اختلاف عمودي المخرج.</li><li>رسم الدائرة قبل كتابة المعادلات.</li></ol>", "أخطر الأخطاء"),
            ("note", "sky", "<b>طريقة التحقق:</b> بعد اشتقاق المعادلات عوّض بالصف <span class='mono'>11,x=1</span>؛ إن أعطت <span class='mono'>y=1</span> و<span class='mono'>Q⁺=11</span> فهي مطابقة للجدول، وإن اختلفت فراجع الخريطة.", "التحقق الأخير"),
        ]
    },
    "lab": {
        "title": "🧪 معمل آلة الحالات — <span class='en'>FSM Stepper</span>",
        "note": "أدخل سلسلة مدخلات ثنائية واختر الحالة الابتدائية، ثم شغّل لترى في كل دورة: الحالة الحالية، المدخل، الحالة التالية، والمخرج. الآلة هي الجدول المعطى في المحاضرة.",
        "controls": """<div class="lab-field"><label>Input bit string / تتابع المدخلات</label><input id="fx" value="11011"></div>
<div class="lab-field"><label>Initial state / الحالة الابتدائية</label><select id="fs"><option value="00">s0 = 00</option><option value="01">s1 = 01</option><option value="10">s2 = 10</option><option value="11">s3 = 11</option></select></div>
<div class="lab-field"><label>Mode / العرض</label><select id="fm"><option value="all">Step-by-step table</option><option value="states">State sequence only</option><option value="outs">Output sequence only</option></select></div>
<div class="lab-field"><label>Reset / إعادة</label><select id="fr"><option value="0">No reset pulse</option><option value="1">Start from s0 after reset</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, x=D.getElementById('fx'), st=D.getElementById('fs'),
        mode=D.getElementById('fm'), rst=D.getElementById('fr'), out=D.getElementById('labOut');
  const T={
    '00':{0:['00',0],1:['10',0]},
    '01':{0:['10',0],1:['10',0]},
    '10':{0:['00',0],1:['11',0]},
    '11':{0:['10',0],1:['11',1]}
  };
  function run(){
    let s = rst.value==='1' ? '00' : st.value;
    const bits=(x.value||'').replace(/[^01]/g,'').split('');
    const rows=['step | present | x | next | y','-----+---------+---+------+---'];
    const states=[s], outs=[];
    bits.forEach((ch,i)=>{
      const b=+ch, r=T[s][b];
      rows.push('  '+String(i+1).padStart(2)+'  |   '+s+'   | '+b+' |  '+r[0]+'  | '+r[1]);
      outs.push(r[1]); s=r[0]; states.push(s);
    });
    let txt='';
    if(mode.value==='states') txt='STATE SEQUENCE: '+states.join(' → ');
    else if(mode.value==='outs') txt='OUTPUT SEQUENCE: '+outs.join(' ');
    else txt=rows.join('\n')+'\n\nSTATE SEQUENCE: '+states.join(' → ')+'\nOUTPUT SEQUENCE: '+outs.join(' ');
    txt+='\n\nTable used: 00→00/10 (0,0) · 01→10/10 (0,0) · 10→00/11 (0,0) · 11→10/11 (0,1)';
    out.textContent=txt;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{x.value='11011';st.value='00';mode.value='all';rst.value='0';out.textContent='—';});
  run();
})();
""",
}
