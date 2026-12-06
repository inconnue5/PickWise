/* script.js - menu and dropdowns, 3D tilt, saved items, search suggestions, quick view, sort and price filter. No libraries. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // menu: a drawer on phones, dropdowns on desktop (disclosure buttons, so keyboard and touch work too)
  var btn = $('.menu-btn'), nav = $('#nav');
  function closeDrawer(focusBtn) {
    if (!btn || !nav || !nav.classList.contains('open')) return;
    nav.classList.remove('open');
    btn.setAttribute('aria-expanded', 'false');
    btn.textContent = 'Menu';
    if (focusBtn) btn.focus();
  }
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
    var wide = window.matchMedia('(min-width: 900px)');
    var onWide = function (m) { if (m.matches) closeDrawer(false); };
    if (wide.addEventListener) wide.addEventListener('change', onWide); else if (wide.addListener) wide.addListener(onWide);
  }
  function closeDd(except) {
    $$('.dd-btn[aria-expanded="true"]').forEach(function (b) {
      if (b === except) return;
      b.setAttribute('aria-expanded', 'false');
      b.parentNode.classList.remove('open');
    });
  }
  $$('.dd-btn').forEach(function (b) {
    var li = b.parentNode;
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') !== 'true';
      closeDd(b);
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
      li.classList.toggle('open', open);
    });
    li.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !li.contains(e.relatedTarget)) {
        b.setAttribute('aria-expanded', 'false');
        li.classList.remove('open');
      }
    });
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest && !e.target.closest('.has-dd')) closeDd(null);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || (dlg && dlg.open)) return;
    var open = $('.dd-btn[aria-expanded="true"]');
    if (open) { closeDd(null); open.focus(); return; }
    closeDrawer(true);
  });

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

  // shop: category chips (all-products page only), sort, price range and the saved view
  var shop = $('[data-shop]');
  var params = new URLSearchParams(location.search);
  var SORTS = ['new', 'low', 'high', 'rated', 'sold'], PRICES = ['0-5', '5-10', '10-20', '20-'];
  var state = {
    chip: params.get('cat') || '',
    q: params.get('q') || '',
    sort: SORTS.indexOf(params.get('sort')) > -1 ? params.get('sort') : 'new',
    price: PRICES.indexOf(params.get('price')) > -1 ? params.get('price') : ''
  };
  var onlySaved = params.get('saved') === '1';
  var hasChips = !!(shop && $('[data-chip]', shop));
  if (!hasChips) { state.chip = ''; state.q = ''; }

  function syncUrl() {
    if (!window.history || !history.replaceState) return;
    var p = new URLSearchParams(location.search);
    ['q', 'cat', 'sort', 'price', 'saved'].forEach(function (k) { p.delete(k); });
    if (state.q) p.set('q', state.q);
    if (state.chip) p.set('cat', state.chip);
    if (state.sort !== 'new') p.set('sort', state.sort);
    if (state.price) p.set('price', state.price);
    if (onlySaved) p.set('saved', '1');
    var str = p.toString();
    var next = location.pathname + (str ? '?' + str : '') + location.hash;
    if (next === location.pathname + location.search + location.hash) return;
    try { history.replaceState(null, '', next); } catch (e) { /* ignore */ }
  }

  var h1 = $('[data-h1]'), lead = $('[data-lead]');
  var orig = { h1: h1 ? h1.textContent : '', lead: lead ? lead.textContent : '', title: document.title };
  function paintTitle() {
    if (!h1) return;
    h1.textContent = onlySaved ? 'Saved items' : orig.h1;
    if (lead) lead.textContent = onlySaved ? 'Saved on this device only. Tap a heart again to remove an item.' : orig.lead;
    document.title = onlySaved ? 'Saved Items | PickWise' : orig.title;
  }

  function num(el, a) { return parseFloat(el.getAttribute(a)) || 0; }

  function applyShop() {
    if (!shop) return;
    var key = $('.toolbar', shop).getAttribute('data-key');
    var grid = $('[data-grid]', shop);
    var cards = $$('.card:not(.ph)', grid);
    var phs = $$('.card.ph', grid);
    var lim = state.price ? state.price.split('-') : null;
    var min = lim ? parseFloat(lim[0]) : NaN, max = lim && lim[1] ? parseFloat(lim[1]) : NaN;
    var q = state.q.trim().toLowerCase();
    var shown = [];
    cards.forEach(function (c) {
      var price = num(c, 'data-price');
      var ok = true;
      if (state.chip && c.getAttribute('data-' + key) !== state.chip) ok = false;
      if (q && c.getAttribute('data-name').indexOf(q) === -1) ok = false;
      if (!isNaN(min) && price < min) ok = false;
      if (!isNaN(max) && price >= max) ok = false;
      if (onlySaved && saved.indexOf(c.getAttribute('data-id')) === -1) ok = false;
      c.hidden = !ok;
      if (ok) shown.push(c);
    });
    var filtering = !!(state.chip || q || lim || onlySaved);
    phs.forEach(function (p) { p.hidden = filtering; });
    shown.sort(function (a, b) {
      var d = 0;
      if (state.sort === 'low') d = num(a, 'data-price') - num(b, 'data-price');
      else if (state.sort === 'high') d = num(b, 'data-price') - num(a, 'data-price');
      else if (state.sort === 'rated') d = num(b, 'data-rating') - num(a, 'data-rating');
      else if (state.sort === 'sold') d = num(b, 'data-orders') - num(a, 'data-orders');
      else d = b.getAttribute('data-added').localeCompare(a.getAttribute('data-added'));
      return d || num(a, 'data-i') - num(b, 'data-i');
    });
    shown.forEach(function (c) { grid.appendChild(c); });
    var real = cards.length > 0;
    var empty = $('[data-empty]', shop);
    if (empty) {
      empty.textContent = onlySaved && !saved.length ?
        'Nothing saved yet. Tap the heart on any product to keep it here.' : empty.getAttribute('data-default');
      empty.hidden = !(filtering ? shown.length === 0 : !real);
    }
    var count = $('[data-count]', shop);
    if (count) count.textContent = real ? shown.length + (shown.length === 1 ? ' product' : ' products') : '';
    var clear = $('[data-clear]', shop);
    if (clear) clear.hidden = !(filtering || state.sort !== 'new');
    syncUrl();
  }

  function pressChips() {
    $$('[data-chip]', shop).forEach(function (o) {
      o.setAttribute('aria-pressed', o.getAttribute('data-chip') === state.chip ? 'true' : 'false');
    });
  }

  if (shop) {
    var sortSel = $('[data-sort]', shop), priceSel = $('[data-price]', shop);
    $$('.card:not(.ph)', shop).forEach(function (c, i) { c.setAttribute('data-i', i); });
    sortSel.value = state.sort;
    priceSel.value = state.price;
    sortSel.addEventListener('change', function () { state.sort = sortSel.value; applyShop(); });
    priceSel.addEventListener('change', function () { state.price = priceSel.value; applyShop(); });
    $$('[data-chip]', shop).forEach(function (c) {
      c.addEventListener('click', function () { state.chip = c.getAttribute('data-chip'); pressChips(); applyShop(); });
    });
    $('[data-clear]', shop).addEventListener('click', function () {
      state.chip = ''; state.q = ''; state.sort = 'new'; state.price = ''; onlySaved = false;
      sortSel.value = 'new'; priceSel.value = '';
      var hq0 = $('#q-h'); if (hq0 && hasChips) hq0.value = '';
      pressChips(); paintTitle(); applyShop();
    });
    var hq = $('#q-h');
    if (hq && hasChips) {
      hq.value = state.q;
      hq.addEventListener('input', function () { state.q = hq.value; applyShop(); });
      hq.form.addEventListener('submit', function (e) { e.preventDefault(); applyShop(); });
    }
    pressChips();
    paintTitle();
    applyShop();
  }
  paintSaved();
})();
