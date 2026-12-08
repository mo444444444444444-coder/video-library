/* مكتبة الفيديو — تشغيل، بحث، فلتر، وعرض على دفعات */
(function () {
  var STEP = 24;
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  var more = document.getElementById('more');
  var search = document.querySelector('.search');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var shown = 0;
  var activeChip = '';

  function matches(card) {
    var q = (search && search.value || '').trim().toLowerCase();
    var hay = (card.getAttribute('data-q') || '').toLowerCase();
    if (q && hay.indexOf(q) === -1) return false;
    if (activeChip && activeChip !== 'all' && hay.indexOf(activeChip.toLowerCase()) === -1) return false;
    return true;
  }

  function render() {
    var filtering = (search && search.value.trim()) || (activeChip && activeChip !== 'all');
    var n = 0;
    cards.forEach(function (c) {
      if (!matches(c)) { c.classList.add('hide'); return; }
      if (filtering) { c.classList.remove('hide'); return; }
      if (n < shown) { c.classList.remove('hide'); } else { c.classList.add('hide'); }
      n++;
    });
    if (more) {
      var left = filtering ? 0 : cards.filter(function (c) { return matches(c); }).length - shown;
      more.classList.toggle('hide', left <= 0);
    }
  }

  shown = more ? STEP : cards.length;
  render();

  if (more) more.addEventListener('click', function () { shown += STEP; render(); });
  if (search) search.addEventListener('input', function () { shown = STEP; render(); });
  chips.forEach(function (ch) {
    ch.addEventListener('click', function () {
      chips.forEach(function (o) { o.classList.remove('on'); });
      ch.classList.add('on');
      activeChip = ch.getAttribute('data-f') || '';
      render();
    });
  });

  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('.play') : null;
    if (!b) return;
    e.preventDefault();
    var src = b.getAttribute('data-src');
    var poster = b.getAttribute('data-poster') || '';
    if (!src) return;
    var v = document.createElement('video');
    v.controls = true; v.autoplay = true; v.playsInline = true; v.preload = 'metadata';
    if (poster) v.poster = poster;
    v.src = src;
    var box = b.parentNode;
    Array.prototype.forEach.call(box.querySelectorAll('img,.play'), function (n) { n.remove(); });
    box.appendChild(v);
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  });
})();
