# -*- coding: utf-8 -*-
"""Lecture 13 — Microarchitecture, MIPS Datapath, Unicycle/Multicycle/Pipeline & Performance (slides 3–11)."""

LECTURE = {
    "num": 13,
    "title_ar": "المعمارية الدقيقة وتحليل الأداء",
    "title_en": "Microarchitecture, MIPS Datapath & Performance Analysis",
    "slides": 12,
    "topics": ["Microarchitecture", "Architecture vs Implementation", "Datapath", "Control Unit", "Single-Cycle", "Multicycle", "Pipelining", "CPI", "Critical Path", "Bottlenecks"],
    "objectives": [
        "تعريف المعمارية الدقيقة <span class='en'>(microarchitecture)</span> كترتيب محدد للسجلات والوحدات الحسابية وآلات الحالات والذاكرة.",
        "التفريق بين بنية التعليمات <span class='en'>(architecture)</span> والتنفيذ الداخلي، مع أمثلة <span class='en'>x86 / Core i7 / 80486</span>.",
        "وصف مسار البيانات وعحدة التحكم في معالج <span class='en'>MIPS</span> ذو الـ 32 بت وإشارات التحكم الصادرة.",
        "مقارنة التصاميم الأحادية الدورة والمتعددة الدورات والأنابيبية من حيث زمن الدورة وعدد التعليمات المنفذة.",
        "حساب زمن التنفيذ من <span class='mono'>IC × CPI × Tc</span> وتحديد المسار الحرج والاختناقات الأخرى.",
    ],
    "pages": [
        {
            "title_ar": "ما المعمارية الدقيقة؟",
            "title_en": "Microarchitecture — The Hardware Realization — slides 3",
            "blocks": [
                ("p", "المعمارية الدقيقة <span class='en'>(microarchitecture)</span> هي <b>الترتيب المحدد</b> للسجلات والوحدات الحسابية <span class='en'>(ALUs)</span> وآلات الحالات <span class='en'>(FSMs)</span> والذاكرة وغيرها من اللبنات المنطقية اللازمة لتنفيذ التعليمة التي تعرّفها البنية <span class='en'>(architecture)</span>. هي مطلوبة لبناء المعالج، وهي <b>الرابط بين هندسة العتاد وهندسة البرمجيات</b>."),
                ("svg", """<svg viewBox="0 0 660 172" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="m13a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="28" y="30" width="604" height="40" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="330" y="48" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">ARCHITECTURE — what instructions the programmer sees</text>
<text x="330" y="63" fill="#475569" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">instruction set, registers, memory model</text>
<line x1="330" y1="72" x2="330" y2="94" stroke="#0B2545" stroke-width="1.6" marker-end="url(#m13a)"/>
<rect x="28" y="98" width="604" height="42" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="330" y="116" fill="#14532D" font-size="11" font-weight="700" text-anchor="middle">MICROARCHITECTURE — how the hardware executes them</text>
<text x="330" y="132" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">registers · ALU · FSMs · memories · multiplexers · buses</text>
<text x="330" y="164" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">the link between hardware engineering and software engineering</text>
</svg>""", "من البنية إلى التنفيذ العتادي"),
                ("cols", [
                    [("note", "sky", "<b>لماذا نحتاجها؟</b><ul class='clean'><li>البنية تحدد <b>ماذا</b> يفعله المعالج.</li><li>المعمارية الدقيقة تحدد <b>كيف</b> يفعله.</li><li>بدونها لا يمكن بناء معالج فعلي.</li></ul>", "السبب")],
                    [("note", "green", "<b>اللبنات الأساسية:</b><ul class='clean'><li>سجلات <span class='en'>registers</span>.</li><li>وحدات <span class='en'>ALU</span> ومضاعفات.</li><li>آلات حالات <span class='en'>FSMs</span> وذاكرة.</li></ul>", "المكونات")],
                ], "1fr 1fr"),
                ("table", {"head": [" اللبنة", "الاسم الإنجليزي", "وظيفتها في التنفيذ"], "rows": [
                    ["السجلات", "<span class='en'>Registers</span>", "تخزين المعطيات والتعليمات مؤقتاً"],
                    ["الوحدة الحسابية", "<span class='en'>ALU</span>", "إجراء العمليات الحسابية والمنطقية"],
                    ["آلة الحالات", "<span class='en'>FSM</span>", "توليد تتابع إشارات التحكم"],
                    ["الذاكرة", "<span class='en'>Memory</span>", "حفظ التعليمات والبيانات"],
                    ["المضاعف", "<span class='en'>Multiplexer</span>", "اختيار مصدر البيانات"],
                ], "cls": "compact", "widths": ["24%", "30%", "46%"]}),
                ("example", {"title": "مثال — صنّف العبارات التالية", "en": "Architecture or microarchitecture?", "steps": [
                    "العبارة الأولى: «المعالج يدعم تعليمة <span class='en'>ADD</span> ذات ثلاثة معاملات» ⇒ هذه <b>بنية</b> لأنها تصف ما يراه المبرمج.",
                    "العبارة الثانية: «التعليمة تُنفَّذ عبر خمس مراحل بسجلات وسيطة» ⇒ هذه <b>معمارية دقيقة</b> لأنها تصف التنفيذ الداخلي.",
                    "العبارة الثالثة: «السجلات 32 بت وعددها 32 سجلاً» ⇒ هذه <b>بنية</b> <span class='en'>(part of the ISA)</span>.",
                    "العبارة الرابعة: «يوجد مضاعف أمام مدخل <span class='en'>ALU</span> تتحكم به إشارة <span class='mono'>RegDst</span>» ⇒ <b>معمارية دقيقة</b>.",
                ], "answer": "البنية: العبارتان 1 و3 · المعمارية الدقيقة: العبارتان 2 و4"}),
                ("drill", {"title": "تدريب سريع — التعريف", "items": [
                    ("ما التي تُبنى منها المعالجات؟", "المعمارية الدقيقة"),
                    ("هل <span class='en'>ALU</span> جزء من البنية؟", "من المعمارية الدقيقة"),
                    ("ما الرابط بين العتاد والبرمجيات؟", "المعمارية الدقيقة"),
                    ("اذكر لبنة أساسية؟", "سجلات أو <span class='en'>ALU</span> أو <span class='en'>FSM</span>")]}),
            ],
            "traps": [
                "اعتبار مجموعة التعليمات جزءاً من المعمارية الدقيقة.",
                "ظن أن لكل بنية معمارية دقيقة واحدة فقط.",
                "نسيان أن آلات الحالات تُستخدم داخل وحدة التحكم",
            ],
            "memory": [
                "Architecture = what · Microarchitecture = how.",
                "المعمارية الدقيقة = ترتيب السجلات و<span class='en'>ALU</span> و<span class='en'>FSM</span> والذاكرة.",
                "هي الرابط بين هندسة العتاد والبرمجيات.",
            ],
        },
        {
            "title_ar": "بنية واحدة ومعماريات دقيقة متعددة",
            "title_en": "One Architecture, Many Microarchitectures — slides 4",
            "blocks": [
                ("p", "لبنية معينة مثل <span class='en'>MIPS</span> أو <span class='en'>x86</span> يمكن أن تكون <b>معماريات دقيقة متعددة</b> تختلف في الأداء والتكلفة والتعقيد، لكنها جميعاً تشغّل <b>نفس البرامج</b> لأنها تنفّذ نفس مجموعة التعليمات. الشائع أن معالجات <span class='en'>Intel Core i7</span> و<span class='en'>Intel 80486</span> تنفّذان بنية <span class='en'>x86</span> نفسها بتصميمين داخليين مختلفين جداً."),
                ("svg", """<svg viewBox="0 0 660 174" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="m13b" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="240" y="26" width="180" height="42" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="330" y="44" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">x86 ARCHITECTURE</text>
<text x="330" y="60" fill="#475569" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">same instruction set</text>
<line x1="300" y1="70" x2="150" y2="104" stroke="#0B2545" stroke-width="1.5" marker-end="url(#m13b)"/>
<line x1="330" y1="70" x2="330" y2="104" stroke="#0B2545" stroke-width="1.5" marker-end="url(#m13b)"/>
<line x1="360" y1="70" x2="510" y2="104" stroke="#0B2545" stroke-width="1.5" marker-end="url(#m13b)"/>
<rect x="40" y="108" width="220" height="44" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="150" y="126" fill="#14532D" font-size="10.5" font-weight="700" text-anchor="middle">Intel 80486</text>
<text x="150" y="142" fill="#475569" font-size="8.5" text-anchor="middle">simpler internal design</text>
<rect x="266" y="108" width="128" height="44" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="330" y="126" fill="#14532D" font-size="10.5" font-weight="700" text-anchor="middle">other x86</text>
<text x="330" y="142" fill="#475569" font-size="8.5" text-anchor="middle">different trade-offs</text>
<rect x="400" y="108" width="220" height="44" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="510" y="126" fill="#5B21B6" font-size="10.5" font-weight="700" text-anchor="middle">Intel Core i7</text>
<text x="510" y="142" fill="#475569" font-size="8.5" text-anchor="middle">deep pipeline · high performance</text>
<text x="330" y="168" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">Same program binary → three different internal implementations</text>
</svg>""", "نفس البنية، تصاميم داخلية مختلفة"),
                ("table", {"head": [" المعيار", "Core i7", "80486"], "rows": [
                    ["البنية", "<span class='en'>x86</span>", "<span class='en'>x86</span>"],
                    ["التعقيد الداخلي", "عالٍ جداً", "بسيط نسبياً"],
                    ["الأداء", "مرتفع", "متواضع"],
                    ["التكلفة والقدرة", "أعلى", "أقل"],
                    ["تشغيل نفس البرنامج", "نعم", "نعم"],
                ], "cls": "compact", "widths": ["30%", "35%", "35%"]}),
                ("example", {"title": "مثال — تتبّع برنامج واحد على معالجين", "en": "Same program, two implementations", "steps": [
                    "البرنامج: <span class='mono'>ADD R1,R2,R3</span> ثم <span class='mono'>STORE R1,0(R4)</span>. كلاهما تعليمتان من بنية <span class='en'>x86</span> (بصيغة مبسطة).",
                    "على <span class='en'>80486</span>: التعليمة الأولى تنفّذ في دورات قليلة بسيطة، والثانية تحتاج عدة دورات للوصول للذاكرة.",
                    "على <span class='en'>Core i7</span>: نفس التعليمتين تُقسَّمان إلى مراحل أنبوب وتُنفَّذان بالتوازي مع تعليمات أخرى.",
                    "النتيجة الوظيفية متطابقة: المخزَّن في <span class='mono'>R1</span> عند <span class='mono'>0(R4)</span> هو نفسه؛ الذي اختلف هو زمن التنفيذ والتكلفة.",
                ], "answer": "نفس البرنامج ⇒ نفس النتيجة · معماريّات مختلفة في الزمن والتكلفة والتعقيد"}),
                ("note", "amber", "<b>قاعدة اختبارية:</b> إذا سُئلت «هل يلزم تغيير البرنامج عند تغيير المعالج من <span class='en'>80486</span> إلى <span class='en'>Core i7</span>؟» فالجواب لا، لأن البنية واحدة؛ الذي يتغيّر هو زمن التنفيذ فقط.", "نفس البرنامج"),
                ("drill", {"title": "تدريب سريع — بنية وتنفيذ", "items": [
                    ("أي بنية ينفّذها <span class='en'>Core i7</span>؟", "<span class='en'>x86</span>"),
                    ("هل <span class='en'>80486</span> ينفّذ نفس البنية؟", "نعم"),
                    ("ما الذي يختلف بينهما؟", "المعمارية الدقيقة: الأداء والتكلفة والتعقيد"),
                    ("هل يتغيّر البرنامج؟", "لا")]}),
            ],
            "traps": [
                "اعتبار أن اختلاف المعالج يعني اختلاف بنية التعليمات بالضرورة.",
                "ظن أن <span class='en'>Core i7</span> و<span class='en'>80486</span> ينفّذان برامج مختلفة.",
                "نسيان أن المعمارية الدقيقة تتيح تبديلات متعددة دون تغيير البرمجيات.",
            ],
            "memory": [
                "<span class='en'>x86</span> ← <span class='en'>80486</span> و<span class='en'>Core i7</span> معاً.",
                "نفس البرنامج + معماريّات مختلفة = نفس النتيجة بأزمنة مختلفة.",
                "المقايضات: <span class='en'>performance · cost · complexity</span>.",
            ],
        },
        {
            "title_ar": "تصميم المعالج: مسار البيانات ووحدة التحكم",
            "title_en": "Microarchitecture Design Process — Datapath & Control — slides 5",
            "blocks": [
                ("p", "تتكوّن المعمارية الدقيقة من جزأين متفاعلين. <b>مسار البيانات</b> <span class='en'>(datapath)</span> يحتوي على الذاكرة والسجلات و<span class='en'>ALU</span> والمضاعفات. <b>وحدة التحكم</b> <span class='en'>(control unit)</span> تستقبل التعليمة الحالية من مسار البيانات وتخبره كيف ينفّذها، مُنتجة إشارات اختيار المضاعف <span class='mono'>mux select</span> وتمكين السجل <span class='mono'>register enable</span> وكتابة الذاكرة <span class='mono'>memory write</span>."),
                ("svg", """<svg viewBox="0 0 660 188" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="m13c" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="20" y="36" width="360" height="126" rx="8" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<text x="200" y="56" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">DATAPATH</text>
<rect x="40" y="70" width="96" height="34" rx="5" fill="#fff" stroke="#94A3B8"/><text x="88" y="92" fill="#334155" font-size="9" text-anchor="middle">INSTRUCTION MEM</text>
<rect x="154" y="70" width="96" height="34" rx="5" fill="#fff" stroke="#94A3B8"/><text x="202" y="92" fill="#334155" font-size="9" text-anchor="middle">REGISTER FILE</text>
<rect x="268" y="70" width="92" height="34" rx="5" fill="#fff" stroke="#94A3B8"/><text x="314" y="92" fill="#334155" font-size="9" text-anchor="middle">ALU</text>
<rect x="154" y="118" width="96" height="30" rx="5" fill="#fff" stroke="#94A3B8"/><text x="202" y="138" fill="#334155" font-size="9" text-anchor="middle">DATA MEMORY</text>
<rect x="278" y="118" width="82" height="30" rx="5" fill="#fff" stroke="#94A3B8"/><text x="319" y="138" fill="#334155" font-size="9" text-anchor="middle">MUX</text>
<rect x="414" y="36" width="226" height="126" rx="8" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.5"/>
<text x="527" y="56" fill="#5B21B6" font-size="11" font-weight="700" text-anchor="middle">CONTROL UNIT (FSM)</text>
<rect x="438" y="72" width="178" height="34" rx="5" fill="#fff" stroke="#94A3B8"/><text x="527" y="94" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">decode instruction</text>
<rect x="438" y="118" width="178" height="30" rx="5" fill="#fff" stroke="#94A3B8"/><text x="527" y="138" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">control signal outputs</text>
<line x1="382" y1="86" x2="412" y2="86" stroke="#0B2545" stroke-width="1.5" marker-end="url(#m13c)"/>
<line x1="412" y1="132" x2="382" y2="132" stroke="#DC2626" stroke-width="1.5" marker-end="url(#m13c)"/>
<text x="398" y="78" fill="#475569" font-size="8">instruction</text>
<text x="398" y="152" fill="#DC2626" font-size="8">signals</text>
<text x="330" y="182" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">MIPS is 32-bit → use a 32-bit datapath for registers, ALU and buses</text>
</svg>""", "تفاعل المسار البياناتي مع وحدة التحكم"),
                ("table", {"head": [" إشارة التحكم", "Control signal", "التأثير على مسار البيانات"], "rows": [
                    ["<span class='mono'>mux select</span>", "اختيار المضاعف", "يقرر أي مصدر بيانات يدخل الوحدة"],
                    ["<span class='mono'>register enable</span>", "تمكين السجل", "يسمح أو يمنع الكتابة في السجل"],
                    ["<span class='mono'>memory write</span>", "كتابة الذاكرة", "يسمح بكتابة نتيجة في الذاكرة"],
                    ["<span class='mono'>ALU control</span>", "تحكم <span class='en'>ALU</span>", "يحدد نوع العملية (جمع/طرح/...)"],
                ], "cls": "compact", "widths": ["32%", "26%", "42%"]}),
                ("example", {"title": "مثال — إشارات تحكم لتعليمة جمع", "en": "ADD control signals", "steps": [
                    "وحدة التحكم تفكّ التعليمة <span class='mono'>ADD</span> ⇒ تعرف أنها تحتاج <span class='en'>ALU</span> ولا تحتاج الذاكرة.",
                    "تضبط <span class='mono'>mux select</span> على مصدر السجلات بدل القيمة الفورية.",
                    "تجعل <span class='mono'>register enable=1</span> حتى تُكتب النتيجة في سجل الهدف.",
                    "تبقي <span class='mono'>memory write=0</span> لأن التعليمة لا تكتب في الذاكرة، وتضبط <span class='mono'>ALU control=ADD</span>.",
                ], "answer": "<span class='mono'>mux=reg · reg enable=1 · mem write=0 · ALU=ADD</span>"}),
                ("note", "green", "<b>القاعدة:</b> «من يأمر وماذا ينفّذ؟» وحدة التحكم تأمر، ومسار البيانات ينفّذ. أي بيانات أو عناوين تنتقل داخل المسار البياناتي، وأي إشارات تحكم تنتقل من الوحدة إلى المسار.", "من يأمر؟"),
                ("drill", {"title": "تدريب سريع — المسار والتحكم", "items": [
                    ("ماذا يحتوي المسار البياناتي؟", "سجلات و<span class='en'>ALU</span> ومضاعفات وذاكرة"),
                    ("من يولّد <span class='mono'>mem write</span>؟", "وحدة التحكم"),
                    ("ماذا يفعل <span class='mono'>reg enable</span>؟", "يسمح بكتابة السجل"),
                    ("لماذا 32 بت؟", "لأن معمارية <span class='en'>MIPS</span> 32 بت")]}),
            ],
            "traps": [
                "اعتبار وحدة التحكم جزءاً من مسار البيانات.",
                "نسيان أن إشارات التحكم تخرج من وحدة التحكم ولا تُخزَّن كبيانات.",
                "استخدام مسار 16 بت لمعمارية <span class='en'>MIPS</span> 32 بت.",
            ],
            "memory": [
                "Microarchitecture = datapath + control unit.",
                "Datapath: memories · registers · ALUs · muxes.",
                "Control: mux select · register enable · memory write.",
            ],
        },
        {
            "title_ar": "مسار بيانات <span class='en'>MIPS</span> ذو الـ 32 بت",
            "title_en": "32-bit MIPS Datapath & Control Unit — slides 5 (detail)",
            "blocks": [
                ("p", "بما أن <span class='en'>MIPS</span> بنية <b>32 بت</b>، فتكون كل السجلات والنواقل و<span class='en'>ALU</span> بعرض 32 بت. يمرّ التدفق من عدّاد البرنامج <span class='en'>PC</span> إلى ذاكرة التعليمات، ثم إلى سجلات المعاملات، ثم <span class='en'>ALU</span>، ثم ذاكرة البيانات عند الحاجة، مع مضاعفات تختار المصدر. وحدة التحكم تراقب التعليمة وتولّد إشاراتها."),
                ("formula", "Instruction width = 32 bits &nbsp;·&nbsp; Data path width = 32 bits &nbsp;·&nbsp; PC + 4 → next instruction"),
                ("svg", """<svg viewBox="0 0 660 200" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="m13d" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="18" y="52" width="62" height="34" rx="5" fill="#EAF3FC" stroke="#1D4E89"/><text x="49" y="74" fill="#0B2545" font-size="10" text-anchor="middle">PC</text>
<rect x="104" y="52" width="86" height="34" rx="5" fill="#EAF3FC" stroke="#1D4E89"/><text x="147" y="74" fill="#0B2545" font-size="9" text-anchor="middle">INSTR MEM</text>
<rect x="214" y="46" width="86" height="46" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="257" y="66" fill="#5B21B6" font-size="9.5" text-anchor="middle">REG FILE</text><text x="257" y="82" fill="#475569" font-size="8" text-anchor="middle">32 × 32-bit</text>
<rect x="326" y="52" width="70" height="34" rx="5" fill="#E8F8EE" stroke="#19A93E"/><text x="361" y="74" fill="#14532D" font-size="10" text-anchor="middle">ALU</text>
<rect x="420" y="52" width="80" height="34" rx="5" fill="#EAF3FC" stroke="#1D4E89"/><text x="460" y="74" fill="#0B2545" font-size="9" text-anchor="middle">DATA MEM</text>
<rect x="526" y="52" width="62" height="34" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="557" y="74" fill="#5B21B6" font-size="9" text-anchor="middle">WB MUX</text>
<g stroke="#0B2545" stroke-width="1.5"><line x1="82" y1="69" x2="100" y2="69" marker-end="url(#m13d)"/><line x1="192" y1="69" x2="210" y2="69" marker-end="url(#m13d)"/><line x1="302" y1="69" x2="322" y2="69" marker-end="url(#m13d)"/><line x1="398" y1="69" x2="416" y2="69" marker-end="url(#m13d)"/><line x1="502" y1="69" x2="522" y2="69" marker-end="url(#m13d)"/></g>
<rect x="214" y="132" width="232" height="42" rx="6" fill="#FEF2F2" stroke="#DC2626"/>
<text x="330" y="150" fill="#991B1B" font-size="10.5" font-weight="700" text-anchor="middle">CONTROL UNIT</text>
<text x="330" y="166" fill="#475569" font-size="8.5" font-family="JetBrains Mono,monospace" text-anchor="middle">RegDst · ALUSrc · RegWrite · MemRead · MemWrite · Branch · ALUOp · MemtoReg</text>
<line x1="147" y1="88" x2="220" y2="132" stroke="#DC2626" stroke-width="1.4" marker-end="url(#m13d)"/>
<g stroke="#DC2626" stroke-width="1.3"><line x1="330" y1="132" x2="257" y2="94" marker-end="url(#m13d)"/><line x1="360" y1="132" x2="361" y2="88" marker-end="url(#m13d)"/><line x1="400" y1="132" x2="460" y2="88" marker-end="url(#m13d)"/><line x1="440" y1="132" x2="557" y2="88" marker-end="url(#m13d)"/></g>
<text x="330" y="192" fill="#138530" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">32-bit datapath: registers, ALU, buses and memories all carry 32-bit words</text>
</svg>""", "مسار <span class='en'>MIPS</span> الكامل وإشارات التحكم"),
                ("table", {"head": [" المرحلة", "الوحدة", "ما يحدث"], "rows": [
                    ["<span class='en'>IF</span>", "<span class='en'>PC</span> + ذاكرة التعليمات", "جلب التعليمة من الذاكرة"],
                    ["<span class='en'>ID</span>", "<span class='en'>Register file</span>", "قراءة المعاملات وفكّ التعليمة"],
                    ["<span class='en'>EX</span>", "<span class='en'>ALU</span>", "تنفيذ العملية أو حساب العنوان"],
                    ["<span class='en'>MEM</span>", "<span class='en'>Data memory</span>", "قراءة أو كتابة البيانات"],
                    ["<span class='en'>WB</span>", "<span class='en'>Write-back mux</span>", "إعادة النتيجة إلى السجل"],
                ], "cls": "compact", "widths": ["18%", "38%", "44%"]}),
                ("example", {"title": "مثال — تتبّع تعليمة <span class='en'>LW</span> عبر المسار", "en": "Load-word trace", "steps": [
                    "المرحلة 1: <span class='en'>PC</span> يرسل العنوان إلى ذاكرة التعليمات فتُقرأ <span class='mono'>LW R1,4(R2)</span>.",
                    "المرحلة 2: وحدة التحكم تفكّ الشفرة ⇒ <span class='mono'>MemRead=1</span> و<span class='mono'>MemtoReg=1</span>، ويُقرأ <span class='mono'>R2</span> من سجل المعاملات.",
                    "المرحلة 3: <span class='en'>ALU</span> يحسب العنوان <span class='mono'>R2+4</span>.",
                    "المرحلة 4: ذاكرة البيانات تُخرج الكلمة الموجودة عند ذلك العنوان.",
                    "المرحلة 5: مضاعف العودة يختار بيانات الذاكرة (<span class='mono'>MemtoReg=1</span>) ويكتبها في <span class='mono'>R1</span> مع <span class='mono'>RegWrite=1</span>.",
                ], "answer": "النتيجة: <span class='mono'>R1 ← Mem[R2+4]</span> بعرض 32 بت"}),
                ("note", "amber", "<b>لماذا مضاعفان؟</b> أحدهما يختار مصدر المعامل الثاني (سجل أو قيمة فورية)، والآخر يختار مصدر القيمة المكتوبة (نتيجة <span class='en'>ALU</span> أو بيانات الذاكرة). هذان هما اللذان تتحكم فيهما إشارتا <span class='mono'>ALUSrc</span> و<span class='mono'>MemtoReg</span>.", "المضاعفات"),
                ("drill", {"title": "تدريب سريع — مسار <span class='en'>MIPS</span>", "items": [
                    ("عرض المسار؟", "32 بت"),
                    ("أين تُنفَّذ العملية؟", "في <span class='en'>ALU</span>"),
                    ("ماذا يفعل <span class='mono'>MemtoReg</span>؟", "يختار مصدر القيمة المكتوبة في السجل"),
                    ("كم مرحلة في التتبّع المعروض؟", "5 مراحل")]}),
            ],
            "traps": [
                "اعتبار أن <span class='en'>PC</span> جزءاً من وحدة التحكم.",
                "نسيان أن التعليمة نفسها تُقرأ من ذاكرة التعليمات لا من سجل المعاملات.",
                "خلط بين <span class='mono'>MemRead</span> و<span class='mono'>MemWrite</span> عند تعليمة <span class='en'>LW</span>.",
            ],
            "memory": [
                "<span class='en'>MIPS</span> = 32-bit datapath.",
                "IF → ID → EX → MEM → WB.",
                "التحكم: <span class='mono'>RegDst · ALUSrc · RegWrite · MemRead · MemWrite · Branch · ALUOp · MemtoReg</span>.",
            ],
        },
        {
            "title_ar": "المعمارية الأحادية الدورة",
            "title_en": "Single-Cycle Microarchitecture — slides 6",
            "blocks": [
                ("p", "في <b>المعمارية الأحادية الدورة</b> <span class='en'>(single-cycle)</span> تُنفَّذ التعليمة <b>كاملة في دورة ساعة واحدة</b>. يسهل شرحها ولها وحدة تحكم بسيطة، لكن <b>زمن الدورة</b> يجب أن يكفي أبطأ تعليمة، ولذلك يطول زمن كل التعليمات حتى البسيطة منها."),
                ("svg", """<svg viewBox="0 0 677 148" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="m13e" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="17" fill="#0B2545" font-size="11" font-weight="700">One full instruction per long clock cycle</text>
<polyline points="50,90 110,90 110,44 170,44 170,90 230,90 230,44 290,44 290,90 350,90 350,44 410,44 410,90 470,90 470,44 530,44 530,90" fill="none" stroke="#1D4E89" stroke-width="2"/>
<text x="290" y="112" fill="#0B2545" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">one cycle = 1 instruction</text>
<line x1="110" y1="122" x2="170" y2="122" stroke="#19A93E" stroke-width="3" marker-end="url(#m13e)"/>
<text x="140" y="140" fill="#138530" font-size="9" text-anchor="middle">I1 (whole)</text>
<line x1="230" y1="122" x2="290" y2="122" stroke="#19A93E" stroke-width="3" marker-end="url(#m13e)"/>
<text x="260" y="140" fill="#138530" font-size="9" text-anchor="middle">I2 (whole)</text>
<line x1="350" y1="122" x2="410" y2="122" stroke="#19A93E" stroke-width="3" marker-end="url(#m13e)"/>
<text x="380" y="140" fill="#138530" font-size="9" text-anchor="middle">I3 (whole)</text>
<text x="540" y="80" fill="#DC2626" font-size="9">Tc = slowest instruction delay</text>
</svg>""", "دورة واحدة بطويلة لكل تعليمة"),
                ("table", {"head": [" الميزة", "التفسير"], "rows": [
                    ["بساطة التحكم", "لا حاجة إلى آلة حالة متعددة المراحل"],
                    ["سهولة الشرح", "كل تعليمة = دورة واحدة واضحة"],
                    ["زمن الدورة", "يطول لأنه يساوي زمن أبطأ تعليمة"],
                    ["الكفاءة", "التعليمات البسيطة تهدر جزءاً كبيراً من الدورة"],
                ], "cls": "compact", "widths": ["32%", "68%"]}),
                ("note", "violet", "<b>لماذا الدورة طويلة؟</b> لأن نفس الدورة يجب أن تكفي جلب التعليمة وفكّها وتنفيذها والوصول إلى الذاكرة الكتابة في سجل الهدف، حتى لو كانت بعض التعليمات لا تستخدم كل تلك المراحل.", "طول الدورة"),
                ("example", {"title": "مثال — حساب زمن برنامج في تصميم أحادي الدورة", "en": "Single-cycle arithmetic", "steps": [
                    "المعطى: <span class='mono'>IC=1,000,000</span> تعليمة، وأبطأ تعليمة تستغرق <span class='mono'>20 ns</span> ⇒ <span class='mono'>Tc=20 ns</span>.",
                    "في التصميم الأحادي <span class='mono'>CPI=1</span> لأن كل تعليمة تأخذ دورة واحدة.",
                    "عدد الدورات = <span class='mono'>IC×CPI = 1,000,000×1 = 1,000,000</span> دورة.",
                    "زمن التنفيذ = <span class='mono'>1,000,000×20 ns = 20,000,000 ns = 0.02 s = 20 ms</span>.",
                ], "answer": "<span class='mono'>T = 1e6 × 1 × 20 ns = 20 ms</span>"}),
                ("note", "red", "<b>الفخ:</b> لا تضرب في التردد؛ استخدم <span class='mono'>Tc</span> مباشرة أو استخدم <span class='mono'>T=IC×CPI/f</span>. و<span class='mono'>f=1/Tc=50 MHz</span> في مثالنا، فيعطي <span class='mono'>1e6/50e6=0.02 s</span> ✓.", "تحقق بالتردد"),
                ("drill", {"title": "تدريب سريع — أحادي الدورة", "items": [
                    ("كم دورة للتعليمة؟", "دورة واحدة ⇒ <span class='mono'>CPI=1</span>"),
                    ("ما الذي يحدد طول الدورة؟", "أبطأ تعليمة"),
                    ("هل التحكم بسيط؟", "نعم"),
                    ("<span class='mono'>Tc=20ns</span> ⇒ التردد؟", "<span class='mono'>50 MHz</span>")]}),
            ],
            "traps": [
                "اعتبار أن <span class='mono'>CPI</span> في التصميم الأحادي أكبر من 1.",
                "اختيار <span class='mono'>Tc</span> من أسرع تعليمة بدل أبطئها.",
                "نسيان ضرب عدد الدورات في زمن الدورة.",
            ],
            "memory": [
                "<span class='en'>Single-cycle</span>: 1 instruction / 1 long cycle.",
                "CPI = 1 · Tc = delay of slowest instruction.",
                "Simple control, poor efficiency for simple instructions.",
            ],
        },
        {
            "title_ar": "المعمارية متعددة الدورات",
            "title_en": "Multicycle Microarchitecture — slides 6",
            "blocks": [
                ("p", "في <b>المعمارية متعددة الدورات</b> <span class='en'>(multicycle)</span> تُنفَّذ التعليمة في <b>سلسلة من الدورات الأقصر</b>. التعليمات البسيطة تنتهي في دورات أقل، والمعقدة تأخذ دورات أكثر. وبذلك يصبح زمن الدورة أصغر بكثير من زمن أبطأ تعليمة كاملة، ويتوسط <span class='mono'>CPI</span> بين 1 وعدد كبير."),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="17" fill="#0B2545" font-size="11" font-weight="700">Short cycles — simple instruction uses fewer cycles</text>
<g stroke="#E2E8F0" stroke-width="1"><line x1="70" y1="28" x2="70" y2="132"/><line x1="130" y1="28" x2="130" y2="132"/><line x1="190" y1="28" x2="190" y2="132"/><line x1="250" y1="28" x2="250" y2="132"/><line x1="310" y1="28" x2="310" y2="132"/><line x1="370" y1="28" x2="370" y2="132"/><line x1="430" y1="28" x2="430" y2="132"/><line x1="490" y1="28" x2="490" y2="132"/><line x1="550" y1="28" x2="550" y2="132"/></g>
<polyline points="40,44 590,44" fill="none" stroke="#1D4E89" stroke-width="1.5"/>
<rect x="72" y="60" width="116" height="22" rx="3" fill="#DCFCE7" stroke="#19A93E"/>
<text x="130" y="76" fill="#14532D" font-size="9" text-anchor="middle">ADD: 2 cycles</text>
<rect x="192" y="60" width="176" height="22" rx="3" fill="#DBEAFE" stroke="#1D4E89"/>
<text x="280" y="76" fill="#0B2545" font-size="9" text-anchor="middle">LW: 4 cycles</text>
<rect x="372" y="60" width="176" height="22" rx="3" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="460" y="76" fill="#5B21B6" font-size="9" text-anchor="middle">complex: 5 cycles</text>
<text x="330" y="108" fill="#475569" font-size="9.5" text-anchor="middle">Each small box is one short cycle; cycle length is set by the slowest STAGE, not the whole instruction.</text>
<text x="330" y="128" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">average CPI = weighted mean of cycles per instruction type</text>
</svg>""", "دورات قصيرة بعدد مختلف لكل تعليمة"),
                ("table", {"head": [" نوع التعليمة", "عدد الدورات", "لماذا؟"], "rows": [
                    ["<span class='en'>ADD (register)</span>", "<span class='mono'>2</span> أو <span class='mono'>3</span>", "لا يحتاج ذاكرة بيانات"],
                    ["<span class='en'>LW</span>", "<span class='mono'>4</span>", "يحتاج حساب عنوان وقراءة ذاكرة"],
                    ["<span class='en'>SW</span>", "<span class='mono'>4</span>", "يحتاج كتابة ذاكرة"],
                    ["<span class='en'>BEQ</span>", "<span class='mono'>2</span>", "مقارنة وقرر الانتقال"],
                ], "cls": "compact", "widths": ["30%", "26%", "44%"]}),
                ("example", {"title": "مثال — حساب متوسط <span class='en'>CPI</span> وزمن التنفيذ", "en": "Weighted CPI arithmetic", "steps": [
                    "المعطى: <span class='mono'>40% ADD (2 cycles)</span>، <span class='mono'>40% LW (4 cycles)</span>، <span class='mono'>20% BEQ (2 cycles)</span>، و<span class='mono'>Tc=5 ns</span>.",
                    "متوسط <span class='mono'>CPI = 0.4×2 + 0.4×4 + 0.2×2 = 0.8+1.6+0.4 = 2.8</span>.",
                    "لـ <span class='mono'>IC=1,000,000</span>: عدد الدورات <span class='mono'>= 1e6×2.8 = 2,800,000</span> دورة.",
                    "زمن التنفيذ <span class='mono'>= 2,800,000×5 ns = 14,000,000 ns = 14 ms</span>.",
                    "مقارنة: التصميم الأحادي بـ <span class='mono'>Tc=20ns</span> يعطي <span class='mono'>20 ms</span>، فمتعدد الدورات أسرع هنا رغم <span class='mono'>CPI>1</span>.",
                ], "answer": "<span class='mono'>CPI=2.8 · T=14 ms</span> مقابل <span class='mono'>20 ms</span> للأحادي"}),
                ("note", "sky", "<b>الدرس المستفاد:</b> تصغير <span class='mono'>Tc</span> قد يعوّض زيادة <span class='mono'>CPI</span>؛ لذلك لا نحكم على التصميم من رقم واحد بل من حاصل الضرب <span class='mono'>CPI×Tc</span>.", "المقارنة بـ <span class='mono'>CPI×Tc</span>"),
                ("drill", {"title": "تدريب سريع — متعدد الدورات", "items": [
                    ("هل كل التعليمة تأخذ نفس العدد؟", "لا"),
                    ("كيف نحسب متوسط <span class='mono'>CPI</span>؟", "مجموع (النسبة × الدورات)"),
                    ("لماذا <span class='mono'>Tc</span> أصغر؟", "لأن أبطأ مرحلة أصغر من أبطأ تعليمة كاملة"),
                    ("متى يتفوق على الأحادي؟", "عندما يجعل <span class='mono'>CPI×Tc</span> أصغر")]}),
            ],
            "traps": [
                "حساب متوسط <span class='mono'>CPI</span> بجمع الدورات دون أوزان النسب.",
                "ظن أن <span class='mono'>CPI>1</span> يعني بالضرورة بطءاً.",
                "اعتبار أن <span class='mono'>Tc</span> يساوي زمن أبطأ تعليمة كاملة.",
            ],
            "memory": [
                "<span class='en'>Multicycle</span>: shorter cycles, different counts per instruction.",
                "CPI = Σ (fractionᵢ × cyclesᵢ).",
                "قارن دائماً <span class='mono'>CPI×Tc</span>.",
            ],
        },
        {
            "title_ar": "المعمارية الأنابيبية",
            "title_en": "Pipelined Microarchitecture — slides 6",
            "blocks": [
                ("p", "تطبّق <b>المعمارية الأنابيبية</b> <span class='en'>(pipelined)</span> مبدأ الأنابيب على التصميم الأحادي الدورة: تُقسَّم التعليمة إلى مراحل، وتبدأ تعليمة جديدة كل دورة قبل أن تنتهي السابقة، فتُنفَّذ عدة تعليمات <b>في وقت واحد</b> بأجزاء مختلفة من المسار. لا ينقص زمن التعليمة الواحدة كثيراً، لكن <b>معدل الإنجاز</b> <span class='en'>(throughput)</span> يزداد بشكل كبير."),
                ("svg", """<svg viewBox="0 0 660 190" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="17" fill="#0B2545" font-size="11" font-weight="700">Five-stage pipeline — several instructions in flight at once</text>
<g fill="#F8FAFC" stroke="#94A3B8"><rect x="40" y="36" width="100" height="26" rx="4"/><rect x="152" y="36" width="100" height="26" rx="4"/><rect x="264" y="36" width="100" height="26" rx="4"/><rect x="376" y="36" width="100" height="26" rx="4"/><rect x="488" y="36" width="100" height="26" rx="4"/></g>
<g fill="#0B2545" font-size="10" text-anchor="middle"><text x="90" y="54">IF</text><text x="202" y="54">ID</text><text x="314" y="54">EX</text><text x="426" y="54">MEM</text><text x="538" y="54">WB</text></g>
<g font-size="9" font-family="JetBrains Mono,monospace"><rect x="40" y="72" width="100" height="22" fill="#DCFCE7"/><text x="90" y="88" text-anchor="middle" fill="#14532D">I1</text>
<rect x="152" y="72" width="100" height="22" fill="#DBEAFE"/><text x="202" y="88" text-anchor="middle" fill="#0B2545">I2</text><rect x="40" y="100" width="100" height="22" fill="#DBEAFE"/><text x="90" y="116" text-anchor="middle" fill="#0B2545">I2</text><rect x="264" y="100" width="100" height="22" fill="#F5F3FF"/><text x="314" y="116" text-anchor="middle" fill="#5B21B6">I3</text>
<rect x="152" y="128" width="100" height="22" fill="#F5F3FF"/><text x="202" y="144" text-anchor="middle" fill="#5B21B6">I3</text><rect x="376" y="128" width="100" height="22" fill="#FEF2F2"/><text x="426" y="144" text-anchor="middle" fill="#991B1B">I4</text>
<rect x="264" y="156" width="100" height="22" fill="#FEF2F2"/><text x="314" y="172" text-anchor="middle" fill="#991B1B">I4</text><rect x="488" y="156" width="100" height="22" fill="#E8F8EE"/><text x="538" y="172" text-anchor="middle" fill="#14532D">I5</text></g>
<text x="614" y="88" fill="#475569" font-size="9">cycle 1</text>
<text x="614" y="116" fill="#475569" font-size="9">cycle 2</text>
<text x="614" y="144" fill="#475569" font-size="9">cycle 3</text>
<text x="614" y="172" fill="#475569" font-size="9">cycle 4</text>
</svg>""", "تراكب التعليمات داخل المراحل"),
                ("table", {"head": [" المعيار", "الأحادي", "الأنابيبي"], "rows": [
                    ["زمن دورة التعليمة الواحدة", "طويل (أبطأ تعليمة)", "قصير (أبطأ مرحلة)"],
                    ["التعليمات المنفذة معاً", "واحدة", "عديدة في مراحل مختلفة"],
                    ["زمن التعليمة الواحدة", "دورة واحدة", "عدد المراحل × زمن الدورة"],
                    ["معدل الإنجاز", "1 لكل دورة", "1 لكل دورة بعد الامتلاء"],
                ], "cls": "compact", "widths": ["36%", "30%", "34%"]}),
                ("example", {"title": "مثال — حساب زمن 10 تعليمات على أنبوب من 5 مراحل", "en": "Pipeline arithmetic", "steps": [
                    "المعطى: <span class='mono'>n=10</span> تعليمات، <span class='mono'>k=5</span> مراحل، وزمن الدورة <span class='mono'>Tc=1 ns</span>.",
                    "عدد الدورات اللازمة <span class='mono'>= k + (n−1) = 5 + 9 = 14</span> دورة (أربع دورات امتلاء ثم تعليمة كل دورة).",
                    "الزمن الكلي <span class='mono'>= 14×1 ns = 14 ns</span>.",
                    "بالمقارنة مع أحادي الدورة بـ <span class='mono'>Tc=5 ns</span>: <span class='mono'>10×5=50 ns</span>، أي أن الأنبوب أسرع بـ <span class='mono'>50/14≈3.6</span> مرة.",
                ], "answer": "<span class='mono'>T=(k+n−1)×Tc=(5+10−1)×1ns=14 ns</span>"}),
                ("note", "amber", "<b>مفهوم إضافي للامتحان:</b> قد تقلّ الفائدة بسبب التوقفات <span class='en'>(hazards)</span> الناتجة عن تبعية البيانات أو القفزات؛ لكن الفكرة الأساسية هي زيادة معدل الإنجاز لا تقليل زمن التعليمة المنفردة.", "التوقفات"),
                ("drill", {"title": "تدريب سريع — الأنابيب", "items": [
                    ("كم تعليمة تُنفَّذ معاً؟", "عديدة في مراحل مختلفة"),
                    ("قانون عدد الدورات؟", "<span class='mono'>k+n−1</span>"),
                    ("ما الذي يحدد <span class='mono'>Tc</span>؟", "أبطأ مرحلة"),
                    ("5 مراحل و10 تعليمات؟", "14 دورة")]}),
            ],
            "traps": [
                "حساب الزمن بـ <span class='mono'>n×Tc</span> ونسيان دورات الامتلاء.",
                "اعتبار أن الأنبوب يقلل زمن التعليمة الواحدة إلى <span class='mono'>Tc</span>.",
                "ظن أن جميع المراحل تعمل في نفس اللحظة على نفس التعليمة.",
            ],
            "memory": [
                "<span class='en'>Pipelined</span>: overlap several instructions.",
                "Cycles = <span class='mono'>k + n − 1</span>.",
                "Improves throughput; stage time sets <span class='mono'>Tc</span>.",
            ],
        },
        {
            "title_ar": "تحليل الأداء: زمن التنفيذ و<span class='en'>CPI</span> والمسار الحرج",
            "title_en": "Performance Analysis — Execution Time, CPI & Critical Path — slides 8–10",
            "blocks": [
                ("p", "لقياس أداء الحاسوب نقيس <b>زمن تنفيذ البرنامج المطلوب</b> <span class='en'>(execution time)</span>؛ فالحاسوب الذي ينفّذه أسرع هو الأعلى أداءً. الزمن بالثواني يُحسب من ثلاثة عوامل: عدد التعليمات، ومتوسط الدورات لكل تعليمة، وزمن الدورة."),
                ("formula", "Execution Time = IC × CPI × Tc &nbsp;·&nbsp; Tc = 1 / f &nbsp;·&nbsp; also T = IC × CPI / f"),
                ("table", {"head": [" العامل", "الرمز", "ما الذي يحدده؟"], "rows": [
                    ["عدد التعليمات", "<span class='mono'>IC</span>", "بنية المعالج وطبيعة البرنامج"],
                    ["الدورات لكل تعليمة", "<span class='mono'>CPI</span>", "المعمارية الدقيقة وتتابع التعليمات"],
                    ["زمن الدورة", "<span class='mono'>Tc</span>", "المسار الحرج <span class='en'>(critical path)</span> في المنطق"],
                    ["التردد", "<span class='mono'>f</span>", "مقلوب زمن الدورة"],
                ], "cls": "compact", "widths": ["34%", "16%", "50%"]}),
                ("svg", """<svg viewBox="0 0 660 158" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="17" fill="#0B2545" font-size="11" font-weight="700">Tc is set by the slowest (critical) path through the logic</text>
<rect x="30" y="44" width="110" height="36" rx="5" fill="#EAF3FC" stroke="#1D4E89"/><text x="85" y="67" fill="#0B2545" font-size="9.5" text-anchor="middle">register A</text>
<rect x="168" y="44" width="110" height="36" rx="5" fill="#E8F8EE" stroke="#19A93E"/><text x="223" y="67" fill="#14532D" font-size="9.5" text-anchor="middle">ALU</text>
<rect x="306" y="44" width="110" height="36" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="361" y="67" fill="#5B21B6" font-size="9.5" text-anchor="middle">mux</text>
<rect x="444" y="44" width="110" height="36" rx="5" fill="#EAF3FC" stroke="#1D4E89"/><text x="499" y="67" fill="#0B2545" font-size="9.5" text-anchor="middle">register B</text>
<g stroke="#DC2626" stroke-width="1.7"><line x1="142" y1="62" x2="164" y2="62"/><line x1="280" y1="62" x2="302" y2="62"/><line x1="418" y1="62" x2="440" y2="62"/></g>
<path d="M85,44 Q85,120 223,120 Q361,120 361,86" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="5 3"/>
<text x="230" y="138" fill="#B45309" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">longest path = critical path ⇒ Tc</text>
<text x="570" y="80" fill="#475569" font-size="9">short paths do not</text>
<text x="570" y="94" fill="#475569" font-size="9">reduce Tc</text>
</svg>""", "المسار الحرج يحدد زمن الدورة"),
                ("example", {"title": "مثال — حساب زمن التنفيذ خطوة بخطوة", "en": "Full CPI arithmetic", "steps": [
                    "المعطى: <span class='mono'>IC=2,000,000</span> تعليمة، <span class='mono'>CPI=1.5</span>، وتردد <span class='mono'>f=1 GHz</span>.",
                    "الخطوة 1: <span class='mono'>Tc = 1/f = 1/1 GHz = 1 ns</span>.",
                    "الخطوة 2: عدد الدورات <span class='mono'>= IC×CPI = 2,000,000×1.5 = 3,000,000</span> دورة.",
                    "الخطوة 3: الزمن <span class='mono'>= 3,000,000×1 ns = 3,000,000 ns = 3 ms</span>.",
                    "الخطوة 4 (تحقق): <span class='mono'>T = IC×CPI/f = 2e6×1.5 / 1e9 = 0.003 s = 3 ms</span> ✓",
                ], "answer": "<span class='mono'>T = 3 ms</span> وعدد الدورات <span class='mono'>3,000,000</span>"}),
                ("example", {"title": "مثال ثانٍ — أثر تغيير التردد و<span class='mono'>CPI</span>", "en": "Second arithmetic trace", "steps": [
                    "التصميم (أ): <span class='mono'>CPI=1.0, f=1 GHz ⇒ Tc=1 ns</span>، و<span class='mono'>IC=1e6</span> ⇒ <span class='mono'>T=1e6×1×1ns=1 ms</span>.",
                    "التصميم (ب): <span class='mono'>CPI=2.0, f=2 GHz ⇒ Tc=0.5 ns</span> ⇒ <span class='mono'>T=1e6×2×0.5ns=1 ms</span>.",
                    "النتيجة: تصميمان مختلفان تماماً يعطيان نفس الزمن لأن حاصل <span class='mono'>CPI×Tc = 1 ns</span> في كل منهما.",
                    "لو خُفّض المسار الحرج في (ب) إلى <span class='mono'>0.25 ns</span> لصار <span class='mono'>T=0.5 ms</span>.",
                ], "answer": "المقارنة تُحسم بـ <span class='mono'>CPI×Tc</span> لا بأي رقم منفرد"}),
                ("note", "green", "<b>خلاصة تحليلية:</b> عدد التعليمات يخص البنية، و<span class='mono'>CPI</span> يخص المعمارية الدقيقة، و<span class='mono'>Tc</span> يخص المنطق والمسار الحرج. تحسين أي واحد منها يقلل الزمن، لكن التكلفة والقدرة تفرضان حدوداً.", "من يملك ماذا؟"),
                ("drill", {"title": "تدريب سريع — الأداء", "items": [
                    ("قانون زمن التنفيذ؟", "<span class='mono'>IC×CPI×Tc</span>"),
                    ("ما الذي يحدد <span class='mono'>Tc</span>؟", "المسار الحرج"),
                    ("<span class='mono'>f=2 GHz</span> ⇒ <span class='mono'>Tc</span>؟", "<span class='mono'>0.5 ns</span>"),
                    ("<span class='mono'>IC=1e6,CPI=2,Tc=1ns</span> ⇒ T؟", "<span class='mono'>2 ms</span>")]}),
            ],
            "traps": [
                "ضرب <span class='mono'>IC×CPI×f</span> بدل القسمة على <span class='mono'>f</span>.",
                "اعتبار أن أسرع تردد يعطي دائماً أقل زمن دون النظر إلى <span class='mono'>CPI</span>.",
                "ظن أن المسار الأقصر يحدد زمن الدورة.",
            ],
            "memory": [
                "<span class='mono'>T = IC × CPI × Tc = IC × CPI / f</span>.",
                "<span class='mono'>Tc = 1/f</span> ويُحدد بالمسار الحرج.",
                "قارن التصاميم بـ <span class='mono'>CPI×Tc</span>.",
            ],
        },
        {
            "title_ar": "قيود التكلفة والقدرة واختناقات النظام",
            "title_en": "Cost / Power Constraints & Other Bottlenecks — slides 11",
            "blocks": [
                ("p", "تحدّي المعمارية الدقيقة هو اختيار التصميم الذي <b>يُصغّر زمن التنفيذ</b> مع الالتزام بقيود <b>التكلفة</b> و/أو <b>استهلاك القدرة</b> <span class='en'>(power consumption)</span>. التكلفة تعتمد على كمية العتاد وتقنية التصنيع. كما أن عوامل أخرى خارج المعالج قد تُهيمن على الأداء الكلي: الذاكرة، والقرص الصلب، ونظام الرسوميات، والاتصال بالشبكة."),
                ("svg", """<svg viewBox="0 0 660 170" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="m13f" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="34" y="56" width="130" height="52" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="99" y="77" fill="#14532D" font-size="10.5" font-weight="700" text-anchor="middle">PROCESSOR</text>
<text x="99" y="94" fill="#475569" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">fast: 0.5 ms</text>
<rect x="228" y="56" width="120" height="52" rx="6" fill="#FEF2F2" stroke="#DC2626"/>
<text x="288" y="77" fill="#991B1B" font-size="10.5" font-weight="700" text-anchor="middle">MEMORY</text>
<text x="288" y="94" fill="#475569" font-size="9" text-anchor="middle">waiting…</text>
<rect x="412" y="56" width="120" height="52" rx="6" fill="#FEF2F2" stroke="#DC2626"/>
<text x="472" y="77" fill="#991B1B" font-size="10.5" font-weight="700" text-anchor="middle">HARD DISK</text>
<text x="472" y="94" fill="#475569" font-size="9" text-anchor="middle">slowest link</text>
<rect x="560" y="56" width="82" height="52" rx="6" fill="#FFFBEB" stroke="#B45309"/>
<text x="601" y="82" fill="#B45309" font-size="10" text-anchor="middle">NETWORK</text>
<line x1="166" y1="82" x2="224" y2="82" stroke="#0B2545" stroke-width="1.5" marker-end="url(#m13f)"/>
<line x1="350" y1="82" x2="408" y2="82" stroke="#0B2545" stroke-width="1.5" marker-end="url(#m13f)"/>
<line x1="534" y1="82" x2="556" y2="82" stroke="#0B2545" stroke-width="1.5" marker-end="url(#m13f)"/>
<text x="330" y="140" fill="#DC2626" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">sequential stages add up; the slowest stage is where optimization pays off</text>
<text x="330" y="160" fill="#475569" font-size="9" text-anchor="middle">Faster processor alone does not help if disk / memory / network dominates.</text>
</svg>""", "أداء المعالج قد لا يكون هو الحاسم"),
                ("cols", [
                    [("note", "amber", "<b>قيود التصميم:</b><ul class='clean'><li>التكلفة = كمية العتاد + تقنية التصنيع.</li><li>القدرة = استهلاك الطاقة والحرارة.</li><li>كل تحسين أداء يكلف أكثر غالباً.</li></ul>", "التكلفة والقدرة")],
                    [("note", "red", "<b>اختناقات النظام:</b><ul class='clean'><li>الذاكرة <span class='en'>memory</span>.</li><li>القرص الصلب <span class='en'>hard disk</span>.</li><li>نظام الرسوميات والشبكة.</li></ul>", "عناصر أخرى")],
                ], "1fr 1fr"),
                ("table", {"head": [" العامل", "نوعه", "أثره على الزمن الكلي"], "rows": [
                    ["<span class='mono'>IC, CPI, Tc</span>", "المعالج", "يحدد زمن الحساب"],
                    ["الذاكرة", "النظام", "قد تسبب انتظاراً طويلاً"],
                    ["القرص", "النظام", "أبطأ غالباً في البرامج الكبيرة"],
                    ["الشبكة", "النظام", "تتحكم في زمن التنزيل والاتصال"],
                ], "cls": "compact", "widths": ["32%", "24%", "44%"]}),
                ("example", {"title": "مثال — حساب الزمن الكلي مع عنق زجاجة", "en": "Bottleneck arithmetic", "steps": [
                    "المعطى: زمن الحساب في المعالج <span class='mono'>0.5 ms</span>، وانتظار الذاكرة <span class='mono'>1.5 ms</span>، وقراءة القرص <span class='mono'>4 ms</span>، والشبكة <span class='mono'>2 ms</span>.",
                    "لو سألنا عن زمن الحساب فقط فالجواب <span class='mono'>0.5 ms</span>.",
                    "الزمن الكلي للبرنامج = <span class='mono'>0.5 + 1.5 + 4 + 2 = 8 ms</span> (المكوّنات تتراكم عند تتابعها).",
                    "العنق الحاسم هو القرص <span class='mono'>4 ms</span>؛ حتى لو صار المعالج أسرع مرتين تصبح <span class='mono'>0.25 ms</span> لكن الكلي <span class='mono'>7.75 ms</span> فقط، أي تحسين ضئيل.",
                ], "answer": "الزمن الكلي <span class='mono'>8 ms</span> — تحسين المعالج وحده لا يكفي"}),
                ("note", "green", "<b>الخلاصة الهندسية:</b> قبل تطوير المعالج، اسأل: أين يقضي البرنامج معظم وقته؟ إن كان في القرص أو الشبكة فإن تحسين <span class='mono'>CPI</span> لا يُحدث فرقاً ملموساً في تجربة المستخدم.", "أين الوقت؟"),
                ("drill", {"title": "تدريب سريع — القيود والاختناقات", "items": [
                    ("ما هدف المعمارية الدقيقة؟", "تصغير الزمن مع قيود التكلفة والقدرة"),
                    ("اذكر عنق زجاجة خارج المعالج؟", "القرص أو الذاكرة أو الشبكة"),
                    ("إذا كان القرص <span class='mono'>4 ms</span> والحساب <span class='mono'>0.5 ms</span> فمن الحاسم؟", "القرص"),
                    ("هل أسرع معالج يعني أسرع نظام دائماً؟", "لا")]}),
            ],
            "traps": [
                "اعتبار أن تحسين المعالج يحسّن الزمن الكلي دائماً بنسب كبيرة.",
                "نسيان قيود التكلفة والقدرة عند اختيار المعمارية.",
                "حساب الزمن الكلي من أكبر مكوّن فقط بدل جمع المتتابع منه.",
            ],
            "memory": [
                "minimize time subject to cost/power constraints.",
                "Bottlenecks: memory · disk · graphics · network.",
                "زمن البرنامج = مجموع أزمنة المراحل المتتابعة.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "المعمارية الدقيقة <span class='en'>(microarchitecture)</span> هي:",
         "options": ["مجموعة التعليمات التي يراها المبرمج", "الترتيب المحدد للسجلات والوحدات المنطقية لتنفيذ البنية", "لغة البرمجة المستخدمة", "زمن تنفيذ البرنامج"], "answer": 1,
         "sol": "المعمارية الدقيقة هي الترتيب المحدد لسجلات ووحدات <span class='en'>ALU</span> وآلات الحالات والذاكرة اللازمة لتنفيذ تعليمات البنية. أما مجموعة التعليمات فهي البنية <span class='en'>(architecture)</span>، والزمن نتيجة أداء لا تعريفاً."},
        {"cat": "MCQ", "q": "أي معالجين ينفّذان بنية <span class='en'>x86</span> نفسها بمعماريتين دقيقتين مختلفتين؟",
         "options": ["<span class='en'>MIPS</span> و<span class='en'>ARM</span>", "<span class='en'>Core i7</span> و<span class='en'>80486</span>", "<span class='en'>MIPS</span> و<span class='en'>Core i7</span>", "<span class='en'>ARM</span> و<span class='en'>80486</span>"], "answer": 1,
         "sol": "كل من <span class='en'>Intel Core i7</span> و<span class='en'>Intel 80486</span> ينفّذ بنية <span class='en'>x86</span>، لكن تصميمهما الداخلي مختلف جداً في الأداء والتعقيد والتكلفة، وكلاهما يشغّل نفس البرامج."},
        {"cat": "MCQ", "q": "قانون زمن تنفيذ البرنامج الصحيح هو:",
         "options": ["<span class='mono'>T=IC×CPI×f</span>", "<span class='mono'>T=IC×CPI/f</span>", "<span class='mono'>T=IC+CPI+Tc</span>", "<span class='mono'>T=f/(IC×CPI)</span>"], "answer": 1,
         "sol": "القانون <span class='mono'>T = IC × CPI × Tc</span>، وبما أن <span class='mono'>Tc=1/f</span> فإن <span class='mono'>T = IC × CPI / f</span>، أي نضرب في عدد الدورات ثم نقسم على التردد."},
        {"cat": "MCQ", "q": "زمن الدورة <span class='mono'>Tc</span> في المعالج يُحدد أساساً بواسطة:",
         "options": ["أسرع تعليمة", "المسار الحرج في المنطق", "عدد أسطر البرنامج", "حجم القرص"], "answer": 1,
         "sol": "زمن الدورة يجب أن يكفي انتشار الإشارة عبر أطول مسار منطقي <span class='en'>(critical path)</span> بين عناصر التخزين؛ المسارات الأقصر لا تقلل <span class='mono'>Tc</span>."},

        {"cat": "TF", "q": "لبنية واحدة يمكن أن توجد عدة معماريّات دقيقة مختلفة.",
         "answer": True,
         "sol": "صح. على سبيل المثال بنية <span class='en'>x86</span> تُنفَّذ بمعماريات <span class='en'>80486</span> و<span class='en'>Core i7</span> وغيرها، كلها تشغّل نفس البرامج مع اختلاف الأداء والتكلفة والتعقيد."},
        {"cat": "TF", "q": "في التصميم الأحادية الدورة تنفّذ كل تعليمة عدة دورات قصيرة.",
         "answer": False,
         "sol": "خطأ. هذا وصف التصميم متعدد الدورات. في التصميم الأحادية الدورة تُنفَّذ التعليمة كاملة في دورة واحدة طويلة يساوي زمنها زمن أبطأ تعليمة، و<span class='mono'>CPI=1</span>."},
        {"cat": "TF", "q": "المعمارية الأنابيبية تستطيع تنفيذ عدة تعليمات في وقت واحد بأجزاء مختلفة من المسار.",
         "answer": True,
         "sol": "صح. تقسّم التعليمة إلى مراحل وتُدخل تعليمة جديدة كل دورة، فتتواجد تعليمات متعددة في مراحل مختلفة في الوقت نفسه؛ هذا يزيد معدل الإنجاز <span class='en'>(throughput)</span>."},
        {"cat": "TF", "q": "قد تكون الذاكرة أو القرص أو الشبكة هي العامل المحدد لأداء النظام كله.",
         "answer": True,
         "sol": "صح. حتى لو كان المعالج سريعاً جداً فإن انتظار الذاكرة أو القرص أو الشبكة قد يهيمن على الزمن الكلي ويجعل تحسين المعالج غير مؤثر عملياً."},

        {"cat": "CALC", "q": "احسب زمن التنفيذ إذا كان <span class='mono'>IC=1,000,000</span>، <span class='mono'>CPI=2</span>، والتردد <span class='mono'>500 MHz</span>.", "answers": ["4 ms", "0.004 s", "4ms"], "ph": "بالمللي ثانية",
         "sol": "الخطوة 1: <span class='mono'>Tc=1/f=1/500 MHz=2 ns</span>. الخطوة 2: عدد الدورات <span class='mono'>=1e6×2=2,000,000</span>. الخطوة 3: الزمن <span class='mono'>=2e6×2 ns=4,000,000 ns=4 ms</span>. تحقق: <span class='mono'>1e6×2/5e8=0.004 s</span> ✓."},
        {"cat": "CALC", "q": "برنامج له <span class='mono'>IC=2,000,000</span> تعليمة و<span class='mono'>CPI=1.5</span> و<span class='mono'>Tc=10 ns</span>. ما زمن التنفيذ؟", "answers": ["30 ms", "0.03 s", "30ms"], "ph": "بالمللي ثانية",
         "sol": "عدد الدورات <span class='mono'>=2e6×1.5=3,000,000</span> دورة. الزمن <span class='mono'>=3e6×10 ns=30,000,000 ns=30 ms</span>. هذه هي صيغة <span class='mono'>IC×CPI×Tc</span> مباشرة."},
        {"cat": "CALC", "q": "معالج تردده <span class='mono'>2 GHz</span> و<span class='mono'>CPI=1.2</span> و<span class='mono'>IC=500,000</span>. احسب <span class='mono'>Tc</span> وزمن التنفيذ.", "answers": ["Tc=0.5ns,T=0.3ms", "0.5 ns, 0.3 ms", "0.5ns and 0.3ms"], "ph": "Tc ثم T",
         "sol": "<span class='mono'>Tc=1/2GHz=0.5 ns</span>. عدد الدورات <span class='mono'>=500,000×1.2=600,000</span>. الزمن <span class='mono'>=600,000×0.5 ns=300,000 ns=0.3 ms</span>."},
        {"cat": "CALC", "q": "أنبوب من 5 مراحل ينفّذ 10 تعليمات بزمن دورة <span class='mono'>1 ns</span>. كم زمن التنفيذ الكلي؟", "answers": ["14 ns", "14ns"], "ph": "بالنانو ثانية",
         "sol": "عدد الدورات <span class='mono'>=k+(n−1)=5+9=14</span> لأن أول تعليمة تحتاج 5 دورات ثم تخرج تعليمة كل دورة. الزمن <span class='mono'>=14×1 ns=14 ns</span>."},

        {"cat": "ANALYSIS", "q": "لديك <span class='mono'>IC=1,000,000</span>، <span class='mono'>CPI=1.1</span>، و<span class='mono'>f=1 GHz</span>. احسب عدد الدورات وزمن التنفيذ.",
         "fields": [
             {"label": "<span class='en'>Cycles</span>", "answers": ["1100000", "1,100,000", "1.1e6"], "ph": "عدد الدورات"},
             {"label": "<span class='en'>Time</span>", "answers": ["1.1 ms", "0.0011 s", "1.1ms"], "ph": "الزمن"},
         ],
         "sol": "عدد الدورات <span class='mono'>=IC×CPI=1e6×1.1=1,100,000</span>. بما أن <span class='mono'>Tc=1/1GHz=1 ns</span>، فالزمن <span class='mono'>=1.1e6×1ns=1.1 ms</span>."},
        {"cat": "ANALYSIS", "q": "قارن تصميمين لنفس البرنامج: (أ) <span class='mono'>CPI=1, f=1 GHz</span>، (ب) <span class='mono'>CPI=2, f=2 GHz</span>. أيهما أسرع؟",
         "fields": [
             {"label": "<span class='en'>Result</span>", "answers": ["equal", "متساويان", "same"], "ph": "أسرع/أبطأ/متساويان"},
             {"label": "<span class='en'>Reason</span>", "answers": ["CPI*Tc=1ns for both", "حاصل الضرب متساوٍ", "CPI×Tc equal"], "ph": "السبب"},
         ],
         "sol": "التصميم (أ): <span class='mono'>Tc=1 ns ⇒ CPI×Tc=1×1=1 ns</span>. التصميم (ب): <span class='mono'>Tc=0.5 ns ⇒ CPI×Tc=2×0.5=1 ns</span>. حاصل الضرب متساوٍ، إذن زمن التنفيذ متساوٍ لنفس <span class='mono'>IC</span>. لا يُحكم من التردد وحده."},
        {"cat": "ANALYSIS", "q": "زمن المعالج <span class='mono'>2 ms</span> وزمن القرص <span class='mono'>8 ms</span>. ما الزمن الكلي وأين عنق الزجاجة؟",
         "fields": [
             {"label": "<span class='en'>Total time</span>", "answers": ["10 ms", "0.01 s", "10ms"], "ph": "الزمن الكلي"},
             {"label": "<span class='en'>Bottleneck</span>", "answers": ["disk", "القرص", "hard disk"], "ph": "العامل الحاسم"},
         ],
         "sol": "الزمن الكلي <span class='mono'>=2+8=10 ms</span>. عنق الزجاجة هو القرص لأنه يستهلك <span class='mono'>8 ms</span> من أصل <span class='mono'>10 ms</span>. تسريع المعالج إلى الصفر يوفر <span class='mono'>2 ms</span> فقط، بينما تحسين القرص هو الأكثر تأثيراً."},

        {"cat": "DESIGN", "q": "اذكر مكوّنات مسار البيانات <span class='en'>(datapath)</span> الأساسية في معالج <span class='en'>MIPS</span>.", "answers": ["registers, ALU, memory, multiplexers, buses", "registers,ALU,mux,memory,buses", "سجلات، ALU، ذاكرة، مضاعفات، نواقل"], "ph": "خمسة مكوّنات",
         "sol": "مسار البيانات يحتوي على: السجلات <span class='en'>(registers)</span>، والوحدة الحسابية <span class='en'>(ALU)</span>، وذاكرة التعليمات والبيانات، والمضاعفات <span class='en'>(muxes)</span> التي تختار المصادر، والنواقل <span class='en'>(buses)</span> التي تنقل الكلمات. كلها بعرض 32 بت في <span class='en'>MIPS</span>."},
        {"cat": "DESIGN", "q": "أبطأ تعليمة في تصميم أحادي الدورة تستغرق <span class='mono'>20 ns</span>. ما أعلى تردد ممكن، وما زمن برنامج من <span class='mono'>100,000</span> تعليمة؟", "answers": ["50 MHz,2 ms", "50MHz and 2ms", "50 MHz و 2 ms"], "ph": "التردد ثم الزمن",
         "sol": "في التصميم الأحادية <span class='mono'>Tc=20 ns</span> ⇒ <span class='mono'>f=1/20ns=50 MHz</span>، و<span class='mono'>CPI=1</span>. عدد الدورات <span class='mono'>=100,000</span>، والزمن <span class='mono'>=100,000×20 ns=2,000,000 ns=2 ms</span>."},
        {"cat": "DESIGN", "q": "صمّم مقارنة بين ثلاث معماريّات من حيث زمن الدورة وعدد الدورات للتعليمة، واختر الأنسب لتطبيق منخفض القدرة وبسيط.", "answers": ["single-cycle for simplicity/low power", "single-cycle", "الأحادية الدورة"], "ph": "الاختيار",
         "sol": "الأحادية الدورة: دورة واحدة طويلة بـ <span class='mono'>CPI=1</span> وتحكم بسيط. متعددة الدورات: دورات قصيرة بعدد متغير. الأنابيبية: معدل إنجاز عالٍ لكن تعقيداً واستهلاكاً أعلى. للتطبيق البسيط منخفض القدرة تُختار الأحادية الدورة لتجنّب منطق التحكم والأنابيب الإضافي."},

        {"cat": "TRAP", "q": "طالب قال: «البنية والمعمارية الدقيقة شيئان متطابقان». صحّح له.", "answers": ["البنية ماذا والمعمارية كيف", "architecture=what, microarchitecture=how", "البنية تحدد التعليمات والمعمارية الدقيقة تنفذها"], "ph": "التصحيح",
         "sol": "الصحيح: البنية <span class='en'>(architecture)</span> تصف ما يراه المبرمج من تعليمات وسجلات، أما المعمارية الدقيقة <span class='en'>(microarchitecture)</span> فهي الترتيب العتادي الذي ينفّذها. لبنية <span class='en'>x86</span> واحدة معماريات <span class='en'>80486</span> و<span class='en'>Core i7</span> مختلفتان."},
        {"cat": "TRAP", "q": "طالب حساب زمن برنامج بـ <span class='mono'>T=IC×CPI×f</span>. ما الخطأ؟", "answers": ["T=IC*CPI/f", "الصحيح القسمة على f أو الضرب في Tc", "T=IC×CPI×Tc"], "ph": "الصيغة الصحيحة",
         "sol": "الخطأ في وحدة التردد. الصيغة <span class='mono'>T=IC×CPI×Tc</span>، وبما أن <span class='mono'>Tc=1/f</span> فتصبح <span class='mono'>T=IC×CPI/f</span>. مثال: <span class='mono'>IC=1e6, CPI=2, f=1GHz</span> يعطي <span class='mono'>2 ms</span> لا <span class='mono'>2e15</span>."},
    ],
    "final": {
        "blocks": [
            ("table", {"head": [" المفهوم", "الحكم السريع", "مثال"], "rows": [
                ["<span class='en'>Architecture</span>", "ماذا تنفّذ", "<span class='en'>x86</span> · <span class='en'>MIPS</span>"],
                ["<span class='en'>Microarchitecture</span>", "كيف تنفّذ", "<span class='en'>Core i7</span> · <span class='en'>80486</span>"],
                ["<span class='en'>Datapath + Control</span>", "<span class='en'>ALU</span> + سجلات + إشارات", "<span class='en'>MIPS</span> 32 بت"],
                ["<span class='en'>Single-cycle</span>", "<span class='mono'>CPI=1</span> · دورة طويلة", "<span class='mono'>Tc=20ns ⇒ 50MHz</span>"],
                ["<span class='en'>Pipelined</span>", "<span class='mono'>k+n−1</span> دورة", "<span class='mono'>5+10−1=14 ns</span>"],
            ], "cls": "compact", "widths": ["26%", "38%", "36%"]}),
            ("formula", "T = IC × CPI × Tc = IC × CPI / f &nbsp;·&nbsp; Tc = 1 / f = critical-path delay"),
            ("note", "green", "<b>أرقام للحفظ:</b> <span class='mono'>1 GHz ⇒ Tc=1 ns</span> · <span class='mono'>500 MHz ⇒ 2 ns</span> · <span class='mono'>2 GHz ⇒ 0.5 ns</span> · <span class='mono'>1e6×1.5×1 ns=1.5 ms</span>.", "أرقام سريعة"),
            ("note", "red", "<b>أخطاء قاتلة:</b><ol class='clean'><li>الخلط بين البنية والمعمارية الدقيقة.</li><li>ضرب التردد بدل القسمة عليه.</li><li>نسيان أن <span class='mono'>Tc</span> يأتي من المسار الحرج.</li><li>حساب الأنبوب بـ <span class='mono'>n×Tc</span> دون <span class='mono'>k−1</span>.</li><li>إهمال اختناقات الذاكرة والقرص.</li></ol>", "أخطر الأخطاء"),
            ("note", "sky", "<b>طريقة التحقق:</b> اكتب دائماً الوحدات: تعليمات × دورات/تعليمة × ثانية/دورة = ثانية. إن لم تتحقق الوحدات فالصيغة خاطئة.", "فحص الوحدات"),
        ]
    },
    "lab": {
        "title": "🧪 معمل الأداء — <span class='en'>CPI &amp; Execution-Time Calculator</span>",
        "note": "أدخل عدد التعليمات و<span class='mono'>CPI</span> والتردد لحساب زمن التنفيذ خطوة بخطوة، أو اختر توزيع تعليمات متعدد الدورات لحساب متوسط <span class='en'>CPI</span>. يعرض المعمل أيضاً زمن الأنبوب للمقارنة.",
        "controls": """<div class="lab-field"><label>Instruction count / عدد التعليمات</label><input id="pi" value="1000000" type="number"></div>
<div class="lab-field"><label>CPI / الدورات لكل تعليمة</label><input id="pc" value="1.5" type="number" step="0.1"></div>
<div class="lab-field"><label>Clock frequency / التردد</label><select id="pf"><option value="500000000">500 MHz</option><option value="1000000000" selected>1 GHz</option><option value="2000000000">2 GHz</option></select></div>
<div class="lab-field"><label>Mode / نمط الحساب</label><select id="pm"><option value="basic">Basic IC×CPI×Tc</option><option value="mix">Weighted CPI mix</option><option value="pipe">Pipeline (k stages)</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, I=D.getElementById('pi'), C=D.getElementById('pc'), F=D.getElementById('pf'),
        M=D.getElementById('pm'), out=D.getElementById('labOut');
  function fmt(s){return Number(s).toLocaleString('en-US');}
  function run(){
    const ic=+I.value, cpi=+C.value, f=+F.value, mode=M.value;
    const tc=1/f*1e9; // ns
    let lines=['IC = '+fmt(ic)+' instructions','CPI = '+cpi,'f  = '+(f/1e9)+' GHz  →  Tc = '+tc.toFixed(3)+' ns',''];
    if(mode==='mix'){
      // 40% ADD(2), 40% LW(4), 20% BEQ(2)
      const avg=0.4*2+0.4*4+0.2*2;
      lines.push('Mix: 40% ADD(2) + 40% LW(4) + 20% BEQ(2)');
      lines.push('Avg CPI = 0.4*2 + 0.4*4 + 0.2*2 = '+avg.toFixed(2));
      const cycles=ic*avg, t=cycles*tc/1e6;
      lines.push('Cycles = '+fmt(cycles)+'  →  T = '+t.toFixed(3)+' ms');
    }else if(mode==='pipe'){
      const k=5, cycles=k+(ic-1), t=cycles*tc;
      lines.push('Pipeline stages k = '+k);
      lines.push('Cycles = k + (n-1) = '+k+' + ('+fmt(ic)+'-1) = '+fmt(cycles));
      lines.push('T = '+fmt(cycles)+' * '+tc.toFixed(3)+' ns = '+(t/1e6).toFixed(4)+' ms  ('+t.toFixed(1)+' ns)');
    }else{
      const cycles=ic*cpi, t=cycles*tc/1e6;
      lines.push('Step 1: cycles = IC * CPI = '+fmt(ic)+' * '+cpi+' = '+fmt(cycles));
      lines.push('Step 2: T = cycles * Tc = '+fmt(cycles)+' * '+tc.toFixed(3)+' ns');
      lines.push('Step 3: T = '+(t/1000).toFixed(6)+' s = '+t.toFixed(3)+' ms');
      lines.push('Check: IC*CPI/f = '+(ic*cpi/f*1000).toFixed(3)+' ms');
    }
    lines.push('', 'Remember: compare designs by CPI × Tc, not by CPI or f alone.');
    out.textContent=lines.join('\n');
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{I.value='1000000';C.value='1.5';F.value='1000000000';M.value='basic';out.textContent='—';});
  run();
})();
""",
}
