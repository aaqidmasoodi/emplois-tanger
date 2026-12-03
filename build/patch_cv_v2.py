import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

# ---------- HTML ----------
# quick-add experience ideas
rep('<button class="btn b" type="button" data-add="experience">+ Ajouter une expérience</button>',
'''<button class="btn b" type="button" data-add="experience">+ Ajouter une expérience</button>
  <p style="margin:14px 0 0;font-weight:bold">Idées d'expérience (appuyez pour ajouter) :<span class="ar">أفكار ديال التجربة (ضغطي باش تزيديها):</span></p>
  <div id="expideas"></div>''')

# new chip groups after qualities
rep('''  <div class="chips" data-chips="qualites"></div>''',
'''  <div class="chips" data-chips="qualites"></div>
  <h2 style="margin-top:18px">Savoir-faire du quotidien</h2><span class="ar">حوايج كتعرفي ديريهم فالدار ولا مع العائلة: كيتحسبو!</span>
  <div class="chips" data-chips="savoirFaire"></div>
  <h2 style="margin-top:18px">Activités et bénévolat</h2><span class="ar">الجمعيات، التطوع، الأنشطة فالليسي ولا دار الشباب</span>
  <div class="chips" data-chips="activites"></div>
  <h2 style="margin-top:18px">Disponibilité</h2><span class="ar">إمتى تقدري تبداي الخدمة</span>
  <div class="chips" data-chips="dispo"></div>
  <h2 style="margin-top:18px">Centres d'intérêt</h2><span class="ar">الهوايات ديالك</span>
  <div class="chips" data-chips="interetsC"></div>''')
rep('''<label>Centres d'intérêt <span class="opt">facultatif</span>''', '''<label>Autres centres d'intérêt <span class="opt">facultatif</span>''')

# email help + send section, inserted before "Mon CV"
rep('''  <h2><span class="n">8</span>Mon CV</h2>''',
'''  <h2><span class="n">8</span>Mon CV</h2>''')
rep('''<div class="wrap"><div id="preview"></div></div>''',
'''<div class="wrap"><div id="preview"></div></div>

<div class="wrap noprint">
 <div class="box" id="envoyer">
  <h2><span class="n">9</span>Envoyer ma candidature</h2>
  <span class="ar">صيفطي الـCV ديالك للشركة بالإيميل ولا بالواتساب</span>
  <div class="tip"><b>Pas encore d'e-mail ?</b> Créez une adresse Gmail gratuite :
   <ol style="margin:6px 0 0;padding-left:20px">
    <li>Ouvrez <a href="https://accounts.google.com/signup" target="_blank" rel="noopener">accounts.google.com/signup</a></li>
    <li>Écrivez votre prénom et votre nom, puis votre date de naissance.</li>
    <li>Choisissez une adresse sérieuse, par exemple <b>prenom.nom@gmail.com</b> (pas de surnom).</li>
    <li>Choisissez un mot de passe et <b>notez-le sur papier</b>.</li>
    <li>Google envoie un code par SMS à votre numéro : écrivez ce code.</li>
    <li>Ensuite, écrivez votre adresse dans l'étape 2 (« E-mail »).</li>
   </ol>
   <span class="ar">ما عندكش إيميل؟ دخلي لـ accounts.google.com/signup، كتبي سميتك ونسبك وتاريخ الازدياد، ختاري إيميل محترم بحال prenom.nom@gmail.com، ديري كلمة السر وكتبيها فورقة، ومن بعد كتبي الكود اللي غادي يجيك فالميساج. من بعد زيدي الإيميل فالخطوة 2.</span>
  </div>
  <div class="tip"><b>Lire mes e-mails :</b> ouvrez <a href="https://mail.google.com" target="_blank" rel="noopener">mail.google.com</a> dans Safari ou Chrome. Sur iPhone, vous pouvez aussi ajouter Gmail dans l'app <b>Mail</b> : Réglages → Mail → Comptes → Ajouter un compte → Google. C'est le plus simple pour joindre le CV.
   <span class="ar">باش تقراي الإيميلات: حلي mail.google.com فـSafari ولا Chrome. فالآيفون تقدري تزيدي Gmail فتطبيق Mail: Réglages ← Mail ← Comptes ← Ajouter un compte ← Google.</span></div>
  <label>E-mail de l'entreprise <span class="ar">الإيميل ديال الشركة (كاين فالإعلان)</span></label>
  <input type="email" data-f="sendTo" autocapitalize="off" placeholder="recrutement@entreprise.ma">
  <label>WhatsApp de l'entreprise <span class="ar">نمرة الواتساب ديال الشركة (إلا كانت فالإعلان)</span></label>
  <input type="tel" data-f="sendWa" placeholder="06 .. .. .. ..">
  <button class="btn big b" type="button" id="sendmail">Préparer l'e-mail ✉</button>
  <button class="btn big" type="button" id="sendwa" style="background:#1f9d55">Envoyer par WhatsApp</button>
  <div class="warn" id="sendwarn"></div>
  <div class="tip"><b>Important :</b> le message s'écrit tout seul, mais il faut <b>joindre le PDF du CV</b> vous-même (trombone 📎 dans Mail ou Gmail, ou « Document » dans WhatsApp). Téléchargez d'abord le CV à l'étape 8.
   <span class="ar">الميساج كيتكتب بوحدو، ولكن خاصك تزيدي الـPDF ديال الـCV بيديك (📎 فالإيميل، ولا «Document» فالواتساب). تيليشارجي الـCV الأول فالخطوة 8.</span></div>
 </div>
</div>''')

# ---------- JS ----------
rep('var QUAL=["Sérieuse","Ponctuelle","Souriante","Organisée","Motivée","Patiente","Dynamique","Honnête","Polie","Apprend vite"];',
'''var QUAL=["Sérieuse","Ponctuelle","Souriante","Organisée","Motivée","Patiente","Dynamique","Honnête","Polie","Apprend vite","Responsable","Calme","Discrète","Respectueuse","Bonne présentation","Aime aider les autres","Débrouillarde","Flexible","Travailleuse","Bonne écoute"];
var SAVOIR=["Patience avec les enfants","Aide aux devoirs","Cuisine et pâtisserie","Couture et broderie","Rangement et organisation","Accueil des invités","Gestion d'un petit budget","Calcul mental","Prise de messages et de notes","Utilisation du smartphone","Prendre soin des personnes âgées","Décoration et sens du détail"];
var ACTIV=["Bénévolat dans une association","Distribution de paniers pendant le Ramadan","Aide aux devoirs pour les enfants du quartier","Organisation de fêtes et d'événements familiaux","Activités à la Maison des jeunes","Club de lecture ou de théâtre au lycée","Collecte de dons pour une association","Participation à des ateliers ou formations gratuites"];
var DISPO=["Disponible immédiatement","Temps plein","Horaires de jour","Temps partiel possible","Prête à suivre une formation"];
var INTER=["Lecture","Cuisine","Pâtisserie","Couture","Dessin","Musique","Marche et sport","Décoration","Photographie","Cinéma","Bénévolat","Apprendre les langues"];
var EXPIDEAS=[
 ["Aide au commerce familial","Commerce familial, Tanger","Accueil et conseil des clients\\nEncaissement et rendu de monnaie\\nRangement et mise en rayon"],
 ["Garde d'enfants","Familles du quartier, Tanger","Garde et surveillance d'enfants\\nAide aux devoirs\\nPréparation des repas et des activités"],
 ["Cours de soutien scolaire","À domicile, Tanger","Aide aux devoirs en français pour des élèves du primaire\\nPréparation d'exercices\\nSuivi des progrès avec les parents"],
 ["Bénévole","Association, Tanger","Accueil et orientation des bénéficiaires\\nOrganisation de distributions\\nTravail en équipe"],
 ["Aide à la vente (saisonnière)","Boutique, Tanger","Accueil des clients pendant les fêtes\\nConseil et vente\\nEmballage des cadeaux"]];''')
rep('var INFO=["Microsoft Word","Microsoft Excel (bases)","Internet et e-mail","PowerPoint (bases)","Saisie rapide au clavier","Réseaux sociaux"];',
    'var INFO=["Microsoft Word","Microsoft Excel (bases)","Internet et e-mail","PowerPoint (bases)","Saisie rapide au clavier","Réseaux sociaux","WhatsApp et smartphone","Recherche sur Google","Canva (bases)"];')
rep(' competences:[],info:[],qualites:[]};}', ' competences:[],info:[],qualites:[],savoirFaire:[],activites:[],dispo:[],interetsC:[],sendTo:"",sendWa:""};}')
rep('var CH={competences:COMP,info:INFO,qualites:QUAL};', 'var CH={competences:COMP,info:INFO,qualites:QUAL,savoirFaire:SAVOIR,activites:ACTIV,dispo:DISPO,interetsC:INTER};')

# keep any old ticked values that are no longer in the lists (never lose data)
rep("each(CH[n],function(v,i){var on=d[n].indexOf(v)>-1;", "var opts=CH[n].slice();each(d[n]||[],function(v){if(opts.indexOf(v)<0)opts.push(v)});each(opts,function(v,i){var on=d[n].indexOf(v)>-1;")

# model: merge new data
rep("inter:trim(d.interets),comp:d.competences.concat(lines(d.autresComp))",
    "inter:d.interetsC.concat(trim(d.interets)?[trim(d.interets)]:[]).join(\", \"),dispo:d.dispo.slice(),activ:d.activites.slice(),comp:d.competences.concat(d.savoirFaire,lines(d.autresComp))")
# preview
rep(" if(m.inter){s+='<h4>Centres d\\'intérêt</h4><p>'+esc(m.inter)+'</p>'}",
    " if(m.dispo.length){s+='<h4>Disponibilité</h4>';each(m.dispo,function(c){s+='<p>'+esc(c)+'</p>'})}\n if(m.inter){s+='<h4>Centres d\\'intérêt</h4><p>'+esc(m.inter)+'</p>'}")
rep(" if(m.comp.length){n+='<h5>Compétences</h5><ul>';each(m.comp,function(c){n+='<li>'+esc(c)+'</li>'});n+='</ul>'}",
    " if(m.comp.length){n+='<h5>Compétences</h5><ul>';each(m.comp,function(c){n+='<li>'+esc(c)+'</li>'});n+='</ul>'}\n if(m.activ.length){n+='<h5>Activités et bénévolat</h5><ul>';each(m.activ,function(c){n+='<li>'+esc(c)+'</li>'});n+='</ul>'}")
# pdf
rep(' if(m.inter){sHead("Centres d\'intérêt");sText(m.inter)}',
    ' if(m.dispo.length){sHead("Disponibilité");each(m.dispo,function(c){sText(c)})}\n if(m.inter){sHead("Centres d\'intérêt");sText(m.inter)}')
rep(' if(m.comp.length){mHead("Compétences");each(m.comp,function(c){mText(c,{bullet:1})})}',
    ' if(m.comp.length){mHead("Compétences");each(m.comp,function(c){mText(c,{bullet:1})})}\n if(m.activ.length){mHead("Activités et bénévolat");each(m.activ,function(c){mText(c,{bullet:1})})}')
# empty check: include new groups
rep("if(!m.name&&!m.titre&&!m.contact.length&&!m.form.length&&!m.exp.length&&!m.comp.length&&!d.photo)",
    "if(!m.name&&!m.titre&&!m.contact.length&&!m.form.length&&!m.exp.length&&!m.comp.length&&!m.activ.length&&!d.photo)")

# experience ideas + sending, before backup
rep('/* backup */', r'''/* experience ideas */
(function(){var box=$("expideas"),h="";each(EXPIDEAS,function(x,i){h+='<button type="button" class="btn g" data-idea="'+i+'" style="font-size:14px;padding:10px 12px">+ '+esc(x[0])+'</button>'});box.innerHTML=h;
 box.addEventListener("click",function(e){var t=e.target;if(!t.getAttribute||t.getAttribute("data-idea")===null)return;var x=EXPIDEAS[+t.getAttribute("data-idea")];
  d.experience.push({dates:"",poste:x[0],entreprise:x[1],missions:x[2]});renderList("experience");update();flash("Ajouté ✓ — تزادت. Modifiez les dates.")})})();

/* sending */
function letter(){var nm=trim(trim(d.prenom)+" "+trim(d.nom))||"............",ti=trim(d.titre);
 return "Bonjour Madame, Monsieur,\n\nJe m'appelle "+nm+" et j'habite à "+(trim(d.adresse)||"Tanger")+". "+(ti?"Je souhaite postuler au poste de "+ti+".":"Je souhaite postuler à votre offre d'emploi.")+" Je parle couramment le français et la darija. Je suis sérieuse, ponctuelle et motivée, et je suis disponible immédiatement pour un poste en horaire de jour.\n\nVous trouverez mon CV en pièce jointe.\n\nJe reste à votre disposition pour un entretien"+(trim(d.tel)?" au "+trim(d.tel):"")+".\n\nCordialement,\n"+nm}
function subj(){var nm=trim(trim(d.prenom)+" "+trim(d.nom)),ti=trim(d.titre);return "Candidature"+(ti?" - "+ti:"")+(nm?" - "+nm:"")}
function sendWarn(t){var w=$("sendwarn");w.innerHTML=t;w.style.display=t?"block":"none"}
$("sendmail").addEventListener("click",function(){sendWarn("");var to=trim(d.sendTo);
 if(to&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(to)){sendWarn("L'adresse e-mail de l'entreprise n'est pas correcte.<span class='ar'>الإيميل ديال الشركة ماشي صحيح.</span>");return}
 location.href="mailto:"+encodeURIComponent(to).replace(/%40/g,"@")+"?subject="+encodeURIComponent(subj())+"&body="+encodeURIComponent(letter());
 setTimeout(function(){sendWarn("Si rien ne s'ouvre : ouvrez Gmail, écrivez à l'entreprise et copiez le message de la page des offres (onglet « Message »).<span class='ar'>إلا ما تحل والو: حلي Gmail وكتبي للشركة، وكوبيي الميساج من صفحة العروض.</span>")},2500)});
$("sendwa").addEventListener("click",function(){sendWarn("");var n=String(d.sendWa||"").replace(/[^0-9]/g,"");
 if(n.indexOf("00")===0)n=n.slice(2);else if(n.charAt(0)==="0")n="212"+n.slice(1);
 if(n.length<11){sendWarn("Écrivez le numéro WhatsApp de l'entreprise (ex. : 06 12 34 56 78).<span class='ar'>كتبي نمرة الواتساب ديال الشركة.</span>");return}
 location.href="https://wa.me/"+n+"?text="+encodeURIComponent(letter())});

/* backup */''')
open(p, 'w', encoding='utf-8').write(s)
print('patched')
