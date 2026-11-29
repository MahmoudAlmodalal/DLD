/* MET Academy — shared engine (quiz + navigation + print modes) */
(function () {
  "use strict";
  const pages = Array.from(document.querySelectorAll('.a4-page'));
  const nav = document.querySelectorAll('.nav-btn');

  /* ---------- navigation ---------- */
  nav.forEach(b => b.addEventListener('click', () => {
    nav.forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    const t = b.dataset.target;
    pages.forEach(p => p.classList.toggle('hidden-page', t !== 'all' && p.id !== t));
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }));

  /* ---------- print modes ---------- */
  function printMode(keys) {
    document.body.classList.toggle('show-keys', !!keys);
    pages.forEach(p => p.classList.remove('hidden-page'));
    nav.forEach(x => x.classList.toggle('active', x.dataset.target === 'all'));
    if (!keys) document.querySelectorAll('.quiz-card').forEach(c => c.classList.remove('reveal'));
    syncKeyToggle();
    setTimeout(() => window.print(), 60);
  }
  const ps = document.getElementById('printStudent');
  const pk = document.getElementById('printKey');
  if (ps) ps.addEventListener('click', () => printMode(false));
  if (pk) pk.addEventListener('click', () => printMode(true));
  window.addEventListener('afterprint', () => {
    document.body.classList.remove('show-keys');
    syncKeyToggle();
  });

  /* ---------- answer key toggle ---------- */
  const tk = document.getElementById('toggleKeys');
  function syncKeyToggle() {
    if (tk) tk.textContent = document.body.classList.contains('show-keys')
      ? '🙈 إخفاء نموذج الإجابة' : '👁️ نموذج الإجابة';
  }
  if (tk) tk.addEventListener('click', () => {
    document.body.classList.toggle('show-keys');
    syncKeyToggle();
  });

  /* ---------- reveal one ---------- */
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-reveal]');
    if (!b) return;
    const card = document.getElementById('q' + b.dataset.reveal);
    if (card) card.classList.toggle('reveal');
  });

  /* ---------- normalization ---------- */
  function norm(s) {
    if (s === null || s === undefined) return '';
    return String(s).trim().toLowerCase()
      .replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d))
      .replace(/[−–—]/g, '-')
      .replace(/[（）()]/g, '')
      .replace(/[،,]/g, '')
      .replace(/[₀-₉]/g, c => '₀₁₂₃₄₅₆₇₈₉'.indexOf(c))
      .replace(/\s+/g, '')
      .replace(/^0+(?=\d)/, '');
  }
  function eq(a, list) {
    const n = norm(a);
    return (list || []).some(x => norm(x) === n);
  }

  /* ---------- grading ---------- */
  function check() {
    let score = 0;
    QUIZ.forEach((q, idx) => {
      const i = idx + 1;
      const card = document.getElementById('q' + i);
      const fb = document.querySelector('[data-fb="' + i + '"]');
      if (!card || !fb) return;
      let ok = false;
      fb.textContent = '';
      card.querySelectorAll('.opt').forEach(o => o.classList.remove('correct', 'wrong'));
      if (q.cat === 'MCQ') {
        const sel = card.querySelector('input[type=radio]:checked');
        const chosen = sel ? parseInt(sel.value, 10) : -1;
        ok = chosen === q.answer;
        card.querySelectorAll('.opt').forEach(o => {
          const j = parseInt(o.dataset.i, 10);
          if (j === q.answer) o.classList.add('correct');
          else if (j === chosen) o.classList.add('wrong');
        });
      } else if (q.cat === 'TF') {
        const sel = card.querySelector('input[type=radio]:checked');
        const just = card.querySelector('.just');
        const val = sel ? sel.value : '';
        const hasJust = just && just.value.trim().length >= 3;
        ok = val === (q.answer ? 'T' : 'F') && hasJust;
        if (val && val !== (q.answer ? 'T' : 'F')) {
          fb.textContent = 'الإجابة خاطئة — والصواب: ' + (q.answer ? 'صح' : 'خطأ');
        } else if (!hasJust && val) {
          fb.textContent = 'التبرير إلزامي — اكتب سبباً واضحاً.';
        }
      } else if (q.cat === 'ANALYSIS' && q.fields) {
        const ins = Array.from(card.querySelectorAll('.ans-input'));
        ok = ins.length === q.fields.length && ins.every((inp, k) => eq(inp.value, q.fields[k].answers));
      } else {
        const inp = card.querySelector('.ans-input');
        ok = inp && eq(inp.value, q.answers);
      }
      fb.className = 'feedback ' + (ok ? 'ok' : 'no');
      if (ok) { score++; fb.textContent = '✓ إجابة صحيحة'; }
      else if (!fb.textContent) fb.textContent = '✕ راجع الحل بالأسفل';
      if (ok && q.cat === 'TF') fb.textContent = '✓ إجابة صحيحة مع تبرير';
    });
    const box = document.getElementById('scoreBox');
    const bar = document.getElementById('progBar');
    if (box) box.textContent = 'النتيجة: ' + score + ' / ' + QUIZ.length;
    if (bar) bar.style.width = Math.round(score / QUIZ.length * 100) + '%';
    return score;
  }

  const cb = document.getElementById('checkBtn');
  if (cb) cb.addEventListener('click', check);
  const sb = document.getElementById('showAllBtn');
  if (sb) sb.addEventListener('click', () => {
    const on = !document.body.classList.contains('show-keys');
    document.body.classList.toggle('show-keys', on);
    sb.textContent = on ? '🙈 إخفاء الحلول' : '📖 كل الحلول';
    syncKeyToggle();
  });
  const rb = document.getElementById('resetBtn');
  if (rb) rb.addEventListener('click', () => {
    document.querySelectorAll('input[type=radio]').forEach(r => r.checked = false);
    document.querySelectorAll('.ans-input,.just').forEach(x => x.value = '');
    document.querySelectorAll('.feedback').forEach(f => { f.textContent = ''; f.className = 'feedback'; });
    document.querySelectorAll('.opt').forEach(o => o.classList.remove('correct', 'wrong'));
    document.querySelectorAll('.quiz-card').forEach(c => c.classList.remove('reveal'));
    document.body.classList.remove('show-keys');
    syncKeyToggle();
    if (sb) sb.textContent = '📖 كل الحلول';
    const box = document.getElementById('scoreBox');
    if (box) box.textContent = 'النتيجة: 0 / ' + QUIZ.length;
    const bar = document.getElementById('progBar');
    if (bar) bar.style.width = '0';
  });

  /* ---------- lab modal ---------- */
  const modal = document.getElementById('labModal');
  const open = document.getElementById('openLab');
  const close = document.getElementById('labClose');
  if (open && modal) open.addEventListener('click', () => modal.classList.add('open'));
  if (close && modal) close.addEventListener('click', () => modal.classList.remove('open'));
  if (modal) modal.addEventListener('click', e => { if (e.target === modal) modal.classList.remove('open'); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && modal) modal.classList.remove('open');
  });
})();
