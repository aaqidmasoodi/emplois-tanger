import json, re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
m = re.search(r'const J=(\[.*?\]\n\]);', s, re.S)
J = json.loads(m.group(1))
I = "https://ma.indeed.com/viewjob?jk="
DJ = "https://www.dreamjob.ma/emploi/"
# fix two generic links with direct offer pages
for j in J:
    if j[1] == "CAP 21 Property, Tanger": j[6] = I + "d54a54f8b3b616db"
    if j[0] == "Réceptionniste — agence immobilière": j[6] = I + "b492a07fad239dc8"
# [title, company, cat, beginner, degree, status, url, url2, note_fr, note_dr, phone]
# status: 0 check, 2 live list, 3 old post, 5 day shift to confirm, 6 open until 20/12/2026
NEW = [
 ["Assistante administrative", "Client industriel, Tanger (Indeed)", "office", 1, 0, 0, I+"5afbfb46db1213db", "", "Aucune expérience exigée dans l'annonce. Demandez les horaires.", "ما طالبينش التجربة. سولي على الوقت.", ""],
 ["Employés & caissier(ère)s", "Grande distribution, Tanger (Indeed)", "retail", 1, 0, 0, I+"592b72383f638409", "", "Recrute des jeunes avec ou sans diplôme, avec ou sans expérience.", "كيشغلو الشباب بديبلوم ولا بلا ديبلوم، بتجربة ولا بلا تجربة.", ""],
 ["Assistante administrative", "Elena Tex, Tanger (Indeed)", "office", 1, 0, 0, I+"807748651e19bd4a", "", "Suivi des clients et des ventes. Expérience seulement « souhaitable ».", "تتبع الكليان والمبيعات. التجربة ماشي ضرورية.", ""],
 ["Opératrice mailing", "E-Mailing, Tanger (Indeed)", "office", 1, 0, 0, I+"e7bedce139df5c68", "", "Travail sur ordinateur (envoi d'e-mails). Aucune expérience exigée.", "خدمة فالكومبيوتر (صيفط الإيميلات). ما طالبينش التجربة.", ""],
 ["Chargé(e) de service clientèle", "Umnia Bank, Tanger (Indeed)", "call", 1, 0, 3, I+"63e2a4ad5d90f87e", "", "Banque, horaires de bureau. Annonce de janvier 2026 : vérifiez.", "بنكة، وقت البيرو. العرض ديال يناير 2026: تأكدي.", ""],
 ["Caissier(ère) — restauration", "Restaurant, Tanger (Jobsquare)", "retail", 1, 0, 5, "https://www.jobsquare.ma/job/19252/caissier-ère-h-f-restauration-tanger/", "", "Restaurant : demandez un horaire de jour uniquement.", "ريسطورون: طلبي غير خدمة النهار.", ""],
 ["Assistante administrative et aide à la gestion de stock", "Société commerciale, Tanger (Jobsquare)", "office", 1, 0, 0, "https://www.jobsquare.ma/job/6248/assistante-administrative-et-aide-%c3%a0-la-gestion-de-stock/", "", "Première expérience « souhaitée », pas obligatoire.", "التجربة مزيانة ولكن ماشي ضرورية.", ""],
 ["Assistante de boutique (cadeaux et bougies)", "Boutique artisanale, Tanger (Jobsquare)", "retail", 1, 0, 0, "https://www.jobsquare.ma/job/8425/une-assistante-pour-une-boutique-sp%c3%a9cialis%c3%a9e-dans-la-cr%c3%a9ation-de-cadeaux-invit%c3%a9s-et-la-fabrication-de-bougies-artisanales/", "", "Petite boutique calme, travail varié. Bon premier emploi.", "حانوت صغير وهادي، خدمة متنوعة. مزيانة للبداية.", ""],
 ["Stagiaire administratif(ve)", "Entreprise, Tanger (Jobsquare)", "office", 1, 0, 0, "https://www.jobsquare.ma/job/21930/stage-stagiaire-administratif-ve-h-f-gestion-administration-comptabilit%C3%A9-tanger/", "", "Stage : une porte d'entrée pour avoir une première expérience.", "ستاج: باب باش تاخدي أول تجربة.", ""],
 ["Employé(e)s polyvalent(e)s — CDI", "Marjane City, Tanger", "retail", 1, 0, 0, DJ+"marjane-city-recrute-des-employes-polyvalents-a-tanger/", "https://ma.indeed.com/q-marjane-emplois.html", "Grande enseigne, CDI. Caisse, rayons, accueil.", "شركة كبيرة، CDI. الكيس، الرفوف، الأكوي.", ""],
 ["Réceptionniste (H/F) — centre de Tanger", "Jobsquare", "reception", 1, 0, 0, "https://www.jobsquare.ma/job/13334/r%c3%a9ceptionniste-h-f-centre-de-tanger/", "", "Accueil au centre-ville. Vérifiez les horaires.", "أكوي فوسط المدينة. تأكدي من الوقت.", ""],
 ["Hôtesses d'accueil", "Tectra (intérim), Tanger", "reception", 1, 0, 0, DJ+"tectra-recrute-des-hotesses-daccueil/", "", "Agence d'intérim : missions d'accueil en entreprise, souvent en journée.", "وكالة ديال الخدمة المؤقتة: أكوي فالشركات، غالبا بالنهار.", ""],
 ["Hôtesse d'accueil", "Hôtel Idou Malabata, Tanger", "reception", 0, 0, 5, "https://www.dreamjob.ma/emploi/nouvelle-opportunite-a-tanger-idou-malabata-recrute/", "", "Hôtel : acceptez seulement avec un horaire de jour.", "أوطيل: قبلي غير إلا كانت الخدمة بالنهار.", ""],
 ["Hôtesses d'accueil", "Le Mirage, Tanger", "reception", 0, 0, 5, "https://www.dreamjob.ma/secteur/hotellerie-et-restauration/le-mirage-tanger-ouvre-4-postes-a-saisir/", "", "Hôtel de luxe : demandez le poste de jour.", "أوطيل فخم: طلبي خدمة النهار.", ""],
 ["Réceptionnistes", "Royal Tulip, Tanger", "reception", 0, 0, 5, DJ+"royal-tulip-tanger-campagne-de-recrutement/", "", "Campagne de recrutement d'hôtel. Horaire de jour à confirmer.", "أوطيل كيشغل. تأكدي من خدمة النهار.", ""],
 ["Réceptionniste", "Mövenpick Malabata, Tanger", "reception", 0, 0, 5, "https://careers.accor.com/job/receptionniste-in-moevenpick-hotel-and-casino-malabata-tanger-tangie-jid-77215", "", "Grand hôtel : rotations possibles, demandez le jour.", "أوطيل كبير: كاين النوبات، طلبي النهار.", ""],
 ["Réceptionnistes", "Aafer Immobilier, Tanger", "reception", 1, 0, 3, DJ+"aafer-immobilier-recrute-receptionnistes/", "", "Agence immobilière, horaires de bureau. Ancienne annonce : appelez l'agence.", "وكالة عقارية، وقت البيرو. عرض قديم: تاصلي بالوكالة.", ""],
 ["Agente administrative et commerciale", "Centre de formation (via CIMACEF), Tanger", "office", 1, 0, 0, DJ+"5-postes-ouverts-a-tanger-avec-cimacef/", "", "Suivi des dossiers des stagiaires et accueil. Horaires de bureau.", "تتبع الدوسيات والأكوي. وقت البيرو.", ""],
 ["Secrétaire polyvalente (CDD)", "ANAPEC, Tanger-Assilah", "office", 0, 1, 0, "https://www.wadifapublic.ma/fr/anapec/13898eca-33d0-4b20-a008-65ff7c36bb17", "", "Demande un diplôme de technicien spécialisé en administration.", "كيطلبو ديبلوم تقني متخصص فالإدارة.", ""],
 ["Toutes les offres ANAPEC à Tanger", "WadifaPublic (environ 128 offres)", "office", 1, 0, 2, "https://www.wadifapublic.ma/fr/anapec/ville/tanger", "", "Offres de l'État. Ex. : 7 postes de vendeuse en prêt-à-porter, expérience non indispensable.", "عروض الدولة. مثلا: 7 بلايص ديال البيع فالحوايج، بلا تجربة ضرورية.", ""],
 ["Caissier(ère) — showroom Toyota", "Jameel Motors, Tanger (ReKrute)", "retail", 0, 0, 0, "https://www.rekrute.com/offre-emploi-caissier---showroom-automobile-toyota-recrutement-jameel-motors-tanger-186461.html", "", "Caisse dans un showroom : horaires de bureau, environnement calme.", "الكيس فشوروم ديال الطوموبيلات: وقت البيرو، بلاصة هادية.", ""],
 ["Vente et accueil en boutique", "Annonce Avito, Tanger", "retail", 1, 0, 0, "https://www.avito.ma/fr/centre_ville/autres_emplois/Offre_d_emploi_à_Tanger_58144221.htm", "", "Annonce locale : le numéro s'affiche sur Avito (bouton « Appeler »).", "إعلان محلي: النمرة كتبان فأفيطو (زر «Appeler»).", ""],
 ["Réceptionnistes", "Groupe CIM Santé, Tanger", "medical", 1, 0, 3, DJ+"groupe-cim-sante-recrute-des-receptionnistes/", "", "Ancienne annonce, mais ce groupe recrute souvent. Envoyez votre CV.", "عرض قديم، ولكن هاد المجموعة كتشغل بزاف. صيفطي CV ديالك.", ""],
 ["Éducatrice — toute petite section", "Nouvelle crèche maternelle, Tanger (ReKrute)", "school", 1, 0, 0, "https://www.rekrute.com/creche-maternelle-emploi-recrutement-318434.html", "", "Crèche : horaires de journée, pas de nuit.", "روض الأطفال: الخدمة بالنهار، بلا ليل.", ""],
 ["Éducateurs du préscolaire", "Teach For Morocco (Tanger possible)", "school", 0, 1, 0, DJ+"teach-for-morocco-recrute-des-educateurs-du-prescolaire/", "", "Demande Bac+2 et intérêt pour la petite enfance.", "كيطلبو Bac+2 والاهتمام بالأطفال الصغار.", ""],
 ["Éducatrices maternelle", "Maroc Force Emploi, Tanger", "school", 0, 1, 3, DJ+"maroc-force-emploi-recrute-educatrices/", "", "Demande un diplôme petite enfance. Ancienne annonce.", "كيطلبو ديبلوم ديال الطفولة الصغيرة. عرض قديم.", ""],
 ["Offres centres d'appels à Tanger", "Jooble", "call", 1, 0, 2, "https://ma.jooble.org/emploi-call-centre/Tanger", "", "Liste réunie de plusieurs sites. Choisissez francophone ou arabophone.", "لائحة من بزاف ديال السيتات. ختاري francophone ولا arabophone.", ""],
 ["Recrutement profils francophones", "Centre d'appels, Tanger (Jobsquare)", "call", 1, 0, 0, "https://www.jobsquare.ma/job/5663/recrutement-des-profils-francophones/", "", "Pour les personnes qui parlent bien français. Vérifiez si l'annonce est ouverte.", "للي كيهضرو الفرنسية مزيان. تأكدي واش باقي مفتوح.", ""],
 ["Opératrice de couture — 20 postes, CDI", "Covercar Maroc, Tanger Free Zone", "factory", 1, 0, 6, "https://www.jobsquare.ma/job/31120/opérateur-trice-de-couture-h-f-20-postes-cdi-débutants-accepté-e-s-tanger-free-zone/", "", "Débutantes acceptées, formation interne. Usine : demandez l'équipe de jour.", "كيقبلو اللي جديدة، والتكوين داخل الشركة. معمل: طلبي نوبة النهار.", "0651185904"],
 ["Opératrices de confection — 50 postes", "Espatex, Tanger (Jobsquare)", "factory", 1, 0, 0, "https://www.jobsquare.ma/job/21004/opérateurs-opératrices-de-confection-h-f-50-postes-débutants-acceptés-tanger/", "", "Sans diplôme, débutantes acceptées, CDI, salaire au SMIG ou plus.", "بلا ديبلوم، كيقبلو اللي جديدة، CDI، الخلصة SMIG ولا كثر.", ""],
 ["Offres caissière / vente — Marjane", "Indeed Maroc", "retail", 1, 0, 2, "https://ma.indeed.com/q-marjane-emplois.html", "", "Cherchez « Tanger » dans la liste.", "قلبي على «Tanger» فاللائحة.", ""],
]
for n in NEW:
    J.append(n)
for j in J:
    while len(j) < 11: j.append("")
out = "const J=[\n" + ",\n".join(" " + json.dumps(j, ensure_ascii=False) for j in J) + "\n];"
s = s[:m.start()] + out + s[m.end():]
open(p, 'w', encoding='utf-8').write(s)
print(len(J), "jobs")
