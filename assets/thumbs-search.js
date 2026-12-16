/* بحث أغلفة الحلقات — يفلتر كروت الأغلفة بالاسم */
(function () {
  function norm(s) {
    return (s || '')
      .replace(/[\u064B-\u0652\u0670\u0640]/g, '')
      .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه')
      .replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').replace(/ء/g, '')
      .replace(/[٠-٩]/g, function (d) { return String(d.charCodeAt(0) - 0x0660); })
      .replace(/\s+/g, ' ').trim().toLowerCase();
  }
  var st = document.createElement('style');
  st.textContent = ''
    + '.tsbar{position:sticky;top:0;z-index:30;background:#0b1020;padding:10px 12px 8px;border-bottom:1px solid #1f2b47}'
    + '.tsbar .wrap{max-width:1200px;margin:0 auto}'
    + '.tsbar input{width:100%;min-height:48px;border-radius:12px;border:1px solid #2a3556;background:#131c33;color:#eef2f8;font:inherit;font-size:16px;padding:10px 14px}'
    + '.tsbar input::placeholder{color:#8496b3}'
    + '.tsbar .hint{display:block;margin:6px 2px 0;font-size:13px;color:#9fb0c8;min-height:18px}'
    + 'section.tsempty{display:none}';
  document.head.appendChild(st);

  var bar = document.createElement('div');
  bar.className = 'tsbar';
  bar.innerHTML = '<div class="wrap"><input id="tq" type="search" inputmode="search" autocomplete="off" '
    + 'placeholder="اكتب اسم الحلقة… مثال: الإيجار" aria-label="بحث في أغلفة الحلقات"><span class="hint" id="tqHint"></span></div>';
  var nav = document.querySelector('nav.chips');
  nav.parentNode.insertBefore(bar, nav.nextSibling);

  var q = document.getElementById('tq'), hint = document.getElementById('tqHint');
  var cards = [].map.call(document.querySelectorAll('article.card'), function (c) {
    var h = c.querySelector('h2');
    var t = c.querySelector('.ttl');
    return { el: c, k: norm((h ? h.textContent : '') + ' ' + (t ? t.textContent : '')) };
  });
  var secs = [].map.call(document.querySelectorAll('section'), function (s) { return s; });

  function run() {
    var t = norm(q.value);
    if (!t) {
      cards.forEach(function (c) { c.el.classList.remove('hide'); });
      secs.forEach(function (s) { s.classList.remove('tsempty'); });
      hint.textContent = '';
      return;
    }
    var n = 0;
    cards.forEach(function (c) {
      var ok = c.k.indexOf(t) >= 0;
      c.el.classList.toggle('hide', !ok);
      if (ok) n++;
    });
    secs.forEach(function (s) {
      var any = s.querySelector('article.card:not(.hide)');
      s.classList.toggle('tsempty', !any);
    });
    hint.textContent = n ? n + ' غلاف' : 'مفيش غلاف بالاسم ده';
  }
  var tm;
  q.addEventListener('input', function () { clearTimeout(tm); tm = setTimeout(run, 100); });
  q.addEventListener('search', run);
})();
