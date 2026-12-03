import re, json, html, sys, os
src, outdir = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
e = lambda x: html.escape(str(x), quote=True)
STR = r'"((?:[^"\\]|\\.)*)"'
J = json.loads(re.search(r'const J=(\[.*?\]\n\]);', s, re.S).group(1))
B = json.loads(re.search(r'const B=(\[.*?\]\]);', s, re.S).group(1))
def block(lang, nxt):
    return re.search(r'\n' + lang + r':\{(.*?)\]\}' + nxt, s, re.S).group(1) + ']'
blocks = {'fr': block('fr', r',\ndr:'), 'dr': block('dr', r'\n\};')}
def lists(b, key):
    return re.findall(STR, re.search(key + r':\[(.*?)\]', b, re.S).group(1))
TX = {}
for L, b in blocks.items():
    d = dict(re.findall(r'(\w+):' + STR, b))
    d['tips'] = lists(b, 'tips'); d['help'] = lists(b, 'help')
    TX[L] = {k: (v.replace('\\"', '"') if isinstance(v, str) else v) for k, v in d.items()}
TX['fr']['factory'] = 'Usine et contrôle qualité'; TX['dr']['factory'] = 'المعمل والكونترول ديال الجودة'
TX['fr']['call_btn'] = 'Appeler'; TX['dr']['call_btn'] = 'عيطي'

ST = {'fr': ["À vérifier", "Ouvert jusqu'au 13/12/2026", "Liste à jour", "Ancienne offre — suivre l'entreprise", "Ouvert jusqu'au 08/12/2026", "Horaire de jour à confirmer", "Ouvert jusqu'au 20/12/2026", "Ouvert jusqu'au 11/12/2026", "Ouvert jusqu'au 05/12/2026"],
      'dr': ["تأكدي واش باقي", "مفتوح حتى 13/12/2026", "لائحة جديدة", "عرض قديم — تبعي الشركة", "مفتوح حتى 08/12/2026", "تأكدي من خدمة النهار", "مفتوح حتى 20/12/2026", "مفتوح حتى 11/12/2026", "مفتوح حتى 05/12/2026"]}
CATS = ["call", "office", "reception", "medical", "retail", "school", "factory"]
EXTRA = {'fr': {'top': 'Haut de page', 'menu': 'Menu', 'close': 'Fermer', 'cnt': 'offres', 'cv': 'Créer mon CV', 'cvTab': 'Mon CV', 'cvSub': 'Photo, formation, langues… et téléchargez un CV PDF prêt à envoyer. Tout est facultatif.'},
         'dr': {'top': 'الفوق', 'menu': 'القائمة', 'close': 'سدي', 'cnt': 'عرض', 'cv': 'صاوبي الـCV ديالك', 'cvTab': 'الـCV', 'cvSub': 'التصويرة، القراية، اللغات… وتيليشارجي CV فـPDF واجد باش تصيفطيه. كلشي اختياري.'}}

css = open(os.path.join(os.path.dirname(__file__), 'style.css'), encoding='utf-8').read()

def page(L):
    t = TX[L]; x = EXTRA[L]; rtl = L == 'dr'
    other = ('dr.html', 'الدارجة') if L == 'fr' else ('index.html', 'Français')
    def card(j):
        ti, co, c, beg, deg, st, u, u2, wfr, wdr, ph = (j + [''])[:11]
        tags = '<span class="tag ok">%s</span>' % e(t['tagBeg']) if beg else ''
        tags += '<span class="tag">%s</span>' % e(t['tagDeg']) if deg else '<span class="tag ok">%s</span>' % e(t['tagNo'])
        tags += '<span class="tag st">%s</span>' % e(ST[L][st])
        alt = '<a class="btn alt" href="%s" target="_blank" rel="noopener">%s</a>' % (e(u2), e(t['other'])) if u2 else ''
        if ph:
            alt += '<a class="btn call" href="tel:%s">%s %s</a>' % (e(ph.replace(' ', '')), e(t['call_btn']), e(ph))
        return ('<div class="job"><h3 dir="ltr">%s</h3><div class="who" dir="ltr">%s</div><div class="tags">%s</div><p>%s</p>'
                '<div class="go"><a class="btn" href="%s" target="_blank" rel="noopener">%s</a>%s</div></div>'
                % (e(ti), e(co), tags, e(wdr if rtl else wfr), e(u), e(t['open']), alt))
    chips = ''.join('<a class="f" href="#c-%s">%s <small>%d</small></a>' % (c, e(t[c]), sum(1 for j in J if j[2] == c)) for c in CATS)
    groups = ''.join('<div class="cat" id="c-%s"><h2>%s <small>%d</small></h2><div class="grid">%s</div></div>'
                     % (c, e(t[c]), sum(1 for j in J if j[2] == c), ''.join(card(j) for j in J if j[2] == c)) for c in CATS)
    dcats = ''.join('<a class="it" href="#c-%s">%s<small>%d</small></a>' % (c, e(t[c]), sum(1 for j in J if j[2] == c)) for c in CATS)
    dsecs = ''.join('<a class="it" href="#%s">%s</a>' % (i, e(t[k])) for i, k in [('offres', 't1'), ('sites', 't2'), ('conseils', 't3'), ('message', 't4')])
    boards = ''.join('<a class="board" href="%s" target="_blank" rel="noopener"><b dir="ltr">%s</b><span>%s</span></a>' % (e(b[1]), e(b[0]), e(b[3] if rtl else b[2])) for b in B)
    li = lambda arr: ''.join('<li>%s</li>' % v for v in arr)
    return f'''<!DOCTYPE html>
<html lang="{'ar-MA' if rtl else 'fr'}" dir="{'rtl' if rtl else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0f3d8c">
<meta name="robots" content="noindex">
<title>{e(t['h1'])}</title>
<style>{css}</style>
</head>
<body class="{'rtl' if rtl else 'ltr'}">
<div id="menu" class="drawer-wrap">
 <a class="scrim" href="#top" aria-label="{e(x['close'])}"></a>
 <div class="drawer">
  <div class="dh"><b>{e(t['logo'])}</b><a class="x" href="#top" aria-label="{e(x['close'])}">&times;</a></div>
  <h4>{e(t['mJobs'])}</h4>{dcats}
  <a class="it cvit" href="cv.html">{e(x['cv'])} &rarr;</a>
  <h4>{e(t['mPages'])}</h4>{dsecs}
  <h4>{e(t['mLang'])}</h4>
  <div class="lg"><a href="index.html"{' class="on"' if not rtl else ''}>Français</a><a href="dr.html"{' class="on"' if rtl else ''}>الدارجة</a></div>
 </div>
</div>
<div class="header" id="top">
 <div class="wrap">
  <div class="topbar">
   <a class="burger" href="#menu" aria-label="{e(x['menu'])}"><span></span><span></span><span></span></a>
   <span class="logo">{e(t['logo'])}</span>
   <a class="langbtn" href="{other[0]}">{other[1]}</a>
  </div>
  <h1>{e(t['h1'])}</h1>
  <p>{e(t['intro'])}</p>
  <div class="day">{e(t['ribbon'])}</div>
 </div>
</div>
<div class="wrap">
 <a class="cvbanner" href="cv.html"><b>{e(x['cv'])} &rarr;</b><span>{e(x['cvSub'])}</span></a>
 <div class="sec" id="offres">
  <div class="chips">{chips}</div>
  <p class="count">{len(J)} {e(x['cnt'])}</p>
  {groups}
 </div>
 <div class="sec" id="sites"><h2>{e(t['sitesH'])}</h2><p class="note">{e(t['sitesP'])}</p><div class="grid">{boards}</div></div>
 <div class="sec" id="conseils"><h2>{e(t['tipsH'])}</h2><div class="panel"><ul>{li(t['tips'])}</ul></div>
  <div class="warnbox">{t['scam']}</div>
  <h2 class="mt">{e(t['helpH'])}</h2><div class="panel"><ul>{li(t['help'])}</ul></div></div>
 <div class="sec" id="message"><h2>{e(t['msgH'])}</h2><p class="note">{e(t['msgP'])}</p>
<textarea id="msg" rows="12" readonly dir="ltr">Bonjour Madame, Monsieur,

Je m'appelle ............, j'habite à Tanger. J'ai étudié à la Faculté des Lettres et Sciences Humaines. Je parle couramment le français et la darija. Je suis sérieuse, ponctuelle et motivée.

Votre offre m'intéresse beaucoup. Je suis disponible immédiatement pour un poste en horaire de jour. Vous trouverez mon CV en pièce jointe.

Je reste à votre disposition pour un entretien.
Cordialement,
............</textarea>
  <button class="copy" id="copy" type="button">{e(t['copy'])}</button>
  <p class="note center" id="copied"></p>
  <p class="note">{e(t['foot'])}</p>
  <p class="center"><a href="#top">{e(x['top'])} &uarr;</a></p>
 </div>
</div>
<div class="tabs">
 <a href="#offres">{e(t['t1'])}</a><a href="#sites">{e(t['t2'])}</a><a href="#conseils">{e(t['t3'])}</a><a href="cv.html" class="tcv">{e(x['cvTab'])}</a><a href="#message">{e(t['t4'])}</a>
</div>
<script>
(function(){{
 var b=document.getElementById('copy'),m=document.getElementById('msg'),o=document.getElementById('copied');
 if(!b||!m)return;
 b.onclick=function(){{
  var ok=false;
  try{{m.removeAttribute('readonly');m.focus();m.select();m.setSelectionRange(0,99999);ok=document.execCommand('copy');m.setAttribute('readonly','readonly');}}catch(err){{}}
  o.innerHTML=ok?'{t['copied']}':'{t['copyFail']}';
 }};
}})();
</script>
</body>
</html>
'''
for L, name in [('fr', 'index.html'), ('dr', 'dr.html')]:
    open(os.path.join(outdir, name), 'w', encoding='utf-8').write(page(L))
print('ok', len(J), 'jobs', {k: len(v) for k, v in TX['fr'].items() if k in ('tips', 'help')}, len(TX['dr']), 'dr keys')
