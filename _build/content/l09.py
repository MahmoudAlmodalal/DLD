# -*- coding: utf-8 -*-
"""Lecture 09 — Bubble Pushing & Adders (slides 1–17)."""

LECTURE = {
    "num": 9,
    "title_ar": "دفع الفقاعات وبناء دوائر الجمع",
    "title_en": "Bubble Pushing, Universal Gates & Adders",
    "slides": 17,
    "topics": ["دفع الفقاعات", "البوابات الكونية", "قواعد دي مورغان", "الجامع نصف الكامل", "الجامع الكامل", "جامع الحمل المتتابع"],
    "objectives": [
        "تطبيق قواعد دفع الفقاعات <span class='en'>bubble pushing</span> لتبسيط الدوائر متعددة المستويات وقراءة الدالة من المخرج.",
        "إثبات تكافؤ الرموز المختلفة لبوابتي <span class='mono'>NAND</span> و<span class='mono'>NOR</span> باستخدام قوانين دي مورغان.",
        "تنفيذ دالة <span class='mono'>F = AB + CD</span> بثلاث طرق مختلفة ببوابات <span class='mono'>NAND</span> فقط أو مع بوابات أخرى.",
        "حساب مخرجات الجامع نصف الكامل والجامع الكامل من جداول الحقيقة ومعادلات <span class='mono'>XOR</span> و<span class='mono'>AND</span>.",
        "تحليل جامع الحمل المتتابع <span class='en'>carry propagate adder</span> وتتبّع الحمل بين خانات العدد متعدد البتات.",
    ],
    "pages": [
        {
            "title_ar": "البوابات الكونية وفكرة دفع الفقاعات",
            "title_en": "Overview — Universal Gates & Bubble Pushing · slides 1–4",
            "blocks": [
                ("p", "بوابتا <span class='mono'>NAND</span> و<span class='mono'>NOR</span> <b>كونيتان</b> <span class='en'>(universal)</span>: يمكن بناء أي دالة منطقية بهما وحدهما. لكن قراءة المعادلة مباشرة من دائرة متعددة المستويات مكوّنة منهما تسبب الارتباك؛ لذلك نعيد رسم الدائرة بطريقة <b>دفع الفقاعات</b> <span class='en'>(bubble pushing)</span> حتى تتلاشى الفقاعات ويمكن قراءة الدالة بسهولة."),
                ("cols", [
                    [("note", "sky", "<b>ما الذي ستنجزه في هذه المحاضرة؟</b><ul class='clean'><li>فهم قواعد دفع الفقاعات.</li><li>إثبات تكافؤ رموز <span class='mono'>NAND</span> و<span class='mono'>NOR</span>.</li><li>تنفيذ <span class='mono'>F = AB + CD</span> بثلاث طرق.</li><li>تصميم الجامعات وإجراء الجمع متعدد البتات.</li></ul>", "<span class='en'>Learning goals</span>")],
                    [("note", "green", "<b>القاعدة الذهبية:</b> ابدأ من المخرج واتجه يساراً نحو المدخلات. ادفع فقاعة المخرج إلى الوراء، وارسم كل بوابة بحيث <b>تتقابل الفقاعات وتُلغى</b>، فتقرأ الدالة بدلالة <span class='mono'>Y</span> لا بدلالة <span class='mono'>Y'</span>.", "<span class='en'>Golden rule</span>")]
                ], "1fr 1fr"),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="20" y="20" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Bubble pushing: two touching bubbles cancel, so the connection reads directly</text>
<path d="M50,45 L85,45 A30,30 0 0 1 85,105 L50,105 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<line x1="16" y1="58" x2="50" y2="58" stroke="#0B2545" stroke-width="1.4"/><line x1="16" y1="92" x2="50" y2="92" stroke="#0B2545" stroke-width="1.4"/>
<circle cx="118" cy="75" r="5" fill="#fff" stroke="#DC2626" stroke-width="1.6"/>
<line x1="123" y1="75" x2="205" y2="75" stroke="#0B2545" stroke-width="1.4"/>
<path d="M235,45 Q268,45 300,75 Q268,105 235,105 Q252,75 235,45 Z" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.5"/>
<circle cx="232" cy="75" r="5" fill="#fff" stroke="#DC2626" stroke-width="1.6"/>
<line x1="300" y1="75" x2="345" y2="75" stroke="#0B2545" stroke-width="1.4"/>
<text x="85" y="130" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">NAND: output bubble</text>
<text x="268" y="130" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">invert-OR: input bubble</text>
<text x="440" y="62" fill="#DC2626" font-size="11" font-weight="700" font-family="Inter">bubble + bubble = no bubble</text>
<text x="440" y="88" fill="#138530" font-size="10" font-weight="700" font-family="Inter">the wire now carries the true value</text>
<text x="440" y="112" fill="#475569" font-size="9" font-family="Inter">Work right-to-left; cancel pairs, keep unpaired bubbles at inputs.</text>
</svg>""", "تلاقي الفقاعات وإلغاؤها"),
                ("ol", [
                    "ابدأ من <b>مخرج</b> الدائرة واتجه نحو المدخلات (<span class='en'>begin at the output</span>).",
                    "ادفع أي فقاعة على المخرج النهائي إلى الخلف كي تقرأ المعادلة بدلالة <span class='mono'>Y</span> وليس <span class='mono'>Y'</span>.",
                    "ارسم كل بوابة بصورة تُلغي الفقاعات: إن كانت البوابة الحالية تحمل فقاعة مدخل، ارسم البوابة السابقة بفقاعة مخرج، وإن لم تكن تحمل فقاعة مدخل فارسمها دون فقاعة مخرج.",
                ]),
                ("table", {"head": ["حالة بوابة المدخل", "صورة البوابة السابقة", "النتيجة عند القراءة"], "rows": [
                    ["لها فقاعة مدخل", "لها فقاعة مخرج", "الفقاعتان تُلغيان — لا تغيير في الرسم"],
                    ["لا فقاعة مدخل", "بلا فقاعة مخرج", "تُزال فقاعة مخرج البوابة السابقة"],
                    ["فقاعة مخرج نهائية", "تُدفع إلى المدخلات", "يتحول الرسم حسب دي مورغان"],
                ], "cls": "compact", "widths": ["32%", "32%", "36%"]}),
                ("note", "amber", "<b>لماذا نفعل هذا؟</b> لو قرأنا المخرج كما هو لكانت الدالة <span class='mono'>Y'</span>، فنحتاج مكملاً إضافياً في نهاية التحليل. بعد الدفع نحصل على <span class='mono'>Y</span> مباشرة كتركيب من <span class='en'>ANDs</span> و<span class='en'>ORs</span> لمدخلات صحيحة أو معكوسة.", "<span class='en'>Why push?</span>"),
                ("drill", {"title": "تدريب سريع — أساسيات دفع الفقاعات", "items": [
                    ("من أين نبدأ في دفع الفقاعات؟", "من المخرج نحو المدخلات"),
                    ("ما الهدف من إلغاء فقاعة المخرج؟", "قراءة Y لا Y'"),
                    ("فقاعتان متقابلتان على وصل واحد", "تُلغيان"),
                    ("هل NAND بوابة كونية؟", "نعم")]}),
            ],
            "traps": [
                "البدء من المدخلات بدل المخرج فيتراكم الخطأ عبر المستويات.",
                "حذف فقاعة مخرج البوابة السابقة عندما تكون البوابة الحالية بلا فقاعة مدخل.",
                "ظن أن دفع الفقاعة يغيّر الدالة المنطقية؛ التغيير في الرسم فقط.",
            ],
            "memory": [
                "ابدأ من Y واتجه يساراً — دائماً.",
                "فقاعة مدخل + فقاعة مخرج = إلغاء.",
                "NAND وNOR كونيتان (universal).",
            ],
        },
        {
            "title_ar": "مثال محلول كامل: الوصول إلى Y = A'B'C + D'",
            "title_en": "Full Worked Bubble-Pushing Example — slides 5–6",
            "blocks": [
                ("p", "الدائرة الأصلية ثلاث بوابات <span class='mono'>NAND</span> على التوالي: المدخلات <span class='mono'>A, B</span> تدخل الأولى، ومخرجها مع <span class='mono'>C</span> يدخل الثانية، ومخرجها مع <span class='mono'>D</span> يدخل الثالثة. نريد قراءة <span class='mono'>Y</span> لا مكمله."),
                ("example", {"title": "المثال الكامل — من ثلاث بوابات NAND إلى المعادلة", "en": "Step-by-step", "steps": [
                    "البوابة الأولى: <span class='mono'>X = (AB)' = A' + B'</span> (دي مورغان).",
                    "البوابة الثانية: <span class='mono'>Z = (X·C)' = X' + C'</span>، إذن <span class='mono'>Z' = X·C</span>.",
                    "البوابة الثالثة: <span class='mono'>Y = (Z·D)' = Z' + D'</span> — هذه هي خطوة (أ): بوابة <span class='en'>OR</span> بمدخلات معكوسة.",
                    "الفقاعة على مدخل <span class='mono'>Z'</span> تُلغي فقاعة مخرج البوابة الثانية، فتُقرأ <span class='mono'>Z' = X·C</span> مباشرة — خطوة (ب).",
                    "الباب الثاني ليس له فقاعة مدخل، لذا نرسم البوابة الأولى دون فقاعة مخرج (رمز <span class='en'>invert-OR</span>): <span class='mono'>X = A' + B'</span> — خطوة (ج).",
                    "التعويض: <span class='mono'>Y = (A' + B')·C + D' = A'B'C + D'</span>.",
                ], "answer": "Y = A'B'C + D'", "warn": "لا تكتفِ بنسخ النتيجة من السلايد: أثبتها خطوة بخطوة عبر Z' = X·C ثم X = A' + B'."}),
                ("svg", """<svg viewBox="0 0 660 190" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Original NAND cascade (top) → equivalent readable circuit (bottom)</text>
<path d="M60,38 L90,38 A22,22 0 0 1 90,82 L60,82 Z" fill="#EAF3FC" stroke="#1D4E89"/><circle cx="114" cy="60" r="4" fill="#fff" stroke="#DC2626"/>
<line x1="28" y1="48" x2="60" y2="48"/><line x1="28" y1="72" x2="60" y2="72"/><line x1="118" y1="60" x2="160" y2="60"/>
<path d="M160,38 L190,38 A22,22 0 0 1 190,82 L160,82 Z" fill="#EAF3FC" stroke="#1D4E89"/><circle cx="214" cy="60" r="4" fill="#fff" stroke="#DC2626"/>
<line x1="130" y1="85" x2="160" y2="60"/><line x1="218" y1="60" x2="258" y2="60"/>
<path d="M258,38 L288,38 A22,22 0 0 1 288,82 L258,82 Z" fill="#EAF3FC" stroke="#1D4E89"/><circle cx="312" cy="60" r="4" fill="#fff" stroke="#DC2626"/>
<line x1="285" y1="85" x2="258" y2="60"/><line x1="316" y1="60" x2="360" y2="60"/>
<text x="365" y="64" fill="#0B2545" font-size="11">Y</text>
<text x="404" y="52" fill="#DC2626" font-size="9.5" font-weight="700" font-family="Inter">X=(AB)'   Z=(XC)'   Y=(ZD)'</text>
<line x1="20" y1="100" x2="640" y2="100" stroke="#CBD5E1" stroke-dasharray="4 3"/>
<path d="M70,120 Q100,120 128,148 Q100,176 70,176 Q86,148 70,120 Z" fill="#E8F8EE" stroke="#19A93E"/><circle cx="67" cy="134" r="3.6" fill="#fff" stroke="#DC2626"/><circle cx="67" cy="162" r="3.6" fill="#fff" stroke="#DC2626"/>
<text x="36" y="137" fill="#0B2545" font-size="9">A</text><text x="36" y="165" fill="#0B2545" font-size="9">B</text><line x1="128" y1="148" x2="164" y2="148"/>
<path d="M164,120 L194,120 A22,22 0 0 1 194,164 L164,164 Z" fill="#E8F8EE" stroke="#19A93E"/><circle cx="218" cy="142" r="3.6" fill="#fff" stroke="#DC2626"/>
<line x1="128" y1="176" x2="164" y2="150"/><text x="128" y="184" fill="#0B2545" font-size="9">C</text><line x1="222" y1="142" x2="258" y2="142"/>
<path d="M258,120 Q286,120 314,142 Q286,164 258,164 Q272,142 258,120 Z" fill="#E8F8EE" stroke="#19A93E"/>
<circle cx="255" cy="130" r="3.6" fill="#fff" stroke="#DC2626"/><circle cx="255" cy="154" r="3.6" fill="#fff" stroke="#DC2626"/>
<line x1="318" y1="142" x2="358" y2="142"/><text x="363" y="146" fill="#0B2545" font-size="10">Y</text>
<text x="400" y="132" fill="#138530" font-size="12" font-weight="700">Y = (A'+B')C + D'</text>
<text x="400" y="158" fill="#0B2545" font-size="12" font-weight="700">= A'B'C + D'</text>
</svg>""", "الدائرة الأصلية والدائرة المكافئة بعد دفع الفقاعات"),
                ("table", {"head": ["الخطوة", "التحويل", "التعبير المقروء"], "rows": [
                    ["(أ)", "فقاعة مخرج نهائية → مدخلات", "Y = Z' + D'"],
                    ["(ب)", "فقاعة Z' تُلغي فقاعة مخرج البوابة الثانية", "Z' = X·C"],
                    ["(ج)", "الباب الثاني بلا فقاعة مدخل → البوابة الأولى بلا فقاعة مخرج", "X = A' + B'"],
                    ["النتيجة", "تعويض وتبسيط", "Y = A'B'C + D'"],
                ], "cls": "compact", "widths": ["14%", "50%", "36%"]}),
                ("example", {"title": "تحقق عددي من النتيجة", "en": "Substitution check", "steps": [
                    "خذ <span class='mono'>A=0, B=1, C=1, D=0</span>.",
                    "من المعادلة: <span class='mono'>A'B'C + D' = 1·0·1 + 1 = 0 + 1 = 1</span>.",
                    "من الدائرة الأصلية: <span class='mono'>X=(0·1)'=1</span>، <span class='mono'>Z=(1·1)'=0</span>، <span class='mono'>Y=(0·0)'=1</span> ✓",
                    "خذ <span class='mono'>A=1, B=1, C=1, D=1</span>: المعادلة <span class='mono'>0·1+0=0</span>، والدائرة <span class='mono'>X=0, Z=1, Y=0</span> ✓",
                ], "answer": "التحقق بالتعويض يطابق المعادلة في الحالتين"}),
                ("drill", {"title": "تدريب سريع — مثال الدفع الكامل", "items": [
                    ("أول تعبير بعد دفع فقاعة المخرج", "Y = Z' + D'"),
                    ("قيمة Z' بدلالة X وC", "X·C"),
                    ("صورة البوابة الأولى في (ج)", "invert-OR دون فقاعة مخرج"),
                    ("المعادلة النهائية", "A'B'C + D'")]}),
            ],
            "traps": [
                "كتابة Z = X'C بدل Z = (XC)' فتنقلب النتيجة.",
                "نسيان قلب D في الحد الأخير فتصبح Y = A'B'C + D.",
                "إيقاف الدفع عند الخطوة (أ) واعتبار Y = Z' + D' إجابة نهائية.",
            ],
            "memory": [
                "X=(AB)' · Z=(XC)' · Y=(ZD)'.",
                "Z' = XC ثم X = A'+B' ⇒ Y=A'B'C+D'.",
                "تحقق دائماً بتعويض حالة واحدة على الأقل.",
            ],
        },
        {
            "title_ar": "الرمزان المكافآن لـ NAND وNOR",
            "title_en": "DeMorgan Equivalent Symbols — slides 7–8",
            "blocks": [
                ("p", "لكل بوابة رمزان مكافآن تماماً. الفقاعة <span class='en'>(bubble)</span> تعني النفي <span class='en'>(complementation)</span>، وقوانين دي مورغان تسمح بنقلها من المخرج إلى المدخلات أو العكس مع تبديل نوع البوابة."),
                ("formula", "(a + b)' = a' b' &nbsp;·&nbsp; (a b)' = a' + b' &nbsp;·&nbsp; a + b = (a' b')' &nbsp;·&nbsp; a b = (a' + b')'"),
                ("svg", """<svg viewBox="0 0 660 170" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">DeMorgan pairs: AND-invert ≡ invert-OR, OR-invert ≡ invert-AND</text>
<path d="M50,38 L80,38 A22,22 0 0 1 80,82 L50,82 Z" fill="#EAF3FC" stroke="#1D4E89"/><circle cx="104" cy="60" r="4" fill="#fff" stroke="#DC2626"/><text x="30" y="64" fill="#0B2545" font-size="9">xy</text>
<text x="124" y="65" fill="#6D28D9" font-size="13" font-weight="700">=</text>
<path d="M160,38 Q190,38 218,60 Q190,82 160,82 Q175,60 160,38 Z" fill="#E8F8EE" stroke="#19A93E"/><circle cx="157" cy="48" r="3.6" fill="#fff" stroke="#DC2626"/><circle cx="157" cy="72" r="3.6" fill="#fff" stroke="#DC2626"/>
<text x="228" y="54" fill="#0B2545" font-size="10.5">(xy)' = x'+y'</text><text x="228" y="74" fill="#475569" font-size="8.5" font-family="Inter">NAND ≡ OR with inverted inputs</text>
<path d="M50,112 Q80,112 108,134 Q80,156 50,156 Q65,134 50,112 Z" fill="#EAF3FC" stroke="#1D4E89"/><circle cx="112" cy="134" r="4" fill="#fff" stroke="#DC2626"/>
<text x="20" y="138" fill="#0B2545" font-size="9">x+y</text><text x="124" y="139" fill="#6D28D9" font-size="13" font-weight="700">=</text>
<path d="M160,112 L190,112 A22,22 0 0 1 190,156 L160,156 Z" fill="#E8F8EE" stroke="#19A93E"/><circle cx="157" cy="122" r="3.6" fill="#fff" stroke="#DC2626"/><circle cx="157" cy="146" r="3.6" fill="#fff" stroke="#DC2626"/>
<text x="228" y="128" fill="#0B2545" font-size="10.5">(x+y)' = x'y'</text><text x="228" y="148" fill="#475569" font-size="8.5" font-family="Inter">NOR ≡ AND with inverted inputs</text>
<text x="430" y="70" fill="#B45309" font-size="10" font-weight="700" font-family="Inter">Push a bubble through a gate:</text>
<text x="430" y="92" fill="#475569" font-size="9" font-family="Inter">AND ↔ OR, and every input bubble flips.</text>
<text x="430" y="114" fill="#475569" font-size="9" font-family="Inter">The number of bubbles stays the same.</text>
<text x="430" y="136" fill="#475569" font-size="9" font-family="Inter">Use this to cancel bubbles pairwise.</text>
</svg>""", "تكافؤ بوابتي NAND وNOR حسب دي مورغان"),
                ("table", {"head": ["البوابة", "الرمز الأول", "الرمز المكافئ", "المعادلة"], "rows": [
                    ["NAND", "AND-invert", "invert-OR", "(xy)' = x' + y'"],
                    ["NOR", "OR-invert", "invert-AND", "(x + y)' = x'y'"],
                    ["NAND بثلاثة مداخل", "AND-invert", "invert-OR", "(xyz)' = x' + y' + z'"],
                    ["NOR بثلاثة مداخل", "OR-invert", "invert-AND", "(x+y+z)' = x'y'z'"],
                ], "cls": "compact", "widths": ["24%", "24%", "24%", "28%"]}),
                ("example", {"title": "إثبات تكافؤ رمز NAND بالتعويض", "en": "Worked check", "steps": [
                    "خذ <span class='mono'>x=1, y=0</span>.",
                    "رمز <span class='en'>AND-invert</span>: <span class='mono'>(xy)' = (1·0)' = 0' = 1</span>.",
                    "رمز <span class='en'>invert-OR</span>: <span class='mono'>x' + y' = 0 + 1 = 1</span>.",
                    "القيمتان متطابقتان، والتطابق نفسه يحدث في كل الصفوف الأربعة ✓",
                ], "answer": "(xy)' ≡ x' + y'"}),
                ("note", "green", "<b>الفائدة العملية:</b> عند دفع فقاعة عبر بوابة <span class='mono'>AND</span> تتغير إلى <span class='mono'>OR</span> وتوضع فقاعات على مداخلها، والعكس صحيح. عدد الفقاعات لا يتغير أبداً؛ يتغير موضعها فقط.", "<span class='en'>Why useful?</span>"),
                ("drill", {"title": "تدريب سريع — رموز دي مورغان", "items": [
                    ("مكافئ NAND", "OR بمدخلات معكوسة"),
                    ("مكافئ NOR", "AND بمدخلات معكوسة"),
                    ("(x+y)' بالصيغة المكافئة", "x'y'"),
                    ("هل يتغير عدد الفقاعات؟", "لا")]}),
            ],
            "traps": [
                "تغيير نوع البوابة دون إضافة فقاعات إلى المدخلات.",
                "ظن أن الرمزين يمثلان دالتين مختلفتين.",
                "تطبيق قاعدة البوابتين على بوابة <span class='mono'>XOR</span> مباشرة.",
            ],
            "memory": [
                "NAND = AND-invert = invert-OR.",
                "NOR = OR-invert = invert-AND.",
                "(xy)'=x'+y' و(x+y)'=x'y'.",
            ],
        },
        {
            "title_ar": "ثلاث طرق لتنفيذ F = AB + CD",
            "title_en": "Three Implementations of F = AB + CD — slides 9",
            "blocks": [
                ("p", "لتنفيذ دالة ببوابات <span class='mono'>NAND</span> يجب أن تكون الدالة بصيغة <b>مجموع النواتج</b> <span class='en'>(sum-of-products)</span>. نستبدل كل بوابة <span class='mono'>AND</span> ببوابة <span class='mono'>NAND</span>، ونستبدل بوابة <span class='mono'>OR</span> النهائية ببوابة <span class='mono'>NAND</span> برمز <span class='en'>OR-invert</span>، ثم يمكن إعادة رسم هذه البوابة النهائية برمز <span class='en'>AND-invert</span>."),
                ("example", {"title": "المثال الكامل — من SOP إلى ثلاث دوائر", "en": "Full worked", "steps": [
                    "الصيغة المعطاة <span class='mono'>F = AB + CD</span> هي <span class='en'>SOP</span> مباشرة."
                    "الطريقة (أ): بوابتا <span class='mono'>AND</span> تنتجان <span class='mono'>AB</span> و<span class='mono'>CD</span>، ثم بوابة <span class='mono'>OR</span>: <span class='mono'>F = AB + CD</span>.",
                    "الطريقة (ب): بوابتا <span class='mono'>NAND</span> تنتجان <span class='mono'>(AB)'</span> و<span class='mono'>(CD)'</span>، ثم بوابة <span class='en'>invert-OR</span>: <span class='mono'>F = (AB) + (CD) = AB + CD</span> لأن فقاعتي المدخل تُلغيان نفي كل حد.",
                    "الطريقة (ج): نفس البوابتين الأولى والثانية، والبوابة النهائية <span class='en'>AND-invert</span>: <span class='mono'>F = ((AB)'·(CD)')' = (AB)'' + (CD)'' = AB + CD</span>.",
                    "التحقق عند <span class='mono'>A=B=1, C=0, D=1</span>: <span class='mono'>AB=1, CD=0 ⇒ F=1</span>؛ وفي (ج) <span class='mono'>(1)'=0</span> و<span class='mono'>(0)'=1</span>، والناتج <span class='mono'>(0·1)'=1</span> ✓",
                ], "answer": "ثلاث دوائر مكافئة: AND-AND-OR · NAND+NAND+invert-OR · NAND-NAND-NAND", "warn": "الخطوة (ج) تعتمد على دي مورغان: ((AB)'(CD)')' = AB + CD — لا تحذف فقاعة المخرج النهائية."}),
                ("svg", """<svg viewBox="0 0 660 200" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="15" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">F = AB + CD — three equivalent implementations</text>
<text x="16" y="48" fill="#1D4E89" font-size="9" font-weight="700" font-family="Inter">(a) AND-AND-OR</text>
<path d="M170,32 L196,32 A17,17 0 0 1 196,66 L170,66 Z" fill="#EAF3FC" stroke="#1D4E89"/><path d="M170,74 L196,74 A17,17 0 0 1 196,108 L170,108 Z" fill="#EAF3FC" stroke="#1D4E89"/>
<path d="M250,55 Q278,55 304,70 Q278,85 250,85 Q265,70 250,55 Z" fill="#EAF3FC" stroke="#1D4E89"/>
<line x1="200" y1="49" x2="250" y2="66"/><line x1="200" y1="91" x2="250" y2="76"/><line x1="304" y1="70" x2="340" y2="70"/><text x="344" y="74" fill="#0B2545">F</text>
<text x="16" y="124" fill="#1D4E89" font-size="9" font-weight="700" font-family="Inter">(b) NAND+NAND+invert-OR</text>
<path d="M170,108 L196,108 A17,17 0 0 1 196,142 L170,142 Z" fill="#E8F8EE" stroke="#19A93E"/><circle cx="200" cy="125" r="3.4" fill="#fff" stroke="#DC2626"/>
<path d="M170,150 L196,150 A17,17 0 0 1 196,184 L170,184 Z" fill="#E8F8EE" stroke="#19A93E"/><circle cx="200" cy="167" r="3.4" fill="#fff" stroke="#DC2626"/>
<path d="M250,128 Q278,128 304,143 Q278,158 250,158 Q265,143 250,128 Z" fill="#E8F8EE" stroke="#19A93E"/><circle cx="247" cy="135" r="3.4" fill="#fff" stroke="#DC2626"/><circle cx="247" cy="151" r="3.4" fill="#fff" stroke="#DC2626"/>
<line x1="204" y1="125" x2="250" y2="137"/><line x1="204" y1="167" x2="250" y2="149"/><line x1="304" y1="143" x2="340" y2="143"/>
<text x="16" y="204" fill="#B45309" font-size="9" font-weight="700" font-family="Inter">(c) final gate redrawn as AND-invert (plain NAND): F=((AB)'(CD)')'</text>
<text x="400" y="60" fill="#0B2545" font-size="10.5">(AB)</text><text x="400" y="96" fill="#0B2545" font-size="10.5">(CD)</text>
<text x="400" y="140" fill="#138530" font-size="11" font-weight="700">((AB)'(CD)')' = AB + CD</text>
<text x="400" y="172" fill="#475569" font-size="9" font-family="Inter">Push bubbles to convert (b) into (c).</text>
</svg>""", "ثلاث تنفيذات مكافئة لـ F = AB + CD"),
                ("table", {"head": ["الطريقة", "بوابات الحدود", "بوابة الدمج", "المعادلة المقروءة"], "rows": [
                    ["(أ)", "AND · AND", "OR", "AB + CD"],
                    ["(ب)", "NAND · NAND", "invert-OR", "(AB) + (CD)"],
                    ["(ج)", "NAND · NAND", "AND-invert (NAND)", "((AB)'(CD)')'"],
                ], "cls": "compact", "widths": ["16%", "28%", "30%", "26%"]}),
                ("note", "red", "<b>شرط أساسي:</b> طريقة تحويل كل بوابات <span class='mono'>AND</span> إلى <span class='mono'>NAND</span> تعمل عندما تكون الدالة <span class='en'>SOP</span>. لو كانت الدالة <span class='mono'>(A+B)(C+D)</span> فيجب أولاً تحويلها إلى <span class='mono'>AC+AD+BC+BD</span> قبل التطبيق.", "<span class='en'>SOP requirement</span>"),
                ("drill", {"title": "تدريب سريع — تنفيذ F = AB + CD", "items": [
                    ("الصيغة المطلوبة قبل التحويل", "sum-of-products"),
                    ("ما الذي يحل محل بوابة OR في (ب)؟", "invert-OR"),
                    ("معادلة الطريقة (ج)", "((AB)'(CD)')'"),
                    ("هل الدوائر الثلاث متكافئة؟", "نعم")]}),
            ],
            "traps": [
                "تطبيق تحويل NAND على دالة ليست بصيغة <span class='en'>SOP</span>.",
                "حذف فقاعة المخرج للبوابة النهائية في الطريقة (ج).",
                "اعتبار <span class='mono'>(AB)' + (CD)'</span> مساوياً لـ <span class='mono'>AB+CD</span> دون دفع الفقاعات.",
            ],
            "memory": [
                "NAND implementation needs SOP form.",
                "AND→NAND، OR→invert-OR أو NAND نهائي.",
                "((AB)'(CD)')' = AB + CD.",
            ],
        },
        {
            "title_ar": "الجامع نصف الكامل Half Adder",
            "title_en": "Half Adder — slides 10–13",
            "blocks": [
                ("p", "الجمع من أكثر العمليات شيوعاً. نبدأ بجمع رقمين ثنائيين من بت واحد: الجامع نصف الكامل له مدخلان <span class='mono'>A, B</span> ومخرجان <span class='mono'>S</span> (المجموع) و<span class='mono'>Cout</span> (الحمل الخارج). إذا كان <span class='mono'>A=B=1</span> فإن المجموع 2 لا يتسع لببت واحد، فنكتب <span class='mono'>S=0</span> ونحمل 1 إلى الخانة التالية."),
                ("formula", "S = A ⊕ B &nbsp;·&nbsp; Cout = A B"),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Half adder: block symbol (left) and XOR + AND implementation (right)</text>
<path d="M120,42 L210,42 L196,118 L134,118 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<text x="165" y="72" fill="#0B2545" font-size="10" text-anchor="middle" font-weight="700" font-family="Inter">Half</text><text x="165" y="88" fill="#0B2545" font-size="10" text-anchor="middle" font-weight="700" font-family="Inter">Adder</text><text x="165" y="106" fill="#19A93E" font-size="12" text-anchor="middle">+</text>
<line x1="55" y1="56" x2="120" y2="56"/><line x1="55" y1="104" x2="120" y2="104"/><line x1="210" y1="56" x2="285" y2="56"/><line x1="196" y1="104" x2="285" y2="104"/>
<text x="48" y="60" fill="#0B2545" font-size="10">A</text><text x="48" y="108" fill="#0B2545" font-size="10">B</text><text x="290" y="60" fill="#0B2545" font-size="10">S</text><text x="290" y="108" fill="#0B2545" font-size="10">Cout</text>
<path d="M400,42 Q430,42 458,72 Q430,102 400,102 Q416,72 400,42 Z" fill="#E8F8EE" stroke="#19A93E"/><path d="M400,104 L430,104 A17,17 0 0 1 430,138 L400,138 Z" fill="#E8F8EE" stroke="#19A93E"/>
<line x1="352" y1="54" x2="400" y2="60"/><line x1="352" y1="90" x2="400" y2="84"/><line x1="352" y1="106" x2="400" y2="114"/><line x1="352" y1="130" x2="400" y2="130"/>
<line x1="458" y1="72" x2="530" y2="72"/><line x1="447" y1="121" x2="530" y2="121"/>
<text x="534" y="76" fill="#0B2545" font-size="10">S=A⊕B</text><text x="534" y="125" fill="#0B2545" font-size="10">Cout=AB</text>
<text x="342" y="36" fill="#475569" font-size="9" font-family="Inter">XOR</text><text x="342" y="150" fill="#475569" font-size="9" font-family="Inter">AND</text>
</svg>""", "رمز الجامع نصف الكامل وتنفيذه بـ XOR وAND"),
                ("table", {"head": ["A", "B", "Cout", "S", "المجموع العشري"], "rows": [
                    ["0", "0", "0", "0", "0"], ["0", "1", "0", "1", "1"],
                    ["1", "0", "0", "1", "1"], ["1", "1", "1", "0", "2 ⇒ 10₂"],
                ], "cls": "compact", "widths": ["12%", "12%", "18%", "14%", "44%"]}),
                ("example", {"title": "حالة A = B = 1 خطوة بخطوة", "en": "Worked row", "steps": [
                    "المجموع الحسابي: <span class='mono'>1 + 1 = 2</span>، و<span class='mono'>2₁₀ = 10₂</span>.",
                    "بت المجموع هو <span class='mono'>S = 1 ⊕ 1 = 0</span> لأن <span class='mono'>XOR</span> يعطي 1 عند اختلاف المدخلين فقط.",
                    "بت الحمل هو <span class='mono'>Cout = 1·1 = 1</span> لأن <span class='mono'>AND</span> يعطي 1 عند تساويهما 1.",
                    "الناتج الكامل للخانة: <span class='mono'>Cout S = 10₂ = 2₁₀</span> ✓",
                ], "answer": "عند A=B=1: S=0 وCout=1"}),
                ("note", "amber", "<b>حدّ الجامع نصف الكامل:</b> ليس له مدخل حمل داخلي <span class='mono'>Cin</span>، لذلك لا يمكنه استقبال <span class='mono'>Cout</span> من الخانة الأقل أهمية. الحل هو الجامع الكامل في الصفحة التالية.", "<span class='en'>Limitation</span>"),
                ("drill", {"title": "تدريب سريع — الجامع نصف الكامل", "items": [
                    ("عدد مداخل الجامع نصف الكامل", "اثنان (A, B)"),
                    ("معادلة المجموع", "S = A ⊕ B"),
                    ("معادلة الحمل", "Cout = AB"),
                    ("عند A=B=1 فإن Cout S", "10₂")]}),
            ],
            "traps": [
                "اعتبار <span class='mono'>S = A·B</span> بدل <span class='mono'>A ⊕ B</span>.",
                "نسيان أن 1+1=10₂ أي <span class='mono'>S=0, Cout=1</span>.",
                "ظن أن الجامع نصف الكامل يقبل <span class='mono'>Cin</span>.",
            ],
            "memory": [
                "Half adder: 2 inputs, 2 outputs.",
                "S = A ⊕ B، Cout = AB.",
                "A=B=1 ⇒ S=0 وCout=1.",
            ],
        },
        {
            "title_ar": "الجامع الكامل Full Adder",
            "title_en": "Full Adder with Carry-In — slides 14–15",
            "blocks": [
                ("p", "في العدد متعدد البتات يُضاف الحمل الخارج من كل خانة إلى الخانة الأكثر أهمية التالية. الجامع الكامل يقبل ثالث مدخل <span class='mono'>Cin</span>، لذا يحل مشكلة الجامع نصف الكامل، ويمكن بناؤه من جامعين نصفين وبوابة <span class='mono'>OR</span>."),
                ("table", {"head": ["Cin", "A", "B", "Cout", "S"], "rows": [
                    ["0", "0", "0", "0", "0"], ["0", "0", "1", "0", "1"],
                    ["0", "1", "0", "0", "1"], ["0", "1", "1", "1", "0"],
                    ["1", "0", "0", "0", "1"], ["1", "0", "1", "1", "0"],
                    ["1", "1", "0", "1", "0"], ["1", "1", "1", "1", "1"],
                ], "cls": "compact", "widths": ["18%", "18%", "18%", "23%", "23%"]}),
                ("formula", "S = A ⊕ B ⊕ Cin &nbsp;·&nbsp; Cout = A B + A Cin + B Cin = AB + Cin(A ⊕ B)"),
                ("svg", """<svg viewBox="0 0 660 160" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">A full adder = two half adders + one OR gate</text>
<rect x="120" y="38" width="120" height="54" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="180" y="58" fill="#0B2545" font-size="9" text-anchor="middle" font-family="Inter">Half adder 1</text><text x="180" y="76" fill="#138530" font-size="11" text-anchor="middle">S₁ = A⊕B</text>
<rect x="340" y="38" width="120" height="54" rx="4" fill="#EAF3FC" stroke="#1D4E89"/><text x="400" y="58" fill="#0B2545" font-size="9" text-anchor="middle" font-family="Inter">Half adder 2</text><text x="400" y="76" fill="#138530" font-size="11" text-anchor="middle">S = S₁⊕Cin</text>
<line x1="45" y1="50" x2="120" y2="50"/><line x1="45" y1="78" x2="120" y2="78"/><line x1="240" y1="50" x2="340" y2="50"/><line x1="180" y1="112" x2="340" y2="78"/>
<line x1="45" y1="118" x2="340" y2="68"/><text x="40" y="54" fill="#0B2545" font-size="9">A</text><text x="40" y="82" fill="#0B2545" font-size="9">B</text><text x="40" y="122" fill="#0B2545" font-size="9">Cin</text>
<path d="M510,44 Q534,44 556,65 Q534,86 510,86 Q522,65 510,44 Z" fill="#E8F8EE" stroke="#19A93E"/>
<line x1="240" y1="78" x2="510" y2="56"/><line x1="460" y1="118" x2="510" y2="74"/><line x1="556" y1="65" x2="610" y2="65"/>
<text x="614" y="69" fill="#0B2545" font-size="10">Cout=C₁+C₂</text>
<text x="460" y="130" fill="#475569" font-size="9" font-family="Inter">C₁=AB (from HA1) · C₂=S₁·Cin (from HA2)</text>
<text x="180" y="118" fill="#B45309" font-size="9" font-family="Inter">C₁=AB</text><text x="252" y="114" fill="#B45309" font-size="9" font-family="Inter">C₂=S₁Cin</text>
<text x="330" y="148" fill="#138530" font-size="10.5" text-anchor="middle" font-weight="700">S = A⊕B⊕Cin · Cout = AB + Cin(A⊕B)</text>
</svg>""", "الجامع الكامل من جامعين نصفين وبوابة OR"),
                ("example", {"title": "اشتقاق معادلتي الجامع الكامل", "en": "Derivation", "steps": [
                    "الجامع الأول: <span class='mono'>S₁ = A ⊕ B</span> و<span class='mono'>C₁ = AB</span>.",
                    "الجامع الثاني يجمع <span class='mono'>S₁</span> مع <span class='mono'>Cin</span>: <span class='mono'>S = S₁ ⊕ Cin = A ⊕ B ⊕ Cin</span>، و<span class='mono'>C₂ = S₁·Cin = Cin(A ⊕ B)</span>.",
                    "الحمل النهائي <span class='mono'>Cout = C₁ + C₂ = AB + Cin(A ⊕ B)</span>، وبالتوسيع <span class='mono'>= AB + A·Cin + B·Cin</span>.",
                    "حالة تحقق <span class='mono'>Cin=1, A=1, B=0</span>: <span class='mono'>S=1⊕0⊕1=0</span>، <span class='mono'>Cout=0 + 1·1=1</span> — يطابق الصف الخامس من الجدول ✓",
                ], "answer": "S = A ⊕ B ⊕ Cin وCout = AB + Cin(A ⊕ B)"}),
                ("note", "sky", "<b>التعامل مع الجدول:</b> اجمع الثلاثة كأعداد عشرية ثم اكتب الناتج ثنائياً؛ فمثلاً <span class='mono'>Cin+A+B=2</span> يعطي <span class='mono'>Cout S = 10₂</span>، و<span class='mono'>=3</span> يعطي <span class='mono'>11₂</span>. عند <span class='mono'>Cin=0</span> يعود الجامع الكامل إلى الجامع نصف الكامل.", "<span class='en'>Reading the table</span>"),
                ("drill", {"title": "تدريب سريع — الجامع الكامل", "items": [
                    ("عدد مداخل الجامع الكامل", "ثلاثة: A, B, Cin"),
                    ("معادلة المجموع", "S = A ⊕ B ⊕ Cin"),
                    ("معادلة الحمل المختصرة", "AB + Cin(A ⊕ B)"),
                    ("عند Cin=1,A=1,B=0", "S=0, Cout=1")]}),
            ],
            "traps": [
                "نسيان إدخال <span class='mono'>Cin</span> في معادلة <span class='mono'>S</span>.",
                "كتابة <span class='mono'>Cout = AB + ACin + BCin</span> ثم نسيان أن الحدود الثلاثة تُجمع بـ <span class='mono'>OR</span> لا بـ <span class='mono'>XOR</span>.",
                "اعتبار <span class='mono'>Cin=0</span> يجعل الجامع الكامل بلا مخرج حمل.",
            ],
            "memory": [
                "Full adder = 3 inputs, 2 outputs.",
                "S = A ⊕ B ⊕ Cin.",
                "Cout = AB + Cin(A ⊕ B) = AB + ACin + BCin.",
            ],
        },
        {
            "title_ar": "جامع الحمل المتتابع CPA",
            "title_en": "Carry Propagate Adder — slides 16",
            "blocks": [
                ("p", "بربط <span class='mono'>N</span> جامع كامل على التوالي نحصل على <b>جامع الحمل المتتابع</b> <span class='en'>(carry propagate adder)</span> الذي يجمع عددين من <span class='mono'>N</span> بتات: يخرج حمل كل خانة ويدخل <span class='mono'>Cin</span> للخانة التالية الأكثر أهمية. البت الأيمن هو <span class='mono'>A₀, B₀</span> ويبدأ عادةً بـ <span class='mono'>Cin₀ = 0</span>."),
                ("svg", """<svg viewBox="0 0 660 160" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">4-bit carry propagate adder: Cout(i) → Cin(i+1)</text>
<g fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.3">
<rect x="430" y="30" width="66" height="50" rx="3"/><rect x="330" y="30" width="66" height="50" rx="3"/><rect x="230" y="30" width="66" height="50" rx="3"/><rect x="130" y="30" width="66" height="50" rx="3"/>
</g>
<g fill="#0B2545" font-size="11" text-anchor="middle"><text x="463" y="60">FA₃</text><text x="363" y="60">FA₂</text><text x="263" y="60">FA₁</text><text x="163" y="60">FA₀</text></g>
<g fill="#475569" font-size="9" text-anchor="middle" font-family="Inter"><text x="463" y="44">bit 3</text><text x="363" y="44">bit 2</text><text x="263" y="44">bit 1</text><text x="163" y="44">bit 0</text></g>
<line x1="108" y1="46" x2="130" y2="46"/><line x1="108" y1="66" x2="130" y2="66"/><line x1="40" y1="86" x2="130" y2="86"/>
<text x="104" y="50" fill="#0B2545" font-size="9">A₀</text><text x="104" y="70" fill="#0B2545" font-size="9">B₀</text><text x="20" y="90" fill="#0B2545" font-size="9">Cin₀=0</text>
<line x1="196" y1="86" x2="230" y2="86"/><line x1="296" y1="86" x2="330" y2="86"/><line x1="396" y1="86" x2="430" y2="86"/>
<text x="200" y="102" fill="#B45309" font-size="9">C₁</text><text x="300" y="102" fill="#B45309" font-size="9">C₂</text><text x="400" y="102" fill="#B45309" font-size="9">C₃</text>
<g fill="#0B2545" font-size="9"><text x="270" y="40">A₁</text><text x="270" y="66">B₁</text><text x="370" y="40">A₂</text><text x="370" y="66">B₂</text><text x="470" y="40">A₃</text><text x="470" y="66">B₃</text></g>
<g stroke="#19A93E" stroke-width="1.4"><line x1="496" y1="46" x2="550" y2="46"/><line x1="496" y1="66" x2="550" y2="66"/><line x1="496" y1="86" x2="550" y2="86"/></g>
<text x="554" y="50" fill="#0B2545" font-size="10">S₃</text><text x="554" y="70" fill="#0B2545" font-size="10">S₂</text><text x="554" y="90" fill="#0B2545" font-size="10">S₁</text>
<text x="490" y="120" fill="#B45309" font-size="10">Cout₄ ← S₀ من FA₀</text>
<text x="120" y="132" fill="#475569" font-size="9" font-family="Inter">Outputs are taken from all FAs; the last carry is the overflow bit.</text>
</svg>""", "ربط أربعة جامعات كاملة لتكوين CPA"),
                ("table", {"head": ["الخانة i", "Ai", "Bi", "Cinᵢ", "Si", "Coutᵢ"], "rows": [
                    ["0", "1", "1", "0", "0", "1"], ["1", "0", "0", "1", "1", "0"],
                    ["2", "0", "1", "0", "1", "0"], ["3", "0", "0", "0", "0", "0"],
                ], "cls": "compact", "widths": ["17%", "15%", "15%", "19%", "17%", "17%"]}),
                ("example", {"title": "جمع 0001₂ + 0101₂ خطوة بخطوة", "en": "4-bit worked addition", "steps": [
                    "الخانة 0: <span class='mono'>1+1+0=2₁₀=10₂ ⇒ S₀=0, C₁=1</span>.",
                    "الخانة 1: <span class='mono'>0+0+1=1 ⇒ S₁=1, C₂=0</span>.",
                    "الخانة 2: <span class='mono'>0+1+0=1 ⇒ S₂=1, C₃=0</span>.",
                    "الخانة 3: <span class='mono'>0+0+0=0 ⇒ S₃=0, Cout=0</span>.",
                    "الناتج <span class='mono'>S₃S₂S₁S₀ = 0110₂ = 6₁₀</span>، وهو فعلاً <span class='mono'>1+5=6</span> ✓",
                ], "answer": "0001₂ + 0101₂ = 0110₂"}),
                ("note", "amber", "<b>المقايضة speed/complexity:</b> بسيط لأننا نكرر نفس الجامع <span class='mono'>N</span> مرة، لكن الحمل يجب أن ينتقل من خانة لأخرى، فيتزايد التأخير خطياً مع <span class='mono'>N</span>. هذا هو ثمن البساطة في التصميم.", "<span class='en'>Speed vs complexity</span>"),
                ("drill", {"title": "تدريب سريع — CPA", "items": [
                    ("عدد الجامعات الكاملة لـ 8 بت", "ثمانية"),
                    ("من أين يبدأ الحمل؟", "Cin₀ = 0 عادةً"),
                    ("نتيجة 0001+0101", "0110₂"),
                    ("إلى أين يذهب Cout؟", "إلى Cin للخانة التالية")]}),
            ],
            "traps": [
                "جمع البتات من اليسار بدل اليمين فتضيع إشارة الحمل.",
                "نسيان إضافة <span class='mono'>Cin</span> من الخانة السابقة في الجمع.",
                " اعتبار آخر حمل <span class='mono'>Cout</span> جزءاً من الـ N بتات بدل بت إضافي.",
            ],
            "memory": [
                "N full adders cascade ⇒ carry propagate adder.",
                "Cout(i) = Cin(i+1)، وCin₀ = 0 غالباً.",
                "0001 + 0101 = 0110.",
            ],
        },
        {
            "title_ar": "أمثلة امتحانية إضافية: تحقق وتصحيح",
            "title_en": "Extra Exam Examples — Verification & Correction — slides 16–17",
            "blocks": [
                ("p", "هذه الصفحة تدريب على نمطين يتكرران في الاختبار: التحقق من دائرة دفع الفقاعات بالتعويض، وتتبّع الحمل في جمع قصير لا يتسع له عدد البتات الأصلي."),
                ("example", {"title": "تحقق عددي شامل من Y = A'B'C + D'", "en": "Case analysis", "steps": [
                    "الدائرة الأصلية: <span class='mono'>X=(AB)', Z=(XC)', Y=(ZD)'</span>.",
                    "الحالة <span class='mono'>A=0,B=1,C=1,D=0</span>: <span class='mono'>X=1, Z=0, Y=1</span>، والمعادلة <span class='mono'>1·0·1+1=1</span> ✓",
                    "الحالة <span class='mono'>A=1,B=1,C=1,D=1</span>: <span class='mono'>X=0, Z=1, Y=0</span>، والمعادلة <span class='mono'>0·1+0=0</span> ✓",
                    "الحالة <span class='mono'>A=1,B=0,C=1,D=0</span>: <span class='mono'>X=1, Z=0, Y=1</span>، والمعادلة <span class='mono'>0·0·1+1=1</span> ✓",
                ], "answer": "كل الحالات الثلاث تؤكد Y = A'B'C + D'"}),
                ("example", {"title": "جمع 11₂ + 01₂ في جامعين", "en": "2-bit addition with overflow bit", "steps": [
                    "الخانة 0: <span class='mono'>1+1+0=2 ⇒ S₀=0, C₁=1</span>.",
                    "الخانة 1: <span class='mono'>1+0+1=2 ⇒ S₁=0, C₂=1</span>.",
                    "الناتج ثلاث بتات: <span class='mono'>C₂S₁S₀ = 100₂ = 4₁₀</span>.",
                    "التحقق: <span class='mono'>11₂=3</span> و<span class='mono'>01₂=1</span> و<span class='mono'>3+1=4=100₂</span> ✓",
                ], "answer": "11₂ + 01₂ = 100₂ — الحمل النهائي بت جديد"}),
                ("svg", """<svg viewBox="0 0 660 140" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="16" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Carry timing for 11 + 01: C0 = 0, C1 rises at column 1, C2 at column 2</text>
<text x="18" y="44" fill="#0B2545" font-size="9">Cin₀</text><line x1="90" y1="40" x2="250" y2="40" stroke="#1D4E89" stroke-width="2"/><line x1="250" y1="40" x2="620" y2="40" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="3 3"/>
<text x="18" y="76" fill="#0B2545" font-size="9">C₁</text><line x1="90" y1="56" x2="360" y2="56" stroke="#1D4E89" stroke-width="2"/><line x1="360" y1="40" x2="360" y2="56" stroke="#1D4E89" stroke-width="2"/><line x1="360" y1="40" x2="620" y2="40" stroke="#19A93E" stroke-width="2"/>
<text x="18" y="108" fill="#0B2545" font-size="9">C₂</text><line x1="90" y1="72" x2="490" y2="72" stroke="#1D4E89" stroke-width="2"/><line x1="490" y1="56" x2="490" y2="72" stroke="#19A93E" stroke-width="2"/><line x1="490" y1="56" x2="620" y2="56" stroke="#19A93E" stroke-width="2"/>
<text x="252" y="34" fill="#B45309" font-size="8.5" font-family="Inter">col 0 sum</text><text x="362" y="34" fill="#B45309" font-size="8.5" font-family="Inter">col 1 sum</text><text x="492" y="50" fill="#B45309" font-size="8.5" font-family="Inter">col 2 (final carry)</text>
<text x="18" y="132" fill="#475569" font-size="9" font-family="Inter">Each carry appears only after its column is added — this is the ripple delay.</text>
</svg>""", "تتابع ظهور الحمل في الجمع"),
                ("table", {"head": ["المفهوم", "المداخل", "المعادلة / القاعدة"], "rows": [
                    ["دفع الفقاعات", "دائرة متعددة المستويات", "من المخرج إلى الداخل، فقاعتان تُلغيان"],
                    ["جامع نصف", "A, B", "S=A⊕B · Cout=AB"],
                    ["جامع كامل", "A, B, Cin", "S=A⊕B⊕Cin · Cout=AB+Cin(A⊕B)"],
                    ["CPA", "N×جامع كامل", "Cout(i)→Cin(i+1)"],
                ], "cls": "compact", "widths": ["26%", "28%", "46%"]}),
                ("note", "green", "<b>طريقة التحقق المزدوجة:</b> عوّض قيماً عددية في المعادلة النهائية، ثم أعد الحساب من الدائرة الأصلية أو من جدول الحقيقة. أي اختلاف يعني خطأً في دفع الفقاعة أو في تتبّع الحمل.", "<span class='en'>Double check</span>"),
                ("drill", {"title": "تدريب سريع — أمثلة إضافية", "items": [
                    ("Y عند A=0,B=1,C=1,D=0", "1"),
                    ("Y عند A=B=C=D=1", "0"),
                    ("نتيجة 11+01 بثلاث بتات", "100₂"),
                    ("سبب تأخر CPA", "انتقال الحمل بين الخانات")]}),
            ],
            "traps": [
                "الاكتفاء بحالة تحقق واحدة قد لا تكشف خطأ النفي.",
                "كتابة نتيجة 11+01 كـ 00₂ ونسيان الحمل النهائي.",
                "اعتبار تأخر الحمل خطأً منطقياً في الجدول.",
            ],
            "memory": [
                "تحقق بالتعويض من اليسار ومن اليمين.",
                "آخر حمل في الجمع بت إضافي.",
                "<span class='mono'>Cin</span> ينتقل من خانة لأخرى.",
            ],
        },
        {
            "title_ar": "خريطة المحاضرة وخلاصة الاختبار",
            "title_en": "Lecture Map & Exam Summary — slides 17",
            "blocks": [
                ("p", "تجمع هذه الصفحة خيوط المحاضرة: من البوابات الكونية إلى دي مورغان، ثم دفع الفقاعات، ثم بناء الجامعات. كل سؤال في الاختبار سيسأل في إحدى هذه النقاط أو في ربطها ببعضها."),
                ("table", {"head": ["الجزء", "الفكرة المحورية", "الأداة الحاسمة"], "rows": [
                    ["البوابات الكونية", "أي دالة بـ NAND أو NOR وحدهما", "NAND وNOR"],
                    ["الرموز المكافئة", "نقل الفقاعة يبدّل البوابة", "دي مورغان"],
                    ["دفع الفقاعات", "الفقاعات المتقابلة تُلغى", "العمل من المخرج"],
                    ["F = AB + CD", "صيغة SOP ثم تحويل البوابات", "invert-OR / NAND"],
                    ["الجامعات", "نصف، كامل، ثم CPA", "XOR وAND وOR"],
                ], "cls": "compact", "widths": ["26%", "42%", "32%"]}),
                ("svg", """<svg viewBox="0 0 660 140" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<defs><marker id="l9a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#19A93E"/></marker></defs>
<text x="16" y="17" fill="#0B2545" font-size="10" font-weight="700" font-family="Inter">Lecture map: universal gates → DeMorgan → bubble pushing → adders</text>
<rect x="20" y="40" width="130" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/><text x="85" y="58" fill="#0B2545" font-size="9.5" text-anchor="middle">NAND / NOR</text><text x="85" y="72" fill="#475569" font-size="8" text-anchor="middle" font-family="Inter">universal gates</text>
<rect x="185" y="40" width="130" height="42" rx="5" fill="#F5F3FF" stroke="#6D28D9"/><text x="250" y="58" fill="#0B2545" font-size="9.5" text-anchor="middle">DeMorgan</text><text x="250" y="72" fill="#475569" font-size="8" text-anchor="middle" font-family="Inter">equivalent symbols</text>
<rect x="350" y="40" width="130" height="42" rx="5" fill="#E8F8EE" stroke="#19A93E"/><text x="415" y="58" fill="#0B2545" font-size="9.5" text-anchor="middle">Bubble pushing</text><text x="415" y="72" fill="#475569" font-size="8" text-anchor="middle" font-family="Inter">Y = A'B'C + D'</text>
<rect x="515" y="40" width="125" height="42" rx="5" fill="#FFFBEB" stroke="#B45309"/><text x="577" y="58" fill="#0B2545" font-size="9.5" text-anchor="middle">Adders</text><text x="577" y="72" fill="#475569" font-size="8" text-anchor="middle" font-family="Inter">half · full · CPA</text>
<line x1="150" y1="61" x2="182" y2="61" stroke="#19A93E" stroke-width="1.6" marker-end="url(#l9a)"/>
<line x1="315" y1="61" x2="347" y2="61" stroke="#19A93E" stroke-width="1.6" marker-end="url(#l9a)"/>
<line x1="480" y1="61" x2="512" y2="61" stroke="#19A93E" stroke-width="1.6" marker-end="url(#l9a)"/>
<path d="M30,92 L50,92 A12,12 0 0 1 50,116 L30,116 Z" fill="#FFFFFF" stroke="#1D4E89" stroke-width="1.3"/><circle cx="64" cy="104" r="3.2" fill="#FFFFFF" stroke="#DC2626" stroke-width="1.3"/><line x1="20" y1="97" x2="30" y2="97" stroke="#0B2545"/><line x1="20" y1="111" x2="30" y2="111" stroke="#0B2545"/><line x1="67" y1="104" x2="92" y2="104" stroke="#0B2545"/>
<text x="98" y="108" fill="#475569" font-size="8" font-family="Inter">NAND gate symbol</text>
<text x="330" y="112" fill="#0B2545" font-size="11" text-anchor="middle" font-weight="700">Half: S=A⊕B, Cout=AB   →   Full: +Cin   →   CPA: cascade N full adders</text>
</svg>""", "خريطة مفاهيم المحاضرة"),
                ("example", {"title": "تحويل حمل الجامع إلى بوابات NAND", "en": "Extra exam example", "steps": [
                    "المطلوب: تنفيذ <span class='mono'>Cout = AB</span> ببوابات <span class='mono'>NAND</span> فقط.",
                    "نأخذ أولاً <span class='mono'>(AB)'</span> من بوابة <span class='mono'>NAND</span>.",
                    "ندخلها إلى بوابة <span class='mono'>NAND</span> ثانية بمساواة مدخليها: <span class='mono'>((AB)'·(AB)')' = ((AB)')' = AB</span>.",
                    "التحقق عند <span class='mono'>A=1,B=0</span>: <span class='mono'>(1·0)'=1</span>، ثم <span class='mono'>(1·1)'=0=AB</span> ✓",
                ], "answer": "Cout = ((AB)')' — بوابتا NAND"}),
                ("note", "red", "<b>أعلى خمسة أخطاء تكراراً:</b><ol class='clean'><li>البدء من المدخلات في دفع الفقاعات.</li><li>حذف فقاعة المخرج الأخيرة.</li><li>نسيان أن <span class='mono'>NOR</span> يكافئ <span class='en'>invert-AND</span>.</li><li>خلط <span class='mono'>S</span> و<span class='mono'>Cout</span> في الجامع.</li><li>نسيان <span class='mono'>Cin</span> في الجمع متعدد البتات.</li></ol>", "<span class='en'>Top 5 traps</span>"),
                ("drill", {"title": "تدريب سريع — خلاصة المحاضرة", "items": [
                    ("مكافئ NOR", "AND بمدخلات معكوسة"),
                    ("نتيجة دفع الفقاعات", "A'B'C + D'"),
                    ("معادلة Cout للجامع الكامل", "AB + ACin + BCin"),
                    ("ما يربط جامعات CPA", "Cout → Cin")]}),
            ],
            "traps": [
                "حفظ النتيجة النهائية دون فهم خطوات الدفع.",
                "الخلط بين رمزي <span class='en'>AND-invert</span> و<span class='en'>invert-OR</span>.",
                "ظن أن الجامع الكامل يكفي وحده لجمع عددين متعددي البتات.",
            ],
            "memory": [
                "من المخرج إلى المدخلات: فقاعتان تُلغيان.",
                "Y = A'B'C + D'.",
                "Half ⊕ وAND · Full +Cin · CPA تسلسل.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "لماذا تُسمى بوابتا NAND وNOR كونيتين؟",
         "options": ["لأنهما تعملان بدون مدخلات", "لأن أي دالة منطقية يمكن بناؤها بهما وحدهما", "لأنهما لا تحتاجان فقاعات", "لأنهما تعطيان دائماً المخرج 1"], "answer": 1,
         "sol": "الخطوة 1: البوابة الكونية تستطيع محاكاة AND وOR وNOT. الخطوة 2: من <span class='mono'>(AA)'=A'</span> نحصل على NOT. الخطوة 3: بتركيب بوابات NAND نحصل على AB وA+B. إذن أي دالة تُبنى بهما وحدهما."},
        {"cat": "MCQ", "q": "عند دفع فقاعة مخرج بوابة NAND إلى الوراء نحصل على:",
         "options": ["<span class='mono'>AND</span> بمدخلات معكوسة", "<span class='mono'>OR</span> بمدخلات معكوسة", "<span class='mono'>NOR</span> بفقاعة مخرج", "<span class='mono'>XOR</span> بمدخلات معكوسة"], "answer": 1,
         "sol": "الخطوة 1: بوابة NAND تعطي <span class='mono'>(xy)'</span>. الخطوة 2: قانون دي مورغان <span class='mono'>(xy)'=x'+y'</span>. الخطوة 3: الطرف الأيمن هو <span class='en'>OR</span> لكل مدخل معكوس، أي رمز <span class='en'>invert-OR</span>."},
        {"cat": "MCQ", "q": "النتيجة النهائية لدفع الفقاعات في مثال السلايد 6 هي:",
         "options": ["<span class='mono'>A'B + C'D</span>", "<span class='mono'>A'B'C + D'</span>", "<span class='mono'>AB'C + D'</span>", "<span class='mono'>A'B'C + D</span>"], "answer": 1,
         "sol": "الخطوة 1: <span class='mono'>Y=(ZD)'=Z'+D'</span>. الخطوة 2: <span class='mono'>Z'=(XC)'=XC</span>. الخطوة 3: <span class='mono'>X=(AB)'=A'+B'</span>. الخطوة 4: <span class='mono'>Y=(A'+B')C+D'=A'B'C+D'</span>."},
        {"cat": "MCQ", "q": "مخرجات الجامع نصف الكامل عند A=B=1 هي:",
         "options": ["<span class='mono'>S=1, Cout=0</span>", "<span class='mono'>S=0, Cout=1</span>", "<span class='mono'>S=1, Cout=1</span>", "<span class='mono'>S=0, Cout=0</span>"], "answer": 1,
         "sol": "الخطوة 1: <span class='mono'>S=A⊕B=1⊕1=0</span>. الخطوة 2: <span class='mono'>Cout=AB=1·1=1</span>. الخطوة 3: الناتج <span class='mono'>10₂=2₁₀</span>، أي مجموع صحيح للعدد 1+1."},

        {"cat": "TF", "q": "الرمزان AND-invert وinvert-OR لبوابة NAND يمثلان الدالة نفسها.", "answer": True,
         "sol": "صح. الخطوة 1: الرمز الأول يعطي <span class='mono'>(xy)'</span>. الخطوة 2: الثاني يعطي <span class='mono'>x'+y'</span>. الخطوة 3: دي مورغان ينص على <span class='mono'>(xy)'=x'+y'</span>، إذن الرمزان متكافآن تماماً."},
        {"cat": "TF", "q": "الجامع نصف الكامل يقبل حملاً داخلياً Cin من الخانة السابقة.", "answer": False,
         "sol": "خطأ. الخطوة 1: الجامع نصف الكامل له مدخلان فقط <span class='mono'>A, B</span>. الخطوة 2: لذلك لا يستطيع استقبال <span class='mono'>Cout</span> من الخانة الأقل. الخطوة 3: الجامع الكامل هو الذي يضيف <span class='mono'>Cin</span>."},
        {"cat": "TF", "q": "في جامع الحمل المتتابع ينتقل Cout من كل خانة إلى Cin للخانة الأكثر أهمية.", "answer": True,
         "sol": "صح. الخطوة 1: نربط <span class='mono'>N</span> جامعات كامل. الخطوة 2: وصل <span class='mono'>Cout(i)</span> بـ <span class='mono'>Cin(i+1)</span>. الخطوة 3: لهذا سمي <span class='en'>carry propagate adder</span>."},
        {"cat": "TF", "q": "معادلة حمل الجامع الكامل هي Cout = AB ⊕ ACin ⊕ BCin.", "answer": False,
         "sol": "خطأ. الخطوة 1: الصحيح <span class='mono'>Cout=AB+ACin+BCin</span> بجمع <span class='en'>OR</span>. الخطوة 2: الصيغة المختصرة <span class='mono'>Cout=AB+Cin(A⊕B)</span>. الخطوة 3: استخدام <span class='mono'>XOR</span> يعطي صفراً عند اجتماع حدين بقيمة 1، وهذا خطأ في الجمع."},

        {"cat": "CALC", "q": "احسب مخرج الدائرة الأصلية Y=(ZD)' عند A=0,B=1,C=1,D=0.",
         "answers": ["1"], "ph": "Y = ?",
         "sol": "الخطوة 1: <span class='mono'>X=(AB)'=(0·1)'=1</span>. الخطوة 2: <span class='mono'>Z=(X·C)'=(1·1)'=0</span>. الخطوة 3: <span class='mono'>Y=(Z·D)'=(0·0)'=1</span>. الخطوة 4: التحقق من المعادلة <span class='mono'>A'B'C+D'=1·0·1+1=1</span> ✓"},
        {"cat": "CALC", "q": "أكمل صف الجامع الكامل: Cin=1, A=1, B=0 — اكتب Cout وS بالترتيب.",
         "answers": ["10", "1,0", "Cout=1,S=0", "Cout1S0"], "ph": "Cout,S",
         "sol": "الخطوة 1: <span class='mono'>S=1⊕0⊕1=0</span>. الخطوة 2: <span class='mono'>Cout=AB+Cin(A⊕B)=0+1·(1⊕0)=1</span>. الخطوة 3: الإجابة <span class='mono'>Cout S = 10₂</span>، أي مجموع 2."},
        {"cat": "CALC", "q": "اجمع بـ 4 بت: 0001₂ + 0101₂.",
         "answers": ["0110", "110", "6"], "ph": "4-bit sum",
         "sol": "الخانة 0: 1+1=2 ⇒ <span class='mono'>S₀=0, C₁=1</span>. الخانة 1: 0+0+1=1 ⇒ <span class='mono'>S₁=1, C₂=0</span>. الخانة 2: 0+1+0=1 ⇒ <span class='mono'>S₂=1, C₃=0</span>. الخانة 3: 0+0+0=0 ⇒ <span class='mono'>S₃=0</span>. الناتج <span class='mono'>0110₂=6₁₀</span> ✓"},
        {"cat": "CALC", "q": "نفّذ Cout=AB ببوابات NAND فقط — اكتب التعبير النهائي.",
         "answers": ["((AB)')'", "((A B)')'", "((AB)')'=AB", "AB"], "ph": "expression",
         "sol": "الخطوة 1: بوابة NAND الأولى تعطي <span class='mono'>(AB)'</span>. الخطوة 2: نوصلها إلى بوابة NAND ثانية بمساواة مدخليها، فنحصل <span class='mono'>((AB)'·(AB)')'</span>. الخطوة 3: بما أن <span class='mono'>XX=X</span> فإن الناتج <span class='mono'>((AB)')'=AB</span>."},

        {"cat": "ANALYSIS", "q": "للدائرة X=(AB)', Z=(XC)', Y=(ZD)' احسب X وZ وY عند A=1,B=1,C=1,D=0.",
         "fields": [{"label": "X", "answers": ["0"], "ph": "..."},
                    {"label": "Z", "answers": ["1"], "ph": "..."},
                    {"label": "Y", "answers": ["1"], "ph": "..."}],
         "sol": "الخطوة 1: <span class='mono'>X=(1·1)'=0</span>. الخطوة 2: <span class='mono'>Z=(0·1)'=1</span>. الخطوة 3: <span class='mono'>Y=(1·0)'=1</span>. الخطوة 4: التحقق بالمعادلة النهائية <span class='mono'>A'B'C+D'=0·1+1=1</span> ✓"},
        {"cat": "ANALYSIS", "q": "جامع كامل: Cin=1, A=0, B=1. حدد S وCout ثم اكتب القيمة العشرية للمجموع.",
         "fields": [{"label": "S", "answers": ["0"], "ph": "..."},
                    {"label": "Cout", "answers": ["1"], "ph": "..."},
                    {"label": "Decimal", "answers": ["2"], "ph": "..."}],
         "sol": "الخطوة 1: <span class='mono'>S=0⊕1⊕1=0</span>. الخطوة 2: <span class='mono'>Cout=0·1+1·0+1·1=1</span>. الخطوة 3: <span class='mono'>Cout S=10₂=2₁₀</span>، وفعلاً <span class='mono'>1+0+1=2</span>."},
        {"cat": "ANALYSIS", "q": "في خطوات دفع الفقاعات: بعد كتابة Y=Z'+D'، ما شكل البوابة الثانية وكيف تُقرأ Z'؟",
         "fields": [{"label": "Gate", "answers": ["NAND", "AND with output bubble", "بوابة NAND"], "ph": "..."},
                    {"label": "Z'", "answers": ["XC", "X·C", "X C"], "ph": "..."},
                    {"label": "First gate", "answers": ["invert-OR", "OR with inverted inputs", "A'+B'"], "ph": "..."}],
         "sol": "الخطوة 1: فقاعة مدخل Z' تُلغي فقاعة مخرج البوابة الثانية فتبقى <span class='mono'>NAND</span> دون تغيير في الرسم. الخطوة 2: تقرأ <span class='mono'>Z'=X·C</span> مباشرة. الخطوة 3: بما أن البوابة الثانية بلا فقاعة مدخل، تُرسم الأولى كـ <span class='en'>invert-OR</span> فتعطي <span class='mono'>X=A'+B'</span>."},

        {"cat": "DESIGN", "q": "صمّم F=AB+CD بثلاث طرق واكتب معادلة الطريقة الثالثة ببوابات NAND فقط.",
         "answers": ["((AB)'(CD)')'", "((AB)'(CD)')'=AB+CD", "AB+CD"], "ph": "3rd form",
         "sol": "الخطوة 1: الدالة <span class='en'>SOP</span> جاهزة <span class='mono'>AB+CD</span>. الخطوة 2: (أ) AND-AND-OR. الخطوة 3: (ب) بوابتا NAND ثم <span class='en'>invert-OR</span>. الخطوة 4: (ج) بوابتا NAND ثم NAND نهائي يعطي <span class='mono'>((AB)'(CD)')'=AB+CD</span>."},
        {"cat": "DESIGN", "q": "صمّم جامعاً كاملًا من جامعين نصفين وبوابة OR — اكتب S وCout.",
         "answers": ["S=A⊕B⊕Cin;Cout=AB+Cin(A⊕B)", "S=A⊕B⊕Cin,Cout=AB+ACin+BCin", "S=A⊕B⊕Cin Cout=AB+ACin+BCin"], "ph": "S ; Cout",
         "sol": "الخطوة 1: الجامع الأول <span class='mono'>S₁=A⊕B, C₁=AB</span>. الخطوة 2: الثاني <span class='mono'>S=S₁⊕Cin=A⊕B⊕Cin</span> و<span class='mono'>C₂=S₁·Cin</span>. الخطوة 3: بوابة <span class='mono'>OR</span> تجمع <span class='mono'>C₁</span> و<span class='mono'>C₂</span> فتنتج <span class='mono'>Cout=AB+Cin(A⊕B)</span>."},
        {"cat": "DESIGN", "q": "صمّم جمع A1A0=11₂ وB1B0=01₂ بجامعين، واكتب الناتج ثلاثي البتات.",
         "answers": ["100", "100₂", "4"], "ph": "3-bit result",
         "sol": "الخطوة 1: الخانة 0: <span class='mono'>1+1+0=2 ⇒ S₀=0, C₁=1</span>. الخطوة 2: الخانة 1: <span class='mono'>1+0+1=2 ⇒ S₁=0, C₂=1</span>. الخطوة 3: الناتج <span class='mono'>C₂S₁S₀=100₂=4₁₀</span>، وهو<span class='mono'>3+1=4</span> ✓"},

        {"cat": "TRAP", "q": "طالب كتب معادلة الجامع نصف الكامل S=A·B. صحّح له.",
         "answers": ["S=A⊕B", "A⊕B", "S=A xor B"], "ph": "التصحيح",
         "sol": "الخطأ في استخدام <span class='en'>AND</span> بدل <span class='en'>XOR</span>. الخطوة 1: المجموع يجب أن يكون 1 عند اختلاف المدخلين: <span class='mono'>0+1=1</span> و<span class='mono'>1+0=1</span>. الخطوة 2: <span class='mono'>A·B</span> يعطي 1 فقط عند <span class='mono'>A=B=1</span>؛ هذه معادلة الحمل <span class='mono'>Cout</span>. الخطوة 3: الصحيح <span class='mono'>S=A⊕B</span> و<span class='mono'>Cout=AB</span>."},
        {"cat": "TRAP", "q": "طالب قرأ الدائرة فكتب Y=A'B'C+D (بدون قلب D). ما التصحيح؟",
         "answers": ["Y=A'B'C+D'", "A'B'C+D'"], "ph": "الإجابة الصحيحة",
         "sol": "الخطوة 1: البوابة الأخيرة <span class='mono'>NAND</span> تعطي <span class='mono'>(ZD)'=Z'+D'</span>. الخطوة 2: إذن D يظهر معكوساً دائماً. الخطوة 3: التصحيح <span class='mono'>Y=A'B'C+D'</span>. تحقق عند <span class='mono'>D=1</span> مع <span class='mono'>A=B=1</span>: <span class='mono'>Y=0</span>، بينما خطأ الطالب يعطي 1."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["الرمز", "المكافئ", "المعادلة"], "rows": [
                    ["NAND", "invert-OR", "(xy)'=x'+y'"], ["NOR", "invert-AND", "(x+y)'=x'y'"],
                    ["دفع فقاعة", "من المخرج للداخل", "فقاعتان تُلغيان"],
                    ["F=AB+CD", "NAND-NAND-NAND", "((AB)'(CD)')'"],
                ], "cls": "compact"})],
                [("table", {"head": ["الجامع", "المعادلة", "ملاحظة"], "rows": [
                    ["Half", "S=A⊕B · Cout=AB", "مدخلان"],
                    ["Full", "S=A⊕B⊕Cin", "Cout=AB+Cin(A⊕B)"],
                    ["CPA", "Cout(i)→Cin(i+1)", "N جامع كامل"],
                    ["0110₂", "1+5=6", "مثال محلول"],
                ], "cls": "compact"})]
            ], "1fr 1fr"),
            ("note", "green", "<b>حقائق للحفظ:</b> <span class='mono'>Y=A'B'C+D'</span> · <span class='mono'>S=A⊕B⊕Cin</span> · <span class='mono'>Cout=AB+ACin+BCin</span> · <span class='mono'>0001+0101=0110</span>.", "<span class='en'>Core facts</span>"),
            ("note", "red", "<b>أخطر خمسة أخطاء:</b><ol class='clean'><li>البدء من المدخلات في دفع الفقاعات.</li><li>نسيان قلب <span class='mono'>D</span> في النتيجة النهائية.</li><li>الخلط بين <span class='mono'>AND-invert</span> و<span class='en'>invert-OR</span>.</li><li>استخدام <span class='mono'>AND</span> بدل <span class='mono'>XOR</span> للمجموع.</li><li>إهمال <span class='mono'>Cin</span> بين خانات CPA.</li></ol>", "<span class='en'>Top 5 traps</span>"),
            ("note", "sky", "<b>طريقة التحقق الذهبية:</b> عوّض قيماً عددية في المعادلة النهائية وأعد الحساب من الدائرة الأصلية؛ ثم تحقق من الجمع بتحويل الناتج إلى عشري. مثال: <span class='mono'>0110₂=6₁₀=1+5</span> ✓", "<span class='en'>Check trick</span>"),
        ]
    },
    "lab": {
        "title": "🧪 معمل الجامع — <span class='en'>Adder & Carry Lab</span>",
        "note": "أدخل عددين واختر عرض البتات وحمل الدخول. يعرض المعمل جدول الحقيقة للجامع أحادي البت، أو تتبّع الحمل خطوة بخطوة عند الجمع متعدد البتات.",
        "controls": """<div class="lab-field"><label><span class='en'>A</span> / العدد الأول</label><input id="laA" value="5" type="number" min="0" max="15"></div>
<div class="lab-field"><label><span class='en'>B</span> / العدد الثاني</label><input id="laB" value="3" type="number" min="0" max="15"></div>
<div class="lab-field"><label><span class='en'>Cin</span> / حمل الدخول</label><select id="laCin"><option value="0">0</option><option value="1">1</option></select></div>
<div class="lab-field"><label><span class='en'>Width</span> / عرض البتات</label><select id="laW"><option value="1">1 bit</option><option value="4" selected>4 bits</option></select></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, a=D.getElementById('laA'), b=D.getElementById('laB'),
        cin=D.getElementById('laCin'), w=D.getElementById('laW'), out=D.getElementById('labOut');
  function bin(x,n){let s='';for(let i=n-1;i>=0;i--)s+=((x>>i)&1);return s;}
  function run(){
    const n=+w.value, A=+a.value & ((1<<n)-1), B=+b.value & ((1<<n)-1), ci=+cin.value;
    let t='A = '+A+' -> '+bin(A,n)+'\nB = '+B+' -> '+bin(B,n)+'\nCin = '+ci+'\n\n';
    if(n===1){
      const x=A&1, y=B&1;
      const S=x^y^ci, Co=(x&y)|(x&ci)|(y&ci);
      t+='Full-adder truth row: Cin A B | Cout S\n';
      for(const q of [[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]]){
        const c=(q[0]&q[1])|(q[0]&q[2])|(q[1]&q[2]), s=q[0]^q[1]^q[2];
        t+='  '+q.join(' ')+'  |   '+c+'   '+s+(q[0]===ci&&q[1]===x&&q[2]===y?'   <== selected':'')+'\n';
      }
      t+='\nRESULT: S='+S+'  Cout='+Co+'  (Cout S = '+Co+''+S+')';
    } else {
      let c=ci, lines=[];
      t+='i  Ai Bi Cin Si Cout\n';
      for(let i=0;i<n;i++){
        const ai=(A>>i)&1, bi=(B>>i)&1, s=ai^bi^c, co=(ai&bi)|(ai&c)|(bi&c);
        lines.push(s);
        t+=' '+i+'   '+ai+'  '+bi+'   '+c+'   '+s+'    '+co+'\n';
        c=co;
      }
      let sum=0; for(let i=0;i<n;i++) sum+=lines[i]<<i;
      t+='\nSum bits: '+lines.slice().reverse().join('')+'\nFinal carry: '+c+'\nRESULT: '+c+''+lines.slice().reverse().join('')+' = '+(sum+(c<<n))+' decimal\n';
      t+='Check: '+A+' + '+B+' + '+ci+' = '+(A+B+ci);
    }
    out.textContent=t;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{a.value=5;b.value=3;cin.value='0';w.value='4';out.textContent='—';});
  run();
})();
""",
}
