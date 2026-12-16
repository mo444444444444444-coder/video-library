/* بحث المكتبة الرئيسية — يدور في كل الكروت بكل الأقسام */
(function () {
  var IDX_URL = 'https://mo444444444444444-coder.github.io/video-library/search-index.json';
  var items = null, loading = false, normed = null;

  function norm(s) {
    return (s || '')
      .replace(/[\u064B-\u0652\u0670\u0640]/g, '')
      .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه')
      .replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').replace(/ء/g, '')
      .replace(/[٠-٩]/g, function (d) { return String(d.charCodeAt(0) - 0x0660); })
      .replace(/\s+/g, ' ').trim().toLowerCase();
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]; }); }

  var css = ''
    + '.hsearch{position:sticky;top:46px;z-index:19;background:var(--bg);padding:10px 12px 8px;border-bottom:1px solid rgba(42,67,115,.55)}'
    + '.hsearch .wrap{max-width:560px;margin:0 auto}'
    + '.hsearch input{width:100%;min-height:48px;border-radius:12px;border:1px solid var(--line);background:#0e2044;color:var(--ink);font:inherit;font-size:16px;padding:10px 14px}'
    + '.hsearch input::placeholder{color:#8b9ab3}'
    + '.hsearch .hint{display:block;margin:6px 2px 0;font-size:12.5px;color:var(--dim);min-height:18px}'
    + '.hres{max-width:560px;margin:0 auto;padding:0 12px;display:grid;gap:10px}'
    + '.hres.hide{display:none}'
    + '.hit{display:flex;gap:10px;align-items:center;padding:8px;background:var(--bg2);border:1px solid var(--line);border-radius:14px}'
    + '.hit .th{flex:none;width:74px;height:74px;border-radius:10px;overflow:hidden;background:#081426}'
    + '.hit .th img{display:block;width:100%;height:100%;object-fit:cover}'
    + '.hit .tx{flex:1;min-width:0}'
    + '.hit .tx b{display:block;font-size:14.5px;line-height:1.5;color:var(--ink);font-weight:700}'
    + '.hit .tx i{display:block;font-style:normal;font-size:12px;color:var(--gold2);margin-top:2px}'
    + '.hit .go{flex:none;min-height:44px;display:inline-flex;align-items:center;padding:0 14px;border-radius:11px;background:var(--gold);color:#1b1200;font-weight:800;font-size:13.5px;text-decoration:none}'
    + '.hres .more{width:100%;min-height:46px;border-radius:12px;border:1px solid var(--gold);background:transparent;color:var(--gold);font:inherit;font-weight:800;cursor:pointer}'
    + '.secs.secs-hide,.gtitle.secs-hide{display:none}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var box = document.createElement('div');
  box.className = 'hsearch';
  box.innerHTML = '<div class="wrap"><input id="hq" type="search" inputmode="search" autocomplete="off" '
    + 'placeholder="ابحث باسم الحلقة أو الفيديو…" aria-label="بحث في المكتبة"><span class="hint" id="hqHint"></span></div>';
  var head = document.querySelector('header.head');
  head.parentNode.insertBefore(box, head.nextSibling);

  var res = document.createElement('div');
  res.className = 'hres hide';
  box.parentNode.insertBefore(res, box.nextSibling);

  var q = document.getElementById('hq'), hint = document.getElementById('hqHint');
  var SHOW = 30, shown = SHOW, cur = [];

  function load() {
    if (items || loading) return;
    loading = true; hint.textContent = 'بيحمّل الفهرس…';
    fetch(IDX_URL).then(function (r) { return r.json(); }).then(function (j) {
      items = j; normed = items.map(function (x) { return norm(x.t) + ' ' + norm(x.s); });
      loading = false; if (q.value.trim()) run();
    }).catch(function () { loading = false; hint.textContent = 'تعذّر تحميل الفهرس، جرّب تاني.'; });
  }

  function sections() {
    var out = [];
    document.querySelectorAll('h2.gtitle').forEach(function (h) { out.push(h); });
    return out;
  }
  function hideAllSections(on) {
    var nodes = document.querySelectorAll('main.grid, main.list, .secs, .docs');
    nodes.forEach(function (n) { n.classList.toggle('secs-hide', on); });
    sections().forEach(function (h) { h.classList.toggle('secs-hide', on); });
    var foot = document.querySelector('footer.foot'); if (foot) foot.classList.toggle('secs-hide', on);
  }

  function render() {
    var parts = [], list = cur.slice(0, shown);
    list.forEach(function (x) {
      parts.push('<a class="hit" href="' + esc(x.d || x.i) + '"' + (x.d ? ' download' : '') + '>'
        + '<span class="th">' + (x.i ? '<img loading="lazy" src="' + esc(x.i) + '" alt="">' : '') + '</span>'
        + '<span class="tx"><b>' + esc(x.t) + '</b><i>' + esc(x.s) + '</i></span>'
        + '<span class="go">' + (x.d ? 'تحميل' : 'فتح') + '</span></a>');
    });
    if (cur.length > shown) parts.push('<button class="more" type="button">عرض المزيد (' + (cur.length - shown) + ')</button>');
    res.innerHTML = parts.join('');
    res.classList.remove('hide');
    var m = res.querySelector('.more');
    if (m) m.addEventListener('click', function () { shown += 30; render(); });
  }

  function run() {
    var t = norm(q.value);
    if (!t) { res.classList.add('hide'); res.innerHTML = ''; hideAllSections(false); hint.textContent = ''; return; }
    if (!items) { load(); return; }
    cur = []; shown = SHOW;
    for (var i = 0; i < items.length; i++) { if (normed[i].indexOf(t) >= 0) cur.push(items[i]); }
    hideAllSections(true);
    if (!cur.length) { res.classList.add('hide'); res.innerHTML = ''; hint.textContent = 'مفيش نتايج لـ«' + q.value.trim() + '»'; return; }
    hint.textContent = cur.length + ' نتيجة';
    render();
  }

  var tm;
  q.addEventListener('input', function () { clearTimeout(tm); tm = setTimeout(run, 120); });
  q.addEventListener('focus', load);
  q.addEventListener('search', run);
})();
