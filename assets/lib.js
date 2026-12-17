/* مكتبة الفيديو — تشغيل، بحث، فلتر بالسلسلة/النوع، ترتيب، وعرض على دفعات
   كل حاجة بتشتغل من غير إعادة تحميل. أولوية الموبايل 360. */
(function () {
  var STEP = 24;

  /* ---------- أدوات نصية عربية ---------- */
  function norm(s) {
    return (s || '')
      .replace(/[\u064B-\u0652\u0670\u0640]/g, '')
      .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه')
      .replace(/[٠-٩]/g, function (d) { return String(d.charCodeAt(0) - 0x0660); })
      .replace(/\s+/g, ' ')
      .trim()
      .toLowerCase();
  }
  function toAr(v) { return String(v).replace(/[0-9]/g, function (d) { return String.fromCharCode(0x0660 + (+d)); }); }
  var AR = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي';
  function akey(s) {
    var n = norm(s), out = '';
    for (var i = 0; i < n.length; i++) {
      var ch = n[i];
      if (ch === 'ء') { out += '\u00ff'; continue; }
      var j = AR.indexOf(ch);
      out += j >= 0 ? String.fromCharCode(0x100 + j) : ch;
    }
    return out;
  }
  function digits(s) {
    var m = (s || '').match(/[0-9٠-٩]+/);
    if (!m) return null;
    var n = parseInt(m[0].replace(/[٠-٩]/g, function (c) { return String(c.charCodeAt(0) - 0x0660); }), 10);
    return isNaN(n) ? null : n;
  }

  /* ---------- تنسيق الأدوات (يُحقن مرة واحدة) ---------- */
  var css = ''
    + '.tools{max-width:560px;margin:10px auto 0;padding:8px 12px;display:flex;gap:8px;align-items:stretch;position:sticky;top:46px;z-index:25;background:var(--bg)}'
    + '.tools .search{flex:1 1 auto;min-width:0;min-height:48px;border-radius:12px;border:1px solid var(--line);background:#0e2044;color:var(--ink);font:inherit;font-size:16px;padding:10px 14px}'
    + '.tools .search::placeholder{color:#8b9ab3}'
    + '.sortwrap{position:relative;flex:0 0 auto}'
    + '.sortbtn{min-height:48px;padding:8px 14px;border-radius:12px;border:1px solid var(--gold);background:#122a52;color:var(--gold2);font:inherit;font-size:14px;font-weight:700;cursor:pointer;white-space:nowrap;max-width:46vw;overflow:hidden;text-overflow:ellipsis}'
    + '.sortbtn[aria-expanded="true"]{background:var(--gold);color:#1b1200}'
    + '.sortmenu{position:absolute;z-index:30;inset-inline-end:0;top:calc(100% + 6px);min-width:215px;background:#122a52;border:1px solid var(--line);border-radius:14px;padding:6px;box-shadow:0 10px 30px rgba(0,0,0,.45)}'
    + '.sortmenu[hidden]{display:none}'
    + '.sortmenu button{display:block;width:100%;min-height:46px;text-align:start;padding:10px 12px;border:0;border-radius:10px;background:transparent;color:var(--ink);font:inherit;font-size:15px;cursor:pointer}'
    + '.sortmenu button:hover,.sortmenu button:focus{background:#1b3763}'
    + '.sortmenu button[aria-checked="true"]{color:var(--gold);font-weight:800}'
    + '.chips{display:flex;gap:8px;overflow-x:auto;padding:8px 12px 8px;max-width:560px;margin:0 auto;scrollbar-width:none;position:sticky;top:104px;z-index:24;background:var(--bg)}'
    + '.chips::-webkit-scrollbar{display:none}'
    + '.chip{flex:none;min-height:40px;padding:8px 14px;border-radius:999px;border:1px solid var(--line);background:#122a52;color:#cfdcf2;font:inherit;font-size:14px;font-weight:700;cursor:pointer}'
    + '.chip.on{background:var(--gold);color:#1b1200;border-color:var(--gold)}'
    + '.empty{display:none;max-width:560px;margin:16px auto;padding:0 12px;color:var(--dim);font-size:15px;text-align:center}'
    + '.empty.on{display:block}'
    + '.gtitle.hide{display:none}'
    + '#grid .card.hide,#grid .ep.hide{display:none}'
    + '.more{max-width:560px;margin:14px auto 6px;padding:0 12px;text-align:center}'
    + '.more button{min-height:46px;padding:10px 18px;border-radius:12px;border:1px solid var(--line);background:#122a52;color:var(--ink);font:inherit;font-size:15px;font-weight:700;cursor:pointer}'
    + '@media(min-width:620px){.tools,.chips,.empty{max-width:900px}}';
  var st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);

  /* ---------- زر التشغيل ▶ ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('.play') : null;
    if (!b) return;
    e.preventDefault();
    var src = b.getAttribute('data-src');
    var poster = b.getAttribute('data-poster') || '';
    if (!src) return;
    var v = document.createElement('video');
    v.controls = true; v.autoplay = true; v.playsInline = true; v.preload = 'none';
    if (poster) v.poster = poster;
    v.src = src;
    var box = b.parentNode;
    Array.prototype.forEach.call(box.querySelectorAll('img,.play'), function (n) { n.remove(); });
    box.appendChild(v);
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  });

  /* ---------- عدّاد الأقسام في الصفحة الرئيسية ---------- */
  var secRows = Array.prototype.slice.call(document.querySelectorAll('.sec[data-count-from]'));
  if (secRows.length) {
    function stamp(row, date) {
      var note = row.querySelector('.cntdate');
      if (!date) { if (note) note.remove(); return; }
      if (!note) {
        note = document.createElement('span');
        note.className = 'cntdate';
        note.style.cssText = 'display:block;font-size:11px;line-height:1.4;opacity:.65;margin-top:2px';
        var badge = row.querySelector('.cnt');
        (badge ? badge.parentNode : row).appendChild(note);
      }
      note.textContent = 'آخر تحديث ' + toAr(date);
    }
    function fill(row, n, unit, date) {
      var badge = row.querySelector('.cnt');
      if (!badge) return;
      if (!n) { badge.hidden = true; stamp(row, null); return; }
      badge.textContent = toAr(n) + ' ' + (unit || row.getAttribute('data-unit') || '');
      badge.hidden = false;
      stamp(row, date || null);
    }
    function slowFill(row) {
      var url = row.getAttribute('data-count-from');
      var sel = row.getAttribute('data-sel') || 'article.card';
      fetch(url, { credentials: 'same-origin' }).then(function (r) {
        if (!r.ok) throw new Error('bad');
        return r.text();
      }).then(function (text) {
        var doc = new DOMParser().parseFromString(text, 'text/html');
        fill(row, doc.querySelectorAll(sel).length, row.getAttribute('data-unit'));
      }).catch(function () { fill(row, 0, null, null); });
    }
    fetch('/video-library/counts.json', { credentials: 'same-origin' }).then(function (r) {
      if (!r.ok) throw new Error('no counts');
      return r.json();
    }).then(function (counts) {
      secRows.forEach(function (row) {
        var path = row.getAttribute('data-count-from').split('/video-library/')[1] || '';
        var c = counts[path];
        if (c && c.n) fill(row, c.n, c.unit, (counts._generated || '').slice(0, 10));
        else slowFill(row);
      });
    }).catch(function () {
      secRows.forEach(slowFill);
    });
  }

  /* ---------- صفحة قسم ---------- */
  var grid = document.getElementById('grid');
  if (!grid) return;

  var SERIES = {
    koko: 'كوكو', ocean: 'حكايات المحيط', science: 'علوم للأطفال',
    letters: 'تعلّم الحروف', numbers: 'تعلّم الأرقام', riddles: 'ألغاز وأجوبة',
    comp: 'مجمعات'
  };

  function init() {
    var isItem = function (el) {
      return el.nodeType === 1 && (el.classList.contains('card') || el.classList.contains('ep'));
    };
    var groups = [], cur = { title: '', header: null, items: [] };
    Array.prototype.slice.call(grid.children).forEach(function (el) {
      if (el.classList && el.classList.contains('gtitle')) {
        if (cur.items.length || cur.header) groups.push(cur);
        cur = { title: el.textContent.trim(), header: el, items: [] };
      } else if (isItem(el)) {
        cur.items.push(el);
      }
    });
    if (cur.items.length || cur.header) groups.push(cur);

    var all = [];
    groups.forEach(function (g) { g.items.forEach(function (el, i) { el.__gi = i; all.push(el); }); });

    function titleOf(el) {
      var h = el.querySelector('h2');
      if (!h) return '';
      var c = h.cloneNode(true);
      var n = c.querySelector('.num');
      if (n) n.remove();
      return c.textContent.trim()
        .replace(/^الحلقة\s*[0-9\u0660-\u0669]+\s*[—:\-–]?\s*/, '')
        .trim();
    }
    function seriesOf(el) {
      var a = el.querySelector('.play, .dl');
      var src = a ? (a.getAttribute('data-src') || a.getAttribute('href') || '') : '';
      var f = src.split('/').pop();
      var m = f.match(/^comp-([a-z]+)-/i);
      if (m) return SERIES.comp;
      m = f.match(/^([a-z]+)-ep\d+/i);
      if (m) return SERIES[m[1].toLowerCase()] || '';
      return '';
    }
    function tagsOf(el) {
      var t = el.querySelector('.tags');
      if (!t) return [];
      return (t.textContent.match(/#[^\s#<]+/g) || []).map(function (x) { return { raw: x, n: norm(x) }; });
    }

    all.forEach(function (el) {
      el.__title = titleOf(el);
      el.__key = akey(el.__title);
      el.__ser = seriesOf(el);
      el.__tags = tagsOf(el);
      el.__num = (function () {
        var n = el.querySelector('.num');
        var d = digits(n ? n.textContent : '');
        if (d === null) d = digits(el.id || '');
        return d;
      })();
      el.__hay = norm(el.getAttribute('data-q') || '') + ' ' + norm(el.__title) + ' ' + norm((el.querySelector('.tags') || {}).textContent || '');
    });

    /* ---------- شريط الأدوات ---------- */
    var tools = document.createElement('div');
    tools.className = 'tools';
    var search = document.createElement('input');
    search.className = 'search';
    search.type = 'search';
    search.placeholder = 'ابحث في العناوين…';
    search.setAttribute('aria-label', 'ابحث في عناوين الحلقات');
    var wrap = document.createElement('div');
    wrap.className = 'sortwrap';
    var btn = document.createElement('button');
    btn.className = 'sortbtn';
    btn.type = 'button';
    btn.setAttribute('aria-haspopup', 'true');
    btn.setAttribute('aria-expanded', 'false');
    var menu = document.createElement('div');
    menu.className = 'sortmenu';
    menu.setAttribute('role', 'menu');
    menu.hidden = true;
    var MODES = [
      { k: 'new', t: 'الأحدث أولًا' },
      { k: 'old', t: 'الأقدم أولًا' },
      { k: 'num', t: 'حسب رقم الحلقة' },
      { k: 'title', t: 'حسب العنوان أبجديًا' }
    ];
    MODES.forEach(function (m) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('role', 'menuitemradio');
      b.setAttribute('data-s', m.k);
      b.textContent = m.t;
      menu.appendChild(b);
    });
    wrap.appendChild(btn);
    wrap.appendChild(menu);
    tools.appendChild(search);
    tools.appendChild(wrap);
    grid.parentNode.insertBefore(tools, grid);

    /* ---------- فلتر بالسلسلة أو بالنوع ---------- */
    var chips = [], activeFilter = null, chipWrap = null;
    var cand = [];
    var withSer = all.filter(function (el) { return el.__ser; });
    if (withSer.length >= all.length * 0.8) {
      var seen = {};
      all.forEach(function (el) {
        if (!el.__ser || seen[el.__ser]) return;
        seen[el.__ser] = 1;
        cand.push({ label: el.__ser, test: function (x) { return x.__ser === el.__ser; } });
      });
    } else {
      var freq = {}, order = [], raw = {};
      all.forEach(function (el) {
        el.__tags.forEach(function (t) {
          if (!freq[t.n]) { freq[t.n] = 0; order.push(t.n); raw[t.n] = t.raw; }
          freq[t.n]++;
        });
      });
      var cut = all.length * 0.8;
      cand = order
        .filter(function (t) { return freq[t] <= cut && freq[t] >= 3; })
        .sort(function (a, b) { return freq[b] - freq[a]; })
        .slice(0, 6)
        .map(function (t) {
          return {
            label: (raw[t] || t).replace(/_/g, ' '),
            test: function (x) { return x.__tags.some(function (g) { return g.n === t; }); }
          };
        });
    }
    if (cand.length >= 2) {
      chipWrap = document.createElement('div');
      chipWrap.className = 'chips';
      function addChip(label, test) {
        var c = document.createElement('button');
        c.type = 'button';
        c.className = 'chip' + (test ? '' : ' on');
        c.textContent = label;
        c.addEventListener('click', function () {
          chips.forEach(function (o) { o.classList.remove('on'); });
          c.classList.add('on');
          activeFilter = test || null;
          shown = STEP;
          render();
        });
        chips.push(c);
        chipWrap.appendChild(c);
      }
      addChip('الكل', null);
      cand.forEach(function (c) { addChip(c.label, c.test); });
      tools.parentNode.insertBefore(chipWrap, grid);
    }

    /* ---------- عرض على دفعات ---------- */
    var more = document.getElementById('more');
    if (!more) {
      more = document.createElement('p');
      more.className = 'more';
      more.id = 'more';
      var mb = document.createElement('button');
      mb.type = 'button';
      mb.textContent = 'اعرض المزيد';
      more.appendChild(mb);
      grid.parentNode.insertBefore(more, grid.nextSibling);
    }
    var empty = document.createElement('p');
    empty.className = 'empty';
    empty.textContent = 'مفيش حلقات مطابقة. جرّب كلمة تانية أو اختار «الكل».';
    grid.parentNode.insertBefore(empty, more);

    var countEl = document.getElementById('epcount') || document.querySelector('.head .count');
    var origCount = countEl ? countEl.textContent.trim() : '';
    var unitTxt = 'حلقة';
    if (origCount) {
      var mm = origCount.match(/^[0-9\u0660-\u0669]+\s*(.*)$/);
      if (mm && mm[1]) unitTxt = mm[1].trim();
    }
    var shown = STEP;

    function cmp(a, b) {
      if (mode === 'old') return b.__gi - a.__gi;
      if (mode === 'num') {
        var na = a.__num === null ? Infinity : a.__num, nb = b.__num === null ? Infinity : b.__num;
        if (na !== nb) return na - nb;
        return a.__gi - b.__gi;
      }
      if (mode === 'title') {
        var ka = a.__key, kb = b.__key;
        if (ka !== kb) return ka < kb ? -1 : 1;
        return a.__gi - b.__gi;
      }
      return a.__gi - b.__gi;
    }

    function applyOrder() {
      groups.forEach(function (g) {
        if (!g.items.length) return;
        var sorted = g.items.slice().sort(cmp);
        g.items = sorted;
        var frag = document.createDocumentFragment();
        sorted.forEach(function (el) { frag.appendChild(el); });
        if (g.header) g.header.parentNode.insertBefore(frag, g.header.nextSibling);
        else grid.appendChild(frag);
      });
    }

    function render() {
      var q = norm(search.value);
      var filtering = !!q || !!activeFilter;
      var visible = 0, total = 0;
      groups.forEach(function (g) {
        var gVisible = 0;
        g.items.forEach(function (el) {
          var ok = (!activeFilter || activeFilter(el)) && (!q || el.__hay.indexOf(q) !== -1);
          total++;
          if (!ok) { el.classList.add('hide'); return; }
          gVisible++;
          if (filtering) { el.classList.remove('hide'); visible++; return; }
          if (visible < shown) { el.classList.remove('hide'); visible++; } else { el.classList.add('hide'); }
        });
        if (g.header) g.header.classList.toggle('hide', gVisible === 0);
      });
      empty.classList.toggle('on', visible === 0);
      more.classList.toggle('hide', filtering || total - shown <= 0);
      if (countEl) {
        var comps = 0;
        all.forEach(function (el) { if (el.__num === null) comps++; });
        var shownTotal = (unitTxt.indexOf('+') !== -1 && comps > 0) ? total - comps : total;
        countEl.textContent = filtering
          ? ('بيظهر ' + toAr(visible) + ' من ' + toAr(total) + ' ' + unitTxt)
          : (toAr(shownTotal) + ' ' + unitTxt);
      }
    }

    var mode = 'new';
    try { var saved = localStorage.getItem('vl-sort'); if (saved) mode = saved; } catch (e) {}

    function label() {
      var m = MODES.filter(function (x) { return x.k === mode; })[0] || MODES[0];
      btn.textContent = 'ترتيب: ' + m.t + ' ▾';
      Array.prototype.forEach.call(menu.children, function (b) {
        b.setAttribute('aria-checked', b.getAttribute('data-s') === mode ? 'true' : 'false');
      });
    }

    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = menu.hidden;
      menu.hidden = !open;
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    menu.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('button[data-s]') : null;
      if (!b) return;
      mode = b.getAttribute('data-s');
      try { localStorage.setItem('vl-sort', mode); } catch (err) {}
      label();
      menu.hidden = true;
      btn.setAttribute('aria-expanded', 'false');
      applyOrder();
      shown = STEP;
      render();
    });
    document.addEventListener('click', function (e) {
      if (!menu.hidden && !wrap.contains(e.target)) {
        menu.hidden = true;
        btn.setAttribute('aria-expanded', 'false');
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !menu.hidden) {
        menu.hidden = true;
        btn.setAttribute('aria-expanded', 'false');
        btn.focus();
      }
    });
    search.addEventListener('input', function () { shown = STEP; render(); });
    more.addEventListener('click', function () { shown += STEP; render(); });

    label();
    if (mode !== 'new') applyOrder();
    render();

    /* ---------- فتح الكارت المطلوب من الهاش (#epNNNN) ---------- */
    function revealHash() {
      var id = (location.hash || '').replace(/^#/, '');
      if (!id) return;
      var el = document.getElementById(id);
      if (!el || !isItem(el)) return;
      var order = [];
      groups.forEach(function (g) { g.items.forEach(function (x) { order.push(x); }); });
      var idx = order.indexOf(el);
      if (idx < 0) { shown = 1e9; render(); }
      else if (idx >= shown) { shown = idx + 1; render(); }
      if (el.classList.contains('hide')) {
        search.value = '';
        activeFilter = null;
        chips.forEach(function (c, i) { c.classList.toggle('on', i === 0); });
        if (idx >= 0) shown = idx + 1;
        render();
        el.classList.remove('hide');
      }
      /* الصور بتتحمّل تحت وبتحرّك الصفحة، فنعيد الضبط كذا مرة لحد ما تستقر */
      var tries = 0;
      (function settle() {
        el.scrollIntoView({ block: 'start' });
        if (++tries < 6) setTimeout(settle, 250 * tries);
      })();
    }
    revealHash();
    window.addEventListener('hashchange', revealHash);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
