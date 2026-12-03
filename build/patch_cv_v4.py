import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

# factory / quality-control experience idea (first in list)
rep('var EXPIDEAS=[\n',
    'var EXPIDEAS=[\n ["Opératrice de production / contrôle qualité","Usine automobile, zone franche de Tanger","Contrôle visuel de la qualité des pièces\\nRespect des consignes de qualité et de sécurité\\nTravail en équipe sur une ligne de production\\nSignalement des pièces non conformes"],\n')
# quality skills (appended so older ticks keep matching)
rep('"Travail en équipe","Gestion des réclamations"];',
    '"Travail en équipe","Gestion des réclamations","Contrôle qualité visuel","Respect des procédures et des normes","Rigueur et précision","Travail sur ligne de production","Respect des consignes de sécurité"];')
rep('<option value="Assistante maternelle"></datalist>',
    '<option value="Assistante maternelle"><option value="Agent de contrôle qualité"><option value="Opératrice de saisie"><option value="Opératrice de production"></datalist>')

# spelling checker UI (above the PDF button)
rep('<button class="btn big" type="button" id="mkpdf">',
    '''<button class="btn g" type="button" id="spell" style="display:block;width:100%;margin:10px 0 0">Vérifier l'orthographe ✓ <span class="ar" style="display:inline">صححي الأخطاء</span></button>
  <div id="spellres"></div>
  <button class="btn big" type="button" id="mkpdf">''')

# spelling checker JS
rep('/* experience ideas */', r'''/* spelling: common mistakes -> fixes */
var FIX={"moroccaine":["Marocaine"],"morrocaine":["Marocaine"],"marrocaine":["Marocaine"],"moroccan":["Marocaine"],"celebataire":["Célibataire"],"celibataire":["Célibataire"],"célébataire":["Célibataire"],
 "siences":["sciences"],"sciance":["science"],"sciances":["sciences"],"francais":["français"],"francaise":["française"],"francaises":["françaises"],
 "facultés":["Faculté","ecole"],"faculte":["Faculté"],"etudes":["Études","diplome"],"lettre":["Lettres","ecole|diplome"],
 "assistance":["Assistante","titre|poste"],"assistant":["Assistante","titre|poste"],"vendeur":["Vendeuse","titre|poste"],
 "secretaire":["Secrétaire"],"receptionniste":["Réceptionniste"],"hotesse":["Hôtesse"],"telephone":["téléphone"],"experience":["expérience"],
 "qualite":["qualité"],"controle":["contrôle"],"control":["Contrôle qualité","missions"],"anglai":["Anglais"],"tetouan":["Tétouan"],"fes":["Fès","ecole|adresse"]};
var CAPS={"arabe":"Arabe","darija":"Darija","français":"Français","francais":"Français","anglais":"Anglais","espagnol":"Espagnol"};
function spellScan(){var out=[];
 function chk(val,path){if(!val)return;var words=String(val).match(/[A-Za-zÀ-ÿ]+/g)||[];each(words,function(w){var k=w.toLowerCase(),f=FIX[k],to;
  if(/^langues/.test(path)&&CAPS[k]){to=CAPS[k]}
  else if(f){if(f[1]&&!new RegExp(f[1]).test(path))return;to=f[0];
   if(w.charAt(0)!==w.charAt(0).toLowerCase())to=to.charAt(0).toUpperCase()+to.slice(1)}
  else if(k==="tanger"&&w==="tanger")to="Tanger";
  if(!to||to===w)return;out.push({path:path,from:w,to:to})})}
 each(["titre","adresse","nationalite","situation","profil","autresComp","interets"],function(k){chk(d[k],k)});
 each(d.formation,function(x,i){chk(x.dates,"formation."+i+".dates");chk(x.diplome,"formation."+i+".diplome");chk(x.ecole,"formation."+i+".ecole")});
 each(d.experience,function(x,i){chk(x.poste,"experience."+i+".poste");chk(x.entreprise,"experience."+i+".entreprise");chk(x.missions,"experience."+i+".missions")});
 each(d.langues,function(x,i){chk(x.nom,"langues."+i+".nom")});
 /* duplicate languages / odd dates */
 var seen={},dup=[];each(d.langues,function(l){var k=trim(l.nom).toLowerCase().replace(/ç/g,"c");if(!k)return;if(seen[k])dup.push(trim(l.nom));seen[k]=1});
 var extra=[];if(dup.length)extra.push("Langue en double : « "+esc(dup.join(", "))+" ». Gardez une seule ligne par langue.<span class='ar'>كاينة لغة مكتوبة جوج مرات. خلي غير سطر واحد لكل لغة.</span>");
 each(d.formation.concat(d.experience),function(x){if(/_/.test(x.dates||""))extra.push("Dates : écrivez « 2023 – 2024 » plutôt que « "+esc(x.dates)+" ».<span class='ar'>كتبي التواريخ بحال: 2023 – 2024</span>")});
 return{fix:out,extra:extra}}
function getP(path){var a=path.split("."),o=d;for(var i=0;i<a.length-1;i++)o=o[a[i]];return[o,a[a.length-1]]}
function spellShow(){var r=spellScan(),h="";
 if(!r.fix.length&&!r.extra.length){h='<div class="tip">Aucune faute trouvée dans la liste ✓<span class="ar">ما لقينا حتى غلطة ✓</span></div>'}
 else{h='<div class="tip">';each(r.fix,function(f,i){h+='<div style="margin:6px 0"><s>'+esc(f.from)+'</s> → <b>'+esc(f.to)+'</b> <button type="button" class="btn" style="padding:6px 12px;font-size:14px;margin:0 0 0 6px" data-fx="'+i+'">Corriger</button></div>'});
  each(r.extra,function(t){h+='<div style="margin:6px 0">⚠ '+t+'</div>'});
  if(r.fix.length)h+='<button type="button" class="btn b" data-fx="all" style="margin-top:8px">Tout corriger — صححي كلشي</button>';h+='</div>'}
 $("spellres").innerHTML=h;$("spellres")._r=r}
function spellApply(f){var t=getP(f.path),o=t[0],k=t[1];o[k]=String(o[k]).replace(new RegExp("(^|[^A-Za-zÀ-ÿ])"+f.from+"(?![A-Za-zÀ-ÿ])"),"$1"+f.to)}
$("spell").addEventListener("click",spellShow);
$("spellres").addEventListener("click",function(e){var t=e.target,v=t.getAttribute&&t.getAttribute("data-fx");if(v===null||v===undefined)return;var r=$("spellres")._r;
 if(v==="all")each(r.fix,spellApply);else spellApply(r.fix[+v]);
 each(F,function(el){el.value=d[el.getAttribute("data-f")]||""});each(["formation","experience","langues"],renderList);update();spellShow()});

/* experience ideas */''')
open(p, 'w', encoding='utf-8').write(s)
print('patched')
