# Audit & Fix Log — MET Academy — فرع الجموم · Digital Logic Design

Scope: `lecture01_summary_met_jumum.html` … `lecture13_summary_met_jumum.html` + `index.html`.
Sources of truth: `جموم/LectureNN.pdf` and `_build/content/lNN.py`; fixes were applied in the
build sources (`content/*.py`, `render.py`, `style.css`, `engine.js`, `index.html`) and all
14 HTML files were regenerated with `python3 build_all.py`.

## Global fixes (all 14 files)

- Unified metadata in every lecture header/footer/toolbar and in `index.html` to
  `MET Academy — فرع الجموم | إعداد وشرح: د. محمود المدلل`.
- Removed the external Google Fonts link from `index.html`; Cairo / Inter / JetBrains Mono
  are now embedded as base64 WOFF2 exactly like the lecture files (fully offline).
- Extended LTR isolation (`direction:ltr; unicode-bidi:isolate`) to
  `.topic-pill, .lec-pill, .page-pill, .sec-sub, .badge, .tag, .fp, .qnum, .ans-input,
  .lab-field input/select, .lab-out, .roadmap-card .n`; added `.topic-pill` as an alias of `.pill`.
- Added automatic render-time bidi isolation: numeric tokens with subscripts
  (e.g. `(11010.11)₂`, `(13)₁₀`) are wrapped in `<span class='mono'>` inside Arabic text so
  subscripts no longer detach or mirror.
- Print: kept the approved `@page { size:A4 portrait; margin:0 }` full-bleed design;
  added `break-inside:avoid` to key items, drills, roadmap cards, stats, QR banners,
  title bars, cover hero and score bar; removed the print rule that leaked revealed
  solutions into the Student Copy. `print-color-adjust:exact` and hidden toolbars verified.
- JS: student print now clears all `.reveal` cards; key-toggle label stays in sync with
  print modes, reveal-all and reset; feedback text is cleared before each check; subscript
  normalisation handles `₀…₉`.
- Layout: grid templates moved from inline styles to a `.cols` CSS custom property so
  mobile (`≤900px`) actually stacks grids, `.opts.two` and `.ans-row`.
- Quiz pagination: 5 questions per quiz page (4 balanced pages) — eliminated +14/+29/+18px
  A4 body overflow.
- SVG: 18 viewBoxes enlarged and `max-height:52mm` removed from `.svg-wrap svg`;
  all 101 inline SVGs now have zero clipped content and correct aspect ratio.
- `index.html`: all 13 card titles now exactly match the corresponding lecture title.

## Lecture 01 — الأنظمة الأعدادية والعمليات الثنائية

- Q01 had two valid octal options (`4021`); changed to `4081` and updated the solution.
- Slide-33 subtraction trace: corrected columns 4–6 (`0−1` borrow chain), rebuilt the
  misaligned table, and removed a stray extra column in the carry table.
- Slide-11 exercise relabelled and extended from `(11010)₂ = 26` to
  `(11010.11)₂ = 26.75` with the `2⁻¹`, `2⁻²` weights.
- Powers-of-two table extended from `2¹²` to `2²³` with `1K/4K/1M` labels.
- Added the missing slide-25 worked example `(2D3.5)₁₆ = (723.3125)₁₀`.
- Corrected all slide-number labels (e.g. `slides 13–14,16,18–19` → `14–15,17,19–20`).
- Removed an invalid 14-bit alternative answer in Q13.

## Lecture 02 — المكاملات والأعداد المؤشّرة

- Removed the false claim that `10001100₂ = −12` in 1's complement (sign-magnitude only).
- Rebuilt the garbled Algorithm-2 derivation; removed the `? لا` self-correction.
- Fixed the false equation `2ⁿ⁻¹ = −2ⁿ⁻¹`; stated the `100…0₂ → −2ⁿ⁻¹` code instead.
- Added the missing slide-8 facts (`zⁿ` unsigned values, `011…11₂`, `100…00₂`).
- Fixed the 5-bit weight (`−2⁴ = −16`, not `−32`) and the related check trick.
- Removed a wrong accepted answer (`1010:1010:1011`) in Q22 and wrong bit-widths in Q11/Q21.
- `Collection rule` → `Subtraction rule`; `carr-in` → `carry-in`; `1111₀` → `1111₂`.
- Corrected slide labels to the 17-page deck; added the missing slide-10 `12 − 1 = +11` example.

## Lecture 03 — الشفرات الثنائية والمسجلات

- Corrected the BCD explanation: `001100101001` read as binary is `809₁₀`, while the
  full binary of `329₁₀` is `101001001₂`.
- Added the missing slide-5 "Putting It All Together" table (0–15 in
  Decimal/Binary/Octal/Hex/BCD); rebuilt the seven-segment figure as the slide's digit 8
  (BCD `1000`, all segments a–g lit) so figure, labels and caption agree.
- Q04 stem reworded to ask for the 8-bit word (its options are 8-bit words); Q09 placeholder
  changed to `3 groups × 4 bits`; Q20 notation fixed to `(6)₁₀ = 0110₂`.
- Corrected slide labels; continued automatic mono isolation in quiz stems.

## Lecture 04 — البوابات والجبر المنطقي

- Corrected all 10 `title_en` slide ranges to the actual 20-slide deck.
- Fixed the duality SVG complement `a′+b′c′` → `a′(b′+c′)` and the matching ANALYSIS Q16 key.
- Fixed an unclosed `<b>` tag and the wrong "complement" wording in Q4.
- Arabic typos: `وهى`→`وهي`, `ل بوابة`→`لبوابة`, missing space before `ولكتابة`.
- Reworded DESIGN Q2 so the prompt asks for the final result it actually keys.

## Lecture 05 — الجبر المنطقي والدوال البوليانية

- **Systematic POS error fixed (13 places):** `F′ = (x+z′)(y′+z)` → `(x+z′)(y′+z′)`,
  including 3 wrong quiz answer keys (CALC 2, DESIGN 2, TRAP 2) and the SVG label.
- **Wrong minimisation fixed:** `x(y+z′) = Σ(4,6,7)` is `xy + xz′`, not `xz`;
  proof, answer, warning, diagram, drill, memory and counterexample updated.
- Completed the truncated `G/G′` truth table (added rows `010` and `110`).
- Fixed the POS→SOP example notation `[(a+b′)(a′+c)]′ = a′b + ac′`.
- Removed the unfinished `F=M0M1? لا` artifact; corrected the slide-33 diagram label and
  the page-13 slide attribution; fixed an Arabic typo and a redundant answer alias.

## Lecture 06 — بوابات NAND/NOR/XOR

- Corrected the four-NAND XOR derivation (`n2=A′+B`, `n3=B′+A`) and removed a
  self-contradictory sentence.
- Reworded the ambiguous NOR sentence, `هاذين`→`هذين`, `فح قاتل`→`فخ قاتل`,
  `التعبرة`→`التعبير`, `رماً`→`رمزاً`, `مثال إضافي)`→`مثال إضافي:`.
- Removed a wrong accepted alias in CALC 4.

## Lecture 07 — خرائط كارنوف (2 و3 متغيرات)

- Corrected 7 slide labels; added the missing slide-11 worked examples
  (`cout = ab + bc + ac` and `f = a` maps).
- Fixed the K-map corner (`y\x` → `x\y`) and the `f = a` cell layout.
- Corrected the `ACin` group to the legal 2-cell pair `m5,m7` (was an illegal 1×3 strip).
- Fixed the non-minimal result `A′+AB` → `A′+B` with the absorption step.
- Corrected the gate count (Cout uses two-input AND gates) in content and quiz key.
- Arabic spacing fixes.

## Lecture 08 — خرائط 4 متغيرات / المبسّطات / Don't Care

- Added all three missing slide 10–12 worked examples and the two slide-21 examples.
- **Stated the non-standard minterm convention explicitly** (`m = 8C+4D+2A+B`, C is MSB)
  in the objectives and the main example, so the slide answers are unambiguous.
- Fixed Q11 (added the column restriction that justifies `A′D`).
- Fixed two K-map cells that displayed group numbers (`4`, `2`) instead of `1`.
- Corrected the covering-procedure cost (`m1` **and** `m10` become uncovered).
- Removed the stray English word in DESIGN Q18; corrected all slide labels; escaped `<`
  in `LT (A<B)` so the HTML is valid.

## Lecture 09 — دفع الفقاعات والجامعات

- Identified the first gate correctly as **NOR**, not NAND; fixed its equation
  `X=(A+B)′=A′B′`, the equivalent invert-AND symbol, the substitution checks,
  memory line, SVG gate shapes and four quiz solution derivations.
- Fixed the false `Z′=(XC)′=XC` step and the dropped factor in Q13.
- Corrected the full-adder verification row (5th → 7th), the missing comma that merged
  two steps, and the missing inversions in method (ب).
- Corrected the CPA diagram (only `S₃` leaves FA₃, plus the final carry; removed misplaced
  `S₂/S₁` wires and the Arabic text inside an LTR SVG), and Arabic typos (`ببت`, `كاملًا`).

## Lecture 10 — المُختارات والمفكّكات

- Rewired all four decoder AND gates in the SVG to the correct one-hot equations
  (`Y3=A1A0`, `Y2=A1A0′`, `Y1=A1′A0`, `Y0=A1′A0′`).
- Added the missing slide-14 full-adder decoder example (`S=Σ(1,2,4,7)`, `C=Σ(3,5,6,7)`)
  and labelled the invented example as extra.
- Corrected the last two slide labels and `أحدي السخونة` → `أحادية السخونة`.

## Lecture 11 — المنطق التتابعي والقلاّبات

- Swapped the master/slave clock pins in the master–slave SVG (`CLK′` on master, `CLK` on slave).
- Rebuilt the D-FF timing waveform: Q holds 0 through e3 and changes only at e4; D levels
  before e1/e3 now match the table.
- Corrected 8 slide labels to the 33-page deck.

## Lecture 12 — آلات الحالات المنتهية

- **Corrected the wrong next-state equation in 8 places + Q16:**
  `Q₁⁺ = x + Q₁Q₀′` → `Q₁⁺ = x + Q₀` (failed at states `01,x=0` and `10,x=0`).
- Rebuilt the y timing pulse (it was one cycle early) and the last x segment.
- Added the entirely missing slide-12 Moore/Mealy `S₀/S₁/S₂` worked example as a new page.
- Corrected two slide labels.

## Lecture 13 — المعمارية الدقيقة وتحليل الأداء

- Fixed an unclosed `<b>` tag, a caption that taught the exact "sum only the slowest stage"
  trap, an Arabic grammar error, and added `ALUSrc`/`Branch` to the control-signal list.

## Validation performed

- `python3 build_all.py`: 13/13 lectures rebuilt, 0 failures.
- `python3 qa_measure.py` on all 13: **0 A4 body overflow** on every page.
- `python3 qa_final.py` on all 13: **0 JS runtime errors**, quiz grading 1/1, key toggle,
  lab run, both print modes OK; student/key PDFs A4 (595×842 pt) with **no tiny/blank pages**.
- All 101 inline SVGs: `viewBox` present, zero clipped content, aspect ratio preserved.
- HTMLParser tag-balance check: 0 errors in all 14 files; all base64 logo/QR images decode;
  zero external resource references.
- `index.html`: 13 sequential links, card titles exactly matching lecture titles.
- `python3 make_audit.py`: 137 content pages, **0 structural issues** (every page has its drill/traps/memory blocks).
