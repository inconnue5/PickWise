/* script.js - menu, 3D tilt, saved items, search suggestions, quick view and shop filtering. No libraries. */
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
    if (onlySaved) applyShop();
  });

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

  // search suggestions (combobox): categories and subcategories
  var data = [];
  try { data = JSON.parse($('#suggest-data').textContent); } catch (e) { data = []; }
  $$('[data-suggest]').forEach(function (form) {
    var input = $('input', form), list = $('.sugg', form), active = -1, items = [];
    function close() {
      list.hidden = true; active = -1;
      input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant');
    }
    function mark(i) {
      $$('li', list).forEach(function (li, n) { li.setAttribute('aria-selected', n === i ? 'true' : 'false'); });
      active = i;
      if (i > -1) input.setAttribute('aria-activedescendant', list.children[i].id);
      else input.removeAttribute('aria-activedescendant');
    }
    function render() {
      var q = input.value.trim().toLowerCase();
      items = q ? data.filter(function (d) { return d.l.toLowerCase().indexOf(q) > -1; }).slice(0, 6) : [];
      if (!items.length) { close(); return; }
      list.innerHTML = '';
      items.forEach(function (d, n) {
        var li = document.createElement('li');
        li.setAttribute('role', 'option'); li.id = list.id + '-' + n; li.setAttribute('aria-selected', 'false');
        var a = document.createElement('a'); a.href = d.h;
        a.appendChild(document.createTextNode(d.l));
        var s = document.createElement('span'); s.textContent = d.i; a.appendChild(s);
        li.appendChild(a); list.appendChild(li);
      });
      list.hidden = false; active = -1;
      input.setAttribute('aria-expanded', 'true');
    }
    input.addEventListener('input', render);
    input.addEventListener('keydown', function (e) {
      if (list.hidden) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark((active + 1) % items.length); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); mark((active - 1 + items.length) % items.length); }
      else if (e.key === 'Enter' && active > -1) { e.preventDefault(); location.href = items[active].h; }
      else if (e.key === 'Escape') { close(); }
    });
    document.addEventListener('click', function (e) { if (!form.contains(e.target)) close(); });
  });

  // quick view dialog
  var dlg = $('#qv');
  if (dlg && typeof dlg.showModal === 'function') {
    document.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('[data-qv]') : null;
      if (b) {
        var card = b.closest('.card');
        var img = $('.media img', card), link = $('.media a', card);
        $('[data-qv-media]', dlg).innerHTML = '';
        if (img) {
          var im = document.createElement('img');
          im.src = img.src; im.alt = img.alt; im.setAttribute('referrerpolicy', 'no-referrer');
          $('[data-qv-media]', dlg).appendChild(im);
        } else {
          var ni = $('.noimg', card);
          if (ni) $('[data-qv-media]', dlg).appendChild(ni.cloneNode(true));
        }
        $('[data-qv-title]', dlg).textContent = $('h2, h3', card).textContent;
        var rate = $('.rate', card), tip = $('.tip', card);
        $('[data-qv-rate]', dlg).innerHTML = rate ? rate.innerHTML : '';
        $('[data-qv-price]', dlg).innerHTML = $('.price', card).innerHTML;
        $('[data-qv-tip]', dlg).textContent = tip ? tip.textContent : '';
        $('[data-qv-tip]', dlg).hidden = !tip;
        $('[data-qv-link]', dlg).href = link.href;
        dlg.showModal();
      } else if (e.target === dlg) {
        dlg.close();
      }
    });
  }

  // shop: search, chips, price range, sort
  var shop = $('[data-shop]');
  var params = new URLSearchParams(location.search);
  var state = { chip: params.get('sub') || '', q: params.get('q') || '' };
  var onlySaved = params.get('saved') === '1';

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

  function pressChips() {
    $$('[data-chip]', shop).forEach(function (o) {
      o.setAttribute('aria-pressed', o.getAttribute('data-chip') === state.chip ? 'true' : 'false');
    });
  }

  if (shop) {
    $$('[data-chip]', shop).forEach(function (c) {
      c.addEventListener('click', function () { state.chip = c.getAttribute('data-chip'); pressChips(); applyShop(); });
    });
    ['[data-sort]', '[data-min]', '[data-max]'].forEach(function (s) {
      $(s, shop).addEventListener('input', applyShop);
    });
    $('[data-clear]', shop).addEventListener('click', function () {
      state.chip = ''; state.q = ''; onlySaved = false;
      $('[data-min]', shop).value = ''; $('[data-max]', shop).value = ''; $('[data-sort]', shop).value = 'new';
      var hq = $('#q-h'); if (hq) hq.value = '';
      pressChips(); applyShop();
    });
    var hq = $('#q-h');
    if (hq) {
      hq.value = state.q;
      hq.addEventListener('input', function () { state.q = hq.value; applyShop(); });
      hq.form.addEventListener('submit', function (e) { e.preventDefault(); applyShop(); });
    }
    pressChips();
    applyShop();
  }
  paintSaved();
})();
