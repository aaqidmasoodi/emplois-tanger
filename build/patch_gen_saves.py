import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

rep('import re, json, html, sys, os', 'import re, json, html, sys, os, hashlib')

# saved-jobs strings
rep("EXTRA = {", """SJ = {
 'fr': {'save': '☆ Enregistrer cette offre', 'saved': '★ Offre enregistrée — retirer', 'title': 'Mes offres enregistrées',
        'empty': 'Aucune offre enregistrée pour le moment. Appuyez sur « ☆ Enregistrer cette offre » sous une offre pour la garder ici.',
        'copy': 'Copier la liste', 'wa': 'Envoyer la liste par WhatsApp', 'copied': 'Liste copiée !', 'copyFail': 'Sélectionnez le texte ci-dessous et copiez-le.',
        'nostore': 'Ce navigateur ne peut pas enregistrer (onglet privé ?). Ouvrez le site dans un onglet normal.', 'go': 'Voir mes offres enregistrées',
        'tabJobs': 'Offres', 'tabCv': 'Mon CV'},
 'dr': {'save': '☆ سجلي هاد العرض', 'saved': '★ تسجل — حيديه', 'title': 'العروض اللي سجلتي',
        'empty': 'ما سجلتي حتى عرض دابا. ضغطي على «☆ سجلي هاد العرض» تحت شي عرض باش يبقى هنا.',
        'copy': 'كوبيي اللائحة', 'wa': 'صيفطي اللائحة فالواتساب', 'copied': 'تكوبات!', 'copyFail': 'حددي النص اللي لتحت وكوبييه.',
        'nostore': 'هاد المتصفح ما يقدرش يسجل (صفحة Privée؟). حلي السيت فصفحة عادية.', 'go': 'شوفي العروض اللي سجلتي',
        'tabJobs': 'العروض', 'tabCv': 'الـCV ديالي'}}
ICON_JOBS = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7M3 12.5h18"/></svg>'
ICON_CV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><circle cx="10.5" cy="11" r="1.8"/><path d="M8 16.5c.6-1.4 1.5-2 2.5-2s1.9.6 2.5 2M14.5 11h1.5M14.5 14h1.5"/></svg>'
def tabbar(L, active):
    t = SJ[L]; home = 'index.html' if L == 'fr' else 'dr.html'
    return ('<nav class="tabs2"><a href="%s#offres"%s>%s<span>%s</span></a><a href="cv.html"%s>%s<span>%s</span></a></nav>'
            % (home, ' class="on"' if active == 'jobs' else '', ICON_JOBS, html.escape(t['tabJobs']),
               ' class="on"' if active == 'cv' else '', ICON_CV, html.escape(t['tabCv'])))
EXTRA = {""")

# card: stable id + big save button
rep("        return ('<div class=\"job\"><h3 dir=\"ltr\">%s</h3>",
    "        jid = hashlib.md5((ti + '|' + u).encode('utf-8')).hexdigest()[:10]\n        return ('<div class=\"job\" data-id=\"' + jid + '\"><h3 dir=\"ltr\">%s</h3>")
rep("""'<div class="go"><a class="btn" href="%s" target="_blank" rel="noopener">%s</a>%s</div></div>'""",
    """'<div class="go"><a class="btn" href="%s" target="_blank" rel="noopener">%s</a>%s</div>'
                '<button type="button" class="save" data-save="' + jid + '">' + e(SJ[L]['save']) + '</button></div>'""")

# drawer link
rep("""  <a class="it cvit" href="cv.html">{e(x['cv'])} &rarr;</a>""",
    """  <a class="it cvit" href="cv.html">{e(x['cv'])} &rarr;</a>
  <a class="it svit jsonly" href="#mes-offres">{e(SJ[L]['title'])} <small class="savedcount">0</small></a>""")

# saved bar under CV banner + saved section after the job list
rep(""" <div class="sec" id="offres">""",
    """ <a class="savedbar jsonly" href="#mes-offres">{e(SJ[L]['go'])} <b class="savedcount">0</b></a>
 <div class="sec" id="offres">""")
rep(""" <div class="sec" id="sites">""",
    """ <div class="sec jsonly" id="mes-offres"><h2>{e(SJ[L]['title'])} <small class="savedcount">0</small></h2>
  <div class="panel" id="saved-empty">{e(SJ[L]['empty'])}</div>
  <div class="grid" id="saved-list"></div>
  <div id="saved-tools" style="display:none">
   <button type="button" class="copy" id="sj-copy">{e(SJ[L]['copy'])}</button>
   <a class="btn wa" id="sj-wa" href="#" target="_blank" rel="noopener">{e(SJ[L]['wa'])}</a>
   <p class="note" id="sj-msg"></p>
   <textarea id="sj-text" rows="8" readonly style="display:none" dir="ltr"></textarea>
  </div>
 </div>
 <div class="sec" id="sites">""")

# two-tab bar
a = s.index('<div class="tabs">'); b = s.index('</div>', a) + len('</div>')
s = s[:a] + "{tabbar(L, 'jobs')}" + s[b:]

# include saved.js with its strings
rep("<script>\n(function(){{", "<script>window.SJ={json.dumps(SJ[L], ensure_ascii=False)};</script>\n<script src=\"saved.js\"></script>\n<script>\n(function(){{")
open(p, 'w', encoding='utf-8').write(s)
print('gen patched')
