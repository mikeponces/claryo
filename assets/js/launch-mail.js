/* "Email me when Claryo launches": which phone the visitor is on.
 *
 * The link's own address (in the markup) opens an email with one line to edit, "My phone: iPhone /
 * Android", which is what a computer and a page without scripts get. On a phone or a tablet this
 * script puts the device in the subject and drops the line, so the visitor types nothing.
 *
 * It reads the browser's own name for itself, here on the page. Nothing is sent anywhere.
 */
(function () {
  var ua = navigator.userAgent || '';
  // An iPad names itself a Mac; a Mac has no touch points.
  var on = /Android/i.test(ua) ? 'Android'
    : /iPhone|iPod/.test(ua) ? 'iPhone'
    : /iPad/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? 'iPad'
    : '';
  if (!on) return;
  var links = document.querySelectorAll('a[data-launch]');
  for (var i = 0; i < links.length; i++) {
    links[i].setAttribute('href', 'mailto:hello@claryoapp.com?subject=' + encodeURIComponent('Tell me when Claryo launches on ' + on));
  }
})();
