/* script.js - mobile menu and the "Before you order" checklist. No libraries. */
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  document.querySelectorAll('[data-check]').forEach(function (box) {
    var inputs = box.querySelectorAll('input[type="checkbox"]');
    var bar = box.querySelector('progress');
    var label = box.querySelector('[data-done]');
    var done = box.querySelector('.check-done');
    function update() {
      var n = 0;
      inputs.forEach(function (i) { if (i.checked) n++; });
      if (bar) bar.value = n;
      if (label) label.textContent = n + ' of ' + inputs.length + ' checked';
      if (done) done.hidden = n !== inputs.length;
    }
    inputs.forEach(function (i) { i.addEventListener('change', update); });
    update();
  });
})();
