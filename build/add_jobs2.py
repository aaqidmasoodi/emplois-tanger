import json, re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
m = re.search(r'const J=(\[.*?\]\n\]);', s, re.S)
J = json.loads(m.group(1))
DJ = "https://www.dreamjob.ma/emploi/"
JS = "https://www.jobsquare.ma/job/"
RK = "https://www.rekrute.com/"
W = "https://www.wadifapublic.ma/fr/anapec/"
# status: 0 check, 3 old, 5 day shift to confirm, 7 open until 11/12/2026, 8 open until 05/12/2026
EXP = "Votre expérience en usine compte ici."
EXP_DR = "التجربة ديالك فالمعمل كتحسب هنا."
NEW = [
 ["Opérateur(trice) de contrôle qualité — 20 postes (CI)", "ANAPEC, Tanger-Fahs-Anjra", "factory", 1, 0, 0, W+"c74c94ad-4fe9-49e3-9d6e-f7222fe97ecc", "", "Sans diplôme, contrat d'insertion ANAPEC. "+EXP, "بلا ديبلوم، عقد إدماج ANAPEC. "+EXP_DR, ""],
 ["Contrôleurs qualité — niveau Bac", "NRR Quality & Metrology, Tanger", "factory", 1, 0, 0, DJ+"postes-de-controleurs-qualite-niveau-bac-a-pourvoir-chez-nrr-quality-metrology-a-tanger/", "", "Annonce du 25/11/2026, pensée comme première expérience. "+EXP, "عرض ديال 25/11/2026، مزيان كأول تجربة. "+EXP_DR, ""],
 ["Opérateur(trice) qualité — contrat ANAPEC", "MMSELEC, Tanger (Jobsquare)", "factory", 1, 0, 0, JS+"17868/opérateur-trice-qualité-h-f-contrat-anapec-tanger/", "", "Niveau Bac, avec ou sans diplôme. "+EXP, "مستوى الباك، بديبلوم ولا بلا. "+EXP_DR, ""],
 ["Agents qualité", "SEBN MA, Tanger", "factory", 1, 0, 0, DJ+"sebn-ma-ouvre-plusieurs-postes-dagents-qualite-a-tanger/", "", "Câblage automobile. Demandez l'équipe de jour. "+EXP, "كابلاج ديال الطوموبيلات. طلبي نوبة النهار. "+EXP_DR, ""],
 ["Contrôleurs qualité", "Covercar Maroc, zone franche Gzenaya", "factory", 0, 0, 0, DJ+"covercar-maroc-recherche-des-controleurs-qualite-a-tanger/", "", "Demande une expérience en contrôle qualité : la vôtre en usine compte.", "كيطلبو تجربة فالكونترول ديال الجودة: التجربة ديالك فالمعمل كتحسب.", "0651185904"],
 ["Contrôleur(se) qualité — 2 équipes", "Zone franche Gzenaya, Tanger (Jobsquare)", "factory", 1, 0, 5, JS+"17143/contrôleur-se-qualité-h-f-2-shifts-zone-franche-gzenaya-tanger/", "", "Deux équipes (matin / après-midi) : demandez celle du matin.", "جوج نوبات (الصباح / العشية): طلبي ديال الصباح.", ""],
 ["Inspectrice qualité IPQC — intérim, 2 postes", "Tectra, Tanger (Jobsquare)", "factory", 1, 1, 0, JS+"24138/inspecteur-trice-qualit%C3%A9-ipqc-h-f-contr%C3%B4le-en-cours-de-production-int%C3%A9rim-2-postes-tanger/", "", "Contrôle pendant la production. Jeunes diplômées acceptées.", "الكونترول وقت الإنتاج. كيقبلو اللي جديدة بالديبلوم.", ""],
 ["Inspectrice qualité IQC — intérim, 3 postes", "Tectra, Tanger (Jobsquare)", "factory", 1, 1, 0, JS+"24137/inspecteur-trice-qualité-iqc-h-f-contrôle-à-la-réception-intérim-3-postes-tanger/", "", "Contrôle des pièces à la réception. Jeunes diplômées acceptées.", "كونترول ديال السلعة ملي كتوصل. كيقبلو اللي جديدة بالديبلوم.", ""],
 ["Contrôleur qualité débutant — industrie (CDI)", "Africarrières, Tanger", "factory", 1, 1, 0, "https://africarrieres.com/maroc/fr/emplois/de-recrutement-controleur-qualite-debutant-industrie-tanger", "", "Pour débutants avec un stage ou une première expérience.", "للي جداد عندهم ستاج ولا أول تجربة.", ""],
 ["Opérateurs sur machines automatiques", "ANAPEC, Tanger (automobile)", "factory", 1, 0, 0, W+"73cd91e9-24ed-4742-9243-90a160ad8eca", "", "Profil débutant accepté (annonce du 2 novembre 2026).", "كيقبلو اللي جديدة (عرض 2 نونبر 2026).", ""],
 ["Agent(e) de saisie — transport international", "SJ Trans, Tanger (Jobsquare)", "office", 1, 0, 7, JS+"28127/agent-e-de-saisie-h-f-transport-international-tanger/", "", "Saisie sur ordinateur, horaires de bureau. Postulez vite.", "الكتابة فالكومبيوتر، وقت البيرو. بعتي دغيا.", ""],
 ["Agents de saisie — 3 postes (Excel, Word)", "JobPlus, Tanger (Jobsquare)", "office", 1, 1, 8, JS+"26106/agent-de-saisie-h-f-bac-2-excel-et-word-3-postes-tanger/", "", "Demande Bac+2 et Excel/Word. Date limite très proche.", "كيطلبو Bac+2 وExcel/Word. الأجل قريب بزاف.", ""],
 ["Agents administratifs débutants", "Medmilk, Tanger", "office", 1, 0, 0, DJ+"medmilk-recrute-des-agents-administratifs-debutants-a-agadir-et-tanger/", "", "Débutants acceptés, travail de bureau dans l'agroalimentaire.", "كيقبلو اللي جداد، خدمة البيرو فشركة ديال الماكلة.", ""],
 ["Stagiaire administratif(ve)", "Akkodis Maroc, Tanger (ReKrute)", "office", 1, 0, 0, RK+"offre-emploi-stagiaire-administratif-recrutement-akkodis-maroc-tanger-182811.html", "", "Stage dans une grande entreprise : bonne première ligne sur le CV.", "ستاج فشركة كبيرة: مزيان للـCV.", ""],
 ["Assistant(e) administratif(ve)", "Akkodis Maroc, Tanger (ReKrute)", "office", 0, 0, 0, RK+"offre-emploi-assistante-admin-recrutement-akkodis-maroc-tanger-186738.html", "", "Grande entreprise, horaires de bureau. Vérifiez les conditions.", "شركة كبيرة، وقت البيرو. شوفي الشروط.", ""],
 ["Chargé(e) clientèle", "Manpower, Tanger (ReKrute)", "call", 1, 0, 0, RK+"offre-emploi-charge-clientele-recrutement-manpower-agences-tanger-180500.html", "", "Service client via une agence d'intérim. Vérifiez si l'offre est ouverte.", "خدمة الكليان مع وكالة. تأكدي واش باقي مفتوح.", ""],
]
urls = {j[6] for j in J}
added = 0
for n in NEW:
    if n[6] not in urls:
        J.append(n); added += 1
out = "const J=[\n" + ",\n".join(" " + json.dumps(j, ensure_ascii=False) for j in J) + "\n];"
s = s[:m.start()] + out + s[m.end():]
open(p, 'w', encoding='utf-8').write(s)
print(added, "added,", len(J), "total")
