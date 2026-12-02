/* script.js - menu, 3D tilt, saved items, and shop filtering. No libraries. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // mobile menu
  var btn = $('.menu-btn'), nav = $('#nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // saved items (stored on this device only)
  var KEY = 'pickwise-saved';
  function getSaved() {
    try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; }
  }
  function setSaved(list) {
    try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) { /* storage blocked */ }
  }
  var saved = getSaved();
  function paintSaved() {
    $$('[data-saved-count]').forEach(function (n) { n.textContent = saved.length; });
    $$('[data-save]').forEach(function (b) {
      b.setAttribute('aria-pressed', saved.indexOf(b.getAttribute('data-save')) > -1 ? 'true' : 'false');
    });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('[data-save]') : null;
    if (!b) return;
    var id = b.getAttribute('data-save'), i = saved.indexOf(id);
    if (i > -1) saved.splice(i, 1); else saved.push(id);
    setSaved(saved);
    paintSaved();
    if (document.body.hasAttribute('data-saved-view')) applyShop();
  });
  paintSaved();

  // 3D tilt and hero parallax (mouse only, skipped when reduced motion is on)
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (!calm && fine) {
    document.addEventListener('pointermove', function (e) {
      var t = e.target.closest ? e.target.closest('.card:not(.ph), .tile3d') : null;
      $$('.card, .tile3d').forEach(function (el) {
        if (el !== t) { el.style.removeProperty('--rx'); el.style.removeProperty('--ry'); }
      });
      if (t) {
        var r = t.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        t.style.setProperty('--ry', (x * 10).toFixed(2) + 'deg');
        t.style.setProperty('--rx', (-y * 10).toFixed(2) + 'deg');
      }
      var hero = $('[data-hero]');
      if (hero) {
        var h = hero.getBoundingClientRect();
        var mx = Math.max(-1, Math.min(1, (e.clientX - h.left) / h.width * 2 - 1));
        var my = Math.max(-1, Math.min(1, (e.clientY - h.top) / h.height * 2 - 1));
        hero.style.setProperty('--mx', mx.toFixed(2));
        hero.style.setProperty('--my', my.toFixed(2));
      }
    });
  }

  // shop: search, chips, price range, sort
  var shop = $('[data-shop]');
  var params = new URLSearchParams(location.search);
  var state = { chip: '', q: params.get('q') || '' };
  var onlySaved = params.get('saved') === '1';
  if (onlySaved) document.body.setAttribute('data-saved-view', '');

  function applyShop() {
    if (!shop) return;
    var key = $('.toolbar', shop).getAttribute('data-key');
    var grid = $('[data-grid]', shop);
    var cards = $$('.card:not(.ph)', grid);
    var phs = $$('.card.ph', grid);
    var min = parseFloat($('[data-min]', shop).value), max = parseFloat($('[data-max]', shop).value);
    var sort = $('[data-sort]', shop).value;
    var q = state.q.trim().toLowerCase();
    var shown = [];
    cards.forEach(function (c) {
      var price = parseFloat(c.getAttribute('data-price'));
      var ok = true;
      if (state.chip && c.getAttribute('data-' + key) !== state.chip) ok = false;
      if (q && c.getAttribute('data-name').indexOf(q) === -1) ok = false;
      if (!isNaN(min) && price < min) ok = false;
      if (!isNaN(max) && price > max) ok = false;
      if (onlySaved && saved.indexOf(c.getAttribute('data-id')) === -1) ok = false;
      c.hidden = !ok;
      if (ok) shown.push(c);
    });
    var filtering = state.chip || q || !isNaN(min) || !isNaN(max) || onlySaved;
    phs.forEach(function (p) { p.hidden = !!filtering; });
    shown.sort(function (a, b) {
      var pa = parseFloat(a.getAttribute('data-price')), pb = parseFloat(b.getAttribute('data-price'));
      if (sort === 'low') return pa - pb;
      if (sort === 'high') return pb - pa;
      if (sort === 'rated') return parseFloat(b.getAttribute('data-rating')) - parseFloat(a.getAttribute('data-rating'));
      return b.getAttribute('data-added').localeCompare(a.getAttribute('data-added'));
    });
    shown.forEach(function (c) { grid.appendChild(c); });
    var real = cards.length > 0;
    var empty = $('[data-empty]', shop);
    if (empty) empty.hidden = !(filtering ? shown.length === 0 : !real);
    var count = $('[data-count]', shop);
    if (count) count.textContent = real ? shown.length + (shown.length === 1 ? ' product' : ' products') : '';
  }

  if (shop) {
    $$('[data-chip]', shop).forEach(function (c) {
      c.addEventListener('click', function () {
        state.chip = c.getAttribute('data-chip');
        $$('[data-chip]', shop).forEach(function (o) { o.setAttribute('aria-pressed', o === c ? 'true' : 'false'); });
        applyShop();
      });
    });
    ['[data-sort]', '[data-min]', '[data-max]'].forEach(function (s) {
      $(s, shop).addEventListener('input', applyShop);
    });
    $('[data-clear]', shop).addEventListener('click', function () {
      state.chip = ''; state.q = ''; onlySaved = false;
      $('[data-min]', shop).value = ''; $('[data-max]', shop).value = ''; $('[data-sort]', shop).value = 'new';
      $$('[data-chip]', shop).forEach(function (o) { o.setAttribute('aria-pressed', o.getAttribute('data-chip') === '' ? 'true' : 'false'); });
      var hq = $('#q-h'); if (hq) hq.value = '';
      applyShop();
    });
    var hq = $('#q-h');
    if (hq) {
      hq.value = state.q;
      hq.addEventListener('input', function () { state.q = hq.value; applyShop(); });
      hq.form.addEventListener('submit', function (e) { e.preventDefault(); applyShop(); });
    }
    applyShop();
  }
})();
