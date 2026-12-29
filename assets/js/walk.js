/* The walk on a Learn page with levers (_layouts/walk.html).
 *
 * A page's state is one number per lever, in the order .stage[data-keys] names them ("l h m", or
 * "g" for a page with one). Each state has one picture, .shot[data-s="0-1-1"]. A step of the walk is
 * a state too, .st[data-s]. Back and Next move along the steps; a lever changes one number. When the
 * state is not one of the steps, the .st.own item shows, headed by that picture's data-own words.
 * On the last step Next reads as the bench's data-next-word and opens its data-next, the next lesson.
 *
 * Only the first picture is in the page's first load: the walk's others follow once the page has
 * loaded, then the rest. Without this script every step stands in turn with its own picture.
 * window.ClaryoWalk.set({ g: 3 }) sets the state from outside.
 */
(function () {
  var bench = document.getElementById('bench');
  if (!bench) return;
  var stage = bench.querySelector('.stage');
  var keys = (stage.getAttribute('data-keys') || 'g').split(' ');
  var shots = bench.querySelectorAll('.shot'), steps = bench.querySelectorAll('.st[data-s]'), segs = bench.querySelectorAll('.seg button');
  var own = bench.querySelector('.st.own'), ownHead = own && own.querySelector('h2');
  var nav = bench.querySelector('.walknav'), no = bench.querySelector('.stepno');
  var prev = bench.querySelector('.prev'), next = bench.querySelector('.next');
  var free = bench.querySelector('.free');
  var onward = bench.getAttribute('data-next'), onwardWord = bench.getAttribute('data-next-word') || 'Next lesson';
  var walk = [], at = 0, s = {}, i;
  for (i = 0; i < steps.length; i++) walk.push(steps[i].getAttribute('data-s'));

  function key() { var p = []; for (var k = 0; k < keys.length; k++) p.push(s[keys[k]]); return p.join('-'); }
  function take(k) { var p = k.split('-'); for (var n = 0; n < keys.length; n++) s[keys[n]] = +p[n]; }
  function load(img) { if (!img.getAttribute('src')) img.src = img.getAttribute('data-src'); }
  function show() {
    var k = key(), on = walk.indexOf(k), shown = null, n;
    for (n = 0; n < shots.length; n++) {
      var hit = shots[n].getAttribute('data-s') === k;
      if (hit) { load(shots[n]); shown = shots[n]; }
      shots[n].classList.toggle('on', hit);
    }
    for (n = 0; n < segs.length; n++) segs[n].setAttribute('aria-pressed', String(s[segs[n].getAttribute('data-k')] === +segs[n].getAttribute('data-v')));
    for (n = 0; n < steps.length; n++) steps[n].classList.toggle('on', n === on);
    if (own) {
      own.hidden = on !== -1;
      own.classList.toggle('on', on === -1);
      if (on === -1 && ownHead && shown) ownHead.textContent = shown.getAttribute('data-own') || '';
    }
    if (on !== -1) at = on;
    if (no) no.textContent = on === -1 ? '' : (on + 1) + ' of ' + walk.length;
    if (prev) {
      var last = on === walk.length - 1;
      prev.disabled = on === 0;
      next.disabled = last && !onward;
      next.textContent = last && onward ? onwardWord : 'Next';
    }
    bench.dispatchEvent(new CustomEvent('walk:change', { detail: { key: k, step: on } }));
  }
  function go(n) { at = Math.max(0, Math.min(walk.length - 1, n)); take(walk[at]); show(); }

  var onWalk = function () { return walk.indexOf(key()) !== -1; };
  if (prev) {
    prev.addEventListener('click', function () { go(onWalk() ? at - 1 : at); });
    next.addEventListener('click', function () {
      if (onward && onWalk() && at === walk.length - 1) { window.location.href = onward; return; }
      go(onWalk() ? at + 1 : at);
    });
  }
  for (i = 0; i < segs.length; i++) (function (btn) {
    btn.addEventListener('click', function () { s[btn.getAttribute('data-k')] = +btn.getAttribute('data-v'); show(); });
  })(segs[i]);

  window.ClaryoWalk = {
    set: function (to) { for (var k in to) if (Object.prototype.hasOwnProperty.call(to, k)) s[k] = to[k]; show(); },
    state: function () { return key(); }
  };

  bench.classList.add('live');
  if (nav) nav.hidden = false;
  if (free) free.hidden = false;
  take(walk[0]);
  show();

  window.addEventListener('load', function () {
    var rest = [];
    for (var n = 0; n < shots.length; n++) if (walk.indexOf(shots[n].getAttribute('data-s')) !== -1) load(shots[n]); else rest.push(shots[n]);
    setTimeout(function () { for (var r = 0; r < rest.length; r++) load(rest[r]); }, 1500);
  });
})();
