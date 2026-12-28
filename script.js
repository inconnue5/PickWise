/* script.js - menu and dropdowns, saved items, recently viewed, search suggestions with products,
   quick view (save, share, Pinterest, previous and next, links that open one product), sort and price filter.
   No libraries. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var dlg = $('#qv');
  var params = new URLSearchParams(location.search);

  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }
  function load(key) { try { return JSON.parse(localStorage.getItem(key)) || []; } catch (e) { return []; } }
  function store(key, list) { try { localStorage.setItem(key, JSON.stringify(list)); } catch (e) { /* storage blocked */ } }
  function thumb(u, n) {
    var m = /\.(jpe?g|png)$/i.exec(u || '');
    return m ? u + '_' + n + 'x' + n + m[0] + '_.webp' : (u || '');
  }
  function money(v) { return '$' + Number(v).toFixed(2); }

  // ---------- menu: a drawer on phones, dropdowns on desktop ----------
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

  // ---------- saved items and recently viewed (stored on this device only) ----------
  var KEY = 'pickwise-saved', RKEY = 'pickwise-recent';
  var saved = load(KEY);
  function paintSaved() {
    $$('[data-saved-count]').forEach(function (n) { n.textContent = saved.length; });
    $$('[data-save]').forEach(function (b) {
      var on = saved.indexOf(b.getAttribute('data-save')) > -1;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (b.hasAttribute('data-qv-save')) { var t = $('span', b); if (t) t.textContent = on ? 'Saved' : 'Save'; }
    });
  }
  function addRecent(id) {
    if (!id) return;
    var r = load(RKEY).filter(function (x) { return x !== id; });
    r.unshift(id);
    store(RKEY, r.slice(0, 12));
  }
  document.addEventListener('click', function (e) {
    if (!e.target.closest) return;
    var b = e.target.closest('[data-save]');
    if (b && b.getAttribute('data-save')) {
      var id = b.getAttribute('data-save'), i = saved.indexOf(id);
      if (i > -1) saved.splice(i, 1); else saved.push(id);
      store(KEY, saved);
      paintSaved();
      if (onlySaved) applyShop();
      return;
    }
    var a = e.target.closest('.card a[href]');
    if (a) addRecent(a.closest('.card').getAttribute('data-id'));
  });

  // ---------- hero cards: turn over to read the tip ----------
  $$('[data-flip]').forEach(function (f) {
    var front = $('.flip-f', f), back = $('.flip-b', f), un = $('button', back);
    function turn(on) {
      f.classList.remove('first');
      f.classList.toggle('on', on);
      front.setAttribute('aria-expanded', on ? 'true' : 'false');
      front.inert = on; back.inert = !on;
      (on ? un : front).focus({ preventScroll: true });
    }
    front.addEventListener('click', function () { turn(true); });
    un.addEventListener('click', function () { turn(false); });
  });

  // ---------- phones: the header slides away while reading down and returns on the way up ----------
  var bar = $('.site-header'), lastY = window.scrollY;
  if (bar) window.addEventListener('scroll', function () {
    var y = window.scrollY;
    if (Math.abs(y - lastY) < 8) return;
    bar.classList.toggle('away', y > lastY && y > 160 && !(nav && nav.classList.contains('open')));
    lastY = y;
  }, { passive: true });

  // ---------- guides: the page list is open beside the text on wide screens ----------
  var toc = $('.toc');
  if (toc && window.matchMedia('(min-width: 900px)').matches) toc.open = true;

  // ---------- 3D tilt and hero parallax (mouse only, skipped when reduced motion is on) ----------
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (!calm && fine) {
    document.addEventListener('pointermove', function (e) {
      var t = e.target.closest ? e.target.closest('.tile3d') : null;
      $$('.tile3d').forEach(function (el) {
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

  // ---------- search index (categories, types, products), loaded on first use ----------
  var sc = $('script[data-index]');
  var idxUrl = sc ? sc.getAttribute('data-index') : 'search-index.json';
  var idx = null, waiting = [];
  function withIndex(fn) {
    if (idx) { fn(idx); return; }
    waiting.push(fn);
    if (waiting.length > 1) return;
    fetch(idxUrl).then(function (r) { return r.json(); }).then(function (d) {
      idx = d;
      var w = waiting; waiting = [];
      w.forEach(function (f) { f(idx); });
    }).catch(function () { waiting = []; });
  }

  // forgiving word matching: "ring" finds rings but not earrings, "glasses" finds sunglasses
  var SYN = { glasses: 'sunglasses', shades: 'sunglasses', purse: 'bag', purses: 'bag', handbag: 'bag', handbags: 'bag',
              lipstick: 'lip', jumper: 'sweater', jumpers: 'sweater', pullover: 'sweater' };
  function words(s) { return String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim().split(' ').filter(Boolean); }
  function stem(w) { return w.length > 3 ? w.replace(/ies$/, 'y').replace(/(es|s)$/, '') : w; }
  function hit(q, list) {
    var s = stem(SYN[q] || q);
    for (var i = 0; i < list.length; i++) {
      if (list[i].indexOf(s) === 0 || stem(list[i]).indexOf(s) === 0) return true;
    }
    return false;
  }
  function score(qw, fields) {
    var total = 0;
    for (var i = 0; i < qw.length; i++) {
      if (hit(qw[i], fields[0])) total += 3;
      else if (fields[1] && hit(qw[i], fields[1])) total += 2;
      else if (fields[2] && hit(qw[i], fields[2])) total += 1;
      else return 0;
    }
    return total;
  }

  // ---------- search suggestions (combobox): types and categories, then products ----------
  $$('[data-suggest]').forEach(function (form) {
    var input = $('input', form), list = $('.sugg', form), active = -1, items = [], seq = 0;
    function close() {
      list.hidden = true; active = -1;
      input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant');
    }
    function mark(i) {
      $$('li', list).forEach(function (li, n) { li.setAttribute('aria-selected', n === i ? 'true' : 'false'); });
      active = i;
      if (i > -1) { input.setAttribute('aria-activedescendant', list.children[i].id); list.children[i].scrollIntoView({ block: 'nearest' }); }
      else input.removeAttribute('aria-activedescendant');
    }
    function option(href, html, cls) {
      var li = document.createElement('li');
      li.setAttribute('role', 'option'); li.id = list.id + '-' + list.children.length; li.setAttribute('aria-selected', 'false');
      if (cls) li.className = cls;
      var a = document.createElement('a'); a.href = href; a.tabIndex = -1; a.innerHTML = html;
      li.appendChild(a); list.appendChild(li); items.push(href);
    }
    function render() {
      var raw = input.value.trim(), qw = words(raw), my = ++seq;
      if (!qw.length) { close(); return; }
      withIndex(function (d) {
        if (my !== seq) return;
        var types = d.t.map(function (t) { return { t: t, s: score(qw, [words(t.l)]) }; })
          .filter(function (x) { return x.s; }).slice(0, 3);
        var prods = d.p.map(function (p) { return { p: p, s: score(qw, [words(p.n), words(p.s), words(p.c)]) }; })
          .filter(function (x) { return x.s; })
          .sort(function (a, b) { return b.s - a.s || b.p.o - a.p.o; }).slice(0, 5);
        list.innerHTML = ''; items = []; active = -1;
        types.forEach(function (x) { option(x.t.h, esc(x.t.l) + '<span>' + esc(x.t.i) + '</span>'); });
        prods.forEach(function (x) {
          var p = x.p;
          option(p.h, '<img src="' + esc(thumb(p.im, 120)) + '" alt="" width="44" height="44" decoding="async" referrerpolicy="no-referrer">' +
            '<div><b>' + esc(p.n) + '</b><small>' + money(p.pr) + ' &middot; ' + esc(p.s) + '</small></div>', 'sp');
        });
        if (!types.length && !prods.length) {
          option('shop.html', 'No matches for &ldquo;' + esc(raw) + '&rdquo;. Browse all products', 'all');
        } else {
          option('shop.html?q=' + encodeURIComponent(raw), 'See all results for &ldquo;' + esc(raw) + '&rdquo;', 'all');
        }
        list.hidden = false; input.setAttribute('aria-expanded', 'true');
      });
    }
    input.addEventListener('input', render);
    input.addEventListener('focus', function () { withIndex(function () {}); });
    input.addEventListener('keydown', function (e) {
      if (list.hidden) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark((active + 1) % items.length); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); mark((active - 1 + items.length) % items.length); }
      else if (e.key === 'Enter' && active > -1) { e.preventDefault(); location.href = items[active]; }
      else if (e.key === 'Escape') { close(); }
    });
    form.addEventListener('submit', close);
    document.addEventListener('click', function (e) { if (!form.contains(e.target)) close(); });
  });

  // ---------- quick view ----------
  var BASE = location.href.split(/[?#]/)[0].replace(/[^/]*$/, '');
  var current = null;
  function siblings(card) {
    return $$('.card:not(.ph)', card.parentNode).filter(function (c) { return !c.hidden; });
  }
  function setParam(id) {
    if (!window.history || !history.replaceState) return;
    var p = new URLSearchParams(location.search);
    if (id) p.set('p', id); else p.delete('p');
    var s = p.toString();
    try { history.replaceState(null, '', location.pathname + (s ? '?' + s : '') + location.hash); } catch (e) { /* ignore */ }
  }
  function fill(card) {
    current = card;
    var id = card.getAttribute('data-id');
    var img = $('.media img', card), link = $('.media a', card);
    var media = $('[data-qv-media]', dlg);
    media.innerHTML = '';
    if (img) {
      var im = document.createElement('img');
      im.src = img.currentSrc || img.src; im.alt = img.alt; im.setAttribute('referrerpolicy', 'no-referrer');
      media.appendChild(im);
    } else {
      var ni = $('.noimg', card);
      if (ni) media.appendChild(ni.cloneNode(true));
    }
    var name = $('h2, h3', card).textContent;
    $('[data-qv-title]', dlg).textContent = name;
    var rate = $('.rate', card), tip = $('.tip', card);
    $('[data-qv-rate]', dlg).innerHTML = rate ? rate.innerHTML : '';
    $('[data-qv-price]', dlg).innerHTML = $('.price', card).innerHTML;
    $('[data-qv-tip]', dlg).textContent = tip ? tip.textContent : '';
    $('[data-qv-tip]', dlg).hidden = !tip;
    $('[data-qv-link]', dlg).href = link.href;
    var page = card.getAttribute('data-page') || '';
    var tl = $('[data-qv-type]', dlg);
    tl.textContent = card.getAttribute('data-type') || '';
    tl.href = page || 'shop.html';
    tl.parentNode.hidden = !page;
    var deep = BASE + page + '?p=' + encodeURIComponent(id);
    $('[data-qv-share]', dlg).setAttribute('data-url', deep);
    $('[data-qv-pin]', dlg).href = 'https://www.pinterest.com/pin/create/button/?url=' + encodeURIComponent(deep) +
      '&media=' + encodeURIComponent(card.getAttribute('data-img') || '') +
      '&description=' + encodeURIComponent(name + ' - found on PickWise');
    $('[data-qv-save]', dlg).setAttribute('data-save', id);
    $('[data-qv-status]', dlg).textContent = '';
    var set = siblings(card), pos = set.indexOf(card);
    $('[data-qv-pos]', dlg).textContent = set.length > 1 ? (pos + 1) + ' of ' + set.length : '';
    $('.qv-nav', dlg).hidden = set.length < 2;
    paintSaved();
    addRecent(id);
    setParam(id);
  }
  function step(d) {
    if (!current) return;
    var set = siblings(current), pos = set.indexOf(current);
    if (set.length < 2) return;
    fill(set[(pos + d + set.length) % set.length]);
  }
  function openCard(card) {
    fill(card);
    if (!dlg.open) dlg.showModal();
  }
  var canDialog = !!(dlg && typeof dlg.showModal === 'function');
  if (canDialog) {
    document.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('[data-qv]') : null;
      if (b) openCard(b.closest('.card'));
      else if (e.target === dlg) { dlg.close(); setParam(null); }
    });
    $('[data-qv-prev]', dlg).addEventListener('click', function () { step(-1); });
    $('[data-qv-next]', dlg).addEventListener('click', function () { step(1); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); step(1); }
    });
    var done = function () { setParam(null); current = null; };
    dlg.addEventListener('close', done);
    dlg.addEventListener('cancel', done);
    $('form[method="dialog"]', dlg).addEventListener('submit', done);
    var shareBtn = $('[data-qv-share]', dlg);
    if (navigator.share) $('span', shareBtn).textContent = 'Share';
    shareBtn.addEventListener('click', function () {
      var url = shareBtn.getAttribute('data-url'), st = $('[data-qv-status]', dlg);
      if (navigator.share) {
        navigator.share({ title: $('[data-qv-title]', dlg).textContent, url: url }).catch(function () { /* closed */ });
        return;
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(function () { st.textContent = 'Link copied.'; },
          function () { st.textContent = 'Copy this link: ' + url; });
      } else {
        st.textContent = 'Copy this link: ' + url;
      }
    });
  }

  // ---------- shop: category chips (all-products page only), sort, price range and the saved view ----------
  var shop = $('[data-shop]');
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
    var qw = words(state.q);
    var shown = [];
    cards.forEach(function (c) {
      var price = num(c, 'data-price');
      var ok = true;
      if (state.chip && c.getAttribute('data-' + key) !== state.chip) ok = false;
      if (ok && qw.length && !score(qw, [words(c.getAttribute('data-terms') || c.getAttribute('data-name'))])) ok = false;
      if (!isNaN(min) && price < min) ok = false;
      if (!isNaN(max) && price >= max) ok = false;
      if (onlySaved && saved.indexOf(c.getAttribute('data-id')) === -1) ok = false;
      c.hidden = !ok;
      if (ok) shown.push(c);
    });
    var filtering = !!(state.chip || qw.length || lim || onlySaved);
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

  // ---------- home: recently viewed on this device ----------
  var recBox = $('[data-recent]');
  if (recBox) {
    var recSec = $('[data-recent-sec]');
    var ids = load(RKEY);
    if (ids.length) {
      withIndex(function (d) {
        var by = {};
        d.p.forEach(function (p) { by[p.id] = p; });
        var html = ids.map(function (id) { return by[id]; }).filter(Boolean).slice(0, 10).map(function (p) {
          return '<a class="mini" href="' + esc(p.h) + '"><img src="' + esc(thumb(p.im, 220)) +
            '" alt="" width="220" height="220" loading="lazy" referrerpolicy="no-referrer"><b>' + esc(p.n) +
            '</b><span>' + money(p.pr) + '</span></a>';
        }).join('');
        if (!html) return;
        recBox.innerHTML = html;
        recSec.hidden = false;
      });
    }
    var clr = $('[data-recent-clear]');
    if (clr) clr.addEventListener('click', function () { store(RKEY, []); recBox.innerHTML = ''; recSec.hidden = true; });
  }

  // ---------- a link with ?p=ID opens that product in quick view ----------
  var want = params.get('p');
  if (want && canDialog) {
    var target = $$('.card[data-id]').filter(function (c) { return c.getAttribute('data-id') === want && !c.hidden; })[0];
    if (target) {
      target.scrollIntoView({ block: 'center' });
      openCard(target);
    }
  }

  paintSaved();
})();
