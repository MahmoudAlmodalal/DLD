# -*- coding: utf-8 -*-
"""Lecture 10 — Multiplexers & Decoders (slides 1–15)."""

LECTURE = {
    "num": 10,
    "title_ar": "المُختارات والمفكّكات",
    "title_en": "Multiplexers & Decoders — Combinational Building Blocks",
    "slides": 15,
    "topics": ["المُختار 2:1", "المُختار كجدول بحث", "تقليل حجم المُختار", "المفكّك one-hot", "تنفيذ المفكّك بـ AND", "المفكّك مع OR"],
    "objectives": [
        "كتابة معادلة المُختار 2:1 وقراءة جدول الحقيقة الخاص به.",
        "برمجة مُختار 2ᴺ:1 لتنفيذ أي دالة ذات <span class='mono'>N</span> مدخلات عبر جدول الحقيقة.",
        "تقليل حجم المُختار إلى 2ᴺ⁻¹:1 بعزل أحد المتغيرات وتعويضه بـ <span class='mono'>0</span> أو <span class='mono'>1</span> أو المتغير نفسه أو نفيه.",
        "وصف عمل المفكّك <span class='mono'>N:2ᴺ</span> وتمييز مخرجاته <span class='en'>one-hot</span>.",
        "بناء المفكّك من بوابات <span class='mono'>AND</span> واستخدامه مع بوابة <span class='mono'>OR</span> لتنفيذ الدوال بصيغة <span class='en'>SOP</span>.",
    ],
    "pages": [
        {
            "title_ar": "نظرة عامة: مُختارات ومفكّكات",
            "title_en": "Overview — MUX & Decoder Building Blocks · slides 1–3",
            "blocks": [
                ("p", "المُختار <span class='en'>(multiplexer أو mux)</span> دائرة تختار مخرجاً واحداً من عدة مدخلات بحسب قيمة إشارة الاختيار <span class='en'>(select)</span>. أما المفكّك <span class='en'>(decoder)</span> فيُفعّل مخرجاً واحداً فقط من بين <span class='mono'>2ᴺ</span> مخرجات بحسب تركيبة المدخلات. كلاهما من أكثر العناصر شيوعاً في المنطق التوافقي."),
                ("cols", [
                    [("note", "sky", "<b>ما الذي ستنجزه في هذه المحاضرة؟</b><ul class='clean'><li>قراءة المُختار 2:1 وكتابة معادلته.</li><li>تنفيذ دالة بمُختار 4:1 كجدول بحث.</li><li>تقليل المُختار إلى 2:1 بعزل متغير.</li><li>بناء مفكّك 2:4 وربطه بـ <span class='mono'>OR</span>.</li></ul>", "<span class='en'>Learning goals</span>")],
                    [("note", "green", "<b>القاعدة الذهبية:</b> المُختار <b>يختار</b> أحد مدخلاته، والمفكّك <b>يُفعّل</b> أحد مخرجاته. في الاثنين تقرأ الدالة من جدول الحقيقة أولاً، ثم توصل الأسلاك.", "<span class='en'>Golden rule</span>")]
                ], "1fr 1fr"),
                ("svg", """<svg viewBox="0 0 660 155" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Two combinational building blocks: 2:1 mux (left) and 2:4 decoder (right)</text>
<path d="M135,42 L205,42 L235,72 L205,132 L135,132 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<line x1="60" y1="58" x2="135" y2="58"/><line x1="60" y1="116" x2="135" y2="116"/><line x1="60" y1="87" x2="135" y2="87"/>
<text x="52" y="62" fill="#0B2545" font-size="9">D0</text><text x="52" y="120" fill="#0B2545" font-size="9">D1</text><text x="52" y="91" fill="#0B2545" font-size="9">S</text>
<text x="148" y="70" fill="#138530" font-size="10">0</text><text x="148" y="112" fill="#138530" font-size="10">1</text>
<line x1="235" y1="87" x2="300" y2="87"/><text x="304" y="91" fill="#0B2545" font-size="10">Y</text>
<rect x="390" y="42" width="120" height="90" rx="4" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.5"/>
<text x="450" y="60" fill="#0B2545" font-size="9" text-anchor="middle" font-weight="700" font-family="Inter">2:4 Decoder</text>
<line x1="330" y1="70" x2="390" y2="70"/><line x1="330" y1="105" x2="390" y2="105"/><text x="322" y="74" fill="#0B2545" font-size="9">A1</text><text x="322" y="109" fill="#0B2545" font-size="9">A0</text>
<g fill="#0B2545" font-size="9"><text x="520" y="62">Y3 (11)</text><text x="520" y="82">Y2 (10)</text><text x="520" y="102">Y1 (01)</text><text x="520" y="122">Y0 (00)</text></g>
<text x="165" y="150" fill="#475569" font-size="8.5" text-anchor="middle" font-family="Inter">select chooses an input</text><text x="450" y="150" fill="#475569" font-size="8.5" text-anchor="middle" font-family="Inter">input selects one hot output</text>
</svg>""", "رمزا المُختار والمفكّك"),
                ("table", {"head": ["العنصر", "عدد المدخلات", "عدد المخرجات", "الوظيفة"], "rows": [
                    ["مُختار 2:1", "2 بيانات + اختيار واحد", "1", "Y = D0 أو D1"],
                    ["مُختار 4:1", "4 بيانات + اختياران", "1", "اختيار بين 4 مدخلات"],
                    ["مفكّك 2:4", "2", "4", "مخرج واحد عالٍ <span class='en'>one-hot</span>"],
                    ["مفكّك 3:8", "3", "8", "مخرج واحد عالٍ"],
                ], "cls": "compact", "widths": ["22%", "30%", "18%", "30%"]}),
                ("note", "amber", "<b>لماذا نهتم بالاثنين؟</b> المُختار يُستخدم لتنفيذ الدوال بأسلاك ثابتة، والمفكّك يُستخدم لتوليد كل الحدود <span class='en'>(minterms)</span> دفعة واحدة ثم جمع الحدود المطلوبة بـ <span class='mono'>OR</span>.", "<span class='en'>Why they matter</span>"),
                ("drill", {"title": "تدريب سريع — نظرة عامة", "items": [
                    ("ماذا يفعل المُختار؟", "يختار مخرجاً من عدة مدخلات"),
                    ("عدد مخرجات مفكّك 3 مداخل", "8"),
                    ("معنى one-hot", "مخرج واحد فقط عالٍ"),
                    ("إشارة الاختيار تُسمى أيضاً", "control signal")]}),
            ],
            "traps": [
                "الخلط بين مدخلات البيانات ومدخلات الاختيار في المُختار.",
                "ظن أن المفكّك يفعّل أكثر من مخرج في الحالة الواحدة.",
                "نسيان أن عدد مخرجات المفكّك <span class='mono'>2ᴺ</span> وليس <span class='mono'>2N</span>.",
            ],
            "memory": [
                "MUX: many inputs → one output.",
                "Decoder: N inputs → 2ᴺ one-hot outputs.",
                "ابدأ دائماً من جدول الحقيقة.",
            ],
        },
        {
            "title_ar": "المُختار 2:1: المعادلة وجدول الحقيقة",
            "title_en": "2:1 Multiplexer — Equation & Truth Table · slides 4–5",
            "blocks": [
                ("p", "للمُختار 2:1 مدخلا بيانات <span class='mono'>D0, D1</span> ومدخل اختيار <span class='mono'>S</span> ومخرج واحد <span class='mono'>Y</span>. إذا <span class='mono'>S=0</span> فـ <span class='mono'>Y=D0</span>، وإذا <span class='mono'>S=1</span> فـ <span class='mono'>Y=D1</span>. لذلك يُسمى <span class='mono'>S</span> أيضاً إشارة تحكم <span class='en'>(control signal)</span>."),
                ("table", {"head": ["S", "D1", "D0", "Y"], "rows": [
                    ["0", "0", "0", "0"], ["0", "0", "1", "1"], ["0", "1", "0", "0"], ["0", "1", "1", "1"],
                    ["1", "0", "0", "0"], ["1", "0", "1", "0"], ["1", "1", "0", "1"], ["1", "1", "1", "1"],
                ], "cls": "compact", "widths": ["25%", "25%", "25%", "25%"]}),
                ("formula", "Y = S' D0 + S D1"),
                ("svg", """<svg viewBox="0 0 660 155" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">2:1 mux symbol and its sum-of-products implementation</text>
<path d="M110,38 L165,38 L190,68 L165,120 L110,120 Z" fill="#EAF3FC" stroke="#1D4E89"/><text x="122" y="64" fill="#138530" font-size="10">0</text><text x="122" y="104" fill="#138530" font-size="10">1</text>
<line x1="40" y1="52" x2="110" y2="52"/><line x1="40" y1="106" x2="110" y2="106"/><line x1="40" y1="80" x2="110" y2="80"/>
<text x="32" y="56" fill="#0B2545" font-size="9">D0</text><text x="32" y="110" fill="#0B2545" font-size="9">D1</text><text x="32" y="84" fill="#0B2545" font-size="9">S</text>
<line x1="190" y1="80" x2="245" y2="80"/><text x="250" y="84" fill="#0B2545" font-size="10">Y</text>
<text x="300" y="46" fill="#475569" font-size="9" font-family="Inter">SOP: Y = S'D0 + SD1</text>
<path d="M330,62 L360,62 A17,17 0 0 1 360,96 L330,96 Z" fill="#E8F8EE" stroke="#19A93E"/><path d="M330,108 L360,108 A17,17 0 0 1 360,142 L330,142 Z" fill="#E8F8EE" stroke="#19A93E"/>
<line x1="280" y1="70" x2="330" y2="70"/><line x1="280" y1="126" x2="330" y2="126"/><text x="272" y="74" fill="#0B2545" font-size="9">D0</text><text x="272" y="130" fill="#0B2545" font-size="9">D1</text>
<path d="M420,60 Q440,60 460,80 Q440,100 420,100 Q430,80 420,60 Z" fill="#EAF3FC" stroke="#1D4E89"/><line x1="377" y1="79" x2="420" y2="79"/><line x1="377" y1="125" x2="420" y2="91"/>
<text x="465" y="84" fill="#0B2545" font-size="10">S'D0</text><text x="465" y="116" fill="#0B2545" font-size="10">SD1</text>
<text x="330" y="155" fill="#475569" font-size="8.5" font-family="Inter">Inverter makes S'; two AND terms feed one OR gate.</text>
</svg>""", "رمز المُختار 2:1 وتنفيذه بمنطق SOP"),
                ("example", {"title": "اشتقاق المعادلة من الجدول", "en": "Minterm derivation", "steps": [
                    "الصفوف التي فيها <span class='mono'>Y=1</span>: <span class='mono'>S'D1'D0</span>، <span class='mono'>S'D1D0</span>، <span class='mono'>SD1D0'</span>، <span class='mono'>SD1D0</span>.",
                    "نجمع أول حدين: <span class='mono'>S'D0(D1'+D1)=S'D0·1=S'D0</span>.",
                    "ونجمع الحدين الأخيرين: <span class='mono'>SD1(D0'+D0)=SD1·1=SD1</span>.",
                    "الناتج <span class='mono'>Y=S'D0+SD1</span>، وهو ما يطابق قراءة الجدول: <span class='mono'>S=0⇒Y=D0</span> و<span class='mono'>S=1⇒Y=D1</span> ✓",
                ], "answer": "Y = S'·D0 + S·D1"}),
                ("note", "sky", "<b>قراءة سريعة:</b> حدّ <span class='mono'>S'D0</span> يعني «اختار المسار الأول عندما <span class='mono'>S=0</span>»، وحدّ <span class='mono'>SD1</span> يعني «اختار المسار الثاني عندما <span class='mono'>S=1</span>». لا تحتاج خريطة كرنوغ هنا.", "<span class='en'>Quick reading</span>"),
                ("drill", {"title": "تدريب سريع — المُختار 2:1", "items": [
                    ("عند S=0 فإن Y", "D0"),
                    ("عند S=1 فإن Y", "D1"),
                    ("معادلة المُختار", "S'D0 + SD1"),
                    ("عدد بياناته", "اثنتان")]}),
            ],
            "traps": [
                "عكس المدخلين في المعادلة فتصبح <span class='mono'>SD0 + S'D1</span>.",
                "نسيان نفي <span class='mono'>S</span> في الحد الأول.",
                "اعتبار <span class='mono'>Y=D0+D1</span> مستقلاً عن الاختيار.",
            ],
            "memory": [
                "S=0 → D0، S=1 → D1.",
                "Y = S'D0 + SD1.",
                "S يُسمى control signal.",
            ],
        },
        {
            "title_ar": "المُختار كجدول بحث: دالة 2:4",
            "title_en": "MUX as a Lookup Table — slides 6",
            "blocks": [
                ("p", "يمكن برمجة المُختار لتنفيذ أي دالة: نُدخل متغيرات الدالة إلى خطوط الاختيار، ثم نضبط كل مدخل بيانات على <span class='mono'>0</span> أو <span class='mono'>1</span> وفق صفٍّ من جدول الحقيقة. مُختار <span class='mono'>2ᴺ:1</span> ينفّذ أي دالة لها <span class='mono'>N</span> مدخلات، وبتغيير ثوابت البيانات نُعيد برمجته لوظيفة أخرى."),
                ("table", {"head": ["A", "B", "Y=AB", " Select A1A0", " Data input"], "rows": [
                    ["0", "0", "0", "00 → D0", "0"], ["0", "1", "0", "01 → D1", "0"],
                    ["1", "0", "0", "10 → D2", "0"], ["1", "1", "1", "11 → D3", "1"],
                ], "cls": "compact", "widths": ["12%", "12%", "20%", "30%", "26%"]}),
                ("svg", """<svg viewBox="0 0 660 160" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">4:1 mux programmed as a two-input AND gate</text>
<path d="M225,34 L300,34 L330,64 L300,146 L225,146 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<g fill="#138530" font-size="10"><text x="235" y="56">0</text><text x="235" y="80">1</text><text x="235" y="104">2</text><text x="235" y="128">3</text></g>
<g stroke="#0B2545" stroke-width="1.3"><line x1="150" y1="50" x2="225" y2="50"/><line x1="150" y1="74" x2="225" y2="74"/><line x1="150" y1="98" x2="225" y2="98"/><line x1="150" y1="122" x2="225" y2="122"/></g>
<g fill="#0B2545" font-size="10"><text x="120" y="54">D0=0</text><text x="120" y="78">D1=0</text><text x="120" y="102">D2=0</text><text x="120" y="126">D3=1</text></g>
<g stroke="#B45309" stroke-width="1.3"><line x1="120" y1="152" x2="225" y2="152"/><line x1="120" y1="154" x2="225" y2="140"/></g>
<text x="60" y="158" fill="#B45309" font-size="9">select = A (MSB), B (LSB)</text>
<line x1="330" y1="90" x2="390" y2="90"/><text x="394" y="94" fill="#0B2545" font-size="11">Y=AB</text>
<text x="430" y="60" fill="#138530" font-size="11" font-weight="700">D0 D1 D2 D3 = 0 0 0 1</text>
<text x="430" y="88" fill="#475569" font-size="9" font-family="Inter">D index = binary value of select (AB).</text>
<text x="430" y="112" fill="#475569" font-size="9" font-family="Inter">Only the 11 row gives 1 for AND.</text>
<text x="430" y="136" fill="#475569" font-size="9" font-family="Inter">Change constants → reprogram the mux.</text>
</svg>""", "مُختار 4:1 منفّذ بوابة AND"),
                ("example", {"title": "برمجة دوال أخرى خطوة بخطوة", "en": "OR and XOR", "steps": [
                    "دالة <span class='mono'>A+B</span>: جدولها <span class='mono'>00→0, 01→1, 10→1, 11→1</span>، إذن <span class='mono'>D0D1D2D3=0111</span>.",
                    "التحقق عند <span class='mono'>A=1,B=0</span>: الاختيار <span class='mono'>10</span> فيختار <span class='mono'>D2=1</span>، و<span class='mono'>A+B=1</span> ✓",
                    "دالة <span class='mono'>A⊕B</span>: جدولها <span class='mono'>00→0, 01→1, 10→1, 11→0</span>، إذن <span class='mono'>D0D1D2D3=0110</span>.",
                    "التحقق عند <span class='mono'>A=B=1</span>: يختار <span class='mono'>D3=0</span>، و<span class='mono'>1⊕1=0</span> ✓",
                ], "answer": "AND=0001 · OR=0111 · XOR=0110 كثوابت بيانات"}),
                ("note", "green", "<b>ترتيب خطوط الاختيار:</b> في هذه المحاضرة <span class='mono'>A</span> هو البت الأكثر أهمية و<span class='mono'>B</span> الأقل أهمية. لو عكسناهما لتبادلنا مواضع <span class='mono'>D1</span> و<span class='mono'>D2</span>، وهو نفس التبادل هنا لأن <span class='mono'>A+B</span> و<span class='mono'>A⊕B</span> متناظرتان، لكنه يهم في الدوال العامة.", "<span class='en'>Select order</span>"),
                ("drill", {"title": "تدريب سريع — مُختار كجدول بحث", "items": [
                    ("ثوابت AND", "0001"),
                    ("ثوابت OR", "0111"),
                    ("ثوابت XOR", "0110"),
                    ("عدد مدخلات بيانات مُختار 4:1", "أربعة")]}),
            ],
            "traps": [
                "ترتيب ثوابت البيانات بترتيب عكسي.",
                "نسيان أن رقم <span class='mono'>Dᵢ</span> يساوي القيمة الثنائية لخطوط الاختيار.",
                "اعتبار تغيير الثوابت يغير الدالة دون تغيير الأسلاك — هذا صحيح، لكنه غير صحيح إذا تغيّر ترتيب الاختيار.",
            ],
            "memory": [
                "MUX data constants = truth-table rows.",
                "AND=0001 · OR=0111 · XOR=0110.",
                "2ᴺ:1 implements any N-input function.",
            ],
        },
        {
            "title_ar": "تقليل المُختار إلى 2ᴺ⁻¹:1",
            "title_en": "Factoring One Literal — 2^(N−1):1 MUX · slides 7–8",
            "blocks": [
                ("p", "يمكن تقليل حجم المُختار إلى النصف باستخدام مُختار <span class='mono'>2ᴺ⁻¹:1</span>: نجعل أحد متغيرات الدالة هو خط الاختيار، ونعوّض مدخلات البيانات بدلالة المتغير المتبقي أو بـ <span class='mono'>0</span> أو <span class='mono'>1</span>. نبدأ بجدول الحقيقة ثم ندمج كل زوج من الصفوف لإلغاء المتغير الأيمن."),
                ("formula", "Y = S' D0 + S D1 &nbsp;·&nbsp; S = A &nbsp;·&nbsp; D0 = Y|A=0 &nbsp;·&nbsp; D1 = Y|A=1"),
                ("example", {"title": "دالة AND بمُختار 2:1 — خطوة بخطوة", "en": "Factored AND", "steps": [
                    "جدول <span class='mono'>Y=AB</span>: <span class='mono'>00→0, 01→0, 10→0, 11→1</span>.",
                    "نجمع الصفين اللذين فيهما <span class='mono'>A=0</span>: <span class='mono'>Y=0</span> مهما كانت <span class='mono'>B</span>، إذن <span class='mono'>D0=0</span>.",
                    "عند <span class='mono'>A=1</span>: <span class='mono'>B=0⇒Y=0</span> و<span class='mono'>B=1⇒Y=1</span>، إذن <span class='mono'>Y=B</span> و<span class='mono'>D1=B</span>.",
                    "النتيجة: مُختار 2:1 باختيار <span class='mono'>S=A</span> وبيانات <span class='mono'>D0=0, D1=B</span>. تحقق <span class='mono'>A=1,B=1⇒Y=B=1=AB</span> ✓",
                ], "answer": "S=A, D0=0, D1=B"}),
                ("example", {"title": "دالة XOR بمُختار 2:1 — خطوة بخطوة", "en": "Factored XOR", "steps": [
                    "جدول <span class='mono'>Y=A⊕B</span>: <span class='mono'>00→0, 01→1, 10→1, 11→0</span>.",
                    "عند <span class='mono'>A=0</span>: <span class='mono'>B=0⇒0</span> و<span class='mono'>B=1⇒1</span>، إذن <span class='mono'>D0=B</span>.",
                    "عند <span class='mono'>A=1</span>: <span class='mono'>B=0⇒1</span> و<span class='mono'>B=1⇒0</span>، إذن <span class='mono'>D1=B'</span>.",
                    "النتيجة: <span class='mono'>S=A, D0=B, D1=B'</span>. تحقق <span class='mono'>A=1,B=1⇒Y=B'=0=1⊕1</span> ✓",
                ], "answer": "S=A, D0=B, D1=B'"}),
                ("svg", """<svg viewBox="0 0 660 196" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="16" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Two 2:1 muxes: factored AND (top) and factored XOR (bottom)</text>
<path d="M160,30 L215,30 L242,58 L215,100 L160,100 Z" fill="#EAF3FC" stroke="#1D4E89"/><text x="170" y="52" fill="#138530" font-size="9">0</text><text x="170" y="84" fill="#138530" font-size="9">1</text>
<line x1="85" y1="44" x2="160" y2="44"/><line x1="85" y1="86" x2="160" y2="86"/><line x1="85" y1="65" x2="160" y2="65"/>
<text x="50" y="48" fill="#0B2545" font-size="9">0</text><text x="50" y="90" fill="#0B2545" font-size="9">B</text><text x="50" y="69" fill="#0B2545" font-size="9">A</text>
<line x1="242" y1="65" x2="300" y2="65"/><text x="304" y="69" fill="#0B2545" font-size="10">Y=AB</text>
<text x="340" y="52" fill="#138530" font-size="10.5" font-weight="700">AND: D0=0, D1=B, S=A</text><text x="340" y="78" fill="#475569" font-size="9" font-family="Inter">A=0 kills the output; A=1 passes B.</text>
<path d="M160,116 L215,116 L242,144 L215,186 L160,186 Z" fill="#E8F8EE" stroke="#19A93E"/><text x="170" y="138" fill="#138530" font-size="9">0</text><text x="170" y="170" fill="#138530" font-size="9">1</text>
<line x1="85" y1="130" x2="160" y2="130"/><line x1="85" y1="172" x2="160" y2="172"/><line x1="85" y1="151" x2="160" y2="151"/>
<text x="50" y="134" fill="#0B2545" font-size="9">B</text><text x="50" y="176" fill="#0B2545" font-size="9">B'</text><text x="50" y="155" fill="#0B2545" font-size="9">A</text>
<line x1="242" y1="151" x2="300" y2="151"/><text x="304" y="155" fill="#0B2545" font-size="10">Y=A⊕B</text>
<text x="340" y="138" fill="#138530" font-size="10.5" font-weight="700">XOR: D0=B, D1=B', S=A</text><text x="340" y="164" fill="#475569" font-size="9" font-family="Inter">A=0 passes B; A=1 passes its complement.</text>
</svg>""", "استخدام مُختار 2:1 لتنفيذ AND وXOR"),
                ("table", {"head": ["الدالة", "صفوف A=0", "D0", "صفوف A=1", "D1"], "rows": [
                    ["AB", "00, 01 ⇒ 0", "0", "10⇒0, 11⇒1", "B"],
                    ["A⊕B", "00⇒0, 01⇒1", "B", "10⇒1, 11⇒0", "B'"],
                    ["A+B", "00⇒0, 01⇒1", "B", "10⇒1, 11⇒1", "1"],
                ], "cls": "compact", "widths": ["18%", "26%", "14%", "26%", "16%"]}),
                ("drill", {"title": "تدريب سريع — تقليل الحجم", "items": [
                    ("حجم مُختار دالة بمتغيرين", "2:1"),
                    ("في AND: D1", "B"),
                    ("في XOR: D0 وD1", "B وB'"),
                    ("ما الذي يُعطى لخط الاختيار؟", "أحد المتغيرات (A)")]}),
            ],
            "traps": [
                "نسيان قلب <span class='mono'>B</span> في <span class='mono'>D1</span> لدالة XOR.",
                "اعتبار <span class='mono'>D0</span> دائماً <span class='mono'>0</span> — يعتمد على الدالة.",
                "اختيار المتغير الخاطئ لخط الاختيار دون إعادة دمج الصفوف.",
            ],
            "memory": [
                "Factor one literal: 2ᴺ:1 → 2ᴺ⁻¹:1.",
                "AND: S=A, D0=0, D1=B.",
                "XOR: S=A, D0=B, D1=B'.",
            ],
        },
        {
            "title_ar": "المفكّك: مخرجات one-hot",
            "title_en": "Decoders — N:2ᴺ One-Hot Outputs · slides 10",
            "blocks": [
                ("p", "المفكّك له <span class='mono'>N</span> مداخل و<span class='mono'>2ᴺ</span> مخرجات، ويُفعّل مخرجاً واحداً فقط بحسب تركيبة المدخلات. في مفكّك 2:4 إذا <span class='mono'>A1A0=00</span> فـ <span class='mono'>Y0=1</span>، وإذا <span class='mono'>01</span> فـ <span class='mono'>Y1=1</span>، وهكذا. تسمى المخرجات <b>أحادية السخونة</b> <span class='en'>(one-hot)</span> لأن واحداً فقط منها يكون عالياً في أي لحظة."),
                ("svg", """<svg viewBox="0 0 660 155" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">2:4 decoder — the input code selects exactly one hot output</text>
<rect x="235" y="30" width="150" height="112" rx="4" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.5"/>
<text x="310" y="50" fill="#0B2545" font-size="10" text-anchor="middle" font-weight="700" font-family="Inter">2:4 Decoder</text>
<line x1="150" y1="68" x2="235" y2="68"/><line x1="150" y1="104" x2="235" y2="104"/><text x="142" y="72" fill="#0B2545" font-size="10">A1</text><text x="142" y="108" fill="#0B2545" font-size="10">A0</text>
<g stroke="#0B2545" stroke-width="1.3"><line x1="385" y1="50" x2="455" y2="50"/><line x1="385" y1="76" x2="455" y2="76"/><line x1="385" y1="102" x2="455" y2="102"/><line x1="385" y1="128" x2="455" y2="128"/></g>
<g fill="#0B2545" font-size="10"><text x="460" y="54">Y3 ← 11</text><text x="460" y="80">Y2 ← 10</text><text x="460" y="106">Y1 ← 01</text><text x="460" y="132">Y0 ← 00</text></g>
<text x="35" y="60" fill="#B45309" font-size="10" font-weight="700">Input 10</text><text x="35" y="86" fill="#138530" font-size="10" font-weight="700">⇒ Y2 = 1</text><text x="35" y="112" fill="#475569" font-size="9" font-family="Inter">Y3=Y1=Y0=0</text>
<text x="35" y="140" fill="#475569" font-size="9" font-family="Inter">one-hot: exactly one HIGH</text>
</svg>""", "مفكّك 2:4 ومخرجاته أحادية السخونة"),
                ("table", {"head": ["A1", "A0", "Y3", "Y2", "Y1", "Y0"], "rows": [
                    ["0", "0", "0", "0", "0", "1"], ["0", "1", "0", "0", "1", "0"],
                    ["1", "0", "0", "1", "0", "0"], ["1", "1", "1", "0", "0", "0"],
                ], "cls": "compact", "widths": ["16%", "16%", "17%", "17%", "17%", "17%"]}),
                ("example", {"title": "تحديد المخرج الفعّال عند A1A0=10", "en": "Worked", "steps": [
                    "نحوّل تركيبة المدخلات إلى عدد عشري: <span class='mono'>10₂ = 2₁₀</span>.",
                    "رقم المخرج الفعّال يساوي هذا الرقم: <span class='mono'>Y2 = 1</span>.",
                    "بقية المخرجات صفرية: <span class='mono'>Y0=Y1=Y3=0</span>.",
                    "التحقق من الجدول: الصف الثالث يعطي <span class='mono'>0001</span> بترتيب <span class='mono'>Y3Y2Y1Y0</span>، أي <span class='mono'>Y2=1</span> ✓",
                ], "answer": "A1A0=10 ⇒ Y2=1 وحدها"}),
                ("formula", "Yᵢ = 1 ⇔ A1A0 = i &nbsp;·&nbsp; 2ᴺ outputs for N inputs"),
                ("note", "amber", "<b>تنبيه ترتيب البتات:</b> في الجدول <span class='mono'>A1</span> هو البت الأكثر أهمية و<span class='mono'>A0</span> الأقل أهمية، والمخرجات مرقّمة من <span class='mono'>Y0</span> إلى <span class='mono'>Y3</span>. خلط الترتيب يغير الصف المقابل.", "<span class='en'>Bit order</span>"),
                ("drill", {"title": "تدريب سريع — المفكّك", "items": [
                    ("عدد مخرجات مفكّك 2:4", "أربعة"),
                    ("عند A1A0=00 أي مخرج؟", "Y0"),
                    ("عند A1A0=11 أي مخرج؟", "Y3"),
                    ("معنى one-hot", "مخرج واحد عالٍ فقط")]}),
            ],
            "traps": [
                "تفعيل مخرجين في الحالة الواحدة.",
                "قراءة <span class='mono'>A0A1</span> بدل <span class='mono'>A1A0</span>.",
                "ظن أن عدد المخرجات <span class='mono'>2N</span> بدل <span class='mono'>2ᴺ</span>.",
            ],
            "memory": [
                "N inputs → 2ᴺ outputs.",
                "code i ⇒ Yi = 1.",
                "one-hot = exactly one HIGH.",
            ],
        },
        {
            "title_ar": "بناء مفكّك 2:4 بأربع بوابات AND",
            "title_en": "Decoder Implementation with AND Gates — slides 11",
            "blocks": [
                ("p", "يُبنى المفكّك <span class='mono'>N:2ᴺ</span> من <span class='mono'>2ᴺ</span> بوابة <span class='mono'>AND</span>، كل بوابة ذات <span class='mono'>N</span> مداخل، وتستقبل كل واحدة تركيبة مختلفة من الصور الصحيحة أو المعكوسة للمتغيرات. لذلك يمثل كل مخرج <b>حدّاً صغيراً</b> <span class='en'>(minterm)</span> واحداً."),
                ("svg", """<svg viewBox="0 0 699 165" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="16" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">2:4 decoder from four 2-input AND gates (true and complemented literals)</text>
<line x1="60" y1="38" x2="60" y2="150" stroke="#1D4E89" stroke-width="1.4"/><line x1="120" y1="38" x2="120" y2="150" stroke="#19A93E" stroke-width="1.4"/>
<line x1="180" y1="38" x2="180" y2="150" stroke="#1D4E89" stroke-width="1.4"/><line x1="240" y1="38" x2="240" y2="150" stroke="#19A93E" stroke-width="1.4"/>
<text x="52" y="32" fill="#1D4E89" font-size="10">A1</text><text x="112" y="32" fill="#19A93E" font-size="10">A1'</text><text x="172" y="32" fill="#1D4E89" font-size="10">A0</text><text x="232" y="32" fill="#19A93E" font-size="10">A0'</text>
<g fill="#E8F8EE" stroke="#19A93E" stroke-width="1.3">
<path d="M330,42 L356,42 A15,15 0 0 1 356,72 L330,72 Z"/><path d="M330,82 L356,82 A15,15 0 0 1 356,112 L330,112 Z"/>
<path d="M330,122 L356,122 A15,15 0 0 1 356,152 L330,152 Z"/><path d="M440,42 L466,42 A15,15 0 0 1 466,72 L440,72 Z"/>
</g>
<g stroke="#475569" stroke-width="1.1"><line x1="60" y1="50" x2="330" y2="50"/><line x1="180" y1="64" x2="330" y2="64"/>
<line x1="60" y1="90" x2="330" y2="90"/><line x1="240" y1="104" x2="330" y2="104"/>
<line x1="120" y1="130" x2="330" y2="130"/><line x1="180" y1="144" x2="330" y2="144"/>
<line x1="120" y1="50" x2="440" y2="50"/><line x1="240" y1="64" x2="440" y2="64"/></g>
<g fill="#0B2545" font-size="10"><text x="372" y="61">Y3</text><text x="372" y="101">Y2</text><text x="372" y="141">Y1</text><text x="482" y="61">Y0</text></g>
<text x="500" y="62" fill="#138530" font-size="10">A1 A0</text><text x="500" y="102" fill="#138530" font-size="10">A1 A0'</text><text x="500" y="142" fill="#138530" font-size="10">A1' A0</text>
<text x="500" y="82" fill="#B45309" font-size="9">… and Y0 = A1' A0' (top-right gate)</text>
</svg>""", "مفكّك 2:4 من أربع بوابات AND ومكاملات المدخلات"),
                ("table", {"head": ["المخرج", "الحد الصغير", "القيمة المطلوبة"], "rows": [
                    ["Y0", "A1' A0'", "A1=0 وA0=0"], ["Y1", "A1' A0", "A1=0 وA0=1"],
                    ["Y2", "A1 A0'", "A1=1 وA0=0"], ["Y3", "A1 A0", "A1=1 وA0=1"],
                ], "cls": "compact", "widths": ["18%", "40%", "42%"]}),
                ("formula", "2ᴺ AND gates &nbsp;·&nbsp; N inputs each &nbsp;·&nbsp; output Yi = minterm(i)"),
                ("example", {"title": "التحقق من Y2 خطوة بخطوة", "en": "Worked check", "steps": [
                    "الحد الصغير لـ <span class='mono'>Y2</span> هو <span class='mono'>A1 A0'</span> لأن <span class='mono'>10₂=2</span>.",
                    "عند <span class='mono'>A1=1, A0=0</span>: <span class='mono'>A0'=1</span>.",
                    "إذن <span class='mono'>Y2=1·1=1</span>.",
                    "المخرجات الأخرى تحتوي على حرف معكوس يحقق صفراً: <span class='mono'>Y0=A1'A0'=0·1=0</span>، <span class='mono'>Y1=A1'A0=0</span>، <span class='mono'>Y3=A1A0=0</span> ✓",
                ], "answer": "Y2 = A1 A0' = 1 عند A1A0=10"}),
                ("note", "sky", "<b>مكوّن إضافي:</b> كل حرف معكوس يحتاج بوابة <span class='en'>NOT</span>؛ أي <span class='mono'>N</span> بوابات عكس على الأقل لتوليد الصور المعكوسة. عدد بوابات <span class='mono'>AND</span> هو <span class='mono'>2ᴺ</span> دائماً.", "<span class='en'>Inverters needed</span>"),
                ("drill", {"title": "تدريب سريع — تنفيذ المفكّك", "items": [
                    ("عدد بوابات AND في مفكّك 2:4", "أربع"),
                    ("مخرج Y0", "A1'A0'"),
                    ("مخرج Y2", "A1A0'"),
                    ("ماذا يمثل كل مخرج؟", "حدّ صغير minterm")]}),
            ],
            "traps": [
                "نسيان تحويل أحد المدخلات إلى صورته المعكوسة.",
                "اعتبار كل مخرج يمثل <span class='en'>maxterm</span> بدل <span class='en'>minterm</span>.",
                "استخدام <span class='mono'>2N</span> بوابة بدل <span class='mono'>2ᴺ</span>.",
            ],
            "memory": [
                "2ᴺ AND gates of N inputs.",
                "Y0=A1'A0' · Y1=A1'A0 · Y2=A1A0' · Y3=A1A0.",
                "Each output = one minterm.",
            ],
        },
        {
            "title_ar": "المفكّك مع OR لتنفيذ XNOR",
            "title_en": "Decoder + OR for XNOR — slides 12",
            "blocks": [
                ("p", "بما أن كل مخرج من مخرجات المفكّك يمثل حدّاً صغيراً واحداً، فإن أي دالة تُكتب بجمع <span class='en'>(OR)</span> للحدود التي تساوي 1 في جدول الحقيقة. دالة <span class='en'>XNOR</span> لها 1 عند <span class='mono'>00</span> و<span class='mono'>11</span>، فنجمع المخرجين <span class='mono'>Y0</span> و<span class='mono'>Y3</span>."),
                ("table", {"head": ["A", "B", "Y=XNOR", "الحد الصغير", "مخرج المفكّك"], "rows": [
                    ["0", "0", "1", "A'B'", "Y0"], ["0", "1", "0", "A'B", "Y1"],
                    ["1", "0", "0", "AB'", "Y2"], ["1", "1", "1", "AB", "Y3"],
                ], "cls": "compact", "widths": ["12%", "12%", "22%", "28%", "26%"]}),
                ("example", {"title": "اشتقاق XNOR من جدول الحقيقة", "en": "Full worked", "steps": [
                    "نحدد صفوف القيمة 1: <span class='mono'>A=0,B=0</span> و<span class='mono'>A=1,B=1</span>.",
                    "الحدان الصغيران: <span class='mono'>m0=A'B'</span> و<span class='mono'>m3=AB</span>.",
                    "نجمعهما بـ <span class='mono'>OR</span>: <span class='mono'>Y=m0+m3=A'B'+AB</span>.",
                    "وهي صيغة <span class='en'>XNOR</span>: <span class='mono'>Y=(A⊕B)'=A'B'+AB</span> ✓",
                    "التحقق عند <span class='mono'>A=1,B=0</span>: <span class='mono'>Y=0+0=0</span>، و<span class='mono'>1⊕0=1</span> فنفيه 0 ✓",
                ], "answer": "Y = A'B' + AB = (A ⊕ B)'"}),
                ("svg", """<svg viewBox="0 0 660 155" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">XNOR from a 2:4 decoder: OR the minterms Y0 and Y3</text>
<rect x="150" y="30" width="130" height="112" rx="4" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<text x="215" y="50" fill="#0B2545" font-size="9.5" text-anchor="middle" font-weight="700" font-family="Inter">2:4 Decoder</text>
<line x1="80" y1="70" x2="150" y2="70"/><line x1="80" y1="105" x2="150" y2="105"/><text x="72" y="74" fill="#0B2545" font-size="10">A</text><text x="72" y="109" fill="#0B2545" font-size="10">B</text>
<g fill="#0B2545" font-size="9.5"><text x="290" y="58">Y3 = AB</text><text x="290" y="80">Y2 = AB'</text><text x="290" y="102">Y1 = A'B</text><text x="290" y="124">Y0 = A'B'</text></g>
<g stroke="#19A93E" stroke-width="2"><line x1="280" y1="54" x2="420" y2="54"/><line x1="280" y1="120" x2="420" y2="120"/></g>
<path d="M420,42 Q452,42 480,80 Q452,118 420,118 Q438,80 420,42 Z" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.5"/>
<line x1="480" y1="80" x2="530" y2="80"/><text x="534" y="84" fill="#0B2545" font-size="11">Y</text>
<text x="420" y="140" fill="#138530" font-size="11" font-weight="700">Y = Y3 + Y0 = AB + A'B' = (A⊕B)'</text>
</svg>""", "مفكّك 2:4 مع بوابة OR لتنفيذ XNOR"),
                ("formula", "Y = Σm(0,3) = A'B' + AB = (A ⊕ B)'"),
                ("note", "green", "<b>القاعدة العامة:</b> إذا كان جدول الحقيقة يحتوي على <span class='mono'>M</span> صفوف ذات القيمة 1، فنحتاج مفكّك <span class='mono'>N:2ᴺ</span> وبوابة <span class='mono'>OR</span> بـ <span class='mono'>M</span> مداخل. هنا <span class='mono'>M=2</span> لوصل <span class='mono'>Y0</span> و<span class='mono'>Y3</span>.", "<span class='en'>General rule</span>"),
                ("drill", {"title": "تدريب سريع — المفكّك مع OR", "items": [
                    ("مخرجات XNOR في مفكّك 2:4", "Y0 وY3"),
                    ("صيغة XNOR", "A'B' + AB"),
                    ("عدد مداخل بوابة OR هنا", "اثنان"),
                    ("هل Y1 وY2 ينتميان للدالة؟", "لا")]}),
            ],
            "traps": [
                "جمع <span class='mono'>Y1</span> و<span class='mono'>Y2</span> فينتج <span class='mono'>XOR</span> بدل <span class='en'>XNOR</span>.",
                "نسيان نفي المتغيرات في الحد <span class='mono'>A'B'</span>.",
                "استخدام بوابة <span class='mono'>AND</span> بدل <span class='mono'>OR</span> لجمع الحدود.",
            ],
            "memory": [
                "XNOR = Σm(0,3) = A'B' + AB.",
                "OR the minterms that equal 1.",
                "M ones ⇒ M-input OR gate.",
            ],
        },
        {
            "title_ar": "القاعدة العامة للدوال بصيغة <span class='en'>Canonical SOP</span>",
            "title_en": "Canonical SOP with Decoders — slides 13–14",
            "blocks": [
                ("p", "أسهل طريقة لاستخدام المفكّك هي كتابة الدالة كجدول حقيقة أو بصيغة <b>مجموع النواتج القانوني</b> <span class='en'>(canonical sum-of-products)</span>. دالة بـ <span class='mono'>N</span> مداخل و<span class='mono'>M</span> صفوف ذات القيمة 1 تُنفَّذ بمفكّك <span class='mono'>N:2ᴺ</span> وبوابة <span class='mono'>OR</span> ذات <span class='mono'>M</span> مداخل.",),
                ("table", {"head": ["N", "المخرجات 2ᴺ", "بوابات AND", "أقصى مداخل OR"], "rows": [
                    ["2", "4", "4", "4"], ["3", "8", "8", "8"], ["4", "16", "16", "16"],
                ], "cls": "compact", "widths": ["16%", "28%", "28%", "28%"]}),
                ("example", {"title": "مثال إضافي — تنفيذ Y=Σm(1,2,5,7) بمفكّك 3:8", "en": "Worked design", "steps": [
                    "المتغيرات <span class='mono'>A,B,C</span> مع <span class='mono'>A</span> الأكثر أهمية، وعدد المخرجات <span class='mono'>2³=8</span>.",
                    "الصفوف ذات القيمة 1 هي <span class='mono'>1, 2, 5, 7</span>، إذن نحتاج بوابة <span class='mono'>OR</span> بـ 4 مداخل.",
                    "الحدود: <span class='mono'>m1=A'B'C</span>، <span class='mono'>m2=A'BC'</span>، <span class='mono'>m5=AB'C</span>، <span class='mono'>m7=ABC</span>.",
                    "الناتج <span class='mono'>Y=m1+m2+m5+m7=A'B'C+A'BC'+AB'C+ABC</span>.",
                    "التحقق عند <span class='mono'>ABC=101</span> (الصف 5): <span class='mono'>AB'C=1·1·1=1</span> وكل حد آخر صفر ⇒ <span class='mono'>Y=1</span> ✓",
                ], "answer": "مفكّك 3:8 + OR بأربعة مداخل: m1, m2, m5, m7"}),
                ("example", {"title": "مثال السلايد 14 — جامع كامل بمفكّك 3:8", "en": "Full adder from a decoder", "steps": [
                    "نوصل المدخلات بالمفكّك: <span class='mono'>x→S₂ · y→S₁ · z→S₀</span> (حيث <span class='mono'>S₂</span> هو البت الأكثر أهمية).",
                    "المجموع <span class='mono'>S = Σm(1,2,4,7)</span> ⇒ نجمع المخارج <span class='mono'>1,2,4,7</span> ببوابة <span class='mono'>OR</span>.",
                    "الحمل <span class='mono'>C = Σm(3,5,6,7)</span> ⇒ نجمع المخارج <span class='mono'>3,5,6,7</span> ببوابة <span class='mono'>OR</span> ثانية.",
                    "التحقق عند <span class='mono'>xyz=111</span>: المخرج <span class='mono'>7</span> يغذّي <span class='mono'>S</span> و<span class='mono'>C</span> معاً ⇒ <span class='mono'>S=1, C=1</span> ✓",
                ], "answer": "<span class='mono'>S=Σm(1,2,4,7) · C=Σm(3,5,6,7)</span>"}),
                ("svg", """<svg viewBox="0 0 660 170" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="16" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">3:8 decoder with a 4-input OR on minterms 1, 2, 5, 7</text>
<rect x="150" y="26" width="130" height="132" rx="4" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<text x="215" y="44" fill="#0B2545" font-size="9.5" text-anchor="middle" font-weight="700" font-family="Inter">3:8 Decoder</text>
<g fill="#0B2545" font-size="9"><text x="90" y="64">A</text><text x="90" y="94">B</text><text x="90" y="124">C</text></g>
<g stroke="#0B2545" stroke-width="1.2"><line x1="100" y1="60" x2="150" y2="60"/><line x1="100" y1="90" x2="150" y2="90"/><line x1="100" y1="120" x2="150" y2="120"/></g>
<g fill="#0B2545" font-size="9.5"><text x="292" y="50">Y7 = ABC</text><text x="292" y="66">Y6 = ABC'</text><text x="292" y="82">Y5 = AB'C</text><text x="292" y="98">Y4 = AB'C'</text><text x="292" y="114">Y3 = A'BC</text><text x="292" y="130">Y2 = A'BC'</text><text x="292" y="146">Y1 = A'B'C</text><text x="292" y="162">Y0 = A'B'C'</text></g>
<g stroke="#19A93E" stroke-width="2"><line x1="282" y1="46" x2="420" y2="46"/><line x1="282" y1="78" x2="420" y2="62"/><line x1="282" y1="126" x2="420" y2="78"/><line x1="282" y1="142" x2="420" y2="94"/></g>
<path d="M420,40 Q455,40 482,70 Q455,100 420,100 Q440,70 420,40 Z" fill="#E8F8EE" stroke="#19A93E"/><line x1="482" y1="70" x2="530" y2="70"/><text x="534" y="74" fill="#0B2545" font-size="10">Y</text>
<text x="420" y="122" fill="#138530" font-size="10" font-weight="700">Σm(1,2,5,7)</text>
</svg>""", "مفكّك 3:8 وبوابة OR لأربعة حدود صغيرة"),
                ("note", "amber", "<b>المقارنة مع المُختار:</b> المفكّك يعطي كل الحدود جاهزة ثم نختار ما نجمعه، والمُختار يختار مساراً واحداً مباشرة. المفكّك أنسب للدوال التي تحتوي عدة حدود، والمُختار أنسب حين نريد عزل متغير واحد.", "<span class='en'>MUX vs decoder</span>"),
                ("drill", {"title": "تدريب سريع — القاعدة العامة", "items": [
                    ("مخرجات مفكّك 3 مداخل", "8"),
                    ("عدد مداخل OR لـ Σm(1,2,5,7)", "4"),
                    ("الحد m5", "AB'C"),
                    ("الصيغة المطلوبة", "canonical SOP")]}),
            ],
            "traps": [
                "استخدام بوابة AND بدل OR لجمع الحدود.",
                "نسيان أن كل متغير يظهر إما صريحاً أو معكوساً في كل حد.",
                "اختيار مفكّك 2:4 لدالة ثلاثية المداخل.",
            ],
            "memory": [
                "N inputs → 2ᴺ minterms.",
                "M ones → M-input OR.",
                "Σm(1,2,5,7) = A'B'C+A'BC'+AB'C+ABC.",
            ],
        },
        {
            "title_ar": "خريطة المحاضرة وخلاصة الاختبار",
            "title_en": "Lecture Map & Exam Summary — slide 15",
            "blocks": [
                ("p", "تلخّص هذه الصفحة المحاضرة كلها: مُختار يختار مدخلاً واحداً بخط اختيار، ومفكّك يفعّل مخرجاً واحداً، وكلاهما ينفّذ الدوال انطلاقاً من جدول الحقيقة. المقارنة المباشرة بين الطريقتين هي أفضل مراجعة قبل الاختبار."),
                ("table", {"head": ["العنصر", "المعادلة / القاعدة", "الاستخدام"], "rows": [
                    ["مُختار 2:1", "Y=S'D0+SD1", "اختيار بين مسارين"],
                    ["مُختار 2ᴺ:1", "Dᵢ = صف الجدول ذو الرقم i", "أي دالة N مداخل"],
                    ["مُختار 2ᴺ⁻¹:1", "S=A، والبيانات دالة بالمتغير المتبقي", "تقليل الحجم"],
                    ["مفكّك N:2ᴺ", "Yi = minterm(i)", "توليد كل الحدود"],
                    ["مفكّك + OR", "Y = OR(الحدود ذات القيمة 1)", "تنفيذ canonical SOP"],
                ], "cls": "compact", "widths": ["24%", "36%", "40%"]}),
                ("svg", """<svg viewBox="0 0 660 155" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">The same function AND, two ways: programmed 4:1 mux (left) vs decoder + OR (right)</text>
<path d="M110,32 L170,32 L195,62 L170,128 L110,128 Z" fill="#EAF3FC" stroke="#1D4E89"/><g fill="#138530" font-size="9"><text x="120" y="50">0</text><text x="120" y="72">1</text><text x="120" y="94">2</text><text x="120" y="116">3</text></g>
<g fill="#0B2545" font-size="9"><text x="42" y="54">D0=0</text><text x="42" y="76">D1=0</text><text x="42" y="98">D2=0</text><text x="42" y="120">D3=1</text></g>
<g stroke="#0B2545"><line x1="95" y1="48" x2="110" y2="48"/><line x1="95" y1="70" x2="110" y2="70"/><line x1="95" y1="92" x2="110" y2="92"/><line x1="95" y1="114" x2="110" y2="114"/></g>
<line x1="195" y1="80" x2="245" y2="80"/><text x="250" y="84" fill="#0B2545" font-size="10">Y=AB</text>
<rect x="340" y="32" width="115" height="96" rx="4" fill="#E8F8EE" stroke="#19A93E"/><text x="397" y="50" fill="#0B2545" font-size="9" text-anchor="middle" font-family="Inter">2:4 Decoder</text>
<g fill="#0B2545" font-size="9"><text x="465" y="62">Y3=AB</text><text x="465" y="82">Y2=AB'</text><text x="465" y="102">Y1=A'B</text><text x="465" y="122">Y0=A'B'</text></g>
<line x1="455" y1="58" x2="520" y2="58" stroke="#19A93E" stroke-width="2"/><path d="M520,44 Q545,44 565,68 Q545,92 520,92 Q532,68 520,44 Z" fill="#E8F8EE" stroke="#19A93E"/>
<line x1="565" y1="68" x2="605" y2="68"/><text x="610" y="72" fill="#0B2545" font-size="10">Y=AB</text>
<text x="120" y="146" fill="#475569" font-size="8.5" text-anchor="middle" font-family="Inter">constants from truth table</text><text x="397" y="146" fill="#475569" font-size="8.5" text-anchor="middle" font-family="Inter">OR the single minterm AB</text>
</svg>""", "تنفيذ AND بالمُختار أو بالمفكّك"),
                ("example", {"title": "تنفيذ AB بالطريقتين — تحقق كامل", "en": "Worked comparison", "steps": [
                    "المُختار 4:1: الاختيار <span class='mono'>AB</span> والبيانات <span class='mono'>D0D1D2D3=0001</span>، فيُختار <span class='mono'>D3=1</span> فقط عند <span class='mono'>AB=11</span>.",
                    "المفكّك 2:4: المخرج <span class='mono'>Y3=AB</span> هو الحد الوحيد المطلوب، فنوصله مباشرة إلى مخرج الدالة (بوابة <span class='mono'>OR</span> ذات مدخل واحد).",
                    "عند <span class='mono'>A=1,B=0</span>: المُختار يختار <span class='mono'>D2=0</span>، والمفكّك يعطي <span class='mono'>Y2=1</span> و<span class='mono'>Y3=0</span> ⇒ <span class='mono'>Y=0</span>.",
                    "عند <span class='mono'>A=B=1</span>: المُختار <span class='mono'>D3=1</span>، والمفكّك <span class='mono'>Y3=1</span> ⇒ <span class='mono'>Y=1</span> ✓",
                ], "answer": "الطريقتان متكافئتان: D=0001 أو Y=Y3=AB"}),
                ("note", "red", "<b>أعلى خمسة أخطاء:</b><ol class='clean'><li>عكس ترتيب مدخلات الاختيار.</li><li>كتابة <span class='mono'>S'D1+SD0</span> بدل <span class='mono'>S'D0+SD1</span>.</li><li>نسيان قلب <span class='mono'>B</span> في دالة XOR المُفكّكة.</li><li>تفعيل أكثر من مخرج في المفكّك.</li><li>جمع حدود <span class='en'>XOR</span> بدل <span class='en'>XNOR</span>.</li></ol>", "<span class='en'>Top 5 traps</span>"),
                ("drill", {"title": " تدريب سريع — خلاصة المحاضرة", "items": [
                    ("معادلة المُختار 2:1", "S'D0 + SD1"),
                    ("ثوابت AND في مُختار 4:1", "0001"),
                    ("XNOR بمفكّك 2:4", "Y0 + Y3"),
                    ("لفظة one-hot تعني", "مخرج واحد عالٍ فقط")]}),
            ],
            "traps": [
                "الخلط بين برمجة المُختار وربط المفكّك.",
                "نسيان أن صف الجدول يحدد رقم مدخل البيانات.",
                "استخدام <span class='mono'>AND</span> لجمع مخرجات المفكّك.",
            ],
            "memory": [
                "MUX: S'D0 + SD1.",
                "Decoder: Yi = minterm(i).",
                "XNOR = Y0 + Y3 = A'B' + AB.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "عندما يكون S=0 في مُختار 2:1 فإن المخرج Y:",
         "options": ["<span class='mono'>D0</span>", "<span class='mono'>D1</span>", "<span class='mono'>D0+D1</span>", "<span class='mono'>0</span>"], "answer": 0,
         "sol": "الخطوة 1: خط الاختيار يحدد أي مدخل بيانات يمر. الخطوة 2: القاعدة <span class='mono'>S=0 ⇒ Y=D0</span> و<span class='mono'>S=1 ⇒ Y=D1</span>. الخطوة 3: إذن الإجابة <span class='mono'>D0</span>، وهذا يظهر في أول أربعة صفوف من الجدول."},
        {"cat": "MCQ", "q": "لتنفيذ AND بمُختار 4:1 باختيار AB تكون ثوابت D0D1D2D3:",
         "options": ["<span class='mono'>0001</span>", "<span class='mono'>0111</span>", "<span class='mono'>0110</span>", "<span class='mono'>1111</span>"], "answer": 0,
         "sol": "الخطوة 1: جدول AND يعطي 1 في الصف <span class='mono'>11</span> فقط. الخطوة 2: الصف <span class='mono'>11</span> يقابل <span class='mono'>D3</span>. الخطوة 3: إذن <span class='mono'>D0=0, D1=0, D2=0, D3=1</span> أي <span class='mono'>0001</span>."},
        {"cat": "MCQ", "q": "مفكّك له 3 مداخل؛ كم عدد مخرجاته؟",
         "options": ["3", "6", "8", "9"], "answer": 2,
         "sol": "الخطوة 1: قاعدة المفكّك <span class='mono'>N:2ᴺ</span>. الخطوة 2: عند <span class='mono'>N=3</span> نحصل <span class='mono'>2³=8</span>. الخطوة 3: كل مخرج يمثل أحد الأكواد الثمانية من <span class='mono'>000</span> إلى <span class='mono'>111</span>."},
        {"cat": "MCQ", "q": "الحد الصغير الذي يمثله المخرج Y0 في مفكّك 2:4 هو:",
         "options": ["<span class='mono'>A1 A0</span>", "<span class='mono'>A1' A0</span>", "<span class='mono'>A1 A0'</span>", "<span class='mono'>A1' A0'</span>"], "answer": 3,
         "sol": "الخطوة 1: الرقم 0 بالثنائي هو <span class='mono'>00</span>. الخطوة 2: الصفر في الحد الصغير يعني الصورة المعكوسة. الخطوة 3: إذن <span class='mono'>Y0=A1'A0'</span>."},

        {"cat": "TF", "q": "يمكن لمُختار 2ᴺ:1 تنفيذ أي دالة منطقية ذات N مداخل.", "answer": True,
         "sol": "صح. الخطوة 1: الدالة ذات <span class='mono'>N</span> مداخل لها <span class='mono'>2ᴺ</span> صفوف في جدول الحقيقة. الخطوة 2: نصل متغيرات الدالة بخطوط الاختيار. الخطوة 3: نضع قيمة كل صف في مدخل البيانات الموافق <span class='mono'>Dᵢ</span>، فتنفَّذ الدالة."},
        {"cat": "TF", "q": "في المفكّك أحادي السخونة قد يكون مخرجان عاليين في الحالة نفسها.", "answer": False,
         "sol": "خطأ. الخطوة 1: كل تركيبة مدخلات تمثل رقماً ثنائياً واحداً. الخطوة 2: هذا الرقم يحدد مخرجاً واحداً فقط. الخطوة 3: لذلك يسمى <span class='en'>one-hot</span> — مخرج واحد عالٍ والباقي صفرية."},
        {"cat": "TF", "q": "يُبنى مفكّك 2:4 من أربع بوابات AND ثنائية المداخل.", "answer": True,
         "sol": "صح. الخطوة 1: عدد البوابات <span class='mono'>2ᴺ=2²=4</span>. الخطوة 2: كل بوابة ذات <span class='mono'>N=2</span> مداخل. الخطوة 3: كل بوابة تستقبل تركيبة مختلفة من المتغيرات الصحيحة أو المعكوسة فتمثل حدّاً صغيراً."},
        {"cat": "TF", "q": "لتنفيذ XNOR بمفكّك 2:4 نجمع Y1 وY2.", "answer": False,
         "sol": "خطأ. الخطوة 1: <span class='mono'>Y1=A'B</span> و<span class='mono'>Y2=AB'</span>. الخطوة 2: جمعهما يعطي <span class='mono'>A'B+AB'=A⊕B</span> أي <span class='en'>XOR</span>. الخطوة 3: الصحيح <span class='mono'>Y0+Y3=A'B'+AB=(A⊕B)'</span> أي <span class='en'>XNOR</span>."},

        {"cat": "CALC", "q": "احسب Y في مُختار 2:1 إذا كان S=1 وD0=0 وD1=1.",
         "answers": ["1"], "ph": "Y = ?",
         "sol": "الخطوة 1: نعوّض في المعادلة <span class='mono'>Y=S'D0+SD1=0·0+1·1</span>. الخطوة 2: <span class='mono'>Y=0+1=1</span>. الخطوة 3: مباشرة <span class='mono'>S=1</span> يختار <span class='mono'>D1=1</span> ✓"},
        {"cat": "CALC", "q": "مُختار 4:1 باختيار AB وبيانات D0D1D2D3=0111؛ احسب Y عند A=1,B=0.",
         "answers": ["1"], "ph": "Y = ?",
         "sol": "الخطوة 1: القيمة <span class='mono'>AB=10₂=2</span>. الخطوة 2: يختار المُختار المدخل <span class='mono'>D2</span>. الخطوة 3: من النمط <span class='mono'>0111</span> نجد <span class='mono'>D2=1</span> ⇒ <span class='mono'>Y=1</span>، وهي دالة <span class='mono'>A+B=1</span> ✓"},
        {"cat": "CALC", "q": "مُختار 2:1 منفّذ AND بـ S=A وD0=0 وD1=B؛ احسب Y عند A=1,B=0.",
         "answers": ["0"], "ph": "Y = ?",
         "sol": "الخطوة 1: <span class='mono'>S=A=1</span> فيُختار <span class='mono'>D1</span>. الخطوة 2: <span class='mono'>D1=B=0</span>. الخطوة 3: <span class='mono'>Y=0=AB=1·0</span> ✓"},
        {"cat": "CALC", "q": "مفكّك 2:4: أي مخرج يكون عالياً عند A1A0=11؟",
         "answers": ["Y3", "3", "y3"], "ph": "output",
         "sol": "الخطوة 1: نحوّل <span class='mono'>11₂=3₁₀</span>. الخطوة 2: المخرج الموافق هو <span class='mono'>Y3</span>. الخطوة 3: الحد الصغير <span class='mono'>Y3=A1A0=1·1=1</span> والباقي صفرية ✓"},

        {"cat": "ANALYSIS", "q": "مُختار 2:1: S=0، D0=1، D1=0. حدد المخرج وأي مدخل بيانات انتقل.",
         "fields": [{"label": "Y", "answers": ["1"], "ph": "..."},
                    {"label": "Selected", "answers": ["D0", "d0"], "ph": "..."},
                    {"label": "Formula", "answers": ["S'D0+SD1", "S'D0", "Y=S'D0+SD1"], "ph": "..."}],
         "sol": "الخطوة 1: <span class='mono'>S=0</span> فينتقل <span class='mono'>D0</span>. الخطوة 2: <span class='mono'>Y=D0=1</span>. الخطوة 3: بالمعادلة <span class='mono'>Y=1·1+0·0=1</span> ✓"},
        {"cat": "ANALYSIS", "q": "حلّل دالة XOR الممثلة بمُختار 2:1 مع S=A: ما D0 وD1؟",
         "fields": [{"label": "D0", "answers": ["B", "b"], "ph": "..."},
                    {"label": "D1", "answers": ["B'", "b'", "B̄"], "ph": "..."},
                    {"label": "Check A=1,B=1", "answers": ["0"], "ph": "..."}],
         "sol": "الخطوة 1: عند <span class='mono'>A=0</span> فإن <span class='mono'>Y=B</span> ⇒ <span class='mono'>D0=B</span>. الخطوة 2: عند <span class='mono'>A=1</span> فإن <span class='mono'>Y=B'</span> ⇒ <span class='mono'>D1=B'</span>. الخطوة 3: عند <span class='mono'>A=B=1</span> يُختار <span class='mono'>D1=B'=0</span>، و<span class='mono'>1⊕1=0</span> ✓"},
        {"cat": "ANALYSIS", "q": "مفكّك 2:4 موصول بـ OR عند مخرجيه Y0 وY3. سمِّ الدالة واكتب صيغتها.",
         "fields": [{"label": "Function", "answers": ["XNOR", "xnor", "(A⊕B)'", "A XNOR B"], "ph": "..."},
                    {"label": "Expression", "answers": ["A'B'+AB", "A'B'+AB=(A⊕B)'"], "ph": "..."},
                    {"label": "At A=0,B=1", "answers": ["0"], "ph": "..."}],
         "sol": "الخطوة 1: <span class='mono'>Y0=A'B'</span> و<span class='mono'>Y3=AB</span>. الخطوة 2: <span class='mono'>Y=Y0+Y3=A'B'+AB</span>. الخطوة 3: هذه <span class='en'>XNOR</span> لأنها تعطي 1 عند تساوي المدخلين. الخطوة 4: عند <span class='mono'>A=0,B=1</span> تصبح <span class='mono'>0+0=0</span> ✓"},

        {"cat": "DESIGN", "q": "صمّم دالة OR بمتغيرين بمُختار 4:1 — اكتب ثوابت البيانات D0D1D2D3.",
         "answers": ["0111", "0,1,1,1", "D0=0,D1=1,D2=1,D3=1"], "ph": "D0D1D2D3",
         "sol": "الخطوة 1: جدول <span class='mono'>A+B</span> يعطي <span class='mono'>00→0, 01→1, 10→1, 11→1</span>. الخطوة 2: الضبط <span class='mono'>D0=0, D1=1, D2=1, D3=1</span>. الخطوة 3: النمط <span class='mono'>0111</span>، والتحقق عند <span class='mono'>AB=10</span> يعطي <span class='mono'>D2=1=A+B</span> ✓"},
        {"cat": "DESIGN", "q": "صمّم دالة AND بمُختار 2:1 بعزل المتغير A — اكتب S وD0 وD1.",
         "answers": ["S=A,D0=0,D1=B", "A;0;B", "S=A D0=0 D1=B"], "ph": "S ; D0 ; D1",
         "sol": "الخطوة 1: نجمع صفّي <span class='mono'>A=0</span>: <span class='mono'>Y=0</span> دائماً ⇒ <span class='mono'>D0=0</span>. الخطوة 2: عند <span class='mono'>A=1</span> يكون <span class='mono'>Y=B</span> ⇒ <span class='mono'>D1=B</span>. الخطوة 3: نجعل <span class='mono'>S=A</span>، فينتج <span class='mono'>Y=S'·0+S·B=AB</span> ✓"},
        {"cat": "DESIGN", "q": "صمّم XNOR بمفكّك 2:4 وبوابة OR — اكتب أي المخرجات توصل.",
         "answers": ["Y0,Y3", "Y0+Y3=A'B'+AB", "0,3"], "ph": "outputs",
         "sol": "الخطوة 1: صفوف القيمة 1 في <span class='en'>XNOR</span> هي <span class='mono'>00</span> و<span class='mono'>11</span>. الخطوة 2: تقابل <span class='mono'>Y0=A'B'</span> و<span class='mono'>Y3=AB</span>. الخطوة 3: نوصلهما ببوابة <span class='mono'>OR</span> فنحصل <span class='mono'>Y=A'B'+AB=(A⊕B)'</span> ✓"},

        {"cat": "TRAP", "q": "طالب كتب S=1,D0=1,D1=0 ثم قال Y=1 لأن D0=1. صحّح له.",
         "answers": ["0", "Y=0", "Y=D1=0"], "ph": "القيمة الصحيحة",
         "sol": "الخطوة 1: عند <span class='mono'>S=1</span> يُختار <span class='mono'>D1</span> وليس <span class='mono'>D0</span>. الخطوة 2: <span class='mono'>D1=0</span> إذن <span class='mono'>Y=0</span>. الخطوة 3: بالمعادلة <span class='mono'>Y=S'D0+SD1=0·1+1·0=0</span> — خطؤه تجاهل <span class='mono'>S'</span>."},
        {"cat": "TRAP", "q": "طالب قال: عند A1A0=01 في مفكّك 2:4 يرتفع Y1 وY2 معاً. صحّح له.",
         "answers": ["Y1 only", "Y1=1,Y2=0", "Y1"], "ph": "التصحيح",
         "sol": "الخطوة 1: <span class='mono'>01₂=1</span> فيُفعّل المخرج ذو الرقم 1 وهو <span class='mono'>Y1=A1'A0</span>. الخطوة 2: <span class='mono'>Y2=A1A0'=0·0=0</span> لأن <span class='mono'>A1=0</span>. الخطوة 3: المفكّك <span class='en'>one-hot</span> — مخرج واحد فقط عالٍ، والصحيح <span class='mono'>Y1=1</span> وحده."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["المُختار", "القاعدة", "مثال"], "rows": [
                    ["2:1", "Y=S'D0+SD1", "S=1 ⇒ D1"],
                    ["4:1 AND", "0001", "11 ⇒ D3=1"],
                    ["4:1 OR", "0111", "10 ⇒ D2=1"],
                    ["4:1 XOR", "0110", "01 ⇒ D1=1"],
                    ["2:1 AND", "S=A, D0=0, D1=B", "تقليل الحجم"],
                ], "cls": "compact"})],
                [("table", {"head": ["المفكّك", "الحد", "الاستخدام"], "rows": [
                    ["Y0", "A1'A0'", "00"], ["Y1", "A1'A0", "01"],
                    ["Y2", "A1A0'", "10"], ["Y3", "A1A0", "11"],
                    ["XNOR", "Y0+Y3=A'B'+AB", "OR للحدين 0 و3"],
                ], "cls": "compact"})]
            ], "1fr 1fr"),
            ("note", "green", "<b>حقائق للحفظ:</b> <span class='mono'>2ᴺ</span> مخرجات للمفكّك · <span class='mono'>Yi=minterm(i)</span> · <span class='mono'>M</span> صفوف 1 ⇒ بوابة <span class='mono'>OR</span> بـ <span class='mono'>M</span> مداخل · <span class='mono'>XNOR=Σm(0,3)</span>.", "<span class='en'>Core facts</span>"),
            ("note", "red", "<b>أخطر خمسة أخطاء:</b><ol class='clean'><li>عكس ترتيب <span class='mono'>D0</span> و<span class='mono'>D1</span>.</li><li>نسيان نفي <span class='mono'>S</span> في المعادلة.</li><li>ترتيب ثوابت البيانات بالعكس.</li><li>تفعيل مخرجين معاً في المفكّك.</li><li>جمع <span class='mono'>Y1+Y2</span> بدل <span class='mono'>Y0+Y3</span> في <span class='en'>XNOR</span>.</li></ol>", "<span class='en'>Top 5 traps</span>"),
            ("note", "sky", "<b>طريقة التحقق الذهبية:</b> اختر صفاً واحداً من جدول الحقيقة، وعوّض قيمته في المعادلة أو في مدخل البيانات المُختار، ثم قارن بمخرج الدالة الأصلية. مثال: <span class='mono'>AB=11 ⇒ D3=1 ⇒ Y=1=1·1</span> ✓", "<span class='en'>Check trick</span>"),
        ]
    },
    "lab": {
        "title": "🧪 معمل المُختار والمفكّك — <span class='en'>MUX & Decoder Lab</span>",
        "note": "اختر نمط التشغيل والدالة والمدخلات. يعرض المعمل جدول الحقيقة مع المدخلات المختارة والمخرج المحسوب، ويبيّن كيف تُبرمج بيانات المُختار أو كيف يُفعّل مخرج المفكّك.",
        "controls": """<div class="lab-field"><label><span class='en'>Mode</span> / النمط</label><select id="lmMode"><option value="mux2">2:1 MUX</option><option value="mux4">4:1 MUX</option><option value="dec">2:4 Decoder</option></select></div>
<div class="lab-field"><label><span class='en'>Function</span> / الدالة</label><select id="lmFn"><option value="and">AND</option><option value="or">OR</option><option value="xor">XOR</option><option value="xnor">XNOR</option></select></div>
<div class="lab-field"><label><span class='en'>A</span> / المدخل الأول</label><input id="lmA" value="1" type="number" min="0" max="3"></div>
<div class="lab-field"><label><span class='en'>B</span> / المدخل الثاني</label><input id="lmB" value="1" type="number" min="0" max="1"></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, mode=D.getElementById('lmMode'), fn=D.getElementById('lmFn'),
        a=D.getElementById('lmA'), b=D.getElementById('lmB'), out=D.getElementById('labOut');
  function val(f,x,y){
    if(f==='and') return x&y;
    if(f==='or')  return x|y;
    if(f==='xor') return x^y;
    return (x^y)^1;
  }
  function row(x,y){return '  '+x+' '+y+'  |   '+val(fn.value,x,y);}
  function run(){
    const m=mode.value, A=+a.value, B=+b.value;
    let t='Function: '+fn.value.toUpperCase()+'\nA='+A+'  B='+B+'\n\n';
    if(m==='mux2'){
      const d0=val(fn.value,0,0), d1=val(fn.value,1,0);
      const d0b=val(fn.value,0,1), d1b=val(fn.value,1,1);
      t+='Factored 2:1 mux with select S=A\n';
      t+='A=0: Y(0,0)='+d0+'  Y(0,1)='+d0b+'  -> D0='+(d0===d0b?String(d0):(d0===0?'B':"B'"))+'\n';
      t+='A=1: Y(1,0)='+d1+'  Y(1,1)='+d1b+'  -> D1='+(d1===d1b?String(d1):(d1===0?'B':"B'"))+'\n';
      const D0=(d0===d0b)?d0:((d0===0)?B:(1-B));
      const D1=(d1===d1b)?d1:((d1===0)?B:(1-B));
      const Y=A?D1:D0;
      t+='\nRESULT: S=A, D0='+D0+', D1='+D1+', Y='+Y+'\n\nTruth table (A B | Y)\n';
      t+=row(0,0)+'\n'+row(0,1)+'\n'+row(1,0)+'\n'+row(1,1);
    } else if(m==='mux4'){
      const ds=[val(fn.value,0,0),val(fn.value,0,1),val(fn.value,1,0),val(fn.value,1,1)];
      t+='4:1 mux: select A1A0=AB, data D0..D3 = '+ds.join('')+'\n';
      const sel=(A&1)*2+(B&1), Y=ds[sel];
      t+='Selected index = '+sel+' -> D'+sel+' = '+Y+'\n';
      t+='\nTruth table (A B | Y)\n'+row(0,0)+'\n'+row(0,1)+'\n'+row(1,0)+'\n'+row(1,1);
      t+='\nRESULT: Y='+Y;
    } else {
      const sel=(A&1)*2+(B&1);
      t+='2:4 decoder: one-hot output Y'+sel+' = 1\n';
      t+='Y3 Y2 Y1 Y0 = '+[3,2,1,0].map(i=>(i===sel?'1':'0')).join('')+'\n';
      let need=[];
      for(let x=0;x<2;x++) for(let y=0;y<2;y++) if(val(fn.value,x,y)) need.push(x*2+y);
      t+='To build '+fn.value.toUpperCase()+': OR the minterms '+need.join(', ')+'\n';
      const Y=(need.indexOf(sel)>=0)?1:0;
      t+='\nTruth table (A B | Y)\n'+row(0,0)+'\n'+row(0,1)+'\n'+row(1,0)+'\n'+row(1,1);
      t+='\nRESULT: Y='+Y;
    }
    out.textContent=t;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{mode.value='mux2';fn.value='and';a.value=1;b.value=1;out.textContent='—';});
  run();
})();
""",
}
