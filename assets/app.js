(function () {
  // ---- Google Tag Manager events: phone clicks, WhatsApp clicks and form submits
  window.dataLayer = window.dataLayer || [];
  document.addEventListener('click', function (e) {
    var l = e.target.closest && e.target.closest('a[href]'); if (!l) return;
    var h = l.getAttribute('href') || '', ev = '';
    if (h.indexOf('tel:') === 0) ev = 'phone_click'; else if (h.indexOf('wa.me/') > -1) ev = 'whatsapp_click';
    if (ev) window.dataLayer.push({ event: ev, link_url: h.split('?')[0], page_path: location.pathname });
  });

  // ---- hero slider (only when there is more than one slide)
  var s = [].slice.call(document.querySelectorAll('.hs')),
      x = [].slice.call(document.querySelectorAll('.ht')),
      d = [].slice.call(document.querySelectorAll('.dot')),
      h = document.querySelector('.hero'), i = 0, tm, x0 = 0;
  if (s.length > 1 && h) {
    var hb = document.querySelector('.hblur');
    var go = function (n) {
      i = (n + s.length) % s.length;
      if (hb) hb.style.backgroundImage = 'url(' + s[i].src + ')';
      s.forEach(function (e, k) { e.classList.toggle('on', k === i); });
      if (x.length === s.length) x.forEach(function (e, k) { e.classList.toggle('on', k === i); });
      d.forEach(function (e, k) { e.classList.toggle('on', k === i); e.setAttribute('aria-current', k === i ? 'true' : 'false'); });
    };
    var stop = function () { clearInterval(tm); };
    var play = function () {
      stop();
      if (window.matchMedia('(prefers-reduced-motion:reduce)').matches) return;
      tm = setInterval(function () { go(i + 1); }, 6000);
    };
    d.forEach(function (e, k) { e.addEventListener('click', function () { go(k); play(); }); });
    h.addEventListener('mouseenter', stop); h.addEventListener('mouseleave', play);
    h.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    h.addEventListener('touchend', function (e) {
      var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) { go(i + (dx < 0 ? 1 : -1)); play(); }
    });
    go(0); play();
  }

  // ---- marquee: duplicate the list for a seamless loop
  document.querySelectorAll('.track').forEach(function (t) {
    var c = t.firstElementChild.cloneNode(true); c.setAttribute('aria-hidden', 'true'); t.appendChild(c);
  });

  // ---- mobile menu
  var b = document.getElementById('menu'), n = document.getElementById('mainnav');
  if (b && n) {
    var t = function (o) {
      n.classList.toggle('open', o); b.setAttribute('aria-expanded', o);
      b.setAttribute('aria-label', o ? 'Close menu' : 'Open menu');
    };
    b.addEventListener('click', function () { t(!n.classList.contains('open')); });
    n.addEventListener('click', function (e) { if (e.target.tagName === 'A') t(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') t(false); });
  }

  // ---- WhatsApp quote form (validates, then opens WhatsApp with a formatted message)
  var f = document.getElementById('f');
  if (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var g = function (k) { return (new FormData(f).get(k) || '').toString().trim(); };
      var err = document.getElementById('ferr');
      var name = g('n'), svc = g('s'), pick = g('p');
      var tyre = !!f.dataset.tyre;
      if (tyre) svc = f.dataset.svc;
      if (!f.dataset.wa) {
        err.textContent = 'WhatsApp number placeholder has not been configured.';
        err.hidden = false; return;
      }
      if (!svc) svc = 'Car recovery';
      if (tyre ? (!name || !pick) : !pick) {
        err.textContent = tyre ? 'Please enter your name and your location.' : 'Please enter your pick-up location.';
        err.hidden = false; return;
      }
      err.hidden = true;
      var lines = ['Hello ' + f.dataset.brand + ',', 'Service: ' + svc, 'Name: ' + (name || 'Not provided')];
      if (tyre) {
        lines.push('Location: ' + pick);
        lines.push('Vehicle brand: ' + (g('b') || 'Not provided'));
        var w = g('w'), p = g('r'), r = g('d'), size = 'Not provided';
        if (w === 'Not sure') size = 'Not sure';
        else if (w && p && r) size = w + '/' + p + ' R' + r;
        else if (w || p || r) size = [w && 'Width ' + w, p && 'Profile ' + p, r && 'Rim R' + r].filter(Boolean).join(', ');
        lines.push('Tyre size: ' + size);
        lines.push('Number of tyres: ' + (g('q') || 'Not provided'));
      } else {
        lines.push('Pick-up: ' + pick);
        lines.push('Drop-off: ' + (g('d') || 'To be confirmed'));
        lines.push('Vehicle: ' + (g('v') || 'Not provided'));
      }
      if (g('m')) lines.push('Details: ' + g('m'));
      if (f.dataset.loc) lines.splice(1, 0, 'Emirate/area page: ' + f.dataset.loc);
      window.dataLayer.push({ event: 'whatsapp_form_submit', page_path: location.pathname, service: svc });
      window.open('https://wa.me/' + f.dataset.wa + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  }
})();
