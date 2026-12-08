/* casperboekee.com – klein beetje gedrag: menu, header, CTA-balk en het formulier. */
(function () {
  'use strict';
  var header = document.querySelector('.site-header');
  var menuBtn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');

  /* Menu (mobiel) */
  function isOpen() { return !!(header && header.classList.contains('is-open')); }
  function setMenu(open) {
    if (!header || !menuBtn) return;
    var wasOpen = isOpen();
    header.classList.toggle('is-open', open);
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    var label = menuBtn.querySelector('.menu-btn__label');
    if (label) label.textContent = open ? menuBtn.dataset.close : menuBtn.dataset.open;
    document.documentElement.style.overflow = open ? 'hidden' : '';
    /* Toetsenbord: bij openen naar de eerste link, bij sluiten terug naar de menuknop */
    if (open && nav) {
      var first = nav.querySelector('a');
      if (first) first.focus();
    } else if (wasOpen && !open && nav && nav.contains(document.activeElement)) {
      menuBtn.focus();
    }
  }
  if (menuBtn) {
    menuBtn.addEventListener('click', function () {
      setMenu(!isOpen());
    });
    /* Tab vanaf de menuknop gaat weer naar het menu, zodat je er niet 'achter' terechtkomt */
    menuBtn.addEventListener('keydown', function (e) {
      if (e.key === 'Tab' && !e.shiftKey && isOpen() && nav) {
        var first = nav.querySelector('a');
        if (first) { e.preventDefault(); first.focus(); }
      }
    });
  }
  if (nav) {
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setMenu(false);
    });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && isOpen()) setMenu(false);
  });
  window.addEventListener('resize', function () {
    if (window.innerWidth >= 1100) setMenu(false);
  });

  /* Header-achtergrond en CTA-balk bij scrollen */
  var bar = document.querySelector('[data-cta-bar]');
  var quiet = false; // true zolang het formulier of de oranje band in beeld is
  function onScroll() {
    var y = window.scrollY || 0;
    if (header) header.classList.toggle('is-scrolled', y > 12);
    if (bar) bar.classList.toggle('is-visible', y > 520 && !quiet);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (bar && 'IntersectionObserver' in window) {
    var seen = new Set();
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) seen.add(en.target); else seen.delete(en.target);
      });
      quiet = seen.size > 0;
      onScroll();
    }, { threshold: 0.05 });
    document.querySelectorAll('.contact__form, .cta-band, .site-footer').forEach(function (el) { io.observe(el); });
  }

  /* Formulier */
  var form = document.getElementById('intro-form');
  if (form) {
    var status = form.querySelector('.form__status');
    var button = form.querySelector('button[type="submit"]');
    function say(kind) {
      status.textContent = status.dataset[kind];
      status.hidden = false;
      status.classList.toggle('is-error', kind === 'error' || kind === 'invalid');
    }
    /* Markering weghalen zodra een veld alsnog is ingevuld */
    form.addEventListener('input', function (e) {
      var el = e.target;
      if (el.classList && el.classList.contains('is-invalid') && el.checkValidity()) {
        el.classList.remove('is-invalid');
        el.setAttribute('aria-invalid', 'false');
      }
    });
    /* Gesprek of direct proeftraining: telefoon verplicht en "beste moment" alleen bij een belafspraak */
    var startOpts = form.querySelectorAll('input[name="start"]');
    function syncStart() {
      var sel = form.querySelector('input[name="start"]:checked');
      var call = !sel || sel.dataset.kind === 'call';
      var phone = form.querySelector('#f-phone'), lab = form.querySelector('label[for="f-phone"]'), when = form.querySelector('#f-when-wrap');
      if (phone && lab && lab.dataset.req) {
        phone.required = call;
        lab.textContent = call ? lab.dataset.req : lab.dataset.opt;
        if (!call) { phone.classList.remove('is-invalid'); phone.setAttribute('aria-invalid', 'false'); }
      }
      if (when) when.hidden = !call;
    }
    startOpts.forEach(function (r) { r.addEventListener('change', syncStart); });
    form.addEventListener('reset', function () { setTimeout(syncStart, 0); });
    syncStart();
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      form.querySelectorAll('[required]').forEach(function (el) {
        var valid = el.checkValidity();
        el.classList.toggle('is-invalid', !valid);
        el.setAttribute('aria-invalid', valid ? 'false' : 'true');
        if (!valid && ok) { el.focus(); ok = false; }
      });
      if (!ok) { say('invalid'); return; }
      status.hidden = true;
      if (form.querySelector('[name="botcheck"]').checked) return;
      var key = form.dataset.key;
      if (!key) { say('demo'); return; }
      var data = {};
      new FormData(form).forEach(function (v, k) { if (k !== 'botcheck') data[k] = v; });
      if (form.querySelector('[name="plan_outline"]')) {
        /* Code voor de PT-app: alle antwoorden als JSON (base64), zodat de app de aanvraag automatisch kan inlezen. */
        var app = { v: 1, ts: new Date().toISOString() };
        Object.keys(data).forEach(function (k) { if (k !== 'access_key' && k !== 'from_name' && k !== 'subject') app[k] = data[k]; });
        ['goal', 'experience', 'location', 'health_any'].forEach(function (n) { var c = form.querySelector('[name="' + n + '"]:checked'); if (c && c.dataset.i != null) app[n + '_i'] = +c.dataset.i; });
        var mq = form.querySelector('[data-med]');
        if (mq) { app.med_i = []; mq.querySelectorAll('.quiz__opts input[type=checkbox]').forEach(function (c, i) { if (c.checked && !c.hasAttribute('data-none')) app.med_i.push(i); }); }
        try { data.pt_app_code = 'CBPLAN1:' + btoa(unescape(encodeURIComponent(JSON.stringify(app)))) + ':END'; } catch (err) {}
      }
      button.disabled = true;
      button.textContent = button.dataset.sending;
      fetch(form.dataset.endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) { return r.json(); }).then(function (res) {
        if (res && res.success) { var pay = form.dataset.pay; form.reset(); say('success'); if (pay) { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'plan-pay', title: 'Sent to payment', event: true }); setTimeout(function () { window.location.href = pay; }, 900); } if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'intro-request', title: 'Intro request sent', event: true }); } else { say('error'); }
      }).catch(function () { say('error'); }).then(function () {
        button.disabled = false;
        button.textContent = button.dataset.label;
      });
    });
  }
})();

/* Fotocarrousel: schuift elke 3 seconden één foto door, stopt als je zelf swipet of eroverheen gaat. */
(function () {
  var car = document.querySelector('.car[data-auto]');
  if (!car || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var paused = false, timer;
  function step() {
    if (paused || document.hidden) return;
    var items = car.querySelectorAll('.car__item');
    var x = car.scrollLeft, next = null;
    for (var i = 0; i < items.length; i++) {
      var left = items[i].offsetLeft - car.querySelector('.car__track').offsetLeft;
      if (left > x + 4) { next = left; break; }
    }
    if (next === null || x + car.clientWidth >= car.scrollWidth - 4) next = 0;
    car.scrollTo({ left: next, behavior: 'smooth' });
  }
  function start() { clearInterval(timer); timer = setInterval(function () { step(); }, 3000); }
  var btn = document.querySelector('.car__pause'), stopped = false;
  if (btn) btn.addEventListener('click', function () {
    stopped = !stopped; btn.setAttribute('aria-pressed', stopped ? 'true' : 'false');
    btn.setAttribute('aria-label', stopped ? btn.dataset.play : btn.dataset.pause);
  });
  var oldStep = step; step = function () { if (!stopped) oldStep(); };
  car.addEventListener('mouseenter', function () { paused = true; });
  car.addEventListener('mouseleave', function () { paused = false; });
  car.addEventListener('touchstart', function () { paused = true; clearTimeout(car._t); }, { passive: true });
  car.addEventListener('touchend', function () { car._t = setTimeout(function () { paused = false; }, 4000); }, { passive: true });
  start();
})();

/* Reviews: meer/minder tonen */
(function () {
  var btn = document.querySelector('.reviews__toggle');
  if (!btn) return;
  var sec = btn.closest('.reviews');
  btn.addEventListener('click', function () {
    var open = !sec.classList.contains('is-open');
    sec.classList.toggle('is-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.textContent = open ? btn.dataset.less : btn.dataset.more;
  });
})();

/* Schema-vragenlijst: één vraag per scherm, aan het eind de schema-opzet */
(function () {
  var form = document.querySelector('.quiz');
  if (!form) return;
  form.classList.add('is-js');
  var steps = [].slice.call(form.querySelectorAll('.quiz__step'));
  var count = form.querySelector('[data-count]');
  var fill = form.querySelector('[data-fill]');
  var bar = form.querySelector('.quiz__bar');
  var cur = 0, started = false;
  function track(path, title) { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: path, title: title, event: true }); }
  function val(name) { var el = form.querySelector('[name="' + name + '"]:checked'); return el ? el : null; }
  function show(i) {
    cur = Math.max(0, Math.min(i, steps.length - 1));
    steps.forEach(function (s, n) { s.classList.toggle('is-on', n === cur); });
    var last = cur === steps.length - 1;
    bar.style.display = last ? 'none' : '';
    count.textContent = cur + 1;
    fill.style.width = ((cur + 1) / (steps.length - 1) * 100) + '%';
    if (last) { summary(); track('plan-result', 'Training plan outline shown'); }
    var top = form.getBoundingClientRect().top + window.pageYOffset - 100;
    if (window.pageYOffset > top) window.scrollTo({ top: top, behavior: 'smooth' });
  }
  function extra(step) {
    var ex = step.querySelector('.quiz__extra');
    if (!ex) return false;
    var sel = step.querySelector('input[type=radio]:checked');
    var on = !!sel && ((ex.dataset.extra === 'equipment' && sel.dataset.i === '1') || (ex.dataset.extra === 'health' && sel.dataset.i === '1'));
    ex.classList.toggle('is-on', on);
    return on;
  }
  function done(step) { return !step.querySelector('input[type=radio]') || !!step.querySelector('input[type=radio]:checked'); }
  var areaStep = form.querySelector('[data-areas]');
  function areas() {
    if (!areaStep) return [];
    return [].slice.call(areaStep.querySelectorAll('input[type=checkbox]:checked')).map(function (c) { return c.value; });
  }
  var medStep = form.querySelector('[data-med]');
  function med() {
    return [].slice.call(medStep.querySelectorAll('.quiz__opts input:checked')).filter(function (c) { return !c.hasAttribute('data-none'); }).map(function (c) { return c.value; });
  }
  function medDone() {
    var none = medStep.querySelector('[data-none]').checked, ok = medStep.querySelector('[data-med-ok]');
    if (none) return true;
    if (!med().length) { medStep.querySelector('.quiz__opts input').focus(); return false; }
    if (!ok.checked) { ok.focus(); ok.classList.add('is-invalid'); return false; }
    return true;
  }
  form.addEventListener('change', function (e) {
    if (medStep && medStep.contains(e.target) && e.target.type === 'checkbox') {
      var noneBox = medStep.querySelector('[data-none]'), ex = medStep.querySelector('[data-med-extra]'), okBox = medStep.querySelector('[data-med-ok]');
      if (e.target === okBox) { okBox.classList.remove('is-invalid'); return; }
      if (e.target === noneBox && noneBox.checked) {
        medStep.querySelectorAll('.quiz__opts input').forEach(function (c) { if (c !== noneBox) c.checked = false; });
      } else if (e.target.checked) { noneBox.checked = false; }
      var list = med();
      ex.classList.toggle('is-on', list.length > 0);
      okBox.required = list.length > 0;
      if (!list.length) okBox.checked = false;
      form.querySelector('[name="medical_check"]').value = noneBox.checked ? noneBox.value : list.join('; ');
      if (noneBox.checked) setTimeout(function () { show(steps.indexOf(medStep) + 1); }, 260);
      return;
    }
    if (e.target.type === 'checkbox' && areaStep && areaStep.contains(e.target)) {
      var max = +areaStep.dataset.max || 2, msg = areaStep.querySelector('[data-max-msg]');
      if (e.target.checked && areas().length > max) { e.target.checked = false; if (msg) msg.hidden = false; }
      else if (msg) msg.hidden = true;
      form.querySelector('[name="focus_areas"]').value = areas().join(', ');
      return;
    }
    if (e.target.type !== 'radio') return;
    var step = e.target.closest('.quiz__step');
    if (!started) { started = true; track('plan-start', 'Training plan questionnaire started'); }
    if (extra(step)) { var f = step.querySelector('.quiz__extra input, .quiz__extra textarea'); if (f) setTimeout(function () { f.focus(); }, 50); return; }
    setTimeout(function () { show(steps.indexOf(step) + 1); }, 260);
  });
  form.addEventListener('click', function (e) {
    if (e.target.closest('[data-back]')) { show(cur - 1); }
    if (e.target.closest('[data-next]')) {
      var step = steps[cur];
      if (step === medStep) { if (!medDone()) return; }
      else if (!done(step)) { var r = step.querySelector('input[type=radio]'); r.focus(); return; }
      show(cur + 1);
    }
  });
  function summary() {
    var sum = form.querySelector('[data-sum]'), d = sum.dataset;
    var focus = JSON.parse(form.dataset.focus), split = JSON.parse(form.dataset.split), levels = JSON.parse(form.dataset.levels);
    var goal = val('goal'), lvl = val('experience'), days = val('days_per_week'), min = val('minutes'), where = val('location'), h = val('health_any');
    var eq = form.querySelector('[name="equipment"]').value.trim();
    var rows = [];
    if (goal) { rows.push([d.lGoal, goal.value]); rows.push([d.lFocus, focus[+goal.dataset.i]]); }
    var ar = areas(), more = form.querySelector('[name="goal_details"]');
    if (ar.length) rows.push([d.lAreas, ar.join(', ')]);
    if (more && more.value.trim()) rows.push([d.lMore, more.value.trim()]);
    if (days) rows.push([d.lSchedule, split[days.value] + (min ? ' · ' + min.value : '')]);
    rows.push([d.lPhases, d.phases]);
    if (lvl) rows.push([d.lLevel, levels[+lvl.dataset.i]]);
    if (where) rows.push([d.lWhere, where.value + (where.dataset.i === '1' && eq ? ' (' + eq + ')' : '')]);
    if (h && h.dataset.i === '1') rows.push([d.lHealth, d.health]);
    if (medStep && med().length) rows.push([d.lMed, med().join('; ') + ' · ' + d.medRow]);
    var sd = form.querySelector('[data-stat="days"]'), sm = form.querySelector('[data-stat="min"]');
    if (sd && days) sd.textContent = days.value + '×';
    if (sm && min) sm.textContent = min.value.split(' ')[0];
    sum.innerHTML = '';
    rows.forEach(function (r) {
      var div = document.createElement('div'), dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = r[0]; dd.textContent = r[1]; div.appendChild(dt); div.appendChild(dd); sum.appendChild(div);
    });
    form.querySelector('[name="plan_outline"]').value = rows.map(function (r) { return r[0] + ': ' + r[1]; }).join('\n');
  }
  show(0);
})();

/* Prijzen: wissel tussen alleen en duo */
(function () {
  document.querySelectorAll('.price-mode').forEach(function (box) {
    box.hidden = false;
    var sec = box.closest('.prices');
    box.addEventListener('click', function (e) {
      var b = e.target.closest('[data-mode]'); if (!b) return;
      var mode = b.dataset.mode;
      box.querySelectorAll('[data-mode]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      sec.querySelectorAll('[data-solo]').forEach(function (el) { el.textContent = el.dataset[mode]; });
      if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'prices-' + mode, title: 'Prices ' + mode, event: true });
    });
  });
})();

/* Footer: groepen open op desktop, dicht op mobiel */
(function () {
  var mq = window.matchMedia('(min-width: 800px)');
  function set() { document.querySelectorAll('[data-fopen]').forEach(function (d) { d.open = mq.matches; }); }
  set(); if (mq.addEventListener) mq.addEventListener('change', set);
  document.querySelectorAll('[data-fopen] > summary').forEach(function (s) { s.addEventListener('click', function (e) { if (mq.matches) e.preventDefault(); }); });
})();
