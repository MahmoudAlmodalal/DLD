# -*- coding: utf-8 -*-
"""Lecture 11 — Synchronous Sequential Logic, Latches, Flip-Flops & Registers (slides 1–33)."""

LECTURE = {
    "num": 11,
    "title_ar": "المنطق التتابعي المتزامن: المزلاجات والقلاّبات والسجلات",
    "title_en": "Synchronous Sequential Logic — Latches, Flip-Flops & Registers",
    "slides": 33,
    "topics": ["Sequential Logic", "State Variables", "Clock", "SR Latch", "D Latch", "D Flip-Flop", "Register"],
    "objectives": [
        "التمييز بين المنطق التركيبي والمنطق التتابعي من حيث الاعتماد على الماضي ووجود الذاكرة.",
        "تعريف الحالة <span class='en'>(state)</span> ومتغيرات الحالة وشرح دور التغذية الراجعة في الدائرة التتابعية.",
        "التفريق بين التشغيل المتزامن <span class='en'>(synchronous)</span> وغير المتزامن <span class='en'>(asynchronous)</span> ودور النبضة الساعية.",
        "تحليل مزلاج <span class='en'>SR</span> ببوابات <span class='en'>NOR</span> و<span class='en'>NAND</span> وتتبّع حالات الضبط وإعادة الضبط والحالة الممنوعة.",
        "تتبّع مزلاج <span class='en'>D</span> الحسّاس للمستوى وقلاّب <span class='en'>D</span> الحسّاس للحافة، وتكوين السجل من قلاّبات مشتركة الساعة.",
    ],
    "pages": [
        {
            "title_ar": "المنطق التركيبي مقابل المنطق التتابعي",
            "title_en": "Combinational vs Sequential Logic — slides 1–6",
            "blocks": [
                ("p", "الدوائر التي درسناها سابقاً <b>تركيبية</b> <span class='en'>(combinational)</span>: مخرجاتها تعتمد فقط وفوراً على مدخلاتها الحالية، وليس لديها ذاكرة. أما المنطق <b>التتابعي</b> <span class='en'>(sequential)</span> فمخرجاته تعتمد على <b>المدخلات الحالية والقيم السابقة</b> معاً؛ لذلك يمتلك قدرة على التذكّر <span class='en'>(memory)</span>."),
                ("cols", [
                    [("note", "sky", "<b>أين يظهر التتابع؟</b><ul class='clean'><li>الهواتف وأجهزة الملاحة.</li><li>الحاسبات والكاميرات الرقمية.</li><li>مشغّلات الوسائط والأجهزة الاستهلاكية.</li><li>كل جهاز يخزّن أو يسترجع معلومات ثنائية.</li></ul>", "أجهزة رقمية")],
                    [("note", "green", "<b>الحالة <span class='en'>(state)</span>:</b> مجموعة من البتات تسمى <b>متغيرات الحالة</b> <span class='en'>(state variables)</span>، وتحتوي كل المعلومات عن الماضي اللازمة لتفسير سلوك الدائرة مستقبلاً.", "الماضي المخزَّن")],
                ], "1fr 1fr"),
                ("svg", """<svg viewBox="0 0 660 170" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c11a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<line x1="330" y1="16" x2="330" y2="158" stroke="#CBD5E1" stroke-dasharray="4 3"/>
<text x="172" y="20" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">COMBINATIONAL LOGIC</text>
<rect x="18" y="40" width="78" height="34" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="57" y="61" fill="#0B2545" font-size="10" text-anchor="middle">INPUTS x</text>
<rect x="128" y="40" width="96" height="34" rx="5" fill="#E8F8EE" stroke="#19A93E"/>
<text x="176" y="61" fill="#14532D" font-size="10" font-weight="700" text-anchor="middle">LOGIC</text>
<rect x="254" y="40" width="62" height="34" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="285" y="61" fill="#0B2545" font-size="10" text-anchor="middle">OUT y</text>
<line x1="98" y1="57" x2="124" y2="57" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11a)"/>
<line x1="226" y1="57" x2="250" y2="57" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11a)"/>
<text x="172" y="104" fill="#475569" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">y = f(x)   —   NO MEMORY</text>
<text x="490" y="20" fill="#0B2545" font-size="11" font-weight="700" text-anchor="middle">SEQUENTIAL LOGIC</text>
<rect x="348" y="40" width="66" height="34" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="381" y="61" fill="#0B2545" font-size="10" text-anchor="middle">INPUTS x</text>
<rect x="444" y="40" width="92" height="34" rx="5" fill="#E8F8EE" stroke="#19A93E"/>
<text x="490" y="61" fill="#14532D" font-size="10" font-weight="700" text-anchor="middle">LOGIC</text>
<rect x="566" y="40" width="72" height="34" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="602" y="61" fill="#0B2545" font-size="10" text-anchor="middle">OUT y</text>
<rect x="444" y="112" width="92" height="32" rx="5" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="490" y="132" fill="#5B21B6" font-size="9.5" text-anchor="middle">STORAGE / STATE</text>
<line x1="416" y1="57" x2="440" y2="57" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11a)"/>
<line x1="538" y1="57" x2="562" y2="57" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11a)"/>
<line x1="490" y1="74" x2="490" y2="108" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#c11a)"/>
<path d="M444,128 Q410,128 410,92 Q410,57 440,57" fill="none" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#c11a)"/>
<text x="490" y="166" fill="#138530" font-size="10" font-family="JetBrains Mono,monospace" text-anchor="middle">y = f(x, present state)   ·   next state = g(x, present state)</text>
</svg>""", "الفرق الجوهري: وجود مسار تخزين وتغذية راجعة"),
                ("table", {"head": [" وجه المقارنة", "Combinational", "Sequential"], "rows": [
                    ["الاعتماد", "المدخلات الحالية فقط", "الحالية + السابقة (الحالة)"],
                    ["الذاكرة", "معدومة", "موجودة في عناصر التخزين"],
                    ["الوصف الزمني", "قيمة لحظية", "تتابع زمني للمدخلات والمخرجات والحالات"],
                    ["المثال", "المجمّع <span class='mono'>adder</span>", "المزلاج والقلاّب والسجل"],
                ], "cls": "compact", "widths": ["24%", "36%", "40%"]}),
                ("note", "amber", "<b>خلاصة الحالة:</b> الدائرة التتابعية إما أن تتذكّر مدخلات سابقة بعينها، أو تختزلها في معلومة أصغر تسمى <b>حالة النظام</b>. هذه الحالة هي التي تُحدد سلوك المستقبل.", "مفهوم الحالة"),
                ("drill", {"title": "تدريب سريع — التركيبي والتتابعي", "items": [
                    ("مخرج الدائرة التركيبية يعتمد على؟", "المدخلات الحالية فقط"),
                    ("ما اسم البتات التي تخزّن الماضي؟", "<span class='en'>state variables</span> — متغيرات الحالة"),
                    ("هل المجمّع دائرة تتابعية؟", "لا، تركيبية"),
                    ("ما المقصود بالحالة؟", "كل معلومات الماضي اللازمة للمستقبل")]}),
            ],
            "traps": [
                "ظن أن الدائرة التركيبية «تتذكّر» بسبب تأخير البوابات — التأخير ليس ذاكرة.",
                "اعتبار متغير الحالة نفسه هو المخرج؛ المخرج دالة فيه وليس هو إياه.",
                "حذف مسار التغذية الراجعة عند رسم الدائرة التتابعية.",
            ],
            "memory": [
                "تركيبي = f(الحالي) · تتابعي = f(الحالي + الحالة).",
                "الحالة = متغيرات بتّية تختزل كل ما مضى.",
                "الدائرة التتابعية = منطق تركيبي + عناصر تخزين + تغذية راجعة.",
            ],
        },
        {
            "title_ar": "متغيرات الحالة والدائرة ذات التغذية الراجعة",
            "title_en": "State Variables & Feedback Structure — slides 7–9",
            "blocks": [
                ("p", "تتكوّن الدائرة التتابعية من <b>دائرة تركيبية</b> تُوصَل بها <b>عناصر تخزين</b> لتشكّل مسار تغذية راجعة <span class='en'>(feedback path)</span>. المعلومة الثنائية المخزّنة في أي لحظة هي <b>حالة الدائرة</b> في تلك اللحظة، وتسمى أيضاً <b>الحالة الحالية</b> <span class='en'>(present state)</span>."),
                ("formula", "Output = f(Inputs , Present State) &nbsp;·&nbsp; Next State = g(Inputs , Present State)"),
                ("svg", """<svg viewBox="0 0 660 178" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c11b" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<rect x="20" y="44" width="96" height="42" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="68" y="63" fill="#0B2545" font-size="10" text-anchor="middle">EXTERNAL</text><text x="68" y="78" fill="#0B2545" font-size="10" text-anchor="middle">INPUTS</text>
<rect x="188" y="34" width="190" height="70" rx="7" fill="#E8F8EE" stroke="#19A93E"/>
<text x="283" y="56" fill="#14532D" font-size="11" font-weight="700" text-anchor="middle">COMBINATIONAL LOGIC</text>
<text x="283" y="76" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">computes outputs + next state</text>
<text x="283" y="94" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">from x and present state</text>
<rect x="452" y="44" width="86" height="42" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="495" y="70" fill="#0B2545" font-size="10" text-anchor="middle">OUTPUTS</text>
<rect x="188" y="132" width="190" height="34" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="283" y="154" fill="#5B21B6" font-size="10" font-weight="700" text-anchor="middle">STORAGE ELEMENTS (FLIP-FLOPS)</text>
<line x1="118" y1="65" x2="184" y2="65" stroke="#0B2545" stroke-width="1.6" marker-end="url(#c11b)"/>
<line x1="380" y1="65" x2="448" y2="65" stroke="#0B2545" stroke-width="1.6" marker-end="url(#c11b)"/>
<line x1="283" y1="104" x2="283" y2="128" stroke="#6D28D9" stroke-width="1.6" marker-end="url(#c11b)"/>
<text x="296" y="122" fill="#6D28D9" font-size="8.5">next state</text>
<path d="M188,149 Q140,149 140,110 Q140,88 184,88" fill="none" stroke="#6D28D9" stroke-width="1.6" marker-end="url(#c11b)"/>
<text x="142" y="128" fill="#6D28D9" font-size="8.5">present state</text>
<text x="585" y="85" fill="#475569" font-size="9" text-anchor="middle">clock decides WHEN</text>
<text x="585" y="103" fill="#475569" font-size="9" text-anchor="middle">inputs decide WHAT</text>
<text x="330" y="176" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">at each clock pulse: present state ← next state</text>
</svg>""", "الحالة الحالية تعود من عناصر التخزين إلى المنطق التركيبي"),
                ("cols", [
                    [("example", {"title": "مثال — تتبّع حالة بت واحد", "en": "Q⁺ = x when x=1, else hold", "steps": [
                        "نفترض القاعدة: إذا كانت <span class='mono'>x=1</span> نكتب <span class='mono'>Q⁺=1</span>، وإلا يبقى <span class='mono'>Q</span> على حاله.",
                        "البداية <span class='mono'>Q=0</span>؛ المدخل <span class='mono'>x=1</span> ⇒ <span class='mono'>Q⁺=1</span>.",
                        "المدخل التالي <span class='mono'>x=0</span> ⇒ نُبقي <span class='mono'>Q=1</span> (لا تغيير).",
                        "المدخل <span class='mono'>x=1</span> ⇒ <span class='mono'>Q⁺=1</span>؛ سلسلة الحالات: <span class='mono'>0 → 1 → 1 → 1</span>.",
                    ], "answer": "التتابع: <span class='mono'>Q = 0,1,1,1</span>"})],
                    [("note", "sky", "<b>دور النبضة:</b> الخارج يُحسب فوراً من المدخلات والحالة الحالية، أما الحالة الجديدة فلا تُكتب في عنصر التخزين إلا عند وصول النبضة الساعية.", "متى يتغيّر؟")],
                ], "1.25fr 1fr"),
                ("table", {"head": ["الرمز", "المعنى", "الإنجليزية"], "rows": [
                    ["<span class='mono'>Q(t)</span>", "الحالة الحالية قبل النبضة", "<span class='en'>present state</span>"],
                    ["<span class='mono'>Q(t+1)</span>", "الحالة التالية بعد النبضة", "<span class='en'>next state</span>"],
                    ["<span class='mono'>x</span>", "المدخل الخارجي", "<span class='en'>external input</span>"],
                    ["<span class='mono'>y</span>", "المخرج", "<span class='en'>output</span>"],
                ], "cls": "compact", "widths": ["22%", "48%", "30%"]}),
                ("drill", {"title": "تدريب سريع — الحالة والتغذية الراجعة", "items": [
                    ("ما الذي يخزّن الحالة؟", "عناصر التخزين مثل القلاّب"),
                    ("الحالة قبل النبضة تسمى؟", "<span class='en'>present state</span>"),
                    ("الحالة بعد النبضة تسمى؟", "<span class='en'>next state</span>"),
                    ("ما الذي يربط المخزّن بالمنطق؟", "مسار التغذية الراجعة")]}),
            ],
            "traps": [
                "اعتبار الحالة التالية هي نفسها الحالة الحالية قبل النبضة.",
                "تجاهل أن المخرج يُحسب من الحالة الحالية لا من القيمة القادمة.",
                "رسم التغذية الراجعة من المخرج بدل من عنصر التخزين.",
            ],
            "memory": [
                "Output = f(x, present state).",
                "Next state = g(x, present state).",
                "الحالة تُحدَّث عند النبضة فقط.",
            ],
        },
        {
            "title_ar": "التزامن وغير التزامن والساعة",
            "title_en": "Synchronous vs Asynchronous & the Clock — slides 10–12",
            "blocks": [
                ("p", "تُصنَّف الدوائر التتابعية بحسب <b>توقيت إشاراتها</b>. في الدائرة <b>المتزامنة</b> <span class='en'>(synchronous)</span> يُعرَّف السلوك عند لحظات منفصلة من الزمن بواسطة ساعة عامة <span class='en'>(global clock)</span>. أما <b>غير المتزامنة</b> <span class='en'>(asynchronous)</span> فيعتمد سلوكها على أي لحظة وعلى <b>ترتيب</b> تغيّر المدخلات، وتعمل بلا ساعة أو بأكثر من ساعة."),
                ("table", {"head": [" وجه المقارنة", "Synchronous", "Asynchronous"], "rows": [
                    ["المرجع الزمني", "ساعة واحدة مشتركة", "لا ساعة أو أكثر من ساعة"],
                    ["لحظة التغيّر", "لحظات منفصلة (حافة النبضة)", "أي لحظة وترتيب التغيّر مهم"],
                    ["الاستقرار", "أسهل في التصميم والتحقق", "حسّاس للتسابق <span class='en'>(race)</span>"],
                    ["الاستخدام", "الأكثر شيوعاً عملياً", "دوائر خاصة صغيرة"],
                ], "cls": "compact", "widths": ["26%", "37%", "37%"]}),
                ("svg", """<svg viewBox="0 0 660 166" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">Periodic clock train — state updates only at rising edges</text>
<polyline points="60,120 120,120 120,52 180,52 180,120 240,120 240,52 300,52 300,120 360,120 360,52 420,52 420,120 480,120 480,52 540,52 540,120 600,120"
 fill="none" stroke="#1D4E89" stroke-width="2"/>
<text x="22" y="90" fill="#0B2545" font-size="11" font-family="JetBrains Mono,monospace">CLK</text>
<g stroke="#DC2626" stroke-width="1" stroke-dasharray="3 3"><line x1="120" y1="44" x2="120" y2="126"/><line x1="240" y1="44" x2="240" y2="126"/><line x1="360" y1="44" x2="360" y2="126"/><line x1="480" y1="44" x2="480" y2="126"/></g>
<g fill="#DC2626" font-size="9" text-anchor="middle"><text x="120" y="38">↑ update</text><text x="240" y="38">↑ update</text><text x="360" y="38">↑ update</text><text x="480" y="38">↑ update</text></g>
<text x="330" y="148" fill="#475569" font-size="9.5" text-anchor="middle">The clock decides WHEN computation happens; the other inputs decide WHAT changes.</text>
<text x="330" y="163" fill="#138530" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">clk · clock · periodic train of pulses</text>
</svg>""", "النبضات الساعية ونقاط التحديث"),
                ("cols", [
                    [("note", "green", "<b>مولّد الساعة:</b> جهاز توقيت <span class='en'>(clock generator)</span> ينتج نبضات ساعة على شكل قطار دوري، تُوزَّع على كل عناصر التخزين.", "مولّد الساعة")],
                    [("note", "amber", "<b>ماذا ومتى:</b> النبضة تحدد <b>متى</b> يحدث النشاط، والمدخلات الخارجية تحدد <b>ماذا</b> سيُخزَّن فعلياً في تلك اللحظة.", "ماذا ومتى")],
                ], "1fr 1fr"),
                ("example", {"title": "مثال — جمع وتخزين عددين عند النبضة", "en": "Clocked sequential operation", "steps": [
                    "المعطى: <span class='mono'>A=1, B=0</span> ⇒ المجمّع ثلاثي البتات يحسب <span class='mono'>Sum=1</span> مباشرة.",
                    "عند النبضة الأولى يُخزَّن <span class='mono'>Q=1</span> في القلاّب.",
                    "يتغيّر المدخل إلى <span class='mono'>A=1, B=1</span> ⇒ <span class='mono'>Sum=0</span> مع حمل <span class='mono'>carry=1</span>؛ <span class='mono'>Q</span> السابق ما زال 1.",
                    "عند النبضة الثانية يُحدَّث <span class='mono'>Q=0</span>. سلسلة القيم المخزّنة: <span class='mono'>1 → 0</span>.",
                ], "answer": "التخزين يتم عند النبضات: <span class='mono'>Q = 1 ثم 0</span>"}),
                ("drill", {"title": "تدريب سريع — الساعة", "items": [
                    ("الدائرة المتزامنة تستخدم؟", "ساعة عامة واحدة"),
                    ("ما الذي يحدد متى يحدث التحديث؟", "النبضة الساعية"),
                    ("غير المتزامن يعتمد أيضاً على؟", "ترتيب تغيّر المدخلات"),
                    ("كيف يُسمى قطار النبضات؟", "<span class='en'>periodic train of clock pulses</span>")]}),
            ],
            "traps": [
                "القول إن المدخل يتغيّر فقط عند النبضة؛ بل يتغيّر في أي وقت، والتخزين هو الذي يقيده.",
                "اعتبار كل دائرة تتابعية متزامنة بالضرورة.",
                "نسيان أن ترتيب تغيّر المدخلات مهم في الدوائر غير المتزامنة.",
            ],
            "memory": [
                "متزامن = لحظات منفصلة + ساعة عامة.",
                "غير متزامن = أي لحظة + ترتيب المدخلات.",
                "الساعة تحدد متى · المدخلات تحدد ماذا.",
            ],
        },
        {
            "title_ar": "القلاّب والدوائر التتابعية المُساعة",
            "title_en": "Flip-Flops & Clocked Sequential Circuits — slides 13–16",
            "blocks": [
                ("p", "عناصر التخزين المستخدمة في الدوائر التتابعية المُساعة تُسمى <b>القلاّبات</b> <span class='en'>(flip-flops)</span>. القلاّب جهاز ثنائي يستطيع تخزين <b>بت واحد</b>، وفي حالته المستقرة يكون مخرجه إما <span class='mono'>0</span> أو <span class='mono'>1</span>. ويُبنى من <b>المزالج</b> <span class='en'>(latches)</span> التي تعمل بمستوى الإشارة، بينما يعمل القلاّب بحافة الإشارة."),
                ("svg", """<svg viewBox="0 0 660 156" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<rect x="204" y="26" width="208" height="96" rx="8" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.6"/>
<text x="308" y="50" fill="#5B21B6" font-size="11" font-weight="700" text-anchor="middle">D FLIP-FLOP</text>
<text x="308" y="70" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">stores one bit</text>
<text x="308" y="105" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">Q = D at rising edge</text>
<text x="168" y="64" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">D</text>
<line x1="180" y1="60" x2="202" y2="60" stroke="#0B2545" stroke-width="1.6"/>
<text x="168" y="104" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">CLK</text>
<line x1="180" y1="100" x2="202" y2="100" stroke="#0B2545" stroke-width="1.6"/>
<path d="M214,96 L214,104 L222,100 z" fill="#6D28D9"/>
<text x="424" y="64" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">Q</text>
<line x1="412" y1="60" x2="444" y2="60" stroke="#0B2545" stroke-width="1.6"/>
<text x="424" y="104" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">Q'</text>
<line x1="412" y1="100" x2="444" y2="100" stroke="#0B2545" stroke-width="1.6"/>
<text x="530" y="60" fill="#138530" font-size="9" font-family="JetBrains Mono,monospace">triangle = edge-triggered</text>
<text x="330" y="146" fill="#475569" font-size="9.5" text-anchor="middle">A clocked sequential circuit may use many flip-flops — one for every stored bit.</text>
</svg>""", "رمز القلاّب ومثلّث الحافة"),
                ("table", {"head": [" العنصر", "المزلاج <span class='en'>Latch</span>", "القلاّب <span class='en'>Flip-Flop</span>"], "rows": [
                    ["المحفّز", "مستوى الإشارة <span class='en'>level</span>", "حافة الإشارة <span class='en'>edge</span>"],
                    ["زمن التحديث", "طوال فترة المستوى الفعّال", "عند الحافة فقط"],
                    ["العلاقة", "لبنة أساسية", "يُبنى من مزالج"],
                    ["مثال", "<span class='en'>D latch</span>", "<span class='en'>D flip-flop</span>"],
                ], "cls": "compact", "widths": ["24%", "38%", "38%"]}),
                ("note", "sky", "<b>قاعدة التحديث:</b> القيمة التي تُخزَّن في القلاّب عند النبضة تُحدد من مدخلات الدائرة أو من القيم المخزّنة حالياً أو منهما معاً، ثم تُحدَّث عند وصول النبضة.", "تحديث القلاّب"),
                ("note", "violet", "<b>تتابع البناء:</b> بوابة ⇒ مزلاج <span class='en'>SR</span> ⇒ مزلاج <span class='en'>D</span> ⇒ قلاّب <span class='en'>D</span> ⇒ سجل. كل عنصر يخزّن بتاً واحداً، ويُجمع عدة عناصر لتخزين كلمة كاملة.", "من البوابة إلى السجل"),
                ("note", "red", "<b>رمز مهم في الامتحان:</b> المثلّث الصغير عند مدخل الساعة يعني أن العنصر <b>حسّاس للحافة</b> <span class='en'>(edge-triggered)</span> وليس حسّاساً للمستوى.", "المثلّث"),
                ("note", "amber", "<b>تذكير بالحالة المستقرة:</b> مخرج القلاّب في حالة مستقرة هو <span class='mono'>0</span> أو <span class='mono'>1</span> فقط، ولا يتغير بين الحواف؛ أي تغيير في المدخلات ينتظر الحافة التالية ليُكتب.", "الحالة المستقرة"),
                ("drill", {"title": "تدريب سريع — القلاّبات", "items": [
                    ("كم بتاً يخزّن القلاّب الواحد؟", "بت واحد"),
                    ("المزلاج يعمل بمستوى أم حافة؟", "بمستوى الإشارة"),
                    ("ماذا يعني المثلث عند <span class='mono'>CLK</span>؟", "<span class='en'>edge-triggered</span>"),
                    ("كيف يُبنى القلاّب؟", "من مزالج مترابطة")]}),
            ],
            "traps": [
                "ظن أن القلاّب يخزّن أكثر من بت واحد.",
                "اعتبار المزلاج والقلاّب نفس الشيء؛ الأول بمستوى والثاني بحافة.",
                "تجاهل أن المخرجات قد تُحسب من القيم المخزّنة لا من المدخلات فقط.",
            ],
            "memory": [
                "Flip-flop = volatile one-bit storage.",
                "Latch = level-sensitive · Flip-flop = edge-triggered.",
                "المثلث عند الساعة = حسّاس للحافة.",
            ],
        },
        {
            "title_ar": "مزلاج <span class='en'>SR</span> ببوابات <span class='en'>NOR</span> المتقاطعة",
            "title_en": "SR Latch with Cross-Coupled NOR Gates — slides 17–18",
            "blocks": [
                ("p", "مزلاج <span class='en'>SR</span> دائرة بمدخلين: <span class='mono'>S</span> للضبط <span class='en'>(set)</span> و<span class='mono'>R</span> لإعادة الضبط <span class='en'>(reset)</span>. يُبنى من بوابتي <span class='en'>NOR</span> <b>متقاطعتين</b> <span class='en'>(cross-coupled)</span>: مخرج كل بوابة يعود كمدخل للبوابة الأخرى، ويخرج <span class='mono'>Q</span> ومكمله <span class='mono'>Q'</span>."),
                ("svg", """<svg viewBox="0 0 660 180" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c11c" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">Cross-coupled NOR SR latch (active-high inputs)</text>
<rect x="238" y="30" width="86" height="52" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="281" y="62" fill="#0B2545" font-size="14" font-weight="700" text-anchor="middle">NOR</text>
<rect x="238" y="122" width="86" height="52" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="281" y="154" fill="#0B2545" font-size="14" font-weight="700" text-anchor="middle">NOR</text>
<circle cx="330" cy="56" r="5" fill="#fff" stroke="#1D4E89" stroke-width="1.4"/>
<circle cx="330" cy="148" r="5" fill="#fff" stroke="#1D4E89" stroke-width="1.4"/>
<text x="150" y="48" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">S</text>
<line x1="162" y1="44" x2="234" y2="44" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11c)"/>
<text x="150" y="140" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">R</text>
<line x1="162" y1="136" x2="234" y2="136" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11c)"/>
<line x1="336" y1="56" x2="450" y2="56" stroke="#0B2545" stroke-width="1.5"/>
<line x1="336" y1="148" x2="450" y2="148" stroke="#0B2545" stroke-width="1.5"/>
<text x="470" y="61" fill="#0B2545" font-size="13" font-family="JetBrains Mono,monospace">Q</text>
<text x="470" y="153" fill="#0B2545" font-size="13" font-family="JetBrains Mono,monospace">Q'</text>
<path d="M392,56 L392,72 L214,72 L214,68" fill="none" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#c11c)"/>
<path d="M392,148 L392,132 L214,132 L214,136" fill="none" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#c11c)"/>
<text x="330" y="100" fill="#6D28D9" font-size="9" text-anchor="middle">cross-coupled feedback</text>
<text x="330" y="174" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">Q = (R + Q')'      Q' = (S + Q)'</text>
</svg>""", "بوابتا <span class='en'>NOR</span> متقاطعتان"),
                ("table", {"head": ["<span class='mono'>S</span>", "<span class='mono'>R</span>", "<span class='mono'>Q</span>", "<span class='mono'>Q'</span>", "الحالة"], "rows": [
                    ["<span class='mono'>0</span>", "<span class='mono'>0</span>", "يحفظ السابق", "يحفظ السابق", "<span class='en'>hold</span> — تذكر"],
                    ["<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='en'>set</span> — ضبط"],
                    ["<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='en'>reset</span> — إعادة"],
                    ["<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='en'>forbidden</span> — ممنوعة"],
                ], "cls": "compact", "widths": ["12%", "12%", "20%", "20%", "36%"]}),
                ("note", "violet", "<b>تحقق ذاتي سريع:</b> عوّض في المعادلتين <span class='mono'>Q=(R+Q')'</span> و<span class='mono'>Q'=(S+Q)'</span>. متى كانت <span class='mono'>S=1,R=0</span> نحصل على <span class='mono'>Q=1</span>، ومتى كانت <span class='mono'>S=0,R=1</span> نحصل على <span class='mono'>Q'=1</span>. أما <span class='mono'>1,1</span> فتُجبر المخرجين على الصفر معاً، وهو دليل على المنع.", "تحقق بالمعادلة"),
                ("example", {"title": "مثال — تتبّع كامل لحالات مزلاج <span class='en'>SR</span>", "en": "Step-by-step state progression", "steps": [
                    "البداية: <span class='mono'>S=R=0</span> ولنفرض <span class='mono'>Q=0, Q'=1</span> (حالة إعادة الضبط).",
                    "نرفع <span class='mono'>S=1, R=0</span>: بوابة <span class='en'>NOR</span> العليا تُخرج <span class='mono'>Q=1</span>، فيصبح <span class='mono'>Q'=0</span> ⇒ حالة الضبط.",
                    "نُعيد <span class='mono'>S=0, R=0</span>: يبقى <span class='mono'>Q=1, Q'=0</span> لأن المزلاج يتذكّر آخر إشارة فاعلة.",
                    "نرفع <span class='mono'>R=1, S=0</span>: تُخرج البوابة السفلى <span class='mono'>Q'=1</span> فيصبح <span class='mono'>Q=0</span> ⇒ حالة إعادة الضبط.",
                    "نُعيد <span class='mono'>R=0</span>: يبقى <span class='mono'>Q=0, Q'=1</span>. سلسلة الحالات: <span class='mono'>reset → set → set → reset → reset</span>.",
                ], "answer": "التتبّع الكامل: <span class='mono'>(S,R)=(0,0)→(1,0)→(0,0)→(0,1)→(0,0)</span> يقابله <span class='mono'>Q=0→1→1→0→0</span>"}),
                ("note", "amber", "<b>الشرط الطبيعي:</b> يبقى المدخلان <span class='mono'>0,0</span> ما لم نرد تغيير الحالة. عند الضبط يجب أن يعود <span class='mono'>S</span> إلى <span class='mono'>0</span> قبل أي تغيير آخر لتجنّب الحالة غير المعرّفة.", "التشغيل الطبيعي"),
                ("drill", {"title": "تدريب سريع — مزلاج <span class='en'>SR</span>", "items": [
                    ("<span class='mono'>S=1,R=0</span> يعطي؟", "<span class='mono'>Q=1,Q'=0</span> — ضبط"),
                    ("<span class='mono'>S=0,R=1</span> يعطي؟", "<span class='mono'>Q=0,Q'=1</span> — إعادة"),
                    ("المدخلان <span class='mono'>0,0</span> يعنيان؟", "الحفظ <span class='en'>hold</span>"),
                    ("أي تركيبة ممنوعة في <span class='en'>NOR</span>؟", "<span class='mono'>S=R=1</span>")]}),
            ],
            "traps": [
                "اعتبار <span class='mono'>S=R=0</span> حالة ممنوعة — الصحيح أنها حالة الحفظ الطبيعية.",
                "توقّع أن تكون <span class='mono'>Q</span> و<span class='mono'>Q'</span> متكاملتين دائماً؛ في الحالة الممنوعة كلاهما صفر.",
                "رفع <span class='mono'>R=1</span> قبل إعادة <span class='mono'>S</span> إلى الصفر.",
            ],
            "memory": [
                "<span class='en'>NOR latch</span>: <span class='mono'>S=1</span> ضبط · <span class='mono'>R=1</span> إعادة · <span class='mono'>00</span> حفظ.",
                "الحالة الممنوعة: <span class='mono'>S=R=1</span> ⇒ <span class='mono'>Q=Q'=0</span>.",
                "المخرجان متكاملان في الحالتين المفيدتين فقط.",
            ],
        },
        {
            "title_ar": "الحالة غير المعرّفة في مزلاج <span class='en'>NOR</span>",
            "title_en": "Undefined & Forbidden States of the NOR SR Latch — slides 19–21",
            "blocks": [
                ("p", "عند تطبيق <span class='mono'>1</span> على <span class='mono'>S</span> و<span class='mono'>R</span> معاً في مزلاج <span class='en'>NOR</span>، تُجبر كل من البوابتين <span class='mono'>0</span>، فيصبح <span class='mono'>Q=Q'=0</span> — وهذا يخالف شرط أن يكون المخرجان متكاملين. وإذا أُعيد المدخلان إلى <span class='mono'>0</span> في اللحظة نفسها، فإن الحالة النهائية تعتمد على <b>ترتيب</b> العودة، فتكون غير متوقّعة <span class='en'>(undefined)</span> أو غير مستقرة <span class='en'>(metastable)</span>. لذلك هذه التركيبة <b>ممنوعة</b> عملياً."),
                ("svg", """<svg viewBox="0 0 660 186" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="16" fill="#0B2545" font-size="11" font-weight="700">SR latch timing — set, hold, reset, hold, forbidden, then ambiguous</text>
<g fill="#0B2545" font-size="11" font-family="JetBrains Mono,monospace"><text x="18" y="58">S</text><text x="18" y="92">R</text><text x="18" y="126">Q</text><text x="18" y="160">Q'</text></g>
<g stroke="#E2E8F0" stroke-width="1"><line x1="80" y1="30" x2="80" y2="172"/><line x1="176" y1="30" x2="176" y2="172"/><line x1="272" y1="30" x2="272" y2="172"/><line x1="368" y1="30" x2="368" y2="172"/><line x1="464" y1="30" x2="464" y2="172"/><line x1="560" y1="30" x2="560" y2="172"/></g>
<polyline points="80,50 176,50 176,42 272,42 272,50 368,50 368,34 464,34 464,50 560,50" fill="none" stroke="#1D4E89" stroke-width="2"/>
<polyline points="80,84 272,84 272,76 368,76 368,84 464,84 464,68 560,68" fill="none" stroke="#1D4E89" stroke-width="2"/>
<polyline points="80,118 176,118 176,110 368,110 368,126 464,126" fill="none" stroke="#19A93E" stroke-width="2"/>
<polyline points="464,126 560,126" fill="none" stroke="#DC2626" stroke-width="2" stroke-dasharray="5 4"/>
<polyline points="80,152 176,152 176,160 368,160 368,144 464,144" fill="none" stroke="#19A93E" stroke-width="2"/>
<polyline points="464,144 560,144" fill="none" stroke="#DC2626" stroke-width="2" stroke-dasharray="5 4"/>
<text x="520" y="122" fill="#DC2626" font-size="12" font-family="JetBrains Mono,monospace">?</text>
<text x="520" y="156" fill="#DC2626" font-size="12" font-family="JetBrains Mono,monospace">?</text>
<g fill="#475569" font-size="8.5" text-anchor="middle"><text x="128" y="182">SET</text><text x="224" y="182">HOLD</text><text x="320" y="182">RESET</text><text x="416" y="182">HOLD</text><text x="512" y="182">FORBIDDEN</text></g>
<text x="430" y="28" fill="#B45309" font-size="9">S=R=1 forces both outputs to 0 — release order decides the result</text>
</svg>""", "الانتقال من الضبط إلى الحظر ثم اللاتعرّف"),
                ("table", {"head": ["الفترة", "<span class='mono'>S</span>", "<span class='mono'>R</span>", "<span class='mono'>Q</span>", "<span class='mono'>Q'</span>", "الوصف"], "rows": [
                    ["<span class='mono'>t₀</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='en'>set</span>"],
                    ["<span class='mono'>t₁</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='en'>hold</span>"],
                    ["<span class='mono'>t₂</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='en'>reset</span>"],
                    ["<span class='mono'>t₃</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='en'>hold</span>"],
                    ["<span class='mono'>t₄</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='en'>forbidden</span>"],
                    ["<span class='mono'>t₅</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "?", "?", "<span class='en'>undefined</span>"],
                ], "cls": "compact", "widths": ["12%", "12%", "12%", "16%", "16%", "32%"]}),
                ("example", {"title": "مثال — لماذا الحالة بعد الحظر غير معرّفة؟", "en": "Release order matters", "steps": [
                    "البداية <span class='mono'>Q=1, Q'=0</span>. نطبّق <span class='mono'>S=R=1</span> ⇒ <span class='mono'>Q=Q'=0</span>.",
                    "الحالة الأولى: إذا عاد <span class='mono'>R</span> إلى <span class='mono'>0</span> أولاً بينما <span class='mono'>S=1</span>، فإن بوابة <span class='en'>NOR</span> العليا تفرض <span class='mono'>Q=1</span> ⇒ النهاية حالة ضبط.",
                    "الحالة الثانية: إذا عاد <span class='mono'>S</span> إلى <span class='mono'>0</span> أولاً بينما <span class='mono'>R=1</span>، فإن البوابة السفلى تفرض <span class='mono'>Q'=1</span> ⇒ النهاية حالة إعادة.",
                    "نفس المدخلات النهائية <span class='mono'>(0,0)</span> أعطت نتيجتين مختلفتين ⇒ الحالة <span class='en'>undefined</span>، ولهذا يُمنع <span class='mono'>S=R=1</span>.",
                ], "answer": "الترتيب يحدد النتيجة: ضبط أو إعادة — لذلك التركيبة ممنوعة", "warn": "لو عاد المدخلان معاً تماماً قد تدخل الدائرة في حالة استقرار غير مؤكدة <span class='en'>(metastability)</span>."}),
                ("note", "red", "<b>قاعدة ذهبية:</b> بعد رفع <span class='mono'>S=1</span> للضبط، يجب أن يعود إلى <span class='mono'>0</span> <b>قبل</b> رفع <span class='mono'>R</span>. وبعد رفع <span class='mono'>R</span> يعود إلى <span class='mono'>0</span> قبل أي ضبط جديد.", "تجنّب اللاتعرّف"),
                ("drill", {"title": "تدريب سريع — الحالة الممنوعة", "items": [
                    ("ماذا يحدث عند <span class='mono'>S=R=1</span>؟", "<span class='mono'>Q=Q'=0</span> — ممنوع"),
                    ("لماذا النتيجة غير معرّفة؟", "لأن ترتيب العودة إلى الصفر يحددها"),
                    ("هل <span class='mono'>Q</span> و<span class='mono'>Q'</span> متكاملان هنا؟", "لا، كلاهما صفر"),
                    ("ما الإجراء الوقائي؟", "إعادة المدخل الفاعل إلى الصفر قبل تغيير الآخر")]}),
            ],
            "traps": [
                "القول إن <span class='mono'>S=R=1</span> يعطي <span class='mono'>Q=Q'=1</span> — هذا خاص بمزلاج <span class='en'>NAND</span>.",
                "اعتبار أن العودة المتزامنة تعطي حالة مؤكدة دائماً.",
                "نسيان أن الحالة الممنوعة تخالف شرط التكامل بين <span class='mono'>Q</span> و<span class='mono'>Q'</span>.",
            ],
            "memory": [
                "<span class='en'>NOR latch</span>: <span class='mono'>11</span> ⇒ <span class='mono'>Q=Q'=0</span> ممنوع.",
                "العودة من <span class='mono'>11</span> إلى <span class='mono'>00</span> ⇒ نتيجة <span class='en'>non-deterministic</span>.",
                "الوقاية: مدخل واحد فاعل في كل مرة.",
            ],
        },
        {
            "title_ar": "مزلاج <span class='en'>SR</span> ببوابات <span class='en'>NAND</span> المتقاطعة",
            "title_en": "SR Latch with Cross-Coupled NAND Gates — slides 22–23",
            "blocks": [
                ("p", "في مزلاج <span class='en'>NAND</span> تتقاطع بوابتا <span class='en'>NAND</span> بدل <span class='en'>NOR</span>، وتكون المدخلات <b>فاعلة بالصفر</b> <span class='en'>(active-low)</span>. الحالة الطبيعية هي <span class='mono'>S=R=1</span>، وتطبيق <span class='mono'>0</span> على <span class='mono'>S</span> يُدخل المزلاج حالة الضبط <span class='mono'>Q=1</span>. أما التركيبة <b>الممنوعة</b> فهي <span class='mono'>S=R=0</span> لأنها تجعل <span class='mono'>Q=Q'=1</span>."),
                ("svg", """<svg viewBox="0 0 660 180" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c11d" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">Cross-coupled NAND SR latch (active-low inputs)</text>
<rect x="238" y="30" width="86" height="52" rx="5" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="281" y="62" fill="#5B21B6" font-size="14" font-weight="700" text-anchor="middle">NAND</text>
<rect x="238" y="122" width="86" height="52" rx="5" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="281" y="154" fill="#5B21B6" font-size="14" font-weight="700" text-anchor="middle">NAND</text>
<circle cx="230" cy="44" r="4" fill="#fff" stroke="#6D28D9" stroke-width="1.3"/>
<circle cx="230" cy="136" r="4" fill="#fff" stroke="#6D28D9" stroke-width="1.3"/>
<circle cx="330" cy="56" r="5" fill="#fff" stroke="#6D28D9" stroke-width="1.4"/>
<circle cx="330" cy="148" r="5" fill="#fff" stroke="#6D28D9" stroke-width="1.4"/>
<text x="152" y="48" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">S'</text>
<line x1="166" y1="44" x2="226" y2="44" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11d)"/>
<text x="152" y="140" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">R'</text>
<line x1="166" y1="136" x2="226" y2="136" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11d)"/>
<line x1="336" y1="56" x2="450" y2="56" stroke="#0B2545" stroke-width="1.5"/>
<line x1="336" y1="148" x2="450" y2="148" stroke="#0B2545" stroke-width="1.5"/>
<text x="470" y="61" fill="#0B2545" font-size="13" font-family="JetBrains Mono,monospace">Q</text>
<text x="470" y="153" fill="#0B2545" font-size="13" font-family="JetBrains Mono,monospace">Q'</text>
<path d="M392,56 L392,72 L214,72 L214,68" fill="none" stroke="#1D4E89" stroke-width="1.5" marker-end="url(#c11d)"/>
<path d="M392,148 L392,132 L214,132 L214,136" fill="none" stroke="#1D4E89" stroke-width="1.5" marker-end="url(#c11d)"/>
<text x="330" y="100" fill="#1D4E89" font-size="9" text-anchor="middle">cross-coupled feedback</text>
<text x="330" y="174" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">Q = (S' · Q')'      Q' = (R' · Q)'</text>
</svg>""", "بوابتا <span class='en'>NAND</span> متقاطعتان بمدخلات فاعلة بالصفر"),
                ("table", {"head": [" المقارنة", "<span class='en'>NOR latch</span>", "<span class='en'>NAND latch</span>"], "rows": [
                    ["المدخلات الساكنة", "<span class='mono'>S=R=0</span>", "<span class='mono'>S=R=1</span>"],
                    ["إشارة الضبط", "<span class='mono'>S=1</span>", "<span class='mono'>S=0</span>"],
                    ["إشارة الإعادة", "<span class='mono'>R=1</span>", "<span class='mono'>R=0</span>"],
                    ["التركيبة الممنوعة", "<span class='mono'>S=R=1</span>", "<span class='mono'>S=R=0</span>"],
                    ["نتيجة المنع", "<span class='mono'>Q=Q'=0</span>", "<span class='mono'>Q=Q'=1</span>"],
                ], "cls": "compact", "widths": ["30%", "35%", "35%"]}),
                ("example", {"title": "مثال — تتبّع مزلاج <span class='en'>NAND</span> خطوة بخطوة", "en": "Active-low progression", "steps": [
                    "البداية <span class='mono'>S=R=1</span> ولنفرض <span class='mono'>Q=0, Q'=1</span>.",
                    "نضع <span class='mono'>S=0, R=1</span>: مخرج البوابة العليا يصبح <span class='mono'>Q=1</span>، فيصبح <span class='mono'>Q'=0</span> ⇒ ضبط.",
                    "نُعيد <span class='mono'>S=1, R=1</span>: يبقى <span class='mono'>Q=1, Q'=0</span> (حفظ).",
                    "نضع <span class='mono'>R=0, S=1</span>: يصبح <span class='mono'>Q'=1</span> و<span class='mono'>Q=0</span> ⇒ إعادة.",
                    "نُعيد <span class='mono'>R=1</span>: يبقى <span class='mono'>Q=0, Q'=1</span>. سلسلة الحالات: <span class='mono'>reset → set → set → reset → reset</span>.",
                ], "answer": "الضبط بصفر على <span class='mono'>S</span>، والإعادة بصفر على <span class='mono'>R</span>، والمنع بـ <span class='mono'>00</span>"}),
                ("note", "sky", "<b>تدوين مهم:</b> نكتب أحياناً <span class='mono'>S'</span> و<span class='mono'>R'</span> (أو بشرطة فوق الحرف) للدلالة على أن المدخل <b>فاعل بالصفر</b>. لا تخلط بين هذا وبين مكمل المخرج <span class='mono'>Q'</span>.", "تدوين المدخل الفاعل بالصفر"),
                ("drill", {"title": "تدريب سريع — مزلاج <span class='en'>NAND</span>", "items": [
                    ("المدخلات الطبيعية في <span class='en'>NAND</span>؟", "<span class='mono'>S=R=1</span>"),
                    ("كيف نضبط المزلاج؟", "<span class='mono'>S=0, R=1</span>"),
                    ("كيف نعيد الضبط؟", "<span class='mono'>R=0, S=1</span>"),
                    ("التركيبة الممنوعة؟", "<span class='mono'>S=R=0</span> ⇒ <span class='mono'>Q=Q'=1</span>")]}),
            ],
            "traps": [
                "تطبيق قواعد <span class='en'>NOR</span> على مزلاج <span class='en'>NAND</span> دون قلب مستوى التنشيط.",
                "ظن أن <span class='mono'>S=R=0</span> في <span class='en'>NAND</span> تعني الحفظ.",
                "القول إن نتيجة المنع في <span class='en'>NAND</span> هي <span class='mono'>Q=Q'=0</span> — الصحيح <span class='mono'>1,1</span>.",
            ],
            "memory": [
                "<span class='en'>NAND latch</span>: <span class='mono'>11</span> حفظ · <span class='mono'>01</span> ضبط · <span class='mono'>10</span> إعادة.",
                "المنع: <span class='mono'>00</span> ⇒ <span class='mono'>Q=Q'=1</span>.",
                "عكس مستوى التنشيط مقارنةً بمزلاج <span class='en'>NOR</span>.",
            ],
        },
        {
            "title_ar": "بناء مزلاج <span class='en'>D</span> من مزلاج <span class='en'>SR</span>",
            "title_en": "D Latch Construction & Internal Nodes — slides 24–25",
            "blocks": [
                ("p", "مزلاج <span class='en'>SR</span> محرج لأن إشارتيه تخلطان بين <b>ماذا</b> <span class='en'>(what)</span> و<b>متى</b> <span class='en'>(when)</span>: تنشيط أحدهما يحدد القيمة الجديدة <i>ويحدد سبب</i> التغيير في اللحظة نفسها. مزلاج <span class='en'>D</span> يفصل المسألتين: مدخل البيانات <span class='mono'>D</span> يقرر <b>ماذا</b> ستكون الحالة، ومدخل الساعة <span class='mono'>CLK</span> يقرر <b>متى</b> تتغيّر."),
                ("formula", "S = D · CLK &nbsp;·&nbsp; R = D' · CLK &nbsp;·&nbsp; Q = D when CLK=1, else Q_prev"),
                ("svg", """<svg viewBox="0 0 660 176" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c11e" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">D latch built from gates + an SR latch</text>
<text x="34" y="66" fill="#0B2545" font-size="12" font-family="JetBrains Mono,monospace">D</text>
<line x1="46" y1="62" x2="118" y2="62" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11e)"/>
<path d="M118,62 L150,46" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11e)"/>
<path d="M118,62 L150,78" stroke="#0B2545" stroke-width="1.5"/>
<polygon points="150,80 150,96 164,88" fill="#EAF3FC" stroke="#1D4E89"/>
<circle cx="168" cy="88" r="3.5" fill="#fff" stroke="#1D4E89"/>
<text x="178" y="92" fill="#475569" font-size="9" font-family="JetBrains Mono,monospace">D'</text>
<rect x="200" y="30" width="72" height="34" rx="4" fill="#E8F8EE" stroke="#19A93E"/>
<text x="236" y="52" fill="#14532D" font-size="10" text-anchor="middle">AND</text>
<rect x="200" y="102" width="72" height="34" rx="4" fill="#E8F8EE" stroke="#19A93E"/>
<text x="236" y="124" fill="#14532D" font-size="10" text-anchor="middle">AND</text>
<text x="120" y="28" fill="#0B2545" font-size="11" font-family="JetBrains Mono,monospace">CLK</text>
<line x1="130" y1="24" x2="130" y2="130" stroke="#0B2545" stroke-width="1.5"/>
<line x1="130" y1="42" x2="196" y2="42" stroke="#0B2545" stroke-width="1.4" marker-end="url(#c11e)"/>
<line x1="130" y1="118" x2="196" y2="118" stroke="#0B2545" stroke-width="1.4" marker-end="url(#c11e)"/>
<line x1="150" y1="46" x2="196" y2="46" stroke="#0B2545" stroke-width="1.4" marker-end="url(#c11e)"/>
<line x1="168" y1="88" x2="196" y2="118" stroke="#0B2545" stroke-width="1.4" marker-end="url(#c11e)"/>
<rect x="310" y="46" width="128" height="76" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="374" y="68" fill="#5B21B6" font-size="10.5" font-weight="700" text-anchor="middle">SR LATCH</text>
<text x="374" y="88" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">S = D·CLK</text>
<text x="374" y="108" fill="#334155" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">R = D'·CLK</text>
<line x1="274" y1="47" x2="306" y2="66" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11e)"/>
<line x1="274" y1="119" x2="306" y2="102" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11e)"/>
<line x1="440" y1="84" x2="492" y2="84" stroke="#0B2545" stroke-width="1.5"/>
<text x="512" y="89" fill="#0B2545" font-size="13" font-family="JetBrains Mono,monospace">Q</text>
<text x="330" y="168" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">CLK=0 → S=R=0 (hold)   ·   CLK=1 → exactly one of S,R is 1</text>
</svg>""", "العقد الداخلية <span class='mono'>D'</span> و<span class='mono'>S</span> و<span class='mono'>R</span>"),
                ("table", {"head": ["<span class='mono'>CLK</span>", "<span class='mono'>D</span>", "<span class='mono'>S</span>", "<span class='mono'>R</span>", "<span class='mono'>Q</span> بعد التحديث"], "rows": [
                    ["<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "يحفظ <span class='mono'>Q_prev</span>"],
                    ["<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "يحفظ <span class='mono'>Q_prev</span>"],
                    ["<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span> — إعادة"],
                    ["<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span> — ضبط"],
                ], "cls": "compact", "widths": ["16%", "16%", "16%", "16%", "36%"]}),
                ("example", {"title": "مثال — تتبّع العقد الداخلية", "en": "D, D', S, R, Q", "steps": [
                    "الحالة الابتدائية: <span class='mono'>CLK=0, D=1</span> ⇒ <span class='mono'>D'=0, S=0, R=0</span> ⇒ <span class='mono'>Q=Q_prev</span> (لا تغيير).",
                    "نرفع <span class='mono'>CLK=1</span> مع <span class='mono'>D=1</span> ⇒ <span class='mono'>S=1, R=0</span> ⇒ <span class='mono'>Q=1</span>.",
                    "نُخفض <span class='mono'>D=0</span> وبقي <span class='mono'>CLK=1</span> ⇒ <span class='mono'>D'=1, S=0, R=1</span> ⇒ <span class='mono'>Q=0</span>.",
                    "نُخفض <span class='mono'>CLK=0</span> ونرفع <span class='mono'>D=1</span> ⇒ <span class='mono'>S=R=0</span> ⇒ يبقى <span class='mono'>Q=0</span> رغم تغيّر <span class='mono'>D</span>.",
                ], "answer": "سلسلة <span class='mono'>Q: Q_prev → 1 → 0 → 0</span>، ولا يحدث أبداً <span class='mono'>S=R=1</span>"}),
                ("note", "green", "<b>الميزة الأساسية:</b> بما أن <span class='en'>AND</span> يعطي <span class='mono'>S=R=1</span> مستحيلاً عندما <span class='mono'>D'=¬D</span>، فقد اختفت الحالة الممنوعة تماماً من مزلاج <span class='en'>D</span>.", "لا حالة ممنوعة"),
                ("drill", {"title": "تدريب سريع — بناء مزلاج <span class='en'>D</span>", "items": [
                    ("ما الذي يقرر القيمة؟", "المدخل <span class='mono'>D</span>"),
                    ("ما الذي يقرر التوقيت؟", "المدخل <span class='mono'>CLK</span>"),
                    ("عند <span class='mono'>CLK=0</span> ما قيمتا <span class='mono'>S,R</span>؟", "<span class='mono'>0,0</span> — حفظ"),
                    ("هل توجد حالة ممنوعة؟", "لا، لأن <span class='mono'>S</span> و<span class='mono'>R</span> لا يكونان 1 معاً")]}),
            ],
            "traps": [
                "اعتبار أن <span class='mono'>D</span> هو مدخل الساعة و<span class='mono'>CLK</span> هو البيانات.",
                "نسيان أن <span class='mono'>D'=¬D</span> هو الذي يمنع تنشيط <span class='mono'>S</span> و<span class='mono'>R</span> معاً.",
                "القول إن مزلاج <span class='en'>D</span> يحتفظ بآخر قيمة عندما <span class='mono'>CLK=1</span> — الصحيح أنه يمرّر <span class='mono'>D</span>.",
            ],
            "memory": [
                "<span class='mono'>D</span> ⇒ ماذا · <span class='mono'>CLK</span> ⇒ متى.",
                "<span class='mono'>S=D·CLK</span> · <span class='mono'>R=D'·CLK</span>.",
                "لا تركيبة ممنوعة في مزلاج <span class='en'>D</span>.",
            ],
        },
        {
            "title_ar": "شفافية مزلاج <span class='en'>D</span> والحساسية للمستوى",
            "title_en": "D Latch Transparency & Level Sensitivity — slides 26–27",
            "blocks": [
                ("p", "عندما تكون الساعة <span class='mono'>CLK=1</span> يكون مزلاج <span class='en'>D</span> <b>شفافاً</b> <span class='en'>(transparent)</span>: تتدفّق بيانات <span class='mono'>D</span> إلى <span class='mono'>Q</span> كما لو كان المزلاج مجرد سلك ناقل، ويتحدّث <span class='mono'>Q</span> <b>باستمرار</b> طوال فترة المستوى العالي. وعند <span class='mono'>CLK=0</span> يصبح <b>معتم</b> <span class='en'>(opaque)</span> ويحفظ قيمته القديمة. لذلك يُسمى <b>مزلاجاً شفافاً</b> أو <b>حسّاساً للمستوى</b> <span class='en'>(level-sensitive)</span>."),
                ("svg", """<svg viewBox="0 0 660 190" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="16" fill="#0B2545" font-size="11" font-weight="700">D latch: Q follows D continuously while CLK is HIGH</text>
<g fill="#0B2545" font-size="11" font-family="JetBrains Mono,monospace"><text x="18" y="54">CLK</text><text x="18" y="106">D</text><text x="18" y="158">Q</text></g>
<polyline points="80,46 170,46 170,30 330,30 330,46 430,46 430,30 560,30 560,46 620,46" fill="none" stroke="#1D4E89" stroke-width="2"/>
<polyline points="80,98 160,98 160,82 250,82 250,114 310,114 310,82 400,82 400,114 500,114 500,82 620,82" fill="none" stroke="#B45309" stroke-width="2"/>
<polyline points="80,150 170,150 170,134 250,134 250,166 310,166 310,134 330,134 330,150 430,150 430,134 500,134 500,150 620,150" fill="none" stroke="#19A93E" stroke-width="2"/>
<g stroke="#E2E8F0" stroke-width="1"><line x1="170" y1="24" x2="170" y2="172"/><line x1="330" y1="24" x2="330" y2="172"/><line x1="430" y1="24" x2="430" y2="172"/></g>
<text x="250" y="184" fill="#138530" font-size="9" text-anchor="middle">transparent window: every change in D appears at Q</text>
<text x="500" y="184" fill="#DC2626" font-size="9" text-anchor="middle">opaque: D changes are ignored</text>
</svg>""", "نافذة الشفافية عندما تكون الساعة عالية"),
                ("table", {"head": ["الفترة", "<span class='mono'>CLK</span>", "<span class='mono'>D</span>", "<span class='mono'>Q</span>", "التفسير"], "rows": [
                    ["<span class='mono'>t₀</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "معتم — يحفظ"],
                    ["<span class='mono'>t₁</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "شفاف — يمرّر <span class='mono'>D</span>"],
                    ["<span class='mono'>t₂</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "شفاف — تحدّث فوري"],
                    ["<span class='mono'>t₃</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "معتم — لا يتغيّر"],
                    ["<span class='mono'>t₄</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "معتم — يتجاهل <span class='mono'>D</span>"],
                ], "cls": "compact", "widths": ["14%", "16%", "16%", "16%", "38%"]}),
                ("example", {"title": "مثال — تتبّع كامل لتغيّر <span class='en'>D</span> داخل نافذة الشفافية", "en": "Full transparency trace", "steps": [
                    "البداية <span class='mono'>CLK=0, D=0</span> ⇒ <span class='mono'>Q=0</span> محفوظ.",
                    "نرفع <span class='mono'>CLK=1</span> و<span class='mono'>D=0</span> ⇒ <span class='mono'>Q=0</span> دون تغيير مرئي.",
                    "أثناء بقاء <span class='mono'>CLK=1</span> نجعل <span class='mono'>D=1</span> ⇒ <span class='mono'>Q</span> يصبح <span class='mono'>1</span> فوراً (استمرارية التحديث).",
                    "نُخفض <span class='mono'>CLK=0</span> ⇒ <span class='mono'>Q=1</span> متجمد رغم أي تغيّر لاحق في <span class='mono'>D</span>.",
                    "نضع <span class='mono'>D=0</span> والساعة منخفضة ⇒ يبقى <span class='mono'>Q=1</span>. الناتج النهائي <span class='mono'>Q=1</span> رغم أن آخر قيمة لـ <span class='mono'>D</span> كانت صفراً.",
                ], "answer": "القيمة المخزّنة هي آخر قيمة لـ <span class='mono'>D</span> <b>قبل هبوط الساعة</b>، وليس قيمتها بعده", "warn": "الفخ الشائع: قراءة <span class='mono'>D</span> في نهاية الرسم بدل قراءته عند لحظة إغلاق النافذة."}),
                ("note", "amber", "<b>مقارنة سريعة:</b> المزلاج الشفاف قد يتغيّر عدة مرات أثناء نبضة واحدة؛ أما القلاّب الحسّاس للحافة فيتغيّر مرة واحدة فقط عند الحافة.", "شفاف أم حافة"),
                ("drill", {"title": "تدريب سريع — الشفافية", "items": [
                    ("متى يكون مزلاج <span class='en'>D</span> شفافاً؟", "عند <span class='mono'>CLK=1</span>"),
                    ("كم مرة يتغيّر <span class='mono'>Q</span> أثناء مستوى عالٍ؟", "كلما تغيّر <span class='mono'>D</span>"),
                    ("ماذا يحدث عند <span class='mono'>CLK=0</span>؟", "الحفظ <span class='en'>(opaque)</span>"),
                    ("كيف يُسمى هذا النوع؟", "<span class='en'>level-sensitive latch</span>")]}),
            ],
            "traps": [
                "اعتبار أن مزلاج <span class='en'>D</span> يتحدّث عند الحافة فقط.",
                "قراءة <span class='mono'>Q</span> من آخر قيمة <span class='mono'>D</span> على الرسم بدل لحظة إغلاق المستوى.",
                "نسيان أن التحديث يتكرر عدة مرات داخل النافذة الشفافة.",
            ],
            "memory": [
                "<span class='en'>D latch</span>: <span class='mono'>CLK=1</span> ⇒ <span class='mono'>Q=D</span> باستمرار.",
                "<span class='mono'>CLK=0</span> ⇒ <span class='mono'>Q</span> يحفظ آخر قيمة.",
                " Level-sensitive means transparent for a whole level.",
            ],
        },
        {
            "title_ar": "قلاّب <span class='en'>D</span> الرئيسي–التابع",
            "title_en": "Master–Slave D Flip-Flop Structure — slides 28–29",
            "blocks": [
                ("p", "يتكوّن قلاّب <span class='en'>D</span> من مزلاجين <span class='en'>D</span> متتاليين يُتحكَم بهما بساعتين متكاملتين. الأول <span class='en'>(L1)</span> يُسمى <b>الرئيسي</b> <span class='en'>(master)</span>، والثاني <span class='en'>(L2)</span> يُسمى <b>التابع</b> <span class='en'>(slave)</span>، والعقدة بينهما <span class='mono'>N1</span>. الرئيسي شفاف عند <span class='mono'>CLK=0</span>، والتابع شفاف عند <span class='mono'>CLK=1</span>، لذلك يوجد دائماً مزلاج معتم يقطع المسار بين <span class='mono'>D</span> و<span class='mono'>Q</span>."),
                ("svg", """<svg viewBox="0 0 660 180" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<defs><marker id="c11f" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0B2545"/></marker></defs>
<text x="20" y="18" fill="#0B2545" font-size="11" font-weight="700">Two back-to-back D latches with complementary clocks</text>
<text x="34" y="82" fill="#0B2545" font-size="13" font-family="JetBrains Mono,monospace">D</text>
<line x1="46" y1="78" x2="112" y2="78" stroke="#0B2545" stroke-width="1.6" marker-end="url(#c11f)"/>
<rect x="116" y="48" width="150" height="62" rx="7" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="191" y="72" fill="#0B2545" font-size="10.5" font-weight="700" text-anchor="middle">L1 · MASTER</text>
<text x="191" y="92" fill="#475569" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">transparent at CLK=0</text>
<line x1="268" y1="78" x2="336" y2="78" stroke="#0B2545" stroke-width="1.6"/>
<circle cx="302" cy="78" r="3.5" fill="#B45309"/>
<text x="302" y="66" fill="#B45309" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">N1</text>
<rect x="340" y="48" width="150" height="62" rx="7" fill="#E8F8EE" stroke="#19A93E"/>
<text x="415" y="72" fill="#14532D" font-size="10.5" font-weight="700" text-anchor="middle">L2 · SLAVE</text>
<text x="415" y="92" fill="#475569" font-size="9" font-family="JetBrains Mono,monospace" text-anchor="middle">transparent at CLK=1</text>
<line x1="492" y1="78" x2="556" y2="78" stroke="#0B2545" stroke-width="1.6"/>
<text x="576" y="83" fill="#0B2545" font-size="13" font-family="JetBrains Mono,monospace">Q</text>
<text x="140" y="138" fill="#0B2545" font-size="11" font-family="JetBrains Mono,monospace">CLK</text>
<line x1="180" y1="134" x2="180" y2="112" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11f)"/>
<text x="390" y="138" fill="#0B2545" font-size="11" font-family="JetBrains Mono,monospace">CLK'</text>
<line x1="426" y1="134" x2="426" y2="112" stroke="#0B2545" stroke-width="1.5" marker-end="url(#c11f)"/>
<text x="330" y="170" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">one latch is always opaque → no path from D to Q except at the rising edge</text>
</svg>""", "الرئيسي والتابع والعقدة <span class='mono'>N1</span>"),
                ("table", {"head": ["طور الساعة", "المزلاج الرئيسي", "المزلاج التابع", "<span class='mono'>N1</span>", "<span class='mono'>Q</span>"], "rows": [
                    ["<span class='mono'>CLK=0</span>", "شفاف", "معتم", "يتبع <span class='mono'>D</span>", "يحفظ القديمة"],
                    ["<span class='mono'>CLK=1</span>", "معتم", "شفاف", "مقطوع عن <span class='mono'>D</span>", "يأخذ <span class='mono'>N1</span>"],
                    ["بعد الحافة", "معتم", "شفاف", "ثابت", "ثابت حتى الحافة التالية"],
                ], "cls": "compact", "widths": ["22%", "22%", "22%", "18%", "16%"]}),
                ("example", {"title": "مثال — تتبّع الرئيسي والتابع عبر حافة صاعدة", "en": "Phase-by-phase trace", "steps": [
                    "قبل الحافة والساعة <span class='mono'>0</span>: الرئيسي شفاف، التابع معتم. نضع <span class='mono'>D=1</span> ⇒ <span class='mono'>N1=1</span> و<span class='mono'>Q</span> ما زال <span class='mono'>0</span>.",
                    "لحظة الصعود <span class='mono'>0→1</span>: الرئيسي يصبح معتماً فيُثبَّت <span class='mono'>N1=1</span>، والتابع يصبح شفافاً.",
                    "بعد الحافة مباشرة: <span class='mono'>N1=1</span> ينتقل إلى <span class='mono'>Q</span> ⇒ <span class='mono'>Q=1</span>.",
                    "أثناء <span class='mono'>CLK=1</span> نغيّر <span class='mono'>D=0</span>: الرئيسي معتم فلا يتغيّر <span class='mono'>N1</span>، و<span class='mono'>Q</span> يبقى <span class='mono'>1</span>.",
                    "عند الهبوط يعود الرئيسي للشفافية فيصبح <span class='mono'>N1=0</span>، لكن <span class='mono'>Q</span> يبقى <span class='mono'>1</span> إلى الحافة الصاعدة التالية.",
                ], "answer": "قيمة <span class='mono'>D</span> قبل الصعود مباشرة هي التي تصل إلى <span class='mono'>Q</span> بعد الصعود", "warn": "التغيّر بعد الحافة لا يصل أبداً إلى <span class='mono'>Q</span> في هذه الدورة."}),
                ("note", "red", "<b>لماذا بُني هكذا؟</b> لو استخدمنا مزلاجاً واحداً لظلّ <span class='mono'>Q</span> يتغيّر طوال المستوى العالي؛ وجود مزلاجين متعاكسين يجعل التغيير محصوراً في لحظة الحافة.", "الدافع"),
                ("drill", {"title": "تدريب سريع — الرئيسي والتابع", "items": [
                    ("أي مزلاج شفاف عند <span class='mono'>CLK=0</span>؟", "الرئيسي <span class='en'>L1</span>"),
                    ("أي مزلاج شفاف عند <span class='mono'>CLK=1</span>؟", "التابع <span class='en'>L2</span>"),
                    ("ما اسم العقدة بينهما؟", "<span class='mono'>N1</span>"),
                    ("متى يتحدّث <span class='mono'>Q</span>؟", "عند الحافة الصاعدة فقط")]}),
            ],
            "traps": [
                "ظن أن <span class='mono'>Q</span> يتبع <span class='mono'>D</span> طوال <span class='mono'>CLK=1</span> في القلاّب.",
                "نسيان أن الرئيسي يصبح معتماً عند الصعود، ولذلك يحتفظ بقيمة <span class='mono'>D</span> السابقة للحافة.",
                "اعتبار أن العقدة <span class='mono'>N1</span> هي نفسها المخرج <span class='mono'>Q</span>.",
            ],
            "memory": [
                "<span class='en'>Master</span>: transparent at <span class='mono'>0</span> · <span class='en'>Slave</span>: transparent at <span class='mono'>1</span>.",
                "القيمة المنقولة هي <span class='mono'>D</span> قبل الحافة الصاعدة.",
                "دائماً مزلاج معتم يمنع المسار المباشر من <span class='mono'>D</span> إلى <span class='mono'>Q</span>.",
            ],
        },
        {
            "title_ar": "سلوك الحافة الصاعدة في قلاّب <span class='en'>D</span>",
            "title_en": "Positive-Edge Behavior & Timing — slides 30–31",
            "blocks": [
                ("p", "قلاّب <span class='en'>D</span> ينسخ <span class='mono'>D</span> إلى <span class='mono'>Q</span> <b>عند الحافة الصاعدة</b> <span class='en'>(rising edge)</span> فقط، ويحتفظ بحالته في كل الأوقات الأخرى. مدخل <span class='mono'>D</span> يحدد <b>ماذا</b> ستكون الحالة الجديدة، والحافة تحدد <b>متى</b> يحدث التحديث. ويُسمى أيضاً <b>قلاّباً رئيسياً–تابعاً</b> أو <b>قلاّباً حسّاساً للحافة</b> أو <b>حسّاساً للحافة الموجبة</b> <span class='en'>(positive edge-triggered)</span>."),
                ("svg", """<svg viewBox="0 0 660 194" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="16" fill="#0B2545" font-size="11" font-weight="700">D flip-flop timing — Q changes only at rising edges</text>
<g fill="#0B2545" font-size="11" font-family="JetBrains Mono,monospace"><text x="18" y="56">CLK</text><text x="18" y="100">D</text><text x="18" y="144">N1</text><text x="18" y="182">Q</text></g>
<polyline points="80,48 140,48 140,28 200,28 200,48 260,48 260,28 320,28 320,48 380,48 380,28 440,28 440,48 500,48 500,28 560,28 560,48 620,48" fill="none" stroke="#1D4E89" stroke-width="2"/>
<polyline points="80,92 140,92 140,76 200,76 200,108 260,108 260,76 320,76 320,92 380,92 380,108 440,108 440,76 500,76 500,92 560,92 560,76 620,76" fill="none" stroke="#B45309" stroke-width="2"/>
<polyline points="80,136 140,136 140,120 200,120 200,152 260,152 260,120 320,120 320,136 380,136 380,152 440,152 440,120 500,120 500,136 560,136 560,120 620,120" fill="none" stroke="#6D28D9" stroke-width="2"/>
<polyline points="80,174 140,174 140,158 200,158 260,158 260,190 320,190 380,190 380,174 440,174 440,158 500,158 560,158 560,174 620,174" fill="none" stroke="#19A93E" stroke-width="2"/>
<g stroke="#DC2626" stroke-width="1" stroke-dasharray="3 3"><line x1="140" y1="24" x2="140" y2="190"/><line x1="260" y1="24" x2="260" y2="190"/><line x1="380" y1="24" x2="380" y2="190"/><line x1="500" y1="24" x2="500" y2="190"/></g>
<g fill="#DC2626" font-size="8.5" text-anchor="middle"><text x="140" y="22">↑e1</text><text x="260" y="22">↑e2</text><text x="380" y="22">↑e3</text><text x="500" y="22">↑e4</text></g>
</svg>""", "القيم عند أربع حواف صاعدة متتالية"),
                ("table", {"head": ["الحافة", "<span class='mono'>D</span> قبل الحافة", "<span class='mono'>Q</span> بعد الحافة", "ملاحظة"], "rows": [
                    ["<span class='mono'>e₁</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "نسخ عند الصعود"],
                    ["<span class='mono'>e₂</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>D</span> تغيّر أثناء المستوى المنخفض"],
                    ["<span class='mono'>e₃</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "لا تغيّر رغم نبضة عالية"],
                    ["<span class='mono'>e₄</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "نسخ جديد"],
                ], "cls": "compact", "widths": ["14%", "26%", "26%", "34%"]}),
                ("example", {"title": "مثال — تتبّع كامل لحواف متعددة", "en": "Edge-by-edge worked trace", "steps": [
                    "البداية <span class='mono'>Q=0</span>، وعند <span class='mono'>e₁</span> كانت <span class='mono'>D=1</span> مباشرة قبل الحافة ⇒ <span class='mono'>Q=1</span>.",
                    "بعد <span class='mono'>e₁</span> يصبح <span class='mono'>D=0</span> أثناء <span class='mono'>CLK=1</span>؛ الرئيسي معتم فلا يصل التغيير ⇒ <span class='mono'>Q=1</span> حتى <span class='mono'>e₂</span>.",
                    "عند <span class='mono'>e₂</span> كانت <span class='mono'>D=0</span> ⇒ <span class='mono'>Q=0</span>.",
                    "أثناء الدورة التالية تظهر نبضة قصيرة على <span class='mono'>D</span> ثم تعود إلى <span class='mono'>0</span> قبل <span class='mono'>e₃</span>؛ عند <span class='mono'>e₃</span> تُقرأ القيمة <span class='mono'>0</span> فقط ⇒ <span class='mono'>Q=0</span> (النبضة لم تُحتسب).",
                    "عند <span class='mono'>e₄</span> كانت <span class='mono'>D=1</span> ⇒ <span class='mono'>Q=1</span>. سلسلة <span class='mono'>Q: 0→1→1→0→0→1</span> عند الحواف.",
                ], "answer": "الحافة ترى القيمة المستقرة قبلها مباشرة، وتتجاهل أي تغيّر بعدها", "warn": "النبضات العابرة بين الحواف لا تصل إلى المخرج في القلاّب الحسّاس للحافة."}),
                ("note", "sky", "<b>المصطلحات في الامتحان:</b> <span class='en'>master-slave</span> = <span class='en'>edge-triggered</span> = <span class='en'>positive edge-triggered</span> لهذا القلاّب، وكلها تعني «ينسخ عند الصعود».", "أسماء متعددة"),
                ("drill", {"title": "تدريب سريع — الحافة الصاعدة", "items": [
                    ("متى يتحدّث <span class='en'>D flip-flop</span>؟", "عند الحافة الصاعدة"),
                    ("ماذا يحدث لتغيّر بعد الحافة؟", "يُنتظر حتى الحافة التالية"),
                    ("ماذا يعني المثلث عند <span class='mono'>CLK</span>؟", "<span class='en'>edge-triggered</span>"),
                    ("كم مرة يتغيّر <span class='mono'>Q</span> لكل نبضة؟", "مرة واحدة فقط")]}),
            ],
            "traps": [
                "حساب نبضة قصيرة على <span class='mono'>D</span> بين الحواف كأنها تحديث.",
                "قراءة <span class='mono'>D</span> بعد الحافة بدل قبلها مباشرة.",
                "اعتبار أن القلاّب يعود إلى <span class='mono'>0</span> عند الحافة الهابطة.",
            ],
            "memory": [
                "<span class='en'>D FF</span>: <span class='mono'>Q⁺ = D</span> at rising edge only.",
                "قبل الحافة مباشرة هي اللحظة الحاسمة.",
                "النبضات العابرة بين الحواف غير مؤثّرة.",
            ],
        },
        {
            "title_ar": "السجل: بنك من قلاّبات <span class='en'>D</span> متشاركة الساعة",
            "title_en": "Register — A Bank of N D Flip-Flops — slides 32",
            "blocks": [
                ("p", "السجل ذو <span class='mono'>N</span> بت هو <b>بنك من <span class='mono'>N</span> قلاّب</b> تشترك كلها في مدخل ساعة واحد <span class='en'>(common CLK)</span>، فتُحدَّث كل البتات <b>في اللحظة نفسها</b>. السجل هو اللبنة الأساسية في معظم الدوائر التتابعية، ويُرمَز له بـ <span class='mono'>D₃:₀</span> و<span class='mono'>Q₃:₀</span> كناقلين <span class='en'>(buses)</span> من أربعة بتات."),
                ("svg", """<svg viewBox="0 0 660 190" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="17" fill="#0B2545" font-size="11" font-weight="700">4-bit register: four D flip-flops sharing one clock</text>
<g font-size="11" font-family="JetBrains Mono,monospace" fill="#0B2545"><text x="20" y="56">D3</text><text x="20" y="87">D2</text><text x="20" y="118">D1</text><text x="20" y="149">D0</text></g>
<g stroke="#0B2545" stroke-width="1.5"><line x1="44" y1="52" x2="126" y2="52"/><line x1="44" y1="83" x2="126" y2="83"/><line x1="44" y1="114" x2="126" y2="114"/><line x1="44" y1="145" x2="126" y2="145"/></g>
<g fill="#F5F3FF" stroke="#6D28D9"><rect x="128" y="34" width="150" height="36" rx="5"/><rect x="128" y="65" width="150" height="36" rx="5"/><rect x="128" y="96" width="150" height="36" rx="5"/><rect x="128" y="127" width="150" height="36" rx="5"/></g>
<g fill="#5B21B6" font-size="10.5" text-anchor="middle" font-family="JetBrains Mono,monospace"><text x="203" y="57">D FF3</text><text x="203" y="88">D FF2</text><text x="203" y="119">D FF1</text><text x="203" y="150">D FF0</text></g>
<g stroke="#0B2545" stroke-width="1.5"><line x1="280" y1="52" x2="360" y2="52"/><line x1="280" y1="83" x2="360" y2="83"/><line x1="280" y1="114" x2="360" y2="114"/><line x1="280" y1="145" x2="360" y2="145"/></g>
<g font-size="11" font-family="JetBrains Mono,monospace" fill="#0B2545"><text x="378" y="56">Q3</text><text x="378" y="87">Q2</text><text x="378" y="118">Q1</text><text x="378" y="149">Q0</text></g>
<line x1="466" y1="30" x2="466" y2="166" stroke="#DC2626" stroke-width="2"/>
<text x="472" y="102" fill="#DC2626" font-size="11" font-family="JetBrains Mono,monospace">CLK</text>
<g stroke="#DC2626" stroke-width="1.4"><line x1="280" y1="52" x2="466" y2="52"/><line x1="280" y1="83" x2="466" y2="83"/><line x1="280" y1="114" x2="466" y2="114"/><line x1="280" y1="145" x2="466" y2="145"/></g>
<text x="330" y="184" fill="#138530" font-size="9.5" font-family="JetBrains Mono,monospace" text-anchor="middle">all four bits update on the SAME rising edge — bus notation D[3:0], Q[3:0]</text>
</svg>""", "أربعة قلاّبات بساعة مشتركة"),
                ("table", {"head": ["الحافة", "<span class='mono'>D₃D₂D₁D₀</span>", "<span class='mono'>Q₃Q₂Q₁Q₀</span> بعد الحافة", "القيمة العشرية"], "rows": [
                    ["ابتدائي", "<span class='mono'>—</span>", "<span class='mono'>0000</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>e₁</span>", "<span class='mono'>1011</span>", "<span class='mono'>1011</span>", "<span class='mono'>11</span>"],
                    ["<span class='mono'>e₂</span>", "<span class='mono'>0010</span>", "<span class='mono'>0010</span>", "<span class='mono'>2</span>"],
                    ["<span class='mono'>e₃</span>", "<span class='mono'>1111</span>", "<span class='mono'>1111</span>", "<span class='mono'>15</span>"],
                ], "cls": "compact", "widths": ["18%", "28%", "34%", "20%"]}),
                ("example", {"title": "مثال — تحميل سجل من أربع بتات", "en": "Step-by-step loading", "steps": [
                    "البداية <span class='mono'>Q₃Q₂Q₁Q₀=0000</span>، والسجل ساكن بين الحواف.",
                    "قبل الحافة <span class='mono'>e₁</span> نضع <span class='mono'>D₃D₂D₁D₀=1011</span>؛ عند الصعود تُنسخ البتات الأربعة معاً ⇒ <span class='mono'>Q=1011</span> = <span class='mono'>11</span>.",
                    "نغيّر <span class='mono'>D</span> إلى <span class='mono'>0010</span> بعد <span class='mono'>e₁</span>؛ <span class='mono'>Q</span> يبقى <span class='mono'>1011</span> حتى الحافة التالية.",
                    "عند <span class='mono'>e₂</span> ⇒ <span class='mono'>Q=0010</span> = <span class='mono'>2</span>، وعند <span class='mono'>e₃</span> مع <span class='mono'>D=1111</span> ⇒ <span class='mono'>Q=1111</span> = <span class='mono'>15</span>.",
                ], "answer": "تسلسل القيم المخزّنة: <span class='mono'>0000 → 1011 → 0010 → 1111</span>"}),
                ("note", "green", "<b>لماذا ساعة واحدة؟</b> لو اختلفت الساعات لوصلت كل بت في لحظة مختلفة فظهرت قيمة مختلطة <span class='en'>(incorrect mixed word)</span>. الساعة المشتركة تضمن تحديث الكلمة كاملة دفعة واحدة.", "تحديث متزامن"),
                ("drill", {"title": "تدريب سريع — السجل", "items": [
                    ("سجل من 8 بت يحتاج كم قلاّب؟", "8 قلاّبات"),
                    ("ما الذي تشترك فيه القلاّبات؟", "مدخل <span class='mono'>CLK</span> واحد"),
                    ("متى تتحدّث كل البتات؟", "عند الحافة نفسها"),
                    ("كيف يُكتب ناقل من أربع بتات؟", "<span class='mono'>D[3:0]</span> و<span class='mono'>Q[3:0]</span>")]}),
            ],
            "traps": [
                "اعتبار أن البتات تُحدَّث واحدة تلو الأخرى داخل السجل.",
                "نسيان أن السجل من <span class='mono'>N</span> بت يحتاج <span class='mono'>N</span> قلاّبات.",
                "ظن أن تغيّر <span class='mono'>D</span> بعد الحافة يظهر فوراً في <span class='mono'>Q</span>.",
            ],
            "memory": [
                "<span class='en'>N-bit register</span> = <span class='mono'>N</span> <span class='en'>D FFs</span> + one shared <span class='mono'>CLK</span>.",
                "تحديث الكلمة كاملة عند الحافة نفسها.",
                "السجل هو لبنة الدوائر التتابعية الأساسية.",
            ],
        },
        {
            "title_ar": "ملخص المحاضرة وأمثلة امتحانية إضافية",
            "title_en": "Summary, Comparison & Extra Worked Examples — slides 33",
            "blocks": [
                ("p", "الخلاصة: المنطق التتابعي يعتمد على الحالي والسابق، والحالة هي ذاكرة النظام. المزالج تبنى أولاً، ثم منها تُبنى القلاّبات، ثم من القلاّبات يُبنى السجل. الفرق الجوهري عملياً هو <b>زمن التحديث</b>: مستوى كامل في المزلاج، حافة واحدة في القلاّب."),
                ("table", {"head": [" العنصر", "التحكم", "زمن التحديث", "الحالة الممنوعة"], "rows": [
                    ["<span class='en'>NOR SR latch</span>", "<span class='mono'>S=1</span> ضبط · <span class='mono'>R=1</span> إعادة", "مستوى فاعل", "<span class='mono'>S=R=1</span>"],
                    ["<span class='en'>NAND SR latch</span>", "<span class='mono'>S=0</span> ضبط · <span class='mono'>R=0</span> إعادة", "مستوى فاعل", "<span class='mono'>S=R=0</span>"],
                    ["<span class='en'>D latch</span>", "<span class='mono'>D</span> = البيانات", "طوال <span class='mono'>CLK=1</span>", "لا توجد"],
                    ["<span class='en'>D flip-flop</span>", "<span class='mono'>D</span> = البيانات", "الحافة الصاعدة فقط", "لا توجد"],
                    ["<span class='en'>Register</span>", "<span class='mono'>D[N-1:0]</span>", "الحافة نفسها للكل", "لا توجد"],
                ], "cls": "compact", "widths": ["24%", "32%", "24%", "20%"]}),
                ("svg", """<svg viewBox="0 0 660 168" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="20" y="16" fill="#0B2545" font-size="11" font-weight="700">Level-sensitive vs edge-triggered: same D waveform, different Q</text>
<g fill="#0B2545" font-size="10" font-family="JetBrains Mono,monospace"><text x="14" y="52">CLK</text><text x="14" y="92">D</text><text x="14" y="130">Q latch</text><text x="14" y="162">Q FF</text></g>
<polyline points="70,44 130,44 130,28 210,28 210,44 270,44 270,28 350,28 350,44 410,44 410,28 490,28 490,44 550,44" fill="none" stroke="#1D4E89" stroke-width="1.8"/>
<polyline points="70,84 150,84 150,68 230,68 230,100 310,100 310,68 430,68 430,100 550,100" fill="none" stroke="#B45309" stroke-width="1.8"/>
<polyline points="70,122 130,122 130,106 150,106 150,138 230,138 230,106 270,106 270,122 350,122 350,138 430,138 430,106 490,106 490,122 550,122" fill="none" stroke="#19A93E" stroke-width="1.8"/>
<polyline points="70,154 130,154 130,138 270,138 270,170 410,170 410,138 550,138" fill="none" stroke="#6D28D9" stroke-width="1.8"/>
<text x="470" y="24" fill="#138530" font-size="8.5">follows every change while CLK=1</text>
<text x="470" y="154" fill="#6D28D9" font-size="8.5">changes at edges only</text>
</svg>""", "مقارنة بصرية بين المستوى والحافة"),
                ("example", {"title": "مثال امتحاني — حدد <span class='mono'>Q</span> المزلاج و<span class='mono'>Q</span> القلاّب", "en": "Same input, two answers", "steps": [
                    "المعطى: <span class='mono'>D=1</span> عند أول حافة، ثم <span class='mono'>D=0</span> أثناء المستوى العالي، ثم يعود <span class='mono'>D=1</span> قبل الحافة الثانية.",
                    "مزلاج <span class='en'>D</span>: أثناء الساعة العالية يتبع <span class='mono'>D</span> لحظياً ⇒ القيم <span class='mono'>1 → 0 → 1</span> داخل النافذة نفسها.",
                    "قلاّب <span class='en'>D</span>: عند الحافة الأولى يأخذ <span class='mono'>1</span>؛ التغيّر إلى <span class='mono'>0</span> بعد الحافة مُهمَل؛ عند الحافة الثانية يأخذ <span class='mono'>1</span> ⇒ <span class='mono'>Q: 1 → 1</span> فقط عند الحواف.",
                    "الفرق: المزلاج سجّل ثلاثة تغيّيرات، والقلاّب لم يسجّل سوى القيم عند الحواف.",
                ], "answer": "المزلاج: <span class='mono'>1,0,1</span> داخل النافذة · القلاّب: <span class='mono'>1 ثم 1</span> عند الحافتين"}),
                ("note", "red", "<b>أخطاء تكلّف الدرجات:</b> خلط مستوى التنشيط بين <span class='en'>NOR</span> و<span class='en'>NAND</span>، اعتبار المزلاج حسّاساً للحافة، ونسيان أن السجل يحدَّث كل بتاته معاً.", "آخر تحذير"),
                ("drill", {"title": "تدريب سريع — ختام المحاضرة", "items": [
                    ("مزلاج حسّاس للمستوى أم الحافة؟", "للمستوى"),
                    ("قلاّب <span class='en'>D</span> متى ينسخ؟", "عند الحافة الصاعدة"),
                    ("<span class='en'>NAND SR</span> الممنوع؟", "<span class='mono'>S=R=0</span>"),
                    ("سجل 4 بت =؟", "4 قلاّبات <span class='en'>D</span> بساعة واحدة")]}),
            ],
            "traps": [
                "تعميم قواعد <span class='en'>NOR</span> على <span class='en'>NAND</span> أو العكس.",
                "رسم منحنى <span class='mono'>Q</span> للقلاّب كأنه يتبع <span class='mono'>D</span> بين الحواف.",
                "نسيان أن كل عناصر السجل تشترك في نفس الساعة.",
            ],
            "memory": [
                "Latch = level · FF = edge · Register = bank of FFs.",
                "<span class='en'>NOR</span> منع بـ <span class='mono'>11</span> · <span class='en'>NAND</span> منع بـ <span class='mono'>00</span>.",
                "القيمة الحاسمة للقلاّب هي <span class='mono'>D</span> قبل الحافة مباشرة.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "أي عنصر تخزين يكون شفافاً طوال فترة <span class='mono'>CLK=1</span>؟",
         "options": ["<span class='en'>SR latch</span>", "<span class='en'>D latch</span>", "<span class='en'>D flip-flop</span>", "<span class='en'>Register</span>"], "answer": 1,
         "sol": "مزلاج <span class='en'>D</span> حسّاس للمستوى <span class='en'>(level-sensitive)</span>: عند <span class='mono'>CLK=1</span> يكون شفافاً فيمرّر <span class='mono'>D</span> إلى <span class='mono'>Q</span> باستمرار، وعند <span class='mono'>CLK=0</span> يحفظ قيمته. القلاّب والسجل كلاهما حسّاس للحافة."},
        {"cat": "MCQ", "q": "التركيبة الممنوعة في مزلاج <span class='en'>SR</span> المبني ببوابات <span class='en'>NOR</span> هي:",
         "options": ["<span class='mono'>S=0, R=0</span>", "<span class='mono'>S=1, R=0</span>", "<span class='mono'>S=0, R=1</span>", "<span class='mono'>S=1, R=1</span>"], "answer": 3,
         "sol": "عند <span class='mono'>S=R=1</span> تُجبر بوابتا <span class='en'>NOR</span> المخرجين على <span class='mono'>Q=Q'=0</span>، وهي حالة ممنوعة؛ فإذا عاد المدخلان إلى الصفر معاً كانت الحالة النهائية غير معرّفة لأنها تعتمد على ترتيب العودة."},
        {"cat": "MCQ", "q": "قلاّب <span class='en'>D</span> الرئيسي–التابع ينسخ قيمة <span class='mono'>D</span> إلى <span class='mono'>Q</span>:",
         "options": ["طوال <span class='mono'>CLK=1</span>", "عند الحافة الصاعدة", "عند الحافة الهابطة", "عند <span class='mono'>CLK=0</span> فقط"], "answer": 1,
         "sol": "الرئيسي شفاف عند <span class='mono'>CLK=0</span> فيملأ <span class='mono'>N1</span> بقيمة <span class='mono'>D</span>، وعند الصعود يصبح معتماً والتابع شفافاً فينقل <span class='mono'>N1</span> إلى <span class='mono'>Q</span>. إذاً التحديث عند الحافة الصاعدة فقط."},
        {"cat": "MCQ", "q": "السجل ذو <span class='mono'>N</span> بت يتكوّن من:",
         "options": ["قلاّب واحد يتخزّن <span class='mono'>N</span> مرة", "<span class='mono'>N</span> مزالج بساعات مختلفة", "<span class='mono'>N</span> قلاّبات تشترك في ساعة واحدة", "<span class='mono'>N</span> بوابات <span class='en'>NOR</span>"], "answer": 2,
         "sol": "كل قلاّب يخزّن بتاً واحداً، لذلك نحتاج <span class='mono'>N</span> قلاّبات. تشترك كلها في مدخل <span class='mono'>CLK</span> واحد حتى تُحدَّث كل البتات في اللحظة نفسها."},

        {"cat": "TF", "q": "مخرجات المنطق التركيبي تعتمد على المدخلات الحالية والقيم السابقة معاً.",
         "answer": False,
         "sol": "خطأ. هذا وصف المنطق التتابعي. المنطق التركيبي <span class='en'>(combinational)</span> يعتمد فقط وفوراً على المدخلات الحالية، ولا يملك ذاكرة ولا متغيرات حالة."},
        {"cat": "TF", "q": "مزلاج <span class='en'>D</span> يسمح بتغيّر <span class='mono'>Q</span> أكثر من مرة أثناء نبضة ساعة واحدة.",
         "answer": True,
         "sol": "صح. بما أنه حسّاس للمستوى وشفاف عند <span class='mono'>CLK=1</span>، فإن كل تغيّر في <span class='mono'>D</span> أثناء المستوى العالي يظهر فوراً على <span class='mono'>Q</span>. القلاّب وحده هو الذي يتقيّد بالحافة."},
        {"cat": "TF", "q": "التركيبة الممنوعة في مزلاج <span class='en'>NAND SR</span> هي <span class='mono'>S=R=1</span>.",
         "answer": False,
         "sol": "خطأ. مدخلات <span class='en'>NAND</span> فاعلة بالصفر، والحالة الطبيعية هي <span class='mono'>S=R=1</span>. الممنوع هو <span class='mono'>S=R=0</span> لأنه يعطي <span class='mono'>Q=Q'=1</span>."},
        {"cat": "TF", "q": "تطبيق صفر على مدخل <span class='mono'>S</span> في مزلاج <span class='en'>NAND SR</span> يؤدي إلى حالة الضبط <span class='mono'>Q=1</span>.",
         "answer": True,
         "sol": "صح. عند <span class='mono'>S=0, R=1</span> تصبح ناتج البوابة العليا <span class='mono'>Q=1</span>، فيصبح <span class='mono'>Q'=0</span>، وهذا هو حالة الضبط. عند عودة <span class='mono'>S=1</span> يبقى المزلاج محتفظاً بالحالة."},

        {"cat": "CALC", "q": "مزلاج <span class='en'>NOR SR</span> يبدأ بـ <span class='mono'>Q=0</span>. طبّق بالترتيب: <span class='mono'>(S,R)=(1,0)</span> ثم <span class='mono'>(0,0)</span> ثم <span class='mono'>(0,1)</span>. ما قيمة <span class='mono'>Q</span> النهائية؟", "answers": ["0", "Q=0", "صفر"], "ph": "0 أو 1",
         "sol": "الخطوة 1: <span class='mono'>S=1,R=0</span> ⇒ ضبط <span class='mono'>Q=1,Q'=0</span>. الخطوة 2: <span class='mono'>0,0</span> ⇒ حفظ فيبقى <span class='mono'>Q=1</span>. الخطوة 3: <span class='mono'>S=0,R=1</span> ⇒ إعادة <span class='mono'>Q=0,Q'=1</span>. لذلك القيمة النهائية <span class='mono'>Q=0</span>."},
        {"cat": "CALC", "q": "مزلاج <span class='en'>D</span> يبدأ بـ <span class='mono'>Q=0</span>. أثناء <span class='mono'>CLK=1</span> كانت <span class='mono'>D=0</span> ثم <span class='mono'>D=1</span>، ثم هبطت الساعة وصار <span class='mono'>D=0</span>. ما <span class='mono'>Q</span> النهائي؟", "answers": ["1", "Q=1"], "ph": "0 أو 1",
         "sol": "أثناء المستوى العالي المزلاج شفاف: <span class='mono'>D=0</span> ⇒ <span class='mono'>Q=0</span>، ثم <span class='mono'>D=1</span> ⇒ <span class='mono'>Q=1</span>. عند هبوط الساعة يُقفل المزلاج فيحتفظ بآخر قيمة قبل الإغلاق <span class='mono'>Q=1</span>، ويُتجاهل <span class='mono'>D=0</span> اللاحق."},
        {"cat": "CALC", "q": "قلاّب <span class='en'>D</span> كانت قيمة <span class='mono'>D</span> قبل حافة صاعدة <span class='mono'>1</span>، ثم أصبحت <span class='mono'>0</span> مباشرة بعد الحافة وقبل الحافة التالية. ما <span class='mono'>Q</span> بعد الحافة الأولى؟", "answers": ["1", "Q=1"], "ph": "0 أو 1",
         "sol": "القلاّب يقرأ <span class='mono'>D</span> في لحظة الحافة الصاعدة فقط: كانت <span class='mono'>1</span> ⇒ <span class='mono'>Q=1</span>. التغيّر إلى <span class='mono'>0</span> بعد الحافة لا يصل إلى المخرج لأن الرئيسي أصبح معتماً، وسيُقرأ عند الحافة التالية فقط."},
        {"cat": "CALC", "q": "سجل من 8 بت يُحمَّل بالكلمة <span class='mono'>10100110</span> عند حافة صاعدة واحدة. كم قلاّباً يتكوّن وما الكلمة المخزّنة؟", "answers": ["8,10100110", "8 FFs, 10100110", "8 و 10100110"], "ph": "عدد القلاّبات والكلمة",
         "sol": "كل قلاّب يخزّن بتاً ⇒ نحتاج 8 قلاّبات. الساعة المشتركة تجعل البتات الثمانية تُنسخ في اللحظة نفسها، فتصبح <span class='mono'>Q₇…Q₀ = 10100110</span> دون خلط مع قيمة قديمة."},

        {"cat": "ANALYSIS", "q": "أمامك مزلاج <span class='en'>NOR SR</span>. اكتب <span class='mono'>Q</span> و<span class='mono'>Q'</span> لكل تركيبة: <span class='mono'>(1,0)</span>، <span class='mono'>(0,1)</span>، <span class='mono'>(1,1)</span>.",
         "fields": [
             {"label": "<span class='mono'>S=1,R=0</span>", "answers": ["1,0", "Q=1,Q'=0"], "ph": "Q,Q'"},
             {"label": "<span class='mono'>S=0,R=1</span>", "answers": ["0,1", "Q=0,Q'=1"], "ph": "Q,Q'"},
             {"label": "<span class='mono'>S=1,R=1</span>", "answers": ["0,0", "Q=Q'=0", "forbidden"], "ph": "Q,Q'"},
         ],
         "sol": "القاعدة: <span class='mono'>Q=(R+Q')'</span> و<span class='mono'>Q'=(S+Q)'</span>. الحالة <span class='mono'>(1,0)</span> تفرض <span class='mono'>Q=1,Q'=0</span> (ضبط). الحالة <span class='mono'>(0,1)</span> تفرض <span class='mono'>Q=0,Q'=1</span> (إعادة). الحالة <span class='mono'>(1,1)</span> تفرض <span class='mono'>Q=Q'=0</span> وهي ممنوعة لأن المخرجين ليسا متكاملين."},
        {"cat": "ANALYSIS", "q": "لديك مزلاج <span class='en'>D</span> وتتابع: <span class='mono'>CLK=1,D=0</span> ⇒ <span class='mono'>D=1</span> ⇒ <span class='mono'>CLK=0,D=0</span> ⇒ <span class='mono'>D=1</span>. حدد <span class='mono'>Q</span> النهائي وعدد تحديثاته.",
         "fields": [
             {"label": "<span class='en'>Final Q</span>", "answers": ["1", "Q=1"], "ph": "0 أو 1"},
             {"label": "<span class='en'>Updates</span>", "answers": ["2", "two", "اثنان"], "ph": "عدد التحديثات"},
         ],
         "sol": "التحديث الأول أثناء <span class='mono'>CLK=1,D=0</span> ⇒ <span class='mono'>Q=0</span>. التحديث الثاني أثناء بقاء الساعة عالية مع <span class='mono'>D=1</span> ⇒ <span class='mono'>Q=1</span>. بعد هبوط الساعة يصبح المزلاج معتماً، لذلك لا يُحتسب أي تحديث إضافي رغم تغيّر <span class='mono'>D</span>. النهائي <span class='mono'>Q=1</span> بعد تحديثين."},
        {"cat": "ANALYSIS", "q": "قلاّب رئيسي–تابع: قبل الحافة الأولى <span class='mono'>D=1</span>، وبعدها <span class='mono'>D=0</span>، وقبل الحافة الثانية <span class='mono'>D=1</span>. اكتب <span class='mono'>Q</span> بعد كل حافة و<span class='mono'>N1</span> قبل الثانية.",
         "fields": [
             {"label": "<span class='en'>Q after edge 1</span>", "answers": ["1", "Q=1"], "ph": "0 أو 1"},
             {"label": "<span class='en'>N1 before edge 2</span>", "answers": ["1", "N1=1"], "ph": "0 أو 1"},
             {"label": "<span class='en'>Q after edge 2</span>", "answers": ["1", "Q=1"], "ph": "0 أو 1"},
         ],
         "sol": "عند <span class='mono'>CLK=0</span> قبل الحافة الأولى الرئيسي شفاف ⇒ <span class='mono'>N1=1</span>، وعند الصعود ينتقل إلى <span class='mono'>Q=1</span>. بعد الحافة يصبح الرئيسي معتماً فيبقى <span class='mono'>N1=1</span> رغم <span class='mono'>D=0</span>. قبل الحافة الثانية يعود الرئيسي للشفافية مع <span class='mono'>D=1</span> ⇒ <span class='mono'>N1=1</span>، وعند الصعود يبقى <span class='mono'>Q=1</span>."},

        {"cat": "DESIGN", "q": "صمّم مزلاج <span class='en'>D</span> انطلاقاً من مزلاج <span class='en'>SR</span>، واكتب تعبيري <span class='mono'>S</span> و<span class='mono'>R</span> اللذين يمنعان الحالة الممنوعة.", "answers": ["S=D·CLK, R=D'·CLK", "S=DCLK,R=D'CLK", "S = D CLK ; R = D' CLK"], "ph": "S = ... , R = ...",
         "sol": "نضيف عاكساً للبيانات فينتج <span class='mono'>D'</span>، ثم بوابتي <span class='en'>AND</span> مع الساعة: <span class='mono'>S=D·CLK</span> و<span class='mono'>R=D'·CLK</span>. بما أن <span class='mono'>D'</span> نقيض <span class='mono'>D</span>، فلا يمكن أن يكون <span class='mono'>S=R=1</span> معاً. عند <span class='mono'>CLK=0</span> يصبح <span class='mono'>S=R=0</span> (حفظ)، وعند <span class='mono'>CLK=1</span> يمرّر <span class='mono'>D</span> إلى <span class='mono'>Q</span>."},
        {"cat": "DESIGN", "q": "صمّم سجلاً من 4 بت يخزّن الكلمة <span class='mono'>1101</span>. اكتب عدد القلاّبات وترتيب الأسلاك عند الحافة.", "answers": ["4 D FFs sharing CLK; Q=1101", "4,1101", "أربعة قلاّبات D بساعة مشتركة"], "ph": "العدد والكلمة",
         "sol": "نأخذ أربعة قلاّبات <span class='en'>D</span>، نربط مداخل بياناتها بـ <span class='mono'>D₃=1, D₂=1, D₁=0, D₀=1</span>، ونشترك بينها كلها في <span class='mono'>CLK</span> واحد. عند الصعود تُنسخ القيم الأربع معاً فيصبح <span class='mono'>Q₃Q₂Q₁Q₀=1101</span>، وتبقى محفوظة حتى الحافة التالية."},
        {"cat": "DESIGN", "q": "حوّل مزلاج <span class='en'>NOR SR</span> إلى ما يعادله ببوابات <span class='en'>NAND</span> من حيث مستويات التنشيط والمنع.", "answers": ["active-low inputs; S=0 sets, R=0 resets, forbidden=00", "NAND: S=0,R=1 set; R=0,S=1 reset; 00 forbidden", "S=0,R=1,forbidden 00"], "ph": "قواعد NAND",
         "sol": "نستبدل بوابتي <span class='en'>NOR</span> ببوابتي <span class='en'>NAND</span> متقاطعتين فتنقلب مستويات التنشيط: الحالة الساكنة <span class='mono'>S=R=1</span>، الضبط بـ <span class='mono'>S=0,R=1</span>، والإعادة بـ <span class='mono'>R=0,S=1</span>، والمنع بـ <span class='mono'>S=R=0</span> حيث يصبح <span class='mono'>Q=Q'=1</span>."},

        {"cat": "TRAP", "q": "طالب كتب: «قلاّب <span class='en'>D</span> يحدّث <span class='mono'>Q</span> طوال فترة <span class='mono'>CLK=1</span>». ما الخطأ؟", "answers": ["هذا وصف مزلاج D؛ القلاّب يتحدث عند الحافة الصاعدة فقط", "القلاّب يتحدث عند الحافة الصاعدة فقط", "edge only"], "ph": "التصحيح",
         "sol": "الخطأ أنه نقل خاصية المزلاج الشفاف إلى القلاّب. مزلاج <span class='en'>D</span> حسّاس للمستوى ويتحدّث طوال <span class='mono'>CLK=1</span>. أما قلاّب <span class='en'>D</span> المبني من مزلاجين متعاكسين فينسخ <span class='mono'>D</span> إلى <span class='mono'>Q</span> عند الحافة الصاعدة فقط، ويحفظ قيمته في باقي الأوقات."},
        {"cat": "TRAP", "q": "طالب قال: «في مزلاج <span class='en'>NOR SR</span>، إذا <span class='mono'>S=R=1</span> فإن <span class='mono'>Q=Q'=1</span>». صحّح له.", "answers": ["الصحيح Q=Q'=0 ممنوعة", "Q=Q'=0", "both zero"], "ph": "القيمة الصحيحة",
         "sol": "الصحيح أن كلا المخرجين يصبح <span class='mono'>0</span>، لأن بوابة <span class='en'>NOR</span> تُخرج صفراً متى كان أي مدخل لها 1. القيمة <span class='mono'>Q=Q'=1</span> تخص مزلاج <span class='en'>NAND</span> عند <span class='mono'>S=R=0</span>. وبعودة مدخلي <span class='en'>NOR</span> إلى الصفر معاً تكون الحالة النهائية غير معرّفة، ولذلك تُمنع هذه التركيبة."},
    ],
    "final": {
        "blocks": [
            ("table", {"head": [" العنصر", "مستوى أم حافة؟", "القاعدة الذهبية", "الممنوع"], "rows": [
                ["<span class='en'>NOR SR</span>", "مستوى", "<span class='mono'>1,0</span> ضبط · <span class='mono'>0,1</span> إعادة · <span class='mono'>00</span> حفظ", "<span class='mono'>11</span>"],
                ["<span class='en'>NAND SR</span>", "مستوى", "<span class='mono'>0,1</span> ضبط · <span class='mono'>1,0</span> إعادة · <span class='mono'>11</span> حفظ", "<span class='mono'>00</span>"],
                ["<span class='en'>D latch</span>", "مستوى", "<span class='mono'>CLK=1 ⇒ Q=D</span>", "لا يوجد"],
                ["<span class='en'>D flip-flop</span>", "حافة صاعدة", "<span class='mono'>Q⁺=D</span> عند الصعود", "لا يوجد"],
                ["<span class='en'>Register</span>", "حافة واحدة", "<span class='mono'>N</span> قلاّبات + <span class='mono'>CLK</span> مشترك", "لا يوجد"],
            ], "cls": "compact", "widths": ["22%", "18%", "42%", "18%"]}),
            ("note", "green", "<b>سلسلة البناء:</b> بوابات متقاطعة ⇒ مزلاج <span class='en'>SR</span> ⇒ مزلاج <span class='en'>D</span> ⇒ قلاّب رئيسي–تابع ⇒ سجل من <span class='mono'>N</span> بت. كل خطوة تحل مشكلة في التي قبلها.", "سلسلة البناء"),
            ("note", "amber", "<b>اللحظة الحاسمة:</b> في مزلاج <span class='en'>D</span> تقرأ آخر قيمة قبل <b>هبوط</b> الساعة، وفي قلاّب <span class='en'>D</span> تقرأ القيمة قبل <b>الصعود</b> مباشرة. أي تغيّر بعد اللحظة الحاسمة مُهمَل في تلك الدورة.", "اللحظة الحاسمة"),
            ("note", "red", "<b>خمسة أخطاء قاتلة:</b><ol class='clean'><li>خلط مستويات <span class='en'>NOR</span> و<span class='en'>NAND</span>.</li><li>اعتبار المزلاج حسّاساً للحافة.</li><li>حساب نبضة بين الحواف.</li><li>ظن أن السجل يحدّث بتاً كل مرة.</li><li>نسيان أن <span class='mono'>Q</span> و<span class='mono'>Q'</span> ليسا متكاملين في الحالة الممنوعة.</li></ol>", "أخطر الأخطاء"),
            ("note", "sky", "<b>طريقة التحقق:</b> ارسم جدولاً بأعمدة <span class='mono'>CLK, D, S, R, Q, Q'</span> واملأه خطوة بخطوة حتى لحظة الحافة أو إغلاق المستوى؛ لا تعتمد على قراءة الرسم النهائية.", "طريقة التحقق"),
        ]
    },
    "lab": {
        "title": "🧪 معمل المزلاج والقلاّب — <span class='en'>Latch / Flip-Flop Timing Stepper</span>",
        "note": "اختر نوع العنصر وأدخل تتابع <span class='mono'>D</span> على شكل بتات مثل 010110، ثم شغّل خطوة بخطوة لترى <span class='mono'>CLK</span> و<span class='mono'>N1</span> و<span class='mono'>Q</span> عند كل لحظة. قارن المزلاج الشفاف بالقلاّب الحسّاس للحافة.",
        "controls": """<div class="lab-field"><label>Element / العنصر</label><select id="lvElem"><option value="latch">D latch (level-sensitive)</option><option value="ff">D flip-flop (rising edge)</option></select></div>
<div class="lab-field"><label>D bit string / تتابع البيانات</label><input id="lvD" value="010110"></div>
<div class="lab-field"><label>Clock pattern / نمط الساعة</label><input id="lvClk" value="001100110011"></div>
<div class="lab-field"><label>Initial Q / الحالة الابتدائية</label><select id="lvInit"><option>0</option><option>1</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document;
  const el=D.getElementById('lvElem'), ds=D.getElementById('lvD'), cs=D.getElementById('lvClk'),
        ini=D.getElementById('lvInit'), out=D.getElementById('labOut');
  function bits(s){return (s||'').replace(/[^01]/g,'').split('').map(Number);}
  function run(){
    const mode=el.value, d=bits(ds.value), clk=bits(cs.value);
    const n=Math.min(d.length,clk.length);
    let q=+ini.value, n1=q, lines=[], prevClk=clk[0]||0;
    lines.push('MODE: '+(mode==='latch'?'D latch (transparent when CLK=1)':'D flip-flop (rising edge)'));
    lines.push('D  : '+d.slice(0,n).join(' '));
    lines.push('CLK: '+clk.slice(0,n).join(' '));
    lines.push('step | CLK | D | N1 | Q  | event');
    lines.push('-----+-----+---+----+----+----------------------------');
    for(let i=0;i<n;i++){
      const c=clk[i], x=d[i]; let ev='hold / opaque';
      if(mode==='latch'){
        if(c===1){q=x;n1=x;ev='TRANSPARENT: Q follows D';}
        else {ev='opaque: Q retains '+q;}
      }else{
        if(c===0){n1=x;ev='master transparent: N1 follows D';}
        else {if(prevClk===0){q=n1;ev='RISING EDGE: Q <- N1';} else ev='slave transparent, master opaque';}
      }
      lines.push('  '+String(i+1).padStart(2)+'  |  '+c+'  | '+x+' | '+n1+'  | '+q+'  | '+ev);
      prevClk=c;
    }
    lines.push('FINAL Q = '+q);
    lines.push(mode==='latch'
      ? 'Check: last D while CLK=1 decides Q; later D changes are ignored.'
      : 'Check: D immediately BEFORE each rising edge decides Q.');
    out.textContent=lines.join('\n');
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{el.value='latch';ds.value='010110';cs.value='001100110011';ini.value='0';out.textContent='—';});
  run();
})();
""",
}
