/* Alessandro Terreno — interazioni.
   Tutto è un miglioramento: senza JS o con "riduci movimento" il sito resta completo. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* 1. Ingressi: righe dei titoli, blocchi, foto che si scoprono */
  var targets = document.querySelectorAll('[data-reveal], [data-wipe], .line, [data-lines]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        (e.target.__targets || [e.target]).forEach(function (t) { t.classList.add('is-in'); });
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    targets.forEach(function (t) {
      /* clip-path nasconde l'elemento anche all'observer: per le foto osservo il contenitore */
      var watch = t.hasAttribute('data-wipe') ? t.parentElement : t;
      (watch.__targets = watch.__targets || []).push(t);
      if (watch !== t) io.observe(watch); else io.observe(t);
    });
  } else {
    targets.forEach(function (t) { t.classList.add('is-in'); });
  }

  /* 2. Testo che si accende parola per parola mentre scorri */
  var ignite = document.querySelector('.ignite');
  if (ignite && !reduce) {
    var words = ignite.textContent.trim().split(/\s+/);
    ignite.setAttribute('aria-label', ignite.textContent.trim());
    ignite.innerHTML = words.map(function (w) { return '<span class="w" aria-hidden="true">' + w + '</span>'; }).join(' ');
    var spans = ignite.querySelectorAll('.w');
    var lit = function () {
      var r = ignite.getBoundingClientRect();
      var vh = window.innerHeight;
      var p = (vh * 0.85 - r.top) / (r.height + vh * 0.35);
      var n = Math.round(Math.max(0, Math.min(1, p)) * spans.length);
      spans.forEach(function (s, i) { s.classList.toggle('on', i < n); });
    };
    window.addEventListener('scroll', function () { requestAnimationFrame(lit); }, { passive: true });
    lit();
  }

  /* 3. Sfondo dell'apertura che scorre più lento della pagina */
  var bg = document.querySelector('.hero__bg, .hero__photo');
  if (bg && !reduce) {
    var move = function () {
      var y = Math.min(window.scrollY, window.innerHeight);
      bg.style.transform = 'translate3d(0,' + (y * 0.25).toFixed(1) + 'px,0)';
    };
    window.addEventListener('scroll', function () { requestAnimationFrame(move); }, { passive: true });
  }

  /* 4. Anteprima foto che segue il cursore sulla lista dei ruoli */
  var list = document.querySelector('[data-preview]');
  if (list && fine && !reduce) {
    var box = document.createElement('div');
    box.className = 'cursor-preview';
    box.setAttribute('aria-hidden', 'true');
    var items = list.querySelectorAll('[data-img]');
    items.forEach(function (it) {
      var img = document.createElement('img');
      img.src = it.getAttribute('data-img'); img.alt = '';
      box.appendChild(img);
    });
    document.body.appendChild(box);
    var imgs = box.querySelectorAll('img');
    var x = 0, y = 0, cx = 0, cy = 0, raf = null;
    var tick = function () {
      cx += (x - cx) * 0.16; cy += (y - cy) * 0.16;
      box.style.left = cx + 'px'; box.style.top = cy + 'px';
      raf = Math.abs(x - cx) + Math.abs(y - cy) > 0.5 ? requestAnimationFrame(tick) : null;
    };
    list.addEventListener('mousemove', function (e) {
      x = e.clientX + 24; y = e.clientY;
      if (!box.classList.contains('is-on')) { cx = x; cy = y; }
      if (!raf) raf = requestAnimationFrame(tick);
    });
    items.forEach(function (it, i) {
      it.addEventListener('mouseenter', function () {
        imgs.forEach(function (im, j) { im.classList.toggle('is-active', i === j); });
        box.classList.add('is-on');
      });
    });
    list.addEventListener('mouseleave', function () { box.classList.remove('is-on'); });
  }

  /* 5. Galleria: frecce, tastiera e trascinamento */
  document.querySelectorAll('[data-strip]').forEach(function (strip) {
    var step = function (dir) {
      var f = strip.querySelector('figure');
      var w = f ? f.getBoundingClientRect().width + 12 : 300;
      strip.scrollBy({ left: dir * w, behavior: reduce ? 'auto' : 'smooth' });
    };
    var root = strip.closest('section');
    var prev = root.querySelector('[data-prev]'), next = root.querySelector('[data-next]');
    if (prev) prev.addEventListener('click', function () { step(-1); });
    if (next) next.addEventListener('click', function () { step(1); });
    strip.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); step(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); }
    });
    var down = false, sx = 0, sl = 0;
    strip.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse') return;
      down = true; sx = e.clientX; sl = strip.scrollLeft; strip.classList.add('is-drag');
    });
    window.addEventListener('pointermove', function (e) { if (down) strip.scrollLeft = sl - (e.clientX - sx); });
    window.addEventListener('pointerup', function () { if (down) { down = false; strip.classList.remove('is-drag'); } });
  });

  /* 6. Box feedback.
     Con data-endpoint (app web Apps Script, vedi feedback-backend/) invia lì;
     altrimenti prepara l'email nel programma di posta. */
  var form = document.getElementById('feedback-form');
  if (form) {
    var status = form.querySelector('.form-status');
    var button = form.querySelector('button[type="submit"]');
    var say = function (text, kind) { status.textContent = text; status.className = 'form-status' + (kind ? ' is-' + kind : ''); };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var data = new FormData(form);
      if (data.get('_gotcha')) return;
      var nome = (data.get('nome') || '').trim();
      var msg = (data.get('messaggio') || '').trim();
      var email = (data.get('email') || '').trim();
      var emailField = form.elements.email;
      if (!nome) { say('Manca il tuo nome.', 'error'); form.elements.nome.focus(); return; }
      if (!msg) { say('Scrivi qualche riga prima di inviare.', 'error'); form.elements.messaggio.focus(); return; }
      if (email && !emailField.checkValidity()) { say('L’indirizzo email non sembra corretto.', 'error'); emailField.focus(); return; }
      var endpoint = form.dataset.endpoint;
      if (!endpoint) {
        var voto = data.get('voto');
        var body = msg + '\n\n' + (voto ? 'Voto: ' + voto + '/5\n' : '') + 'Pubblicabile sul sito: ' + (data.get('pubblica') ? 'sì' : 'no') + '\n— ' + nome + (email ? ' (' + email + ')' : '');
        window.location.href = 'mailto:' + form.dataset.mailto + '?subject=' + encodeURIComponent('Feedback dal sito — ' + nome) + '&body=' + encodeURIComponent(body);
        say('Ho preparato l’email nel tuo programma di posta: controlla e premi «Invia». Se non si è aperto, scrivi a ' + form.dataset.mailto + '.', 'ok');
        return;
      }
      button.disabled = true;
      say('Invio in corso…');
      // URLSearchParams = richiesta semplice: niente preflight CORS verso Apps Script
      fetch(endpoint, { method: 'POST', body: new URLSearchParams(data) })
        .then(function (r) { return r.json(); })
        .then(function (res) {
          if (!res || !res.ok) throw new Error('rifiutato');
          form.reset();
          say('Grazie, ' + nome.split(' ')[0] + '. Ho ricevuto il tuo feedback.', 'ok');
        })
        .catch(function () { say('Qualcosa non è andato. Riprova tra poco, oppure scrivimi a ' + form.dataset.mailto + '.', 'error'); })
        .finally(function () { button.disabled = false; });
    });
  }
})();

/* Galleria: striscia di foto con frecce, trascinamento e contatore */
(function () {
  var cf = document.querySelector('.cf');
  if (!cf) return;
  var track = cf.querySelector('.cf__track');
  var items = [].slice.call(track.children);
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var prev = document.querySelector('[data-cf="prev"]');
  var next = document.querySelector('[data-cf="next"]');
  var now = document.querySelector('[data-cf-now]');
  var bar = cf.querySelector('.cf__progress span');
  var pad = function () { return parseFloat(getComputedStyle(track).paddingLeft) || 0; };

  function current() {
    var x = track.scrollLeft + pad(), best = 0, dist = Infinity;
    items.forEach(function (el, i) { var d = Math.abs(el.offsetLeft - x); if (d < dist) { dist = d; best = i; } });
    return best;
  }
  function goTo(i) {
    i = Math.max(0, Math.min(items.length - 1, i));
    track.scrollTo({ left: items[i].offsetLeft - pad(), behavior: reduce ? 'auto' : 'smooth' });
  }
  function update() {
    var max = track.scrollWidth - track.clientWidth;
    var p = max > 0 ? track.scrollLeft / max : 0;
    var c = p > 0.995 ? items.length - 1 : current();
    now.textContent = String(c + 1).padStart(2, '0');
    bar.style.width = (Math.max(p, 1 / items.length) * 100).toFixed(2) + '%';
    prev.disabled = track.scrollLeft < 4;
    next.disabled = track.scrollLeft > max - 4;
  }
  var raf = 0;
  track.addEventListener('scroll', function () { cancelAnimationFrame(raf); raf = requestAnimationFrame(update); }, { passive: true });
  window.addEventListener('resize', update);
  prev.addEventListener('click', function () { goTo(current() - 1); });
  next.addEventListener('click', function () { goTo(current() + 1); });
  track.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { e.preventDefault(); goTo(current() + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); goTo(current() - 1); }
  });

  var down = false, x0 = 0, s0 = 0;
  track.addEventListener('pointerdown', function (e) {
    if (e.pointerType !== 'mouse') return;
    down = true; x0 = e.clientX; s0 = track.scrollLeft; track.classList.add('is-drag');
  });
  window.addEventListener('pointermove', function (e) { if (down) track.scrollLeft = s0 - (e.clientX - x0); });
  window.addEventListener('pointerup', function () {
    if (!down) return;
    down = false; track.classList.remove('is-drag'); goTo(current());
  });
  update();
})();

/* Header sopra le sezioni blu: niente blend, bianco pieno */
(() => {
  const header = document.querySelector('.site-header');
  const fires = document.querySelectorAll('.fire');
  if (!header || !fires.length) return;
  let ticking = false;
  const check = () => {
    ticking = false;
    const y = header.getBoundingClientRect().bottom - 16;
    let on = false;
    fires.forEach((el) => { const r = el.getBoundingClientRect(); if (r.top <= y && r.bottom >= y) on = true; });
    header.classList.toggle('on-fire', on);
  };
  const ask = () => { if (!ticking) { ticking = true; requestAnimationFrame(check); } };
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  check();
})();

/* Striscia dei feedback: legge i feedback approvati (JSON) e resta nascosta se non ce ne sono.
   Formato: [{"nome":"Mario Rossi","voto":5,"testo":"…","data":"2026-12"}] */
(function () {
  var box = document.querySelector('[data-voci-src]');
  if (!box) return;
  var track = box.querySelector('.voci__track');
  var mesi = ['gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre'];
  var breve = function (nome) {
    var p = String(nome || '').trim().split(/\s+/);
    return p.length > 1 ? p[0] + ' ' + p[p.length - 1].charAt(0).toUpperCase() + '.' : p[0];
  };
  var quando = function (d) {
    var m = /^(\d{4})-(\d{2})/.exec(d || '');
    return m ? mesi[+m[2] - 1] + ' ' + m[1] : '';
  };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function naviga(tot) {
    var nav = box.querySelector('.voci__nav');
    var items = [].slice.call(track.children);
    var prev = nav.querySelector('[data-voci="prev"]'), next = nav.querySelector('[data-voci="next"]');
    var now = nav.querySelector('[data-voci-now]');
    var pad = function () { return parseFloat(getComputedStyle(track).paddingLeft) || 0; };
    var two = function (n) { return (n < 10 ? '0' : '') + n; };
    nav.querySelector('[data-voci-tot]').textContent = two(tot);
    var current = function () {
      var x = track.scrollLeft + pad(), best = 0, dist = Infinity;
      items.forEach(function (el, i) { var d = Math.abs(el.offsetLeft - x); if (d < dist) { dist = d; best = i; } });
      return best;
    };
    var goTo = function (i) {
      i = Math.max(0, Math.min(items.length - 1, i));
      track.scrollTo({ left: items[i].offsetLeft - pad(), behavior: reduce ? 'auto' : 'smooth' });
    };
    var update = function () {
      var max = track.scrollWidth - track.clientWidth;
      nav.hidden = max < 4;
      var atEnd = track.scrollLeft >= max - 4;
      now.textContent = two(atEnd ? items.length : current() + 1);
      prev.disabled = track.scrollLeft <= 4;
      next.disabled = atEnd;
    };
    prev.addEventListener('click', function () { goTo(current() - 1); });
    next.addEventListener('click', function () { goTo(current() + 1); });
    track.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); goTo(current() + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); goTo(current() - 1); }
    });
    var down = false, sx = 0, sl = 0;
    track.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse') return;
      down = true; sx = e.clientX; sl = track.scrollLeft; track.classList.add('is-drag');
    });
    window.addEventListener('pointermove', function (e) { if (down) track.scrollLeft = sl - (e.clientX - sx); });
    window.addEventListener('pointerup', function () {
      if (!down) return;
      down = false; track.classList.remove('is-drag'); goTo(current());
    });
    track.addEventListener('scroll', function () { requestAnimationFrame(update); }, { passive: true });
    addEventListener('resize', update);
    update();
  }
  fetch(box.dataset.vociSrc, { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.json() : []; })
    .then(function (list) {
      list = (Array.isArray(list) ? list : []).filter(function (f) { return f && f.testo && f.nome; });
      if (!list.length) return;
      list.forEach(function (f) {
        var li = document.createElement('li'); li.className = 'voce';
        var q = document.createElement('blockquote'); q.className = 'voce__testo';
        var t = String(f.testo).trim(); q.textContent = t.length > 320 ? t.slice(0, 317).trim() + '…' : t;
        var meta = document.createElement('p'); meta.className = 'voce__meta';
        var who = document.createElement('span'); who.className = 'voce__nome'; who.textContent = breve(f.nome);
        meta.appendChild(who);
        var extra = [f.voto ? f.voto + '/5' : '', quando(f.data)].filter(Boolean).join(' · ');
        if (extra) { var e = document.createElement('span'); e.textContent = extra; meta.appendChild(e); }
        li.appendChild(q); li.appendChild(meta); track.appendChild(li);
      });
      if (list.some(function (f) { return f.esempio; })) {
        var note = box.querySelector('.voci__note');
        if (note) { note.textContent = 'Anteprima con feedback di esempio: testi e nomi non sono reali.'; note.classList.add('is-esempio'); }
      }
      box.hidden = false;
      naviga(list.length);
    })
    .catch(function () {});
})();
