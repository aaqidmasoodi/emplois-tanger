/* Saved jobs ("Mes offres enregistrées"). ES5 only, so it runs on old phones.
   Saved ids live in localStorage under a fixed key: site updates never erase them. */
(function () {
  var C = window.SJ;
  if (!C) return;
  var KEY = 'saved_jobs_v1', ok = true, ids = [];
  try {
    var raw = localStorage.getItem(KEY);
    ids = raw ? JSON.parse(raw) : [];
    if (Object.prototype.toString.call(ids) !== '[object Array]') ids = [];
    localStorage.setItem('__sj', '1'); localStorage.removeItem('__sj');
  } catch (e) { ok = false; }
  try { if (C.lang) localStorage.setItem('site_lang', C.lang); } catch (e) {}
  var root = document.documentElement;
  root.className += ' js' + (ok ? '' : ' nostore');

  function $(id) { return document.getElementById(id); }
  function all(sel, r) { return (r || document).querySelectorAll(sel); }
  function idx(id) { for (var i = 0; i < ids.length; i++) if (ids[i] === id) return i; return -1; }
  function store() { try { localStorage.setItem(KEY, JSON.stringify(ids)); } catch (e) {} }
  function txt(el) { return el ? (el.textContent || el.innerText || '').replace(/^\s+|\s+$/g, '') : ''; }

  function render() {
    var list = $('saved-list'), lines = [], shown = 0, i;
    if (list) {
      list.innerHTML = '';
      for (i = 0; i < ids.length; i++) {
        var src = document.querySelector('#offres .job[data-id="' + ids[i] + '"]');
        if (!src) continue;                      /* job removed from the site: keep the id, skip it */
        list.appendChild(src.cloneNode(true));
        shown++;
        var a = src.querySelector('a.btn');
        lines.push('• ' + txt(src.querySelector('h3')) + ' — ' + txt(src.querySelector('.who')) + '\n' + (a ? a.href : ''));
      }
    }
    var b = all('.save');
    for (i = 0; i < b.length; i++) {
      var on = idx(b[i].getAttribute('data-save')) > -1;
      b[i].innerHTML = on ? C.saved : C.save;
      b[i].className = 'save' + (on ? ' on' : '');
    }
    var c = all('.savedcount');
    for (i = 0; i < c.length; i++) {
      c[i].innerHTML = shown;
      if (c[i].className.indexOf('badge') > -1) c[i].className = 'badge savedcount' + (shown ? ' has' : '');
    }
    if ($('saved-empty')) $('saved-empty').style.display = shown ? 'none' : 'block';
    if ($('saved-tools')) $('saved-tools').style.display = shown ? 'block' : 'none';
    var text = C.title + ' :\n\n' + lines.join('\n\n');
    if ($('sj-text')) $('sj-text').value = text;
    if ($('sj-wa')) $('sj-wa').href = 'https://wa.me/?text=' + encodeURIComponent(text);
  }

  document.addEventListener('click', function (e) {
    var t = e.target;
    while (t && t !== document && !(t.getAttribute && t.getAttribute('data-save'))) t = t.parentNode;
    if (!t || t === document) return;
    var id = t.getAttribute('data-save'), i = idx(id);
    if (i > -1) ids.splice(i, 1); else ids.push(id);
    store(); render();
  });

  var cp = $('sj-copy');
  if (cp) cp.onclick = function () {
    var ta = $('sj-text'), m = $('sj-msg'), done = false;
    ta.style.display = 'block';
    try { ta.removeAttribute('readonly'); ta.focus(); ta.select(); ta.setSelectionRange(0, 999999); done = document.execCommand('copy'); ta.setAttribute('readonly', 'readonly'); } catch (err) {}
    m.innerHTML = done ? C.copied : C.copyFail;
  };

  if (!ok && $('saved-empty')) $('saved-empty').innerHTML = C.nostore;
  function tabs() {
    var tj = $('tab-jobs'), ts = $('tab-saved'), onSaved = location.hash === '#mes-offres';
    if (tj) tj.className = onSaved ? '' : 'on';
    if (ts) ts.className = onSaved ? 'on' : '';
  }
  window.addEventListener('hashchange', tabs);
  var tsl = $('tab-saved');
  if (tsl) tsl.addEventListener('click', function () { setTimeout(tabs, 50); });
  tabs();
  render();
})();
