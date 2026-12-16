/* مكتبة الفيديو — تصفّح بالسور (يُحمّل بعد lib.js)
   يبني شريط أسماء السور من محتوى الكروت نفسها، بترتيب المصحف،
   والحلقات جوه السورة بترتيب الآيات. الفلترة على الكروت الموجودة بس. */
(function () {
  'use strict';

  var SURAHS = ['الفاتحة','البقرة','آل عمران','النساء','المائدة','الأنعام','الأعراف','الأنفال','التوبة','يونس',
  'هود','يوسف','الرعد','إبراهيم','الحجر','النحل','الإسراء','الكهف','مريم','طه',
  'الأنبياء','الحج','المؤمنون','النور','الفرقان','الشعراء','النمل','القصص','العنكبوت','الروم',
  'لقمان','السجدة','الأحزاب','سبأ','فاطر','يس','الصافات','ص','الزمر','غافر',
  'فصلت','الشورى','الزخرف','الدخان','الجاثية','الأحقاف','محمد','الفتح','الحجرات','ق',
  'الذاريات','الطور','النجم','القمر','الرحمن','الواقعة','الحديد','المجادلة','الحشر','الممتحنة',
  'الصف','الجمعة','المنافقون','التغابن','الطلاق','التحريم','الملك','القلم','الحاقة','المعارج',
  'نوح','الجن','المزمل','المدثر','القيامة','الإنسان','المرسلات','النبأ','النازعات','عبس',
  'التكوير','الانفطار','المطففين','الانشقاق','البروج','الطارق','الأعلى','الغاشية','الفجر','البلد',
  'الشمس','الليل','الضحى','الشرح','التين','العلق','القدر','البينة','الزلزلة','العاديات',
  'القارعة','التكاثر','العصر','الهمزة','الفيل','قريش','الماعون','الكوثر','الكافرون','النصر',
  'المسد','الإخلاص','الفلق','الناس'];

  var AR = '\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669';

  function norm(s) {
    s = (s || '').replace(/[\u064B-\u0652\u0670\u0640]/g, '');
    s = s.replace(/[\u0623\u0625\u0622\u0671]/g, '\u0627')
         .replace(/\u0649/g, '\u064A').replace(/\u0629/g, '\u0647');
    return s.replace(/\s+/g, ' ').trim();
  }
  function toAr(n) {
    return String(n).replace(/[0-9]/g, function (d) { return AR.charAt(+d); });
  }
  function toInt(s) {
    if (!s) return null;
    var t = String(s).replace(/[\u0660-\u0669]/g, function (d) {
      return String(d.charCodeAt(0) - 0x0660);
    }).replace(/[^0-9]/g, '');
    if (!t) return null;
    var n = parseInt(t, 10);
    return isNaN(n) ? null : n;
  }

  var NAMES = SURAHS.map(norm);
  var NAMERE = NAMES.map(function (n) {
    return new RegExp('\u0633\u0648\u0631\u0647\\s+' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\u0600-\\u06FF])');
  });

  var AYAH = [
    /\(\s*([\u0660-\u0669]+)\s*[-\u2013\u2212]\s*([\u0660-\u0669]+)\s*\)/,
    /\u0627\u064A\u0627\u062A?\s*([\u0660-\u0669]+)\s*(?:[-\u2013\u2212]|\u0627\u0644\u064A|\u0627\u0644\u0649)\s*([\u0660-\u0669]+)/,
    /\u0645\u0646\s*([\u0660-\u0669]+)\s*(?:\u0627\u0644\u064A|\u0627\u0644\u0649)\s*([\u0660-\u0669]+)/,
    /\(\s*([\u0660-\u0669]+)\s*\)/,
    /\u0627\u064A\u0627\u062A?\s*([\u0660-\u0669]+)/
  ];

  function surahOf(txt) {
    var best = -1, bestLen = 0;
    for (var i = 0; i < NAMERE.length; i++) {
      var m = NAMERE[i].exec(txt);
      if (m && m[0].length > bestLen) { best = i; bestLen = m[0].length; }
    }
    return best;
  }
  function ayahOf(txt) {
    for (var i = 0; i < AYAH.length; i++) {
      var m = AYAH[i].exec(txt);
      if (m) { var n = toInt(m[1]); if (n !== null) return n; }
    }
    return null;
  }

  function init() {
    var grid = document.getElementById('grid');
    if (!grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll('section.ep, article.card'));
    if (cards.length < 40) return;
    if (grid.getAttribute('data-surah-browse') === '1') return;
    grid.setAttribute('data-surah-browse', '1');

    var groups = {}, order = [], unknown = [];
    cards.forEach(function (el, i) {
      el.__i = i;
      var h = el.querySelector('h2');
      var t = h ? h.cloneNode(true) : null;
      if (t) { var n0 = t.querySelector('.num'); if (n0) n0.remove(); }
      var txt = norm((t ? t.textContent : '') + ' ' + (el.querySelector('.note') ? el.querySelector('.note').textContent : '') + ' ' + (el.querySelector('img') ? (el.querySelector('img').getAttribute('alt') || '') : ''));
      var s = surahOf(txt);
      el.__s = s;
      el.__a = ayahOf(txt);
      if (s < 0) { unknown.push(el); return; }
      if (!groups[s]) { groups[s] = []; order.push(s); }
      groups[s].push(el);
    });
    if (!order.length) return;
    order.sort(function (a, b) { return a - b; });

    var css = ''
      + '.schips-wrap{position:relative;max-width:560px;margin:0 auto;position:sticky;top:110px;z-index:23;background:var(--bg)}'
      + '.schips{display:flex;gap:8px;overflow-x:auto;padding:10px 12px 6px;max-width:100%;margin:0;'
      + 'scrollbar-width:none}'
      + '.schips::-webkit-scrollbar{display:none}'
      + '.sfade{position:absolute;top:0;bottom:6px;left:0;width:72px;pointer-events:none;'
      + 'background:linear-gradient(to right,var(--bg) 52%,rgba(11,26,51,0));'
      + 'opacity:0;transition:opacity .18s}'
      + '.schips-wrap.has-more .sfade{opacity:1}'
      + '.snext{position:absolute;left:7px;top:50%;transform:translateY(-50%);'
      + 'width:32px;height:32px;min-width:32px;min-height:32px;max-width:32px;max-height:32px;'
      + 'border-radius:999px;border:1px solid var(--line);background:#17325e;color:var(--gold2);'
      + 'display:grid;place-items:center;font-size:17px;font-weight:800;line-height:1;cursor:pointer;'
      + 'padding:0;margin:0;direction:ltr;opacity:0;transition:opacity .18s;box-shadow:0 2px 8px rgba(0,0,0,.35)}'
      + '.schips-wrap.has-more .snext{opacity:1}'
      + '.schips-wrap:not(.has-more) .snext{pointer-events:none}'
      + '.sstart{position:absolute;top:0;bottom:6px;right:0;width:40px;pointer-events:none;'
      + 'background:linear-gradient(to left,var(--bg) 30%,rgba(11,26,51,0));opacity:0;transition:opacity .18s}'
      + '.schips-wrap.start .sstart{opacity:1}'
      + '.schips .chip{flex:none;min-height:40px;padding:8px 13px;border-radius:999px;border:1px solid var(--line);'
      + 'background:#122a52;color:#cfdcf2;font:inherit;font-size:14px;font-weight:700;cursor:pointer;white-space:nowrap}'
      + '.schips .chip.on{background:var(--gold);color:#1b1200;border-color:var(--gold)}'
      + '.schips .chip b{font-weight:800;opacity:.75;margin-inline-start:6px;font-size:12px}'
      + '.surah-lead{max-width:560px;margin:2px auto 0;padding:0 14px;color:var(--dim);font-size:13px;text-align:center}'
      + '@media(min-width:620px){.schips-wrap{max-width:900px}}';
    var st = document.createElement('style');
    st.textContent = css;
    document.head.appendChild(st);

    var wrap = document.createElement('div');
    wrap.className = 'schips';
    wrap.setAttribute('role', 'group');
    wrap.setAttribute('aria-label', '\u0627\u062E\u062A\u0631 \u0633\u0648\u0631\u0629');
    var chips = [];

    function chip(label, count, idx) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'chip';
      b.setAttribute('data-s', String(idx));
      b.innerHTML = label + (count ? '<b>' + toAr(count) + '</b>' : '');
      b.addEventListener('click', function () {
        if (active === null && idx !== null) snapshot();
        chips.forEach(function (o) { o.classList.remove('on'); });
        b.classList.add('on');
        active = idx;
        apply();
      });
      chips.push(b);
      wrap.appendChild(b);
      return b;
    }

    var active = null;
    chip('\u0627\u0644\u0643\u0644', cards.length, null).classList.add('on');
    order.forEach(function (s) { chip(SURAHS[s], groups[s].length, s); });
    if (unknown.length) chip('\u063A\u064A\u0631 \u0645\u062D\u062F\u062F', unknown.length, -1);

    var outer = document.createElement('div');
    outer.className = 'schips-wrap';
    outer.appendChild(wrap);
    var fade = document.createElement('i');
    fade.className = 'sfade';
    fade.setAttribute('aria-hidden', 'true');
    var snext = document.createElement('button');
    snext.type = 'button';
    snext.className = 'snext';
    snext.setAttribute('aria-label', '\u0627\u0644\u0633\u0648\u0631 \u0627\u0644\u062a\u0627\u0644\u064a\u0629');
    snext.textContent = '\u2039';
    snext.addEventListener('click', function (e) {
      e.preventDefault();
      var step = Math.round(wrap.clientWidth * 0.72);
      wrap.scrollLeft -= step;
      setTimeout(syncFade, 260);
    });
    var sstart = document.createElement('i');
    sstart.className = 'sstart';
    sstart.setAttribute('aria-hidden', 'true');
    outer.appendChild(sstart);
    outer.appendChild(fade);
    outer.appendChild(snext);

    var tools = document.querySelector('.tools');
    var libchips = document.querySelector('.chips');
    var anchor = libchips || tools;
    if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(outer, anchor.nextSibling);
    else grid.parentNode.insertBefore(outer, grid);

    function syncFade() {
      var max = wrap.scrollWidth - wrap.clientWidth;
      var pos = Math.abs(wrap.scrollLeft);
      outer.classList.toggle('has-more', max > 8 && pos < max - 4);
      outer.classList.toggle('start', pos > 4);
    }
    wrap.addEventListener('scroll', syncFade, { passive: true });
    window.addEventListener('resize', syncFade);
    setTimeout(syncFade, 60);
    syncFade();

    var countEl = document.getElementById('epcount') || document.querySelector('.head .count');
    var baseCount = countEl ? countEl.textContent.trim() : '';

    var snap = null;
    function snapshot() {
      snap = { hidden: cards.filter(function (el) { return el.classList.contains('hide'); }),
               more: (document.getElementById('more') || {}).className || '' };
    }
    function restore() {
      var frag = document.createDocumentFragment();
      cards.slice().sort(function (a, b) { return a.__i - b.__i; }).forEach(function (el) { frag.appendChild(el); });
      grid.appendChild(frag);
      if (snap) {
        cards.forEach(function (el) { el.classList.remove('hide'); });
        snap.hidden.forEach(function (el) { el.classList.add('hide'); });
        var m = document.getElementById('more');
        if (m) m.className = snap.more;
      }
    }

    function apply() {
      var shown = 0;
      if (active === null) {
        restore();
        shown = cards.filter(function (el) { return !el.classList.contains('hide'); }).length;
      } else {
        var list = active === -1 ? unknown : groups[active];
        cards.forEach(function (el) { el.classList.add('hide'); });
        var sorted = list.slice().sort(function (a, b) {
          var x = a.__a === null ? 1e9 : a.__a, y = b.__a === null ? 1e9 : b.__a;
          return x !== y ? x - y : a.__i - b.__i;
        });
        var frag = document.createDocumentFragment();
        sorted.forEach(function (el) { el.classList.remove('hide'); frag.appendChild(el); });
        grid.appendChild(frag);
        shown = sorted.length;
      }
      var more = document.getElementById('more');
      if (more) more.classList.toggle('hide', active !== null);
      var empty = document.querySelector('.empty');
      if (empty) empty.classList.toggle('on', shown === 0);
      if (countEl) {
        countEl.textContent = active === null ? baseCount
          : ('\u0628\u064A\u0638\u0647\u0631 ' + toAr(shown) + ' \u0645\u0646 ' + toAr(cards.length) + ' \u062D\u0644\u0642\u0629');
      }
    }

    /* إعادة التطبيق بعد أي فلترة/ترتيب من lib.js */
    function reapply() { if (active !== null) setTimeout(apply, 0); }
    var search = document.querySelector('.tools .search');
    if (search) search.addEventListener('input', reapply);
    document.addEventListener('click', reapply);
    document.addEventListener('keyup', function (e) { if (e.key === 'Enter') reapply(); });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else setTimeout(init, 0);
})();
