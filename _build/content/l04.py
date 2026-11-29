# -*- coding: utf-8 -*-
"""Lecture 04 — Boolean Algebra (slides 1–20)."""

LECTURE = {
    "num": 4,
    "title_ar": "الجبر البولياني والبوابات المنطقية",
    "title_en": "Boolean Algebra & Logic Gates — Binary Logic, Laws, DeMorgan",
    "slides": 20,
    "topics": ["Binary Logic", "Truth Table", "Inverter", "AND", "OR", "Waveforms",
               "Precedence", "Postulates", "Duality", "Involution", "Absorption", "DeMorgan"],
    "objectives": [
        "شرح سبب ملاءمة القيمتين 0 و1 للدوائر الكهربائية وتحليل الضوضاء <span class='en'>(noise)</span>.",
        "قراءة وكتابة جداول الصدق <span class='en'>(truth tables)</span> والرموز والموجات الزمنية <span class='en'>(waveforms)</span> للبوابات الأساسية.",
        "تطبيق ترتيب الأولوية <span class='en'>(precedence)</span> والقوانين الأساسية: التبادلية والتجميعية والتوزيعية والهوية والمكمّل.",
        "استعمال مبدأي الثنائية <span class='en'>(duality)</span> والتجديد <span class='en'>(involution)</span> وقانوني الامتصاص <span class='en'>(absorption)</span> ودي مورغان <span class='en'>(DeMorgan)</span>.",
        "تبسيط التعابير المعقّدة خطوة بخطوة بقانون دي مورغان <span class='en'>(DeMorgan)</span> مع التحقق بالتعويض.",
    ],
    "pages": [
        {
            "title_ar": "لماذا المنطق الثنائي؟",
            "title_en": "Binary Logic & Digital Systems — slides 4–5",
            "blocks": [
                ("p", "تبدأ المحاضرة بسؤال بسيط: كيف نبني دوائر تعمل بالقيمتين 0 و1 فقط؟ الإجابة أن القيمتين يسهل تمثيلهما <b>كهربائياً</b> بجهد عالٍ ومنخفض، ويمكن للدائرة أن <b>تتحمل الضوضاء</b> <span class='en'>(noise)</span> لأنها لا تحتاج قياس قيمة دقيقة بل فقط تحديد «أعلى أم أدنى». كما أن إرسال البتات سهل، وبناء الدوائر الثنائية بسيط. بعد ذلك نتعلم جداول الصدق والرموز والموجات، ثم قوانين الجبر البولياني لتقليل الدوائر وتحويلها."),
                ("cols", [
                    [("note", "sky", "<b>مسألة التحليل <span class='en'>(analysis)</span>:</b> في ضوء الدائرة والمدخلات، حدد المخرجات الثنائية <b>لكل تركيبة</b> من تركيبات المدخلات.", "Analysis")],
                    [("note", "green", "<b>مسألة التصميم <span class='en'>(design)</span>:</b> انطلق من المهمة وابنِ دائرة تنفّذها. توجد طرق كثيرة، ونختار «الأفضل» حسب معيار <span class='en'>(size, power, performance)</span>.", "Design")]
                ], "1fr 1fr"),
                ("svg", """<svg viewBox="0 0 660 146" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="19" fill="#0B2545" font-size="10.5" font-weight="700">Two electrical levels; noise stays inside the tolerated bands</text>
<line x1="46" y1="104" x2="624" y2="104" stroke="#94A3B8" stroke-width="1.4"/>
<line x1="46" y1="104" x2="46" y2="48" stroke="#94A3B8" stroke-width="1.4"/>
<rect x="60" y="56" width="300" height="22" rx="3" fill="#FEF2F2" stroke="#DC2626"/>
<text x="210" y="72" fill="#991B1B" font-size="9.5" font-weight="700" text-anchor="middle">LOW  =  logic 0</text>
<rect x="360" y="28" width="250" height="22" rx="3" fill="#E8F8EE" stroke="#19A93E"/>
<text x="485" y="44" fill="#14532D" font-size="9.5" font-weight="700" text-anchor="middle">HIGH =  logic 1</text>
<path d="M62,88 L120,88 L120,62 L188,62 L188,90 L250,90 L250,42 L340,42 L340,86 L410,86 L410,38 L500,38 L500,80 L600,80" fill="none" stroke="#1D4E89" stroke-width="2"/>
<text x="210" y="124" fill="#475569" font-size="9" text-anchor="middle">small voltage variations do not change the interpreted bit</text>
<text x="330" y="140" fill="#138530" font-size="9.5" font-weight="700" text-anchor="middle">0 and 1 are ranges, not exact voltages.</text>
</svg>""", "المستويان الكهربائيان والضوضاء المسموحة"),
                ("table", {"head": ["المسألة", "المعطى", "المطلوب"], "rows": [
                    ["<span class='en'>Analysis</span>", "دائرة + تركيبات المدخلات", "مخرجات ثنائية لكل تركيبة"],
                    ["<span class='en'>Design</span>", "وصف المهمة", "دائرة تحقق المهمة"],
                    ["<span class='en'>Best circuit</span>", "عدة حلول ممكنة", "أصغر حجماً / أقل قدرة / أسرع"],
                ], "cls": "compact", "widths": ["26%", "38%", "36%"]}),
                ("example", {"title": "مثال امتحاني — من الجهد إلى البت", "en": "voltage → logic value", "steps": [
                    "في دائرة تعمل بـ <span class='mono'>5V</span>، نقرأ الجهد <span class='mono'>4.7V</span> مستوىً عالياً ⇒ <span class='mono'>1</span>.",
                    "ونقرأ الجهد <span class='mono'>0.2V</span> مستوىً منخفضاً ⇒ <span class='mono'>0</span>.",
                    "ضوضاء بمقدار <span class='mono'>±0.3V</span> لا تغيّر التفسير لأنها لا تعبر حدّ التمييز بين المستويين.",
                ], "answer": "المعالج لا يستقبل سوى بت واحد: <span class='mono'>1</span> أو <span class='mono'>0</span>"}),
                ("note", "amber", "<b>ملخص الأسباب الأربعة:</b> تمثيل سهل بقيمة كهربائية، تحمّل للضوضاء، إرسال بيانات بسيط، ودوائر ثنائية سهلة البناء. هذه الأسباب تجعل المنطق الثنائي أساس كل نظام رقمي.", "Why binary"),
                ("drill", {"title": "تدريب سريع — Binary Logic", "items": [
                    ("القيمة المنطقية العالية تعني؟", "<span class='mono'>1</span>"),
                    ("مسألة إيجاد مخارج دائرة تُسمى؟", "<span class='en'>analysis</span>"),
                    ("ومسألة بناء دائرة من مهمة؟", "<span class='en'>design</span>"),
                    ("ما معيار «الأفضل»؟", "الحجم، القدرة، الأداء")]}),
            ],
            "traps": [
                "اعتبار الجهد العالي قيمة واحدة بالضبط؛ الصحيح أنه نطاق <span class='en'>(range)</span>.",
                "خلط مسألة التحليل <span class='en'>(analysis)</span> بمسألة التصميم <span class='en'>(design)</span>.",
            ],
            "memory": [
                "ثنائي = سهل كهربائياً، محتمل للضوضاء، سهل الإرسال والبناء.",
                "تحليل ⇒ من الدائرة إلى المخارج؛ تصميم ⇒ من المهمة إلى الدائرة.",
            ],
        },
        {
            "title_ar": "العاكس Inverter ودواله",
            "title_en": "The Inverter — slide 6",
            "blocks": [
                ("p", "<b>العاكس</b> <span class='en'>(inverter)</span> أبسط دائرة منطقية: إذا كان المدخل <span class='mono'>0</span> فالمخرج <span class='mono'>1</span>، وإذا كان المدخل <span class='mono'>1</span> فالمخرج <span class='mono'>0</span>. رمزه مثلث صغير مع دائرة صغيرة <span class='en'>(bubble)</span> عند المخرج، ودالته <span class='mono'>Y = A′</span>. <b>جدول الصدق</b> <span class='en'>(truth table)</span> يحدد المخرج <b>لكل</b> تركيبة ممكنة من المدخلات، وهو بذلك يصف الدائرة وصفاً كاملاً."),
                ("svg", """<svg viewBox="0 0 660 152" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Inverter symbol, truth table and output waveform</text>
<text x="54" y="76" fill="#0B2545" font-size="13">A</text>
<line x1="72" y1="72" x2="132" y2="72" stroke="#0B2545" stroke-width="1.6"/>
<polygon points="132,48 132,96 184,72" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.6"/>
<circle cx="192" cy="72" r="8" fill="#fff" stroke="#1D4E89" stroke-width="1.6"/>
<line x1="200" y1="72" x2="240" y2="72" stroke="#0B2545" stroke-width="1.6"/>
<text x="248" y="77" fill="#14532D" font-size="13">Y=A′</text>
<text x="164" y="116" fill="#475569" font-size="9" font-family="Inter" text-anchor="middle">bubble = inversion</text>
<table x="340" y="38"><tr><td>A</td><td>Y</td></tr><tr><td>0</td><td>1</td></tr><tr><td>1</td><td>0</td></tr></table>
<g font-family="Inter" font-size="9" fill="#475569" text-anchor="middle"><text x="410" y="122">truth table</text></g>
<path d="M480,66 L520,66 L520,42 L560,42 L560,66 L600,66" fill="none" stroke="#1D4E89" stroke-width="2"/>
<path d="M480,104 L520,104 L520,80 L560,80 L560,104 L600,104" fill="none" stroke="#19A93E" stroke-width="2"/>
<text x="474" y="60" fill="#1D4E89" font-size="9">A</text><text x="474" y="98" fill="#138530" font-size="9">Y</text>
<text x="330" y="140" fill="#475569" font-size="9" text-anchor="middle" font-family="Inter">The waveform of Y is the exact mirror image of the waveform of A.</text>
</svg>""", "رمز العاكس وجدول صدقه وموجته"),
                ("table", {"head": ["A", "Y = A′", "القراءة"], "rows": [
                    ["<span class='mono'>0</span>", "<span class='mono'>1</span>", "الصفر يُعكس إلى واحد"],
                    ["<span class='mono'>1</span>", "<span class='mono'>0</span>", "الواحد يُعكس إلى صفر"],
                ], "cls": "compact", "widths": ["25%", "30%", "45%"]}),
                ("example", {"title": "مثال — موجة مدخل متناوبة", "en": "waveform → truth table", "steps": [
                    "الموجة تعطي <span class='mono'>A = 0, 1, 0, 1</span> في أربع فترات متتالية.",
                    "نطبّق العكس في كل فترة: <span class='mono'>Y = 1, 0, 1, 0</span>.",
                    "نكتب الصفين في جدول: <span class='mono'>A: 0 1</span> مقابل <span class='mono'>Y: 1 0</span>.",
                ], "answer": "<span class='mono'>Y = A′</span> — كل قيمة معاكسة لقيمة المدخل"}),
                ("note", "sky", "<b>طريقة القراءة:</b> الدائرة الصغيرة على رمز العاكس تعني «اعكس القيمة». إذا كُتب <span class='mono'>Y=A′</span> فاقرأها «واي يساوي لا إيه».", "Reading the symbol"),
                ("example", {"title": "مثال إضافي — عاكسان متتاليان", "en": "double inversion", "steps": [
                    "المدخل <span class='mono'>A=1</span> يدخل العاكس الأول فيعطي <span class='mono'>Y₁=0</span>.",
                    "القيمة <span class='mono'>0</span> تدخل العاكس الثاني فتعطي <span class='mono'>Y₂=1</span>.",
                    "الناتج يعيد المدخل الأصلي، وهذا هو التجديد <span class='en'>(involution)</span> على مستوى الدوائر.",
                ], "answer": "<span class='mono'>(A′)′ = A</span> — عاكسان يلغي أحدهما الآخر"}),
                ("note", "green", "<b>تطبيقات العاكس:</b><ul class='clean'><li>توليد المكمّل <span class='mono'>A′</span> من المتغير.</li><li>بناء بوابتَي <span class='en'>NAND</span> و<span class='en'>NOR</span> بدمج العكس مع AND أو OR.</li><li>تصحيح المستوى المنطقي عند نهايات الأسلاك الطويلة.</li></ul>", "Applications"),
                ("drill", {"title": "تدريب سريع — Inverter", "items": [
                    ("مدخل <span class='mono'>0</span> يعطي مخرج؟", "<span class='mono'>1</span>"),
                    ("دالة العاكس", "<span class='mono'>Y = A′</span>"),
                    ("ماذا تعني الدائرة الصغيرة؟", "عكس القيمة <span class='en'>(inversion)</span>"),
                    ("كم صفاً في جدول صدق مدخل واحد؟", "<span class='mono'>2</span>")]}),
            ],
            "traps": [
                "نسيان الدائرة الصغيرة في رمز العاكس فتُقرأ الدالة كأنها <span class='mono'>Y=A</span>.",
                "ظن أن جدول الصدق يعطي حالة واحدة فقط؛ يعطي كل التركيبات.",
            ],
            "memory": [
                "<span class='mono'>Y=A′</span> : <span class='mono'>0→1</span> و<span class='mono'>1→0</span>.",
                "جدول الصدق = وصف كامل لكل تركيبات المدخلات.",
            ],
        },
        {
            "title_ar": "بوابة AND",
            "title_en": "The AND Gate — slide 7",
            "blocks": [
                ("p", "بوابة <b>AND</b> تعطي <span class='mono'>1</span> <b>فقط</b> عندما تكون كل مدخلاتها <span class='mono'>1</span>، وتعطي <span class='mono'>0</span> في باقي الحالات. دالتها <span class='mono'>Y = A·B</span> ورمزها يشبه حرف D. تعمل كعملية الضرب المنطقي: وجود صفر في أي مدخل يُسقط الناتج إلى <span class='mono'>0</span>."),
                ("svg", """<svg viewBox="0 0 660 146" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700">AND gate symbol and its four-row truth table</text>
<text x="42" y="62" fill="#0B2545" font-size="12">A</text><text x="42" y="98" fill="#0B2545" font-size="12">B</text>
<line x1="60" y1="58" x2="140" y2="58" stroke="#0B2545" stroke-width="1.6"/>
<line x1="60" y1="94" x2="140" y2="94" stroke="#0B2545" stroke-width="1.6"/>
<path d="M140,42 L140,110 Q210,110 210,76 Q210,42 140,42 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.8"/>
<line x1="210" y1="76" x2="264" y2="76" stroke="#0B2545" stroke-width="1.6"/>
<text x="272" y="82" fill="#14532D" font-size="13" font-family="JetBrains Mono">Y=A·B</text>
<rect x="352" y="36" width="272" height="88" rx="5" fill="#fff" stroke="#94A3B8"/>
<g font-family="JetBrains Mono" font-size="11" fill="#0B2545" text-anchor="middle">
<text x="420" y="56">A</text><text x="490" y="56">B</text><text x="570" y="56">Y</text>
<text x="420" y="78">0</text><text x="490" y="78">0</text><text x="570" y="78">0</text>
<text x="420" y="98">0</text><text x="490" y="98">1</text><text x="570" y="98">0</text>
<text x="420" y="116">1</text><text x="490" y="116">1</text><text x="570" y="116">1</text>
</g>
<text x="488" y="140" fill="#475569" font-size="9" text-anchor="middle">Only the last row gives Y = 1.</text>
</svg>""", "رمز بوابة AND وجدول صدقها"),
                ("table", {"head": ["A", "B", "Y = A·B"], "rows": [
                    ["<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>"],
                ], "cls": "compact", "widths": ["30%", "30%", "40%"]}),
                ("example", {"title": "مثال إضافي — AND ثلاثي المدخلات", "en": "A·B·C", "steps": [
                    "نضيف مدخلاً ثالثاً <span class='mono'>C</span> فتصبح الدالة <span class='mono'>Y=A·B·C</span>.",
                    "عدد تركيبات المدخلات <span class='mono'>2³=8</span>.",
                    "المخرج <span class='mono'>1</span> في التركيبة <span class='mono'>111</span> فقط، و<span class='mono'>0</span> في السبع الباقية.",
                ], "answer": "<span class='mono'>A·B·C = 1</span> فقط عند <span class='mono'>A=B=C=1</span>"}),
                ("note", "amber", "<b>قاعدة الصفر:</b> في AND يكفي صفر واحد ليصبح الناتج صفراً. لذلك تُسمى العملية «ضرباً منطقياً» ويرمز لها أحياناً بعلامة <span class='mono'>·</span> أو بلا علامة إطلاقاً.", "Zero rule"),
                ("example", {"title": "مثال إضافي — AND ثلاثي بمدخلات مختلطة", "en": "A·B·C", "steps": [
                    "الحالة الأولى: <span class='mono'>A=1, B=1, C=0</span> ⇒ <span class='mono'>1·1·0=0</span>.",
                    "الحالة الثانية: <span class='mono'>A=1, B=1, C=1</span> ⇒ <span class='mono'>1·1·1=1</span>.",
                    "الخلاصة: أحد الصفوف السبعة يعطي صفراً، والصف <span class='mono'>111</span> وحده يعطي واحداً.",
                ], "answer": "<span class='mono'>A·B·C=1</span> فقط في التركيبة <span class='mono'>111</span>"}),
                ("drill", {"title": "تدريب سريع — AND", "items": [
                    ("<span class='mono'>1·0</span> = ؟", "<span class='mono'>0</span>"),
                    ("متى يكون ناتج AND واحداً؟", "كل المدخلات <span class='mono'>1</span>"),
                    ("عدد صفوف جدول مدخلين", "<span class='mono'>4</span>"),
                    ("دالة AND ثلاثية", "<span class='mono'>A·B·C</span>")]}),
            ],
            "traps": [
                "ظن أن ناتج AND يكون 1 إذا كان أي مدخل 1؛ هذا سلوك بوابة OR.",
                "نسيان الصف <span class='mono'>0 0</span> في جدول الصدق.",
            ],
            "memory": [
                "<span class='mono'>Y=A·B</span> : الواحد فقط عند <span class='mono'>11</span>.",
                "AND = ضرب منطقي؛ الصفر يسيطر.",
            ],
        },
        {
            "title_ar": "بوابة OR والبوابات ثلاثية المدخلات",
            "title_en": "OR Gate & Three-Input Gates — slides 8, 10",
            "blocks": [
                ("p", "بوابة <b>OR</b> تعطي <span class='mono'>1</span> إذا كان <b>أي</b> من مدخلاتها <span class='mono'>1</span>، ولا تعطي <span class='mono'>0</span> إلا إذا كانت كل المدخلات <span class='mono'>0</span>. دالتها <span class='mono'>Y=A+B</span> وهي «الجمع المنطقي». أما البوابات <b>ثلاثية المدخلات</b> <span class='en'>(three-input gates)</span> فتقبل ثلاثة مدخلات؛ عدد تركيباتها <span class='mono'>2³=8</span>، وتُكتب دالتها <span class='mono'>A·B·C</span> أو <span class='mono'>A+B+C</span>."),
                ("svg", """<svg viewBox="0 0 660 150" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700">OR symbol (curved input, pointed output) and three-input gates</text>
<text x="38" y="62" fill="#0B2545" font-size="12">A</text><text x="38" y="98" fill="#0B2545" font-size="12">B</text>
<line x1="56" y1="58" x2="132" y2="58" stroke="#0B2545" stroke-width="1.6"/>
<line x1="56" y1="94" x2="132" y2="94" stroke="#0B2545" stroke-width="1.6"/>
<path d="M132,42 Q176,60 132,76 Q176,92 132,110 Q206,110 224,76 Q206,42 132,42 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.8"/>
<line x1="224" y1="76" x2="270" y2="76" stroke="#0B2545" stroke-width="1.6"/>
<text x="278" y="82" fill="#14532D" font-size="13" font-family="JetBrains Mono">Y=A+B</text>
<text x="356" y="44" fill="#0B2545" font-size="10" font-weight="700" text-anchor="middle">3-input AND</text>
<path d="M356,58 L356,126 Q420,126 420,92 Q420,58 356,58 Z" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.6"/>
<text x="388" y="96" fill="#14532D" font-size="11" font-family="JetBrains Mono" text-anchor="middle">ABC</text>
<text x="520" y="44" fill="#0B2545" font-size="10" font-weight="700" text-anchor="middle">3-input OR</text>
<path d="M520,58 Q556,68 520,80 Q556,92 520,104 Q568,104 582,81 Q568,58 520,58 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.6"/>
<text x="550" y="94" fill="#0B2545" font-size="11" font-family="JetBrains Mono" text-anchor="middle">A+B+C</text>
<text x="330" y="142" fill="#475569" font-size="9" text-anchor="middle">Three inputs give eight input combinations in the truth table.</text>
</svg>""", "رمز OR ورموز البوابات ثلاثية المدخلات"),
                ("table", {"head": ["البوابة", "الدالة", "عدد التركيبات", "متى المخرج 1؟"], "rows": [
                    ["<span class='en'>AND</span> (2)", "<span class='mono'>A·B</span>", "<span class='mono'>4</span>", "<span class='mono'>11</span> فقط"],
                    ["<span class='en'>OR</span> (2)", "<span class='mono'>A+B</span>", "<span class='mono'>4</span>", "أي تركيبة عدا <span class='mono'>00</span>"],
                    ["<span class='en'>AND</span> (3)", "<span class='mono'>A·B·C</span>", "<span class='mono'>8</span>", "<span class='mono'>111</span> فقط"],
                    ["<span class='en'>OR</span> (3)", "<span class='mono'>A+B+C</span>", "<span class='mono'>8</span>", "أي تركيبة عدا <span class='mono'>000</span>"],
                ], "cls": "compact", "widths": ["26%", "26%", "20%", "28%"]}),
                ("example", {"title": "مثال امتحاني — ثلاثة مدخلات", "en": "three-input evaluation", "steps": [
                    "لتكن <span class='mono'>A=1, B=0, C=1</span>.",
                    "بوابة AND: <span class='mono'>1·0·1 = 0</span> لوجود صفر.",
                    "بوابة OR: <span class='mono'>1+0+1 = 1</span> لوجود واحد على الأقل.",
                ], "answer": "AND = <span class='mono'>0</span> · OR = <span class='mono'>1</span>"}),
                ("note", "green", "<b>قاعدة الواحد:</b> في OR يكفي واحد واحد ليصبح الناتج <span class='mono'>1</span>. لذلك تعمل كالجمع المنطقي، بينما يعمل AND كالضرب المنطقي.", "One rule"),
                ("example", {"title": "مثال إضافي — OR ثلاثي بمدخلات مختلطة", "en": "A+B+C", "steps": [
                    "الحالة الأولى: <span class='mono'>A=0, B=0, C=1</span> ⇒ <span class='mono'>0+0+1=1</span>.",
                    "الحالة الثانية: <span class='mono'>A=0, B=0, C=0</span> ⇒ <span class='mono'>0+0+0=0</span>.",
                    "الخلاصة: المخرج صفر في التركيبة <span class='mono'>000</span> فقط، وواحد في السبع الباقية.",
                ], "answer": "<span class='mono'>A+B+C=0</span> فقط في التركيبة <span class='mono'>000</span>"}),
                ("drill", {"title": "تدريب سريع — OR & 3-input", "items": [
                    ("<span class='mono'>1+0 = ؟</span>", "<span class='mono'>1</span>"),
                    ("متى ناتج OR صفر؟", "كل المدخلات <span class='mono'>0</span>"),
                    ("عدد تركيبات ثلاثة مدخلات", "<span class='mono'>8</span>"),
                    ("<span class='mono'>1·0·1 = ؟</span>", "<span class='mono'>0</span>")]}),
            ],
            "traps": [
                "تطبيق قاعدة AND على بوابة OR والعكس.",
                "اعتبار جدول البوابة ثلاثية المدخلات ذو أربعة صفوف فقط؛ الصحيح <span class='mono'>8</span>.",
            ],
            "memory": [
                "<span class='mono'>Y=A+B</span> : الصفر فقط عند <span class='mono'>00</span>.",
                "ثلاثة مدخلات ⇒ <span class='mono'>2³=8</span> تركيبة.",
            ],
        },
        {
            "title_ar": "الموجات الزمنية وجداول الصدق",
            "title_en": "Waveforms & Truth Tables — slide 9",
            "blocks": [
                ("p", "الموجات الزمنية <span class='en'>(waveforms)</span> طريقة ثالثة لتمثيل وظيفة الدائرة بجانب الرمز وجدول الصدق. كل قيمة إما <b>عالية</b> <span class='en'>(logic 1)</span> أو <b>منخفضة</b> <span class='en'>(logic 0)</span>. من الموجات يمكننا <b>بناء جدول الصدق</b> مباشرة: نقرأ قيمة كل مدخل في كل فترة زمنية ثم نحسب المخرج."),
                ("svg", """<svg viewBox="0 0 660 162" xmlns="http://www.w3.org/2000/svg" font-family="Inter,JetBrains Mono" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700">AND gate waveforms — read one column per time interval</text>
<g stroke="#CBD5E1" stroke-width="1"><line x1="120" y1="34" x2="120" y2="140"/><line x1="220" y1="34" x2="220" y2="140"/><line x1="320" y1="34" x2="320" y2="140"/><line x1="420" y1="34" x2="420" y2="140"/><line x1="520" y1="34" x2="520" y2="140"/></g>
<text x="40" y="62" fill="#1D4E89" font-size="11" font-weight="700">A</text>
<path d="M120,54 L220,54 L220,80 L320,80 L320,54 L420,54 L420,80 L520,80" fill="none" stroke="#1D4E89" stroke-width="2.2"/>
<text x="40" y="104" fill="#B45309" font-size="11" font-weight="700">B</text>
<path d="M120,96 L220,96 L220,96 L320,96 L320,122 L420,122 L420,96 L520,96" fill="none" stroke="#B45309" stroke-width="2.2"/>
<text x="40" y="146" fill="#138530" font-size="11" font-weight="700">Y</text>
<path d="M120,138 L220,138 L220,138 L320,138 L320,138 L420,138 L420,138 L520,138" fill="none" stroke="#19A93E" stroke-width="2.2"/>
<path d="M320,112 L420,112 L420,138" fill="none" stroke="#19A93E" stroke-width="2.2" stroke-dasharray="4 3"/>
<g font-family="JetBrains Mono" font-size="9" fill="#475569" text-anchor="middle"><text x="170" y="30">t1</text><text x="270" y="30">t2</text><text x="370" y="30">t3</text><text x="470" y="30">t4</text></g>
<text x="580" y="66" fill="#0B2545" font-size="9" font-family="JetBrains Mono">A: 0 0 1 1</text>
<text x="580" y="92" fill="#0B2545" font-size="9" font-family="JetBrains Mono">B: 0 1 0 1</text>
<text x="580" y="150" fill="#138530" font-size="9" font-family="JetBrains Mono">Y: 0 0 0 1</text>
</svg>""", "استخراج جدول الصدق من الموجات"),
                ("table", {"head": ["الفترة", "A", "B", "Y = A·B"], "rows": [
                    ["<span class='mono'>t1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>t2</span>", "<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>t3</span>", "<span class='mono'>1</span>", "<span class='mono'>0</span>", "<span class='mono'>0</span>"],
                    ["<span class='mono'>t4</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>", "<span class='mono'>1</span>"],
                ], "cls": "compact", "widths": ["22%", "24%", "24%", "30%"]}),
                ("example", {"title": "مثال — تحويل الموجات إلى جدول", "en": "waveform → truth table", "steps": [
                    "قرأنا أربع فترات: <span class='mono'>(A,B) = 00, 01, 10, 11</span>.",
                    "حسبنا المخرج باستخدام بوابة AND: <span class='mono'>0, 0, 0, 1</span>.",
                    "كتبنا كل فترة صفاً في جدول الصدق، فحصلنا على جدول بوابة AND المعروف.",
                ], "answer": "الموجات تعطي جدول AND: المخرج <span class='mono'>1</span> في الفترة الرابعة فقط"}),
                ("note", "amber", "<b>تنبيه قراءة:</b> اقرأ القيم في منتصف كل فترة مستقرة، لا عند لحظة الانتقال <span class='en'>(edge)</span>؛ لأن القيمة قد تكون غير مؤكدة هناك.", "Reading tip"),
                ("example", {"title": "مثال إضافي — موجات بوابة OR", "en": "waveform → Y=A+B", "steps": [
                    "لدينا <span class='mono'>A=0,1,1,0</span> و<span class='mono'>B=0,0,1,1</span> في أربع فترات.",
                    "نحسب الجمع في كل فترة: <span class='mono'>0+0=0</span>، <span class='mono'>1+0=1</span>، <span class='mono'>1+1=1</span>، <span class='mono'>0+1=1</span>.",
                    "المخرج <span class='mono'>Y=0,1,1,1</span>؛ ويبقى صفراً في الفترة الأولى فقط.",
                ], "answer": "<span class='mono'>Y = 0,1,1,1</span>"}),
                ("note", "sky", "<b>تطبيق امتحاني:</b> إذا بلغ عدد المدخلات ثلاثة، فاقرأ ثماني فترات من الموجات واكتب ثمانية صفوف في جدول الصدق؛ ترتيب الصفوف <span class='mono'>000,001,…,111</span>.", "Three-input case"),
                ("drill", {"title": "تدريب سريع — Waveforms", "items": [
                    ("المستوى العالي يعني؟", "<span class='mono'>1</span>"),
                    ("عدد صفوف جدول مدخلين", "<span class='mono'>4</span>"),
                    ("في الفترة <span class='mono'>A=1,B=0</span> ناتج AND", "<span class='mono'>0</span>"),
                    ("أين نقرأ الموجة؟", "في وسط الفترة المستقرة")]}),
            ],
            "traps": [
                "قراءة الموجة عند حافة الانتقال بدل المنتصف.",
                "اعتبار الموجة تعطي صفاً واحداً فقط؛ تعطي صفاً لكل فترة.",
            ],
            "memory": [
                "موجة عالية = <span class='mono'>1</span>، منخفضة = <span class='mono'>0</span>.",
                "من الموجات نبني جدول الصدق عموداً بعمود.",
            ],
        },
        {
            "title_ar": "أولوية العمليات وعناصر الهوية",
            "title_en": "Order of Precedence & Identity Elements — slides 12–13",
            "blocks": [
                ("p", "كيف نقرأ <span class='mono'>A·B+C</span>؟ هل هو <span class='mono'>(A·B)+C</span> أم <span class='mono'>A·(B+C)</span>؟ قاعدة الجبر البولياني أن <b>AND قبل OR</b>، لذلك المعنى هو <span class='mono'>(A·B)+C</span>، وللحصول على المعنى الآخر <b>لا بد من الأقواس</b>. أما الجبر البولياني نفسه فهو نظام جبري مغلق <span class='en'>(closed algebraic system)</span> على مجموعة <span class='mono'>K</span> من عنصرين أو أكثر مع العمليتين <span class='mono'>·</span> و<span class='mono'>+</span>، وهو أداة لتحديد الدوال وتقليلها."),
                ("formula", "A·B + C = (A·B) + C &nbsp;≠&nbsp; A·(B+C) &nbsp;·&nbsp; AND before OR"),
                ("svg", """<svg viewBox="0 0 660 132" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700">Parsing A·B+C: the AND node is deeper, so it is computed first</text>
<rect x="258" y="34" width="124" height="30" rx="5" fill="#E8F8EE" stroke="#19A93E"/>
<text x="320" y="54" fill="#14532D" font-size="13" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">+</text>
<rect x="128" y="82" width="114" height="28" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="185" y="101" fill="#0B2545" font-size="12" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">·</text>
<rect x="392" y="82" width="88" height="28" rx="5" fill="#FFFBEB" stroke="#B45309"/>
<text x="436" y="101" fill="#B45309" font-size="12" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">C</text>
<rect x="52" y="112" width="70" height="22" rx="4" fill="#fff" stroke="#94A3B8"/><text x="87" y="128" fill="#0B2545" font-size="11" font-family="JetBrains Mono" text-anchor="middle">A</text>
<rect x="152" y="112" width="70" height="22" rx="4" fill="#fff" stroke="#94A3B8"/><text x="187" y="128" fill="#0B2545" font-size="11" font-family="JetBrains Mono" text-anchor="middle">B</text>
<g stroke="#475569" stroke-width="1.3" fill="none"><line x1="262" y1="64" x2="190" y2="82"/><line x1="322" y1="64" x2="436" y2="82"/><line x1="160" y1="110" x2="87" y2="112"/><line x1="210" y1="110" x2="187" y2="112"/></g>
<text x="530" y="62" fill="#138530" font-size="9.5" font-weight="700">compute · first</text>
<text x="530" y="84" fill="#B45309" font-size="9.5" font-weight="700">then +</text>
</svg>""", "شجرة التحليل: AND أعمق فيُحسب أولاً"),
                ("table", {"head": ["القانون", "الصيغة", "اسم العنصر"], "rows": [
                    ["هوية الجمع", "<span class='mono'>a + 0 = a</span>", "<span class='mono'>0</span> هو عنصر الهوية لـ <span class='mono'>+</span>"],
                    ["هوية الضرب", "<span class='mono'>a · 1 = a</span>", "<span class='mono'>1</span> هو عنصر الهوية لـ <span class='mono'>·</span>"],
                    ["المكمّل", "<span class='mono'>a+a′=1 , a·a′=0</span>", "لكل <span class='mono'>a</span> مكمّل وحيد"],
                ], "cls": "compact", "widths": ["26%", "38%", "36%"]}),
                ("example", {"title": "مثال امتحاني — فرق الأقواس", "en": "parentheses matter", "steps": [
                    "خذ <span class='mono'>A=0, B=1, C=1</span>.",
                    "بالأولوية الصحيحة: <span class='mono'>(A·B)+C = (0·1)+1 = 0+1 = 1</span>.",
                    "بالأقواس الأخرى: <span class='mono'>A·(B+C) = 0·(1+1) = 0·1 = 0</span>.",
                ], "answer": "نتيجتان مختلفتان ⇒ الأقواس غيّرت معنى التعبير", "warn": "لو حذفت الأقواس لقرأ المصحح <span class='mono'>(A·B)+C</span> دائماً."}),
                ("note", "sky", "<b>الهدف من الجبر:</b> تمكّن القوانين من <b>تقليل</b> <span class='en'>(minimizing)</span> الدالة إلى أقل عدد من البوابات، و<b>تحويل</b> <span class='en'>(transforming)</span> صيغة إلى صيغة أخرى مكافئة دون تغيير وظيفتها.", "Purpose"),
                ("drill", {"title": "تدريب سريع — Precedence", "items": [
                    ("أي عملية أولاً في <span class='mono'>A·B+C</span>؟", "<span class='mono'>AND</span>"),
                    ("هوية الجمع", "<span class='mono'>a+0=a</span>"),
                    ("هوية الضرب", "<span class='mono'>a·1=a</span>"),
                    ("كيف نجعل OR أولاً؟", "بالأقواس <span class='mono'>A·(B+C)</span>")]}),
            ],
            "traps": [
                "قراءة <span class='mono'>A·B+C</span> على أنها <span class='mono'>A·(B+C)</span>.",
                "اعتبار <span class='mono'>0</span> هو هوية عملية الضرب و<span class='mono'>1</span> هوية الجمع.",
            ],
            "memory": [
                "AND قبل OR؛ الأقواس تلغي الأولوية.",
                "<span class='mono'>a+0=a</span> و<span class='mono'>a·1=a</span>.",
            ],
        },
        {
            "title_ar": "التبادلية والتجميعية والتوزيعية والمكمّل",
            "title_en": "Commutative, Associative & Distributive Laws — slides 14–15",
            "blocks": [
                ("p", "لهاتي العمليتين خصائص أساسية: <b>التبادلية</b> <span class='en'>(commutativity)</span> تعني أن ترتيب المعاملين لا يؤثر في النتيجة، و<b>التجميعية</b> <span class='en'>(associativity)</span> تعني أن تجميع ثلاثة معاملات لا يؤثر فيها، و<b>التوزيعية</b> <span class='en'>(distributivity)</span> تربط العمليتين ببعضهما. كما يوجد لكل عنصر <span class='mono'>a</span> <b>مكمّل وحيد</b> <span class='mono'>a′</span> يحقق <span class='mono'>a+a′=1</span> و<span class='mono'>a·a′=0</span>. وكثيراً ما <b>يُحذف رمز AND</b> بين معاملين متجاورين."),
                ("table", {"head": ["الخاصية", "صيغة OR", "صيغة AND"], "rows": [
                    ["<span class='en'>Commutative</span>", "<span class='mono'>a+b=b+a</span>", "<span class='mono'>a·b=b·a</span>"],
                    ["<span class='en'>Associative</span>", "<span class='mono'>a+(b+c)=(a+b)+c</span>", "<span class='mono'>a·(b·c)=(a·b)·c</span>"],
                    ["<span class='en'>Distributive</span>", "<span class='mono'>a+(b·c)=(a+b)·(a+c)</span>", "<span class='mono'>a·(b+c)=a·b+a·c</span>"],
                    ["<span class='en'>Complement</span>", "<span class='mono'>a+a′=1</span>", "<span class='mono'>a·a′=0</span>"],
                ], "cls": "compact", "widths": ["26%", "38%", "36%"]}),
                ("example", {"title": "مثال امتحاني — التوزيعية", "en": "a + bc = (a+b)(a+c)", "steps": [
                    "نوسّع الطرف الأيمن: <span class='mono'>(a+b)(a+c) = a·a + a·c + a·b + b·c</span>.",
                    "بما أن <span class='mono'>a·a=a</span> و<span class='mono'>a+a·b+a·c=a</span> بالامتصاص، يتبقى <span class='mono'>a + bc</span>.",
                    "إذن الصيغتان متكافئتان، وهذا هو شكل التوزيعية المستخدم في السلايد.",
                ], "answer": "<span class='mono'>a + bc = (a+b)(a+c)</span>"}),
                ("svg", """<svg viewBox="0 0 660 138" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Two distributive forms linked by the swap of + and ·</text>
<rect x="34" y="42" width="248" height="44" rx="6" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="158" y="69" fill="#0B2545" font-size="12" font-weight="700" text-anchor="middle">a·(b+c) = a·b + a·c</text>
<rect x="378" y="42" width="248" height="44" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="502" y="69" fill="#14532D" font-size="12" font-weight="700" text-anchor="middle">a+(b·c) = (a+b)·(a+c)</text>
<line x1="286" y1="66" x2="372" y2="66" stroke="#B45309" stroke-width="1.8"/>
<text x="329" y="56" fill="#B45309" font-size="9" font-family="Inter" text-anchor="middle">swap + / ·</text>
<text x="330" y="114" fill="#475569" font-size="9.5" font-family="Inter" text-anchor="middle">Commutativity and associativity allow reordering; distributivity changes the structure.</text>
<text x="330" y="132" fill="#6D28D9" font-size="9.5" font-weight="700" font-family="Inter" text-anchor="middle">a·b may be written simply as ab.</text>
</svg>""", "خريطة القوانين الأساسية"),
                ("note", "green", "<b>حذف رمز AND:</b> عند تجاور متغيرين مثل <span class='mono'>ab</span> فالمقصود <span class='mono'>a·b</span>. لكن لا يحذف رمز OR أبداً؛ <span class='mono'>a+b</span> تبقى كما هي.", "Omitted operator"),
                ("example", {"title": "مثال امتحاني — تحقق بالتعويض", "en": "a+bc = (a+b)(a+c)", "steps": [
                    "خذ <span class='mono'>a=0, b=1, c=1</span>.",
                    "الطرف الأيسر: <span class='mono'>a+bc = 0+1·1 = 1</span>.",
                    "الطرف الأيمن: <span class='mono'>(a+b)(a+c) = (0+1)(0+1) = 1·1 = 1</span> — تساويا ✓.",
                ], "answer": "التوزيعية صحيحة: <span class='mono'>a+bc=(a+b)(a+c)</span>"}),
                ("drill", {"title": "تدريب سريع — Laws", "items": [
                    ("<span class='mono'>a+b</span> = ؟", "<span class='mono'>b+a</span>"),
                    ("<span class='mono'>a+(b+c)</span> = ؟", "<span class='mono'>(a+b)+c</span>"),
                    ("<span class='mono'>a·(b+c)</span> = ؟", "<span class='mono'>ab+ac</span>"),
                    ("مكمّل <span class='mono'>a</span> يحقق؟", "<span class='mono'>a+a′=1</span>")]}),
            ],
            "traps": [
                "تطبيق التوزيعية بشكل خاطئ: <span class='mono'>a+bc ≠ (a+b)+c</span>.",
                "حذف رمز OR بظن أنه مسموح كحذف رمز AND.",
            ],
            "memory": [
                "تبادلية + تجميعية = إعادة ترتيب بلا تغيير نتيجة.",
                "توزيعية: <span class='mono'>a+bc=(a+b)(a+c)</span>.",
            ],
        },
        {
            "title_ar": "الثنائية والتجديد",
            "title_en": "Duality & Involution — slides 16–17",
            "blocks": [
                ("p", "مبدأ <b>الثنائية</b> <span class='en'>(duality)</span> ينص على أن أي تعبير صحيح في الجبر البولياني فإن <b>ثنائيته</b> صحيحة أيضاً. نحصل عليه بتبديل كل <span class='mono'>+</span> بـ <span class='mono'>·</span> والعكس، وتبديل <span class='mono'>0</span> بـ <span class='mono'>1</span> والعكس، <b>مع الإبقاء على مواضع الأقواس</b>. أما <b>التجديد</b> <span class='en'>(involution)</span> فينص على أن مكمل المكمل يعيد العنصر نفسه: <span class='mono'>a″=a</span>."),
                ("example", {"title": "سلايد 15 — ثنائية قانون التوزيعية", "en": "forming the dual", "steps": [
                    "ابدأ من <span class='mono'>a + (bc) = (a+b)(a+c)</span>.",
                    "بدّل <span class='mono'>+</span> بـ <span class='mono'>·</span> و<span class='mono'>·</span> بـ <span class='mono'>+</span> مع ترك الأقواس في مواضعها.",
                    "الناتج <span class='mono'>a(b+c) = ab + ac</span> — وهو صحيح أيضاً.",
                ], "answer": "ثنائية <span class='mono'>a+(bc)=(a+b)(a+c)</span> هي <span class='mono'>a(b+c)=ab+ac</span>", "warn": "لا تغيّر موضع الأقواس أثناء التبديل."}),
                ("formula", "a″ = a &nbsp;·&nbsp; a+a′ = 1 &nbsp;·&nbsp; a·a′ = 0"),
                ("svg", """<svg viewBox="0 0 660 140" xmlns="http://www.w3.org/2000/svg" font-family="JetBrains Mono,monospace" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700" font-family="Inter">Duality swaps operators and constants; places of parentheses stay fixed</text>
<circle cx="330" cy="78" r="40" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.5"/>
<text x="330" y="72" fill="#0B2545" font-size="15" font-weight="700" text-anchor="middle">a+(bc)</text>
<text x="330" y="92" fill="#1D4E89" font-size="8.5" text-anchor="middle" font-family="Inter">original</text>
<circle cx="150" cy="78" r="36" fill="#E8F8EE" stroke="#19A93E" stroke-width="1.5"/>
<text x="150" y="74" fill="#14532D" font-size="12" font-weight="700" text-anchor="middle">a(b+c)</text>
<text x="150" y="92" fill="#138530" font-size="8" text-anchor="middle" font-family="Inter">dual</text>
<circle cx="510" cy="78" r="36" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.5"/>
<text x="510" y="74" fill="#5B21B6" font-size="12" font-weight="700" text-anchor="middle">a′(b′+c′)</text>
<text x="510" y="92" fill="#6D28D9" font-size="8" text-anchor="middle" font-family="Inter">complement</text>
<line x1="290" y1="66" x2="188" y2="66" stroke="#19A93E" stroke-width="1.6"/>
<line x1="370" y1="66" x2="472" y2="66" stroke="#6D28D9" stroke-width="1.6"/>
<text x="238" y="56" fill="#138530" font-size="8.5" font-family="Inter" text-anchor="middle">+ ↔ ·</text>
<text x="422" y="56" fill="#6D28D9" font-size="8.5" font-family="Inter" text-anchor="middle">vars → complements</text>
<text x="330" y="136" fill="#475569" font-size="9" font-family="Inter" text-anchor="middle">Involution: complementing twice returns the original value: a″ = a.</text>
</svg>""", "الفرق بين الثنائية والمكمّل"),
                ("note", "violet", "<b>برهان التجديد:</b> <span class='mono'>a′</span> هو مكمّل <span class='mono'>a</span> لأن <span class='mono'>a+a′=1</span> و<span class='mono'>a·a′=0</span>. وبالمثل <span class='mono'>a</span> هو مكمّل <span class='mono'>a′</span>. وبما أن المكمّل <b>وحيد</b>، فلا بد أن يكون <span class='mono'>a″=a</span>.", "Involution proof"),
                ("table", {"head": ["التعبير", "الثنائيته", "مكمّله"], "rows": [
                    ["<span class='mono'>a+0=a</span>", "<span class='mono'>a·1=a</span>", "<span class='mono'>a′·1=a′</span>"],
                    ["<span class='mono'>a·1=a</span>", "<span class='mono'>a+0=a</span>", "<span class='mono'>a′+0=a′</span>"],
                    ["<span class='mono'>a+bc</span>", "<span class='mono'>a·(b+c)</span>", "<span class='mono'>a′(b′+c′)</span>"],
                ], "cls": "compact", "widths": ["32%", "34%", "34%"]}),
                ("example", {"title": "مثال إضافي — ثنائية قانون الامتصاص", "en": "dual of a+ab=a", "steps": [
                    "ابدأ من الصيغة الصحيحة <span class='mono'>a+ab=a</span>.",
                    "بدّل <span class='mono'>+</span> بـ <span class='mono'>·</span> و<span class='mono'>·</span> بـ <span class='mono'>+</span> دون تحريك الأقواس.",
                    "الناتج <span class='mono'>a(a+b)=a</span>، وهو القانون الآخر للامتصاص.",
                ], "answer": "ثنائية <span class='mono'>a+ab=a</span> هي <span class='mono'>a(a+b)=a</span>"}),
                ("drill", {"title": "تدريب سريع — Duality", "items": [
                    ("ثنائية <span class='mono'>a+0=a</span>", "<span class='mono'>a·1=a</span>"),
                    ("ماذا يتبدل في الثنائية؟", "<span class='mono'>+ ↔ ·</span> و<span class='mono'>0 ↔ 1</span>"),
                    ("هل تتغير الأقواس؟", "لا — مواضعها ثابتة"),
                    ("<span class='mono'>a″</span> = ؟", "<span class='mono'>a</span>")]}),
            ],
            "traps": [
                "تغيير مواضع الأقواس أثناء تكوين الثنائية.",
                "خلط الثنائية <span class='en'>(dual)</span> بالمكمّل <span class='en'>(complement)</span>؛ الأولى لا تغيّر المتغيرات.",
            ],
            "memory": [
                "ثنائية: <span class='mono'>+↔·</span> و<span class='mono'>0↔1</span> والأقواس ثابتة.",
                "التجديد: <span class='mono'>a″=a</span> لأن المكمّل وحيد.",
            ],
        },
        {
            "title_ar": "الامتصاص ومبرهنة دي مورغان",
            "title_en": "Absorption & DeMorgan — slides 18–19",
            "blocks": [
                ("p", "قانون <b>الامتصاص</b> <span class='en'>(absorption)</span> ينص على <span class='mono'>a+ab=a</span> و<span class='mono'>a(a+b)=a</span>؛ أي أن الحد الأصغر «يمتص» الحد الأكبر. أما <b>مبرهنة دي مورغان</b> <span class='en'>(DeMorgan's theorem)</span> فهي من أهم أدوات التبسيط، وتنص على أن مكمّل الجمع يساوي ضرب المكمّلات، ومكمّل الضرب يساوي جمع المكمّلات."),
                ("example", {"title": "سلايد 17 — برهان الامتصاص", "en": "a+ab=a", "steps": [
                    "نكتب <span class='mono'>a</span> على صورة <span class='mono'>a·1</span> لأن <span class='mono'>1</span> هو هوية الضرب.",
                    "<span class='mono'>a+ab = a·1 + ab = a(1+b)</span>.",
                    "وبما أن <span class='mono'>1+b=1</span> فالناتج <span class='mono'>a·1=a</span>.",
                ], "answer": "<span class='mono'>a+ab=a</span> — وبالثنائية <span class='mono'>a(a+b)=a</span>"}),
                ("svg", """<svg viewBox="0 0 660 146" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial" direction="ltr">
<text x="18" y="18" fill="#0B2545" font-size="10.5" font-weight="700">DeMorgan gate equivalences: bubble moves and the gate flips</text>
<text x="148" y="40" fill="#0B2545" font-size="9.5" font-weight="700" text-anchor="middle">NAND = (A·B)′</text>
<path d="M100,58 L100,108 Q146,108 146,83 Q146,58 100,58 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.6"/>
<circle cx="154" cy="83" r="6" fill="#fff" stroke="#1D4E89" stroke-width="1.5"/>
<line x1="36" y1="66" x2="100" y2="66" stroke="#0B2545" stroke-width="1.4"/><line x1="36" y1="100" x2="100" y2="100" stroke="#0B2545" stroke-width="1.4"/>
<text x="24" y="70" fill="#0B2545" font-size="10">A</text><text x="24" y="104" fill="#0B2545" font-size="10">B</text>
<text x="216" y="86" fill="#6D28D9" font-size="12" font-weight="700">≡</text>
<path d="M252,58 Q282,68 252,80 Q282,92 252,104 Q296,104 310,81 Q296,58 252,58 Z" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.6"/>
<circle cx="232" cy="66" r="5" fill="#fff" stroke="#6D28D9"/><circle cx="232" cy="96" r="5" fill="#fff" stroke="#6D28D9"/>
<text x="336" y="86" fill="#14532D" font-size="11" font-family="JetBrains Mono">A′ + B′</text>
<line x1="360" y1="82" x2="420" y2="82" stroke="#CBD5E1" stroke-width="1.2"/>
<text x="500" y="40" fill="#0B2545" font-size="9.5" font-weight="700" text-anchor="middle">NOR = (A+B)′</text>
<path d="M452,58 Q482,68 452,80 Q482,92 452,104 Q496,104 510,81 Q496,58 452,58 Z" fill="#EAF3FC" stroke="#1D4E89" stroke-width="1.6"/>
<circle cx="518" cy="81" r="6" fill="#fff" stroke="#1D4E89" stroke-width="1.5"/>
<text x="558" y="86" fill="#B45309" font-size="11" font-family="JetBrains Mono">A′·B′</text>
<text x="330" y="134" fill="#475569" font-size="9" font-family="Inter" text-anchor="middle">Invert each input and flip AND ↔ OR; the output bubble disappears.</text>
</svg>""", "تكافؤ بوابات NAND وNOR وفق دي مورغان"),
                ("table", {"head": ["القانون", "الصيغة", "الاستخدام"], "rows": [
                    ["<span class='en'>Absorption</span>", "<span class='mono'>a+ab=a</span>", "حذف حد زائد"],
                    ["<span class='en'>Absorption</span>", "<span class='mono'>a(a+b)=a</span>", "ثنائية القانون الأول"],
                    ["<span class='en'>DeMorgan</span>", "<span class='mono'>(a+b)′=a′b′</span>", "تكملة جمع ⇒ ضرب مكمّلات"],
                    ["<span class='en'>DeMorgan</span>", "<span class='mono'>(ab)′=a′+b′</span>", "تكملة ضرب ⇒ جمع مكمّلات"],
                ], "cls": "compact", "widths": ["24%", "40%", "36%"]}),
                ("example", {"title": "مثال امتحاني — تطبيق دي مورغان", "en": "(a+b)′ + ab", "steps": [
                    "نطبّق دي مورغان على الحد الأول: <span class='mono'>(a+b)′ = a′b′</span>.",
                    "التعبير يصبح <span class='mono'>a′b′ + ab</span> ولا يمكن اختزاله أكثر.",
                    "وبأخذ مكمّل النتيجة: <span class='mono'>(a′b′+ab)′ = (a+b)(a′+b′)</span>.",
                ], "answer": "<span class='mono'>(a+b)′ + ab = a′b′ + ab</span>"}),
                ("note", "amber", "<b>فخ الشرطة:</b> الشرطة التي فوق <span class='mono'>(a+b)</span> تغطي <b>المجموع كاملاً</b>. إذا كُتبت <span class='mono'>a′+b′</span> فهي مكمّلات الأفراد؛ والفرق كبير.", "Bar scope"),
                ("drill", {"title": "تدريب سريع — Absorption & DeMorgan", "items": [
                    ("<span class='mono'>a+ab</span> = ؟", "<span class='mono'>a</span>"),
                    ("ثنائية <span class='mono'>a+ab=a</span>", "<span class='mono'>a(a+b)=a</span>"),
                    ("<span class='mono'>(a+b)′</span> = ؟", "<span class='mono'>a′b′</span>"),
                    ("<span class='mono'>(ab)′</span> = ؟", "<span class='mono'>a′+b′</span>")]}),
            ],
            "traps": [
                "كتابة <span class='mono'>(a+b)′ = a′+b′</span> بدل <span class='mono'>a′b′</span>.",
                "تطبيق الامتصاص على <span class='mono'>a+a′b</span> ظناً أنه <span class='mono'>a</span>؛ الصحيح <span class='mono'>a+b</span>.",
            ],
            "memory": [
                "امتصاص: <span class='mono'>a+ab=a</span> و<span class='mono'>a(a+b)=a</span>.",
                "دي مورغان: <span class='mono'>(a+b)′=a′b′</span> و<span class='mono'>(ab)′=a′+b′</span>.",
            ],
        },
        {
            "title_ar": "مثال محلول: تكملة تعبير معقّد",
            "title_en": "DeMorgan Worked Example — slide 19",
            "blocks": [
                ("p", "السلايد الأخير يطبّق <b>مبرهنة دي مورغان</b> على تعبير متعدد الأقواس: نطلّب مكمّل <span class='mono'>a(b+z(x+a′))</span> وتبسيطه. الفكرة أن نطبّق القانون <b>مستوى بمستوى</b> من الخارج إلى الداخل، ثم نستخدم <b>التجديد</b> <span class='mono'>a″=a</span> في النهاية. هذه هي أكثر مسائل الجبر البولياني تكراراً في الاختبار."),
                ("formula", "(a(b+z(x+a′)))′ = a′ + (b + z(x+a′))′"),
                ("example", {"title": "سلايد 19 — الخطوات الخمس الكاملة", "en": "step-by-step complement", "steps": [
                    "المنتج الخارجي يُكمَّل: <span class='mono'>(a·M)′ = a′ + M′</span> حيث <span class='mono'>M = b+z(x+a′)</span>.",
                    "مكمّل المجموع: <span class='mono'>(b+M₁)′ = b′·M₁′</span> حيث <span class='mono'>M₁ = z(x+a′)</span>.",
                    "مكمّل المنتج: <span class='mono'>(z·N)′ = z′ + N′</span> حيث <span class='mono'>N = x+a′</span>.",
                    "مكمّل المجموع الأخير: <span class='mono'>(x+a′)′ = x′·a″</span>.",
                    "بالتجديد <span class='mono'>a″=a</span> نصل إلى النتيجة النهائية.",
                ], "answer": "<span class='mono'>a′ + b′(z′ + x′a)</span>"}),
                ("svg", """<svg viewBox="0 0 660 152" xmlns="http://www.w3.org/2000/svg" font-family="Inter,JetBrains Mono" direction="ltr">
<text x="18" y="17" fill="#0B2545" font-size="10.5" font-weight="700">DeMorgan applied level by level, from the outermost operator inward</text>
<rect x="16" y="34" width="124" height="42" rx="5" fill="#0B2545"/>
<text x="78" y="52" fill="#86EFAC" font-size="10" text-anchor="middle">LEVEL 1</text>
<text x="78" y="68" fill="#fff" font-size="9" text-anchor="middle" font-family="JetBrains Mono">(a·M)′</text>
<rect x="164" y="34" width="124" height="42" rx="5" fill="#EAF3FC" stroke="#1D4E89"/>
<text x="226" y="52" fill="#0B2545" font-size="10" text-anchor="middle">LEVEL 2</text>
<text x="226" y="68" fill="#0B2545" font-size="9" text-anchor="middle" font-family="JetBrains Mono">(b+M₁)′</text>
<rect x="312" y="34" width="124" height="42" rx="5" fill="#FFFBEB" stroke="#B45309"/>
<text x="374" y="52" fill="#B45309" font-size="10" text-anchor="middle">LEVEL 3</text>
<text x="374" y="68" fill="#B45309" font-size="9" text-anchor="middle" font-family="JetBrains Mono">(z·N)′</text>
<rect x="460" y="34" width="124" height="42" rx="5" fill="#F5F3FF" stroke="#6D28D9"/>
<text x="522" y="52" fill="#6D28D9" font-size="10" text-anchor="middle">LEVEL 4</text>
<text x="522" y="68" fill="#6D28D9" font-size="9" text-anchor="middle" font-family="JetBrains Mono">(x+a′)′</text>
<g stroke="#94A3B8" stroke-width="1.4"><line x1="142" y1="55" x2="160" y2="55"/><line x1="290" y1="55" x2="308" y2="55"/><line x1="438" y1="55" x2="456" y2="55"/></g>
<rect x="146" y="100" width="368" height="36" rx="6" fill="#E8F8EE" stroke="#19A93E"/>
<text x="330" y="123" fill="#14532D" font-size="12" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">a′ + b′(z′ + x′a)</text>
<text x="330" y="148" fill="#475569" font-size="9" font-family="Inter" text-anchor="middle">Finally apply involution: a″ = a.</text>
</svg>""", "تطبيق دي مورغان مستوى بمستوى"),
                ("table", {"head": ["المستوى", "التعبير بعد التكملة", "القاعدة"], "rows": [
                    ["1", "<span class='mono'>a′ + (b+z(x+a′))′</span>", "<span class='en'>DeMorgan</span> للمنتج"],
                    ["2", "<span class='mono'>a′ + b′(z(x+a′))′</span>", "<span class='en'>DeMorgan</span> للمجموع"],
                    ["3", "<span class='mono'>a′ + b′(z′ + (x+a′)′)</span>", "<span class='en'>DeMorgan</span> للمنتج"],
                    ["4", "<span class='mono'>a′ + b′(z′ + x′a″)</span>", "<span class='en'>DeMorgan</span> للمجموع"],
                    ["5", "<span class='mono'>a′ + b′(z′ + x′a)</span>", "<span class='en'>Involution</span>: <span class='mono'>a″=a</span>"],
                ], "cls": "compact", "widths": ["10%", "56%", "34%"]}),
                ("note", "green", "<b>التحقق بالتعويض:</b> خذ <span class='mono'>a=1, b=0, z=1, x=1</span>. الأصل <span class='mono'>1(0+1(1+0))=1</span>، والمكمّل النهائي <span class='mono'>0+1(0+0·1)=0</span> — معاكس تماماً ✓.", "Verification"),
                ("note", "amber", "<b>نصيحة امتحانية:</b> لا تحاول حذف الأقواس الوسيطة مبكراً؛ اكتب كل مستوى في سطر مستقل كما في الجدول، فالمصحح يمنح درجات الجزئيات.", "Exam tip"),
                ("drill", {"title": "تدريب سريع — Worked Example", "items": [
                    ("أول خطوة في المثال", "<span class='mono'>a′ + (b+z(x+a′))′</span>"),
                    ("قبل خطوة التجديد", "<span class='mono'>a′ + b′(z′ + x′a″)</span>"),
                    ("النتيجة النهائية", "<span class='mono'>a′ + b′(z′ + x′a)</span>"),
                    ("لماذا <span class='mono'>a″=a</span>؟", "لأن المكمّل وحيد")]}),
            ],
            "traps": [
                "تطبيق دي مورغان على المتغيرات قبل الأقواس الخارجية.",
                "ترك <span class='mono'>a″</span> دون تحويله إلى <span class='mono'>a</span> في النهاية.",
                "كتابة <span class='mono'>x′+a</span> بدل <span class='mono'>x′a</span> عند تكملة <span class='mono'>(x+a′)</span>.",
            ],
            "memory": [
                "الترتيب: منتج خارجي ← مجموع ← منتج ← مجموع ← تجديد.",
                "النتيجة: <span class='mono'>a′ + b′(z′ + x′a)</span>.",
                "تحقق دائماً بالتعويض بقيم مفردة.",
            ],
        },
    ],
    "questions": [
        {"cat": "MCQ", "q": "مخرج العاكس عندما يكون مدخله <span class='mono'>1</span> هو:",
         "options": ["<span class='mono'>0</span>", "<span class='mono'>1</span>", "<span class='mono'>A</span>", "<span class='mono'>A′+1</span>"], "answer": 0,
         "sol": "دالة العاكس <span class='mono'>Y=A′</span>، فإذا كان <span class='mono'>A=1</span> فإن <span class='mono'>Y=0</span>؛ الدائرة الصغيرة في الرمز تعني عكس القيمة."},
        {"cat": "MCQ", "q": "مخرج بوابة <span class='en'>AND</span> يكون <span class='mono'>1</span> عندما:",
         "options": ["أي مدخل <span class='mono'>1</span>", "كل المدخلات <span class='mono'>1</span>", "كل المدخلات <span class='mono'>0</span>", "أحد المدخلات <span class='mono'>0</span>"], "answer": 1,
         "sol": "دالة AND هي <span class='mono'>Y=A·B</span>، وهي ضرب منطقي؛ لا يعطي واحداً إلا إذا كانت كل مدخلاته واحداً، وأي صفر يُسقط الناتج."},
        {"cat": "MCQ", "q": "المعنى الصحيح للتعبير <span class='mono'>A·B+C</span> وفق ترتيب الأولوية هو:",
         "options": ["<span class='mono'>A·(B+C)</span>", "<span class='mono'>(A·B)+C</span>", "<span class='mono'>A+B·C</span>", "غير محدد"], "answer": 1,
         "sol": "قاعدة الجبر البولياني أن عملية AND تُحسب قبل OR، لذلك التعبير يعني <span class='mono'>(A·B)+C</span> ولكتابة المعنى الآخر لا بد من أقواس صريحة."},
        {"cat": "MCQ", "q": "ثنائية التعبير <span class='mono'>a+0=a</span> هي:",
         "options": ["<span class='mono'>a·1=a</span>", "<span class='mono'>a+1=a</span>", "<span class='mono'>a·0=0</span>", "<span class='mono'>a′+0=a′</span>"], "answer": 0,
         "sol": "في الثنائية نبدّل <span class='mono'>+</span> بـ <span class='mono'>·</span> و<span class='mono'>0</span> بـ <span class='mono'>1</span> مع ثبات المتغيرات، فنحصل <span class='mono'>a·1=a</span>. أما <span class='mono'>a′·1=a′</span> فهو المكمّل لا الثنائي."},

        {"cat": "TF", "q": "جدول الصدق يحدد مخارج الدائرة لكل تركيبات المدخلات الممكنة.", "answer": True,
         "sol": "صح. هذا هو تعريف جدول الصدق <span class='en'>(truth table)</span>، ولذلك يُعد وصفاً كاملاً لوظيفة الدائرة؛ فمدخلان يعطيان <span class='mono'>4</span> صفوف وثلاثة مدخلات <span class='mono'>8</span>."},
        {"cat": "TF", "q": "مخرج بوابة <span class='en'>OR</span> يكون صفراً فقط إذا كانت كل مدخلاتها صفراً.", "answer": True,
         "sol": "صح. دالة OR هي <span class='mono'>Y=A+B</span>، وأي واحد في أي مدخل يجعل الناتج <span class='mono'>1</span>؛ لذلك الصف الوحيد صفراً هو <span class='mono'>A=B=0</span>."},
        {"cat": "TF", "q": "قانون التوزيعية ينص على أن <span class='mono'>a(b+c)=ab+c</span>.", "answer": False,
         "sol": "خطأ. الصحيح <span class='mono'>a(b+c)=ab+ac</span>؛ يجب توزيع <span class='mono'>a</span> على كل حد داخل الأقواس. أما الصيغة الأخرى للتوزيعية فهي <span class='mono'>a+bc=(a+b)(a+c)</span>."},
        {"cat": "TF", "q": "المكمّل مرتين يعيد العنصر الأصلي: <span class='mono'>a″=a</span>.", "answer": True,
         "sol": "صح. هذه مبرهنة التجديد <span class='en'>(involution)</span>؛ لأن مكمّل <span class='mono'>a′</span> هو <span class='mono'>a</span> نفسه، والمكمّل وحيد في الجبر البولياني."},

        {"cat": "CALC", "q": "احسب <span class='mono'>Y=A·B+C</span> عند <span class='mono'>A=0, B=1, C=1</span> مراعيةً ترتيب الأولوية.", "answers": ["1"], "ph": "0 or 1",
         "sol": "AND أولاً: <span class='mono'>A·B=0·1=0</span>، ثم OR: <span class='mono'>0+C=0+1=1</span>. الناتج <span class='mono'>1</span>."},
        {"cat": "CALC", "q": "ما مخرج بوابة <span class='en'>OR</span> إذا كان <span class='mono'>A=1</span> و<span class='mono'>B=0</span>؟", "answers": ["1"], "ph": "0 or 1",
         "sol": "<span class='mono'>Y=A+B=1+0=1</span>؛ يكفي مدخل واحد يساوي واحداً ليكون المخرج واحداً."},
        {"cat": "CALC", "q": "بسّط التعبير <span class='mono'>a+ab</span> بخطوات.", "answers": ["a"], "ph": "متغير واحد",
         "sol": "<span class='mono'>a+ab = a·1+ab = a(1+b) = a·1 = a</span>. هذه قانون الامتصاص <span class='en'>(absorption)</span>."},
        {"cat": "CALC", "q": "ما مكمّل <span class='mono'>(a+b)</span>؟", "answers": ["a'b'", "a′b′"], "ph": "a′b′",
         "sol": "بمبرهنة دي مورغان: مكمّل الجمع يساوي ضرب المكمّلات، أي <span class='mono'>(a+b)′ = a′b′</span>."},

        {"cat": "ANALYSIS", "q": "لبوابة <span class='en'>AND</span> ثلاثية المدخلات: كم تركيبة مدخلات؟ ومتى يكون المخرج <span class='mono'>1</span>؟",
         "fields": [{"label": "Combinations", "answers": ["8"], "ph": "..."},
                    {"label": "Y = 1 when", "answers": ["111", "A=B=C=1"], "ph": "..."}],
         "sol": "بثلاثة مدخلات ثنائية يصبح عدد التركيبات <span class='mono'>2³=8</span>. وبوابة AND لا يعطي المخرج واحداً إلا إذا كانت كل المدخلات واحدة، أي التركيبة <span class='mono'>111</span>."},
        {"cat": "ANALYSIS", "q": "لديك الموجات <span class='mono'>A = 0,1,1,0</span> و<span class='mono'>B = 0,0,1,1</span>. اكتب ناتج <span class='mono'>Y=A·B</span> في الفترات الأربع.",
         "fields": [{"label": "t1", "answers": ["0"], "ph": "..."}, {"label": "t2", "answers": ["0"], "ph": "..."},
                    {"label": "t3", "answers": ["1"], "ph": "..."}, {"label": "t4", "answers": ["0"], "ph": "..."}],
         "sol": "نضرب المدخلات في كل فترة: <span class='mono'>0·0=0</span>، <span class='mono'>1·0=0</span>، <span class='mono'>1·1=1</span>، <span class='mono'>0·1=0</span>؛ فالناتج <span class='mono'>0,0,1,0</span>."},
        {"cat": "ANALYSIS", "q": "للتعبير <span class='mono'>a(b+c)</span>: اكتب ثنائيته ومكمّله.",
         "fields": [{"label": "Dual", "answers": ["a+bc"], "ph": "..."},
                    {"label": "Complement", "answers": ["a′(b′+c′)", "a'(b'+c')"], "ph": "..."}],
         "sol": "الثنائية: نبدّل <span class='mono'>+</span> بـ <span class='mono'>·</span> والعكس فنحصل <span class='mono'>a+bc</span> دون تغيير المتغيرات. المكمّل: نكمّل كل متغير ونبدّل العمليتين فنحصل <span class='mono'>(a+bc)′ = a′·(bc)′ = a′(b′+c′)</span>."},

        {"cat": "DESIGN", "q": "صمّم دائرة تحقق <span class='mono'>Y=(A+B)′</span> واكتب اسم البوابة المستخدمة.", "answers": ["NOR", "نور"], "ph": "اسم البوابة",
         "sol": "التعبير هو مكمّل جمع متغيرين، فبوابة <span class='en'>NOR</span> تنفّذه مباشرة: بوابة OR يليها عاكس <span class='en'>(inverter)</span>، أي <span class='en'>OR</span> ثم <span class='en'>inverter</span>، وتُسمى <span class='en'>NOR</span>."},
        {"cat": "DESIGN", "q": "ما الناتج النهائي لقانون الامتصاص <span class='mono'>a(a+b)=a</span>؟ اكتبه.", "answers": ["a"], "ph": "الناتج النهائي",
         "sol": "بالثنائية من <span class='mono'>a+ab=a</span>، أو مباشرة: <span class='mono'>a(a+b)=aa+ab=a+ab=a</span> لأن <span class='mono'>aa=a</span> ثم بالامتصاص."},
        {"cat": "DESIGN", "q": "طبّق مبرهنة دي مورغان على <span class='mono'>(ab+c′)′</span> وبسّط الناتج.", "answers": ["(a'+b')c", "(a′+b′)c"], "ph": "التعبير المبسّط",
         "sol": "نكمّل المجموع: <span class='mono'>(ab)′·(c′)′</span>. ثم نكمّل المنتج: <span class='mono'>(ab)′=a′+b′</span>، وبالتجديد <span class='mono'>(c′)′=c</span>. الناتج <span class='mono'>(a′+b′)c</span>."},

        {"cat": "TRAP", "q": "طالب كتب: <span class='mono'>(a+b)′=a′+b′</span>. صحّح خطأه.", "answers": ["a′b′", "a'b'"], "ph": "الإجابة الصحيحة",
         "sol": "الصحيح <span class='mono'>(a+b)′=a′b′</span>. الطالب طبّق التكملة على كل متغير وحده ونسى تبديل عملية OR إلى AND؛ قاعدة دي مورغان تقول إن مكمّل الجمع يساوي ضرب المكمّلات."},
        {"cat": "TRAP", "q": "طالب كتب مكمّل <span class='mono'>a(b+z(x+a′))</span> هكذا <span class='mono'>a′+b′(z′+x′a′)</span>. صحّح له.",
         "answers": ["a′+b′(z′+x′a)", "a'+b'(z'+x'a)"], "ph": "التصحيح",
         "sol": "الخطأ في البت الأخير: عند تكملة <span class='mono'>(x+a′)</span> نحصل <span class='mono'>x′·a″</span>، وبالتجديد <span class='mono'>a″=a</span>. الصحيح <span class='mono'>a′+b′(z′+x′a)</span>."},
    ],
    "final": {
        "blocks": [
            ("cols", [
                [("table", {"head": ["القانون", "الصيغة"], "rows": [
                    ["هوية", "<span class='mono'>a+0=a , a·1=a</span>"],
                    ["مكمّل", "<span class='mono'>a+a′=1 , a·a′=0</span>"],
                    ["تبادلية", "<span class='mono'>a+b=b+a , ab=ba</span>"],
                    ["تجميعية", "<span class='mono'>a+(b+c)=(a+b)+c</span>"],
                    ["توزيعية", "<span class='mono'>a+bc=(a+b)(a+c)</span>"],
                    ["امتصاص", "<span class='mono'>a+ab=a , a(a+b)=a</span>"],
                ], "cls": "compact"})],
                [("table", {"head": ["القاعدة", "الصيغة"], "rows": [
                    ["ثنائية", "<span class='mono'>+↔·</span> و<span class='mono'>0↔1</span>"],
                    ["تجديد", "<span class='mono'>a″=a</span>"],
                    ["دي مورغان", "<span class='mono'>(a+b)′=a′b′</span>"],
                    ["دي مورغان", "<span class='mono'>(ab)′=a′+b′</span>"],
                    ["AND", "واحد فقط عند <span class='mono'>11</span>"],
                    ["OR", "صفر فقط عند <span class='mono'>00</span>"],
                ], "cls": "compact"})]
            ], "1fr 1fr"),
            ("note", "green", "<b>أولوية الحفظ:</b> <span class='mono'>AND</span> قبل <span class='mono'>OR</span>، والأقواس أولاً، ثم المكمّل <span class='en'>(prime)</span>. لاحظ أن الشرطة تغطي ما تحتها بالكامل.", "Core facts"),
            ("note", "red", "<b>أخطر خمسة أخطاء:</b><ol class='clean'><li><span class='mono'>(a+b)′=a′+b′</span> (الصحيح <span class='mono'>a′b′</span>).</li><li>قراءة <span class='mono'>a+bc</span> كـ <span class='mono'>(a+b)+c</span>.</li><li>تغيير الأقواس في الثنائية.</li><li>ترك <span class='mono'>a″</span> دون تحويل.</li><li>ظن أن جدول ثلاثة مدخلات له 4 صفوف.</li></ol>", "Top 5 traps"),
            ("note", "sky", "<b>وصفة الحل:</b> اكتب القانون أولاً، ثم عوّض، ثم اكتب جملة تحقق. في مبرهنة دي مورغان <span class='en'>(DeMorgan)</span> طبّق مستوى بمستوى من الخارج للداخل، واختم بالتعويض بقيم <span class='mono'>0/1</span>.", "Method"),
        ]
    },
    "lab": {
        "title": "🧪 معمل الجبر البولياني — Boolean Algebra Lab",
        "note": "أدخل تعبيراً بوليانياً واختر العملية: حساب القيمة، جدول الصدق، أو الثنائية، أو المكمّل. المتغيرات المقبولة A وB وC، والمعاملات + و * و ' والأقواس.",
        "controls": """<div class="lab-field"><label>Expression / التعبير</label><input id="labVal" value="A*(B+C')" type="text"></div>
<div class="lab-field"><label>Operation / العملية</label><select id="labFrom"><option value="eval">Evaluate / احسب</option><option value="truth">Truth table / جدول الصدق</option><option value="dual">Dual / الثنائية</option><option value="compl">Complement / المكمّل</option></select></div>
<div class="lab-field"><label>Variables / عدد المتغيرات</label><select id="labBits"><option selected>2</option><option>3</option></select></div>
<div class="lab-field"><label>Values (A,B,C) / القيم</label><input id="labWire" value="1,0,1" type="text"></div>""",
    },
    "labjs": r"""
(function(){
  const D=document, val=D.getElementById('labVal'), from=D.getElementById('labFrom'),
        bits=D.getElementById('labBits'), wire=D.getElementById('labWire'), out=D.getElementById('labOut');
  function tokens(s){return (s.replace(/\s/g,'').match(/[A-C01+*()']/g)||[]);}
  function parse(ts){
    let i=0;
    function prim(){const t=ts[i++]; if(t==='('){const v=or(); if(ts[i]===')')i++; return v;}
      if(t==='0'||t==='1')return {k:'c',v:+t}; if(/[A-C]/.test(t))return {k:'v',n:t}; return {k:'c',v:0};}
    function not(){let v=prim(); while(ts[i]==="'"){i++; v={k:'n',a:v};} return v;}
    function and(){let v=not(); while(ts[i]==='*'){i++; v={k:'a',l:v,r:not()};} return v;}
    function or(){let v=and(); while(ts[i]==='+'){i++; v={k:'o',l:v,r:and()};} return v;}
    return or();
  }
  function ev(n,e){switch(n.k){
    case 'c':return n.v;
    case 'v':return e[n.n]?1:0;
    case 'n':return 1-ev(n.a,e);
    case 'a':return ev(n.l,e)&ev(n.r,e);
    case 'o':return ev(n.l,e)|ev(n.r,e);
    default:return 0;}}
  function transform(ts,mode){let s='';for(const t of ts){
    if(t==='+')s+=mode==='dual'?'*':'+';
    else if(t==='*')s+=mode==='dual'?'+':'*';
    else if(t==='0')s+='1';
    else if(t==='1')s+='0';
    else if(/[A-C]/.test(t))s+=t+(mode==='compl'?"'":'');
    else s+=t;}
    return s;}
  function run(){
    const expr=val.value||'0', op=from.value, w=+bits.value;
    const ts=tokens(expr), tree=parse(ts);
    const parts=(wire.value||'0,0,0').split(',').map(x=>+x||0);
    const env={A:parts[0]||0,B:parts[1]||0,C:parts[2]||0};
    let txt='Expression : '+expr+'\nTokens     : '+ts.join(' ')+'\n\n';
    if(op==='eval'){
      txt+='A='+env.A+'  B='+env.B+'  C='+env.C+'\n';
      txt+='RESULT     : '+ev(tree,env)+'\n';
      txt+='Check      : '+ev(tree,{A:1-env.A,B:1-env.B,C:1-env.C});
    } else if(op==='truth'){
      const names=w===3?['A','B','C']:['A','B'];
      txt+=names.join(' ')+' | Y\n';
      for(let m=0;m<(1<<w);m++){
        const e={A:(m>>2)&1,B:(m>>1)&1,C:m&1};
        txt+=names.map(n=>e[n]).join(' ')+'  | '+ev(tree,e)+'\n';}
      txt+='Rows: '+(1<<w);
    } else if(op==='dual'){
      txt+='Dual       : '+transform(ts,'dual')+'\n';
      txt+='Rule       : + <-> * , 0 <-> 1 , parentheses unchanged';
    } else {
      txt+='Complement : '+transform(ts,'compl')+'\n';
      txt+='Rule       : swap +/* and 0/1, then prime every variable';
      txt+='Involution : (a\')\' = a';
    }
    out.textContent=txt;
  }
  D.getElementById('labRun').addEventListener('click',run);
  D.getElementById('labReset').addEventListener('click',()=>{
    val.value="A*(B+C')"; from.value='eval'; bits.value='2'; wire.value='1,0,1'; out.textContent='—'; run();
  });
  run();
})();
""",
}
