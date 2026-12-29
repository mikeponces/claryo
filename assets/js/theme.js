/* The site's two themes: light, and the app's own dark.
 *
 * A page's head sets <html data-theme="dark"> before first paint when the visitor chose dark
 * (localStorage "theme"). This script runs the header's switch (.mode) and turns the pictures: every
 * picture of the app under assets/scene/ has a night twin at the same path under assets/scene/night/
 * (_tests/night.test.mjs holds the two sets level).
 *
 * The choice stays in the browser. With no script the switch stays hidden and the page stays light.
 */
(function () {
  var root = document.documentElement, KEY = 'theme';
  var DAY = 'assets/scene/', NIGHT = 'assets/scene/night/';
  var GROUND = { light: '#F5F2F8', dark: '#0D1120' };   // --ground, for the browser's own bar
  var PICTURES = 'img[src*="' + DAY + '"], img[data-src*="' + DAY + '"], video[data-src*="' + DAY + '"]';
  var btn = document.querySelector('.mode');
  var meta = document.querySelector('meta[name="theme-color"]');

  function now() { return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light'; }
  function chosen() { try { return localStorage.getItem(KEY) === 'dark' ? 'dark' : 'light'; } catch (e) { return now(); } }
  function twin(url, night) { var day = url.replace(NIGHT, DAY); return night ? day.replace(DAY, NIGHT) : day; }

  // The pictures now on screen: what a turn waits for, so the page and its pictures change together.
  function inView() {
    var all = document.querySelectorAll('img[src*="' + DAY + '"]'), seen = [];
    for (var i = 0; i < all.length; i++) {
      var r = all[i].getBoundingClientRect();
      if (r.width && r.bottom > 0 && r.top < window.innerHeight) seen.push(all[i]);
    }
    return seen;
  }
  // Resolves when every promise has settled, or after [ms], whichever comes first.
  function within(ms, promises) {
    return new Promise(function (done) {
      var left = promises.length;
      if (!left) return done();
      setTimeout(done, ms);
      for (var i = 0; i < promises.length; i++) promises[i].then(tick, tick);
      function tick() { if (!--left) done(); }
    });
  }
  function fetched(url) {
    return new Promise(function (done) { var im = new Image(); im.onload = im.onerror = done; im.src = url; });
  }
  // A picture that has just been given a new address says so once it is in, from the cache or not.
  function loaded(img) {
    return new Promise(function (done) {
      img.addEventListener('load', done, { once: true });
      img.addEventListener('error', done, { once: true });
    });
  }

  // Turns every picture, and answers with the ones now loading their other twin. A picture yet to
  // load keeps its address in data-src (walk.js, the household's films), so both attributes turn.
  function pictures(night) {
    var all = document.querySelectorAll(PICTURES), turned = [];
    for (var i = 0; i < all.length; i++) {
      var el = all[i], film = el.tagName === 'VIDEO', playing = film && el.getAttribute('src') && !el.paused;
      var later = el.getAttribute('data-src'), src = el.getAttribute('src');
      if (later && twin(later, night) !== later) el.setAttribute('data-src', twin(later, night));
      if (!src || twin(src, night) === src) continue;
      if (film) el.classList.remove('on');   // its still stands in until the other film plays
      el.setAttribute('src', twin(src, night));
      if (playing) { var p = el.play(); if (p && p.catch) p.catch(function () {}); }
      if (!film) turned.push(el);
    }
    return turned;
  }

  function apply(theme) {
    if (theme === 'dark') root.setAttribute('data-theme', 'dark'); else root.removeAttribute('data-theme');
    if (meta) meta.setAttribute('content', GROUND[theme]);
    if (btn) btn.setAttribute('aria-pressed', String(theme === 'dark'));
    return pictures(theme === 'dark');
  }

  // The switch: the other theme's pictures are fetched first, then the whole page crossfades (300ms,
  // easeInOutCubic, in the page's CSS) where the browser can and the visitor has not asked for less motion.
  function flip() {
    var to = now() === 'dark' ? 'light' : 'dark', seen = inView();
    try { localStorage.setItem(KEY, to); } catch (e) {}
    within(400, seen.map(function (img) { return fetched(twin(img.getAttribute('src'), to === 'dark')); })).then(function () {
      var fade = document.startViewTransition && window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
      if (!fade) return apply(to);
      var turn = document.startViewTransition(function () {
        var onScreen = apply(to).filter(function (img) { return seen.indexOf(img) !== -1; });
        return within(300, onScreen.map(loaded));
      });
      turn.ready.catch(function () {});   // a turn the browser skips (a hidden window) has still happened
    });
  }

  // A page that opens dark: its pictures turn at once and stay unseen (`night-wait`, set in the head)
  // until those in the first load are in.
  if (now() === 'dark') {
    var first = apply('dark').filter(function (img) { return img.getAttribute('loading') !== 'lazy'; });
    within(2500, first.map(loaded)).then(function () { root.classList.remove('night-wait'); });
  }
  if (btn) {
    btn.hidden = false;
    btn.addEventListener('click', flip);
  }
  // A page brought back by the Back button may have been left in the other theme.
  window.addEventListener('pageshow', function (e) { if (e.persisted && chosen() !== now()) apply(chosen()); });
})();
