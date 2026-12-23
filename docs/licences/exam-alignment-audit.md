# Audit par matière des examens théoriques

Inventaire exécuté le 2026-12-23 — avions, France / EASA.

**Conclusion : format PPL/LAPL vérifié et chaque rubrique de leur programme enseignée et interrogée ; validation par un instructeur à obtenir. Les cinq parcours couvrent leur programme.**

Cet audit contrôle tous les fichiers de contenu, les catégories d’examen, les choix, traductions, références et quotas déclarés. Il inventorie les chapitres et les priorités par matière ; il ne prétend pas valider individuellement toutes les affirmations ni tous les objectifs EASA. Une quantité suffisante de QCM ne constitue pas une preuve de représentativité.

La [contre-vérification réglementaire et pédagogique du 28 septembre 2026](regulatory-level-review-2026-09-28.md) précise les sources actuelles, les lacunes confirmées et les limites de cette comparaison. La date d’exécution de ce script ne vaut pas nouvelle validation des textes réglementaires.

## Références et limites

- [DGAC : quotas PPL/LAPL](https://www.ecologie.gouv.fr/sites/default/files/documents/nouveau_format_examens_theoriques_PPL_LAPL_BPL_SPL.pdf) : 9 matières, 128 questions, 212 minutes, 75 % par matière.
- [EASA : quotas par matière](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67) : tableau public édition août 2023 ; comparaison ATPL(A), CPL(A), IR(A) modulaire complet.
- [Amendement 2025/002/R](https://www.easa.europa.eu/sites/default/files/dfu/amc_gm_to_part-ara_-_issue_1_amendment_13.pdf) : correction de durée du 070 CPL(H), sans modification des colonnes avion contrôlées ici.
- [ECQB 2026 et objectifs](https://www.easa.europa.eu/en/domains/aircrew-and-medical/european-central-question-bank-ecqb) : banque officielle non publique ; aucune comparaison question par question avec cette banque. Les objectifs publiés et les annexes de référence sont la base de la revue pédagogique.
- IR désigne ici la qualification complète, pas le CB-IR ni le BIR. Le choix de langue/unités ne transforme pas le cours en préparation FAA ou UK CAA.

## Mode examen et couverture

Le code `internal/learning/ppl_exam.go` propose les neuf épreuves du PPL et du LAPL, chacune avec sa propre banque. Les quotas et durées sont comparés ci-dessous à la note DGAC. Le site applique 75 % par matière, zéro aux blancs, aucun point négatif, un délai conservé au rechargement et des corrections après remise. IR(A) dispose du même simulateur, avec le nombre de questions par thème de AMC1 ARA.FCL.300(b) (`internal/learning/professional_papers.json`). CPL(A) dispose du même simulateur, avec le nombre de questions par thème de AMC1 ARA.FCL.300(b) (`internal/learning/professional_papers.json`). ATPL(A) dispose du même simulateur, avec le nombre de questions par thème de AMC1 ARA.FCL.300(b) (`internal/learning/professional_papers.json`). Les limites de tentatives, sessions et validité administrative ne sont pas simulées.

Les vrai/faux des parcours PPL et LAPL sont des révisions et sont exclus des épreuves blanches ; le tableau de chaque parcours les compte à part. Le marquage `exam-mcq` indique un type de question éligible ; il ne constitue pas une validation par une autorité. Chaque question PPL porte la rubrique du programme qu’elle évalue (`scripts/seed/ppl_syllabus.json`, AMC1 FCL.210, colonne avion) ; `docs/ppl-syllabus-index.json` donne le nombre de QCM par rubrique. Les questions sont originales : la banque officielle n’est pas publique.

## PPL(A)

| Matière | Officiel Q / min | Chapitres | QCM / révision | Déficit numérique QCM | Format déclaré |
|---|---:|---:|---:|---:|---|
| airlaw — Droit aérien | 20 / 30 | 22 | 304 / 70 | 0 | Moteur concordant |
| human_performance — Performance humaine | 12 / 18 | 9 | 156 / 0 | 0 | Moteur concordant |
| meteorology — Météorologie | 20 / 30 | 16 | 266 / 0 | 0 | Moteur concordant |
| communications — Communications | 8 / 12 | 8 | 136 / 0 | 0 | Moteur concordant |
| navigation — Navigation | 20 / 50 | 17 | 273 / 0 | 0 | Moteur concordant |
| principles_of_flight — Principes du vol | 12 / 18 | 11 | 172 / 0 | 0 | Moteur concordant |
| operational_procedures — Procédures opérationnelles | 12 / 18 | 10 | 164 / 0 | 0 | Moteur concordant |
| flight_performance_planning — Performances et préparation du vol | 12 / 18 | 12 | 194 / 0 | 0 | Moteur concordant |
| aircraft_general — Connaissance générale de l’aéronef | 12 / 18 | 18 | 299 / 0 | 0 | Moteur concordant |

Le déficit est seulement le nombre de QCM manquants pour un tirage sans répétition ; zéro ne prouve ni la couverture ni la difficulté attendue.

### Droit aérien

Chapitres : `PPL_AIRLAW_001` — L’OACI, ses annexes et l’application des règles; `PPL_AIRLAW_002` — Licences PPL et LAPL : obtenir, exercer, maintenir; `PPL_AIRLAW_003` — Navigabilité, immatriculation et assurance de l’aéronef; `PPL_AIRLAW_004` — Espaces aériens : volumes, limites et accès; `PPL_AIRLAW_005` — Vol à vue et vol aux instruments : règles et conditions; `PPL_AIRLAW_006` — Règles de l’air : responsabilité, vigilance et rencontres; `PPL_AIRLAW_007` — Le plan de vol : quand, comment, jusqu’à la clôture; `PPL_AIRLAW_008` — Services de la circulation aérienne et clairances; `PPL_AIRLAW_009` — Urgence, détresse et imprévus : les règles; `PPL_AIRLAW_010` — Documents de bord et responsabilités avant le vol; `PPL_AIRLAW_011` — Minima VMC : visibilité et distance aux nuages; `PPL_AIRLAW_012` — Priorités et prévention des abordages; `PPL_AIRLAW_013` — Classes d’espace A à G, RMZ et TMZ; `PPL_AIRLAW_014` — Aérodromes : pistes, marques, feux et panneaux; `PPL_AIRLAW_015` — Signaux visuels et de circulation au sol; `PPL_AIRLAW_016` — Interception, recherche et sauvetage, sûreté; `PPL_AIRLAW_017` — Calage altimétrique, niveaux et transpondeur; `PPL_AIRLAW_018` — Information aéronautique et notification des événements; `PPL_AIRLAW_019` — Règles françaises utiles au pilote VFR; `PPL_AIRLAW_020` — Circuit, contrôle d’aérodrome, AFIS et VFR spécial; `PPL_AIRLAW_021` — Licences, qualifications et aptitude médicale; `PPL_AIRLAW_022` — Convention de Chicago, OACI et statut des aéronefs.

**Revue à mener / approfondir :** Relire les règles à chaque amendement de SERA, de Part-FCL, de Part-NCO et de l’AIP : c’est la matière qui se périme le plus vite.

### Performance humaine

Chapitres : `PPL_HP_001` — Aptitude, atmosphère, respiration et circulation; `PPL_HP_002` — Attention, perception et prise de décision; `PPL_HP_003` — Hypoxie, hyperventilation et vision en altitude; `PPL_HP_004` — Système nerveux, audition, équilibre et désorientation; `PPL_HP_005` — Voir et être vu : œil, exploration visuelle et illusions d’approche; `PPL_HP_006` — Santé, barotraumatismes, alimentation et substances; `PPL_HP_007` — Mémoire, erreur humaine et conscience de la situation; `PPL_HP_008` — Personnalité, attitudes, stress et fatigue; `PPL_OP_006` — Gestion des ressources, menaces et communication à bord.

**Revue à mener / approfondir :** Faire relire les seuils d’oxygène, d’alcool et de plongée par un instructeur ou un médecin aéronautique.

### Météorologie

Chapitres : `PPL_MET_001` — L’atmosphère terrestre et l’atmosphère type; `PPL_MET_002` — Altimétrie : calages, altitudes et erreurs; `PPL_MET_003` — Température, humidité et changements d’état; `PPL_MET_004` — Vent, pression et circulation générale; `PPL_MET_005` — Nuages et précipitations; `PPL_MET_006` — Brumes, brouillards et visibilité; `PPL_MET_007` — Masses d’air et fronts; `PPL_MET_008` — Orage, givrage et cisaillement : reconnaître le danger; `PPL_MET_009` — METAR, TAF et SIGMET : décoder et décider; `PPL_MET_010` — Météo du vol VFR : dossier, analyse et décision; `PPL_MET_011` — Anticyclones, dépressions et situations types; `PPL_MET_012` — Vents locaux, ondes, turbulence et montagne; `PPL_MET_013` — Orages, lignes de grains, foudre et microrafales; `PPL_MET_014` — Givrage : types, sévérité et stratégies; `PPL_MET_015` — Observations et cartes : TEMSI, WINTEM, isobares; `PPL_MET_016` — Stabilité, gradients adiabatiques et inversions.

**Revue à mener / approfondir :** Comparer chaque année les exemples de METAR, TAF, TEMSI et WINTEM au guide aviation de Météo-France.

### Communications

Chapitres : `PPL_COM_001` — Construire un appel et collationner; `PPL_COM_002` — Panne radio et communications d’urgence; `PPL_COM_003` — Alphabet, nombres, heures et mots normalisés; `PPL_COM_004` — Fréquences VHF, stations, abréviations et codes Q; `PPL_COM_005` — Indicatifs, catégories de messages et essais radio; `PPL_COM_006` — Un vol VFR à la radio, du parking au parking; `PPL_OP_004` — Communiquer sur un aérodrome et en route; `PPL_RAD_001` — Comprendre une clairance et la collationner.

**Revue à mener / approfondir :** Un QCM ne valide pas la compétence orale : la pratique de la phraséologie reste à faire avec un instructeur.

### Navigation

Chapitres : `PPL_NAV_001` — Distances, directions, route et cap; `PPL_NAV_002` — Lire la carte aéronautique; `PPL_NAV_003` — Navigation à l’estime; `PPL_NAV_004` — VOR, NDB et DME : lire et se situer; `PPL_NAV_005` — GNSS : principe, précision et pièges; `PPL_NAV_006` — Journal de navigation et calculs de vol; `PPL_NAV_007` — Navigation à vue : repères et égarement; `PPL_NAV_008` — Construire une navigation VFR; `PPL_NAV_009` — Triangle des vitesses et correction de route; `PPL_NAV_010` — La Terre, les coordonnées et le temps; `PPL_NAV_011` — Magnétisme, compas et conversions de cap; `PPL_NAV_012` — Projections : Mercator et Lambert; `PPL_NAV_013` — Ondes, VDF, NDB et ADF; `PPL_NAV_014` — VOR et DME : radiales, erreurs et portée; `PPL_NAV_015` — Radar, SSR et transpondeur; `PPL_NAV_016` — Calculateur : vitesses, altitudes et conversions; `PPL_NAV_017` — Lire la carte aéronautique au 1/500 000.

**Revue à mener / approfondir :** Faire vérifier les exercices de carte et de triangle des vitesses avec le matériel admis à l’examen (rapporteur, computeur).

### Principes du vol

Chapitres : `PPL_POF_001` — Lois de base et forces aérodynamiques; `PPL_POF_002` — Décrochage, virage et facteur de charge; `PPL_POF_003` — Stabilité longitudinale, finesse et effet de sol; `PPL_POF_004` — Profil, forme de l’aile et répartition des pressions; `PPL_POF_005` — Coefficients, tourbillons marginaux et traînées; `PPL_POF_006` — Couche limite, décrochage et vrille; `PPL_POF_007` — Volets, becs et contamination de la voilure; `PPL_POF_008` — Gouvernes, lacet inverse et stabilité latérale; `PPL_POF_009` — Domaine de vol : limites, V-n, rafales et flutter; `PPL_POF_010` — Hélice : traction et effets sur l’avion; `PPL_POF_011` — Mécanique du vol : palier, montée, descente, plané, virage.

**Revue à mener / approfondir :** Faire relire les courbes et les facteurs de charge par un instructeur.

### Procédures opérationnelles

Chapitres : `PPL_EMG_001` — Se dérouter : décider, calculer, annoncer; `PPL_OP_001` — Préparer le vol et inspecter l’avion; `PPL_OP_002` — Rouler et décoller; `PPL_OP_003` — Approche, atterrissage et remise de gaz; `PPL_OP_005` — Pannes et urgences en vol; `PPL_OP_007` — Règles d’exploitation : Part-NCO; `PPL_OP_008` — Feu et fumée : reconnaître et agir; `PPL_OP_009` — Turbulence de sillage et cisaillement de vent; `PPL_OP_010` — Atterrissage d’urgence, de précaution, amerrissage, évacuation; `PPL_OP_011` — Pistes contaminées, bruit et incursions sur piste.

**Revue à mener / approfondir :** Relire les procédures de sillage, de contamination des pistes et d’urgence à chaque amendement.

### Performances et préparation du vol

Chapitres : `PPL_AC_006` — Performances : décider avant de décoller; `PPL_FP_001` — Calculer le carburant et les réserves; `PPL_FP_002` — Le plan de vol OACI et son dépôt; `PPL_FP_003` — Suivre le vol et replanifier; `PPL_FP_004` — Préparer le vol : carte VAC, AIP, NOTAM et espaces; `PPL_MB_001` — Calculer la masse et le centrage; `PPL_MB_002` — Devis de masse et enveloppe de centrage; `PPL_MB_003` — Documents, limites et méthode graphique; `PPL_PERF_001` — Lire et interpoler un tableau de performances; `PPL_PERF_002` — Monter : taux, pente et altitude-densité; `PPL_PERF_003` — Décollage et atterrissage : distances, facteurs et marges; `PPL_PERF_004` — Croisière : autonomie, distance franchissable et plané.

**Revue à mener / approfondir :** Les tableaux et enveloppes sont des exercices : ils ne remplacent pas le manuel de vol de l’avion utilisé.

### Connaissance générale de l’aéronef

Chapitres : `PPL_AC_001` — Cellule : structure, matériaux et efforts; `PPL_AC_002` — Le moteur à pistons : principe et surveillance; `PPL_AC_003` — Circuits carburant, électrique et hydraulique; `PPL_AC_004` — Instruments de base : principe et lecture; `PPL_AC_005` — Équipements radio et surveillance à bord; `PPL_AC_007` — Commandes de vol : du manche à la gouverne; `PPL_AC_008` — Limitations : lire et respecter le manuel de vol; `PPL_AC_009` — Électricité : bases, batterie, alternateur et protections; `PPL_AC_010` — Carburant, carburation et givrage carburateur; `PPL_AC_011` — Allumage, lubrification et refroidissement; `PPL_AC_012` — Hélice, réglages et conduite du moteur; `PPL_AC_013` — Train, freins, pneus, hydraulique et antigivrage; `PPL_INS_001` — Vitesses : de l’indication au sol; `PPL_INS_002` — Recouper les instruments et détecter une panne; `PPL_INS_003` — Le compas magnétique; `PPL_INS_004` — Les instruments gyroscopiques; `PPL_INS_005` — Altimètre, variomètre et anémomètre : erreurs et blocages; `PPL_INS_006` — Instruments moteur, jauges, alarmes et écrans.

**Revue à mener / approfondir :** Les limites citées sont des ordres de grandeur : le manuel de vol de l’avion utilisé fait foi.

## LAPL(A)

| Matière | Officiel Q / min | Chapitres | QCM / révision | Déficit numérique QCM | Format déclaré |
|---|---:|---:|---:|---:|---|
| airlaw — Droit aérien | 20 / 30 | 22 | 304 / 70 | 0 | Moteur concordant |
| human_performance — Performance humaine | 12 / 18 | 9 | 156 / 0 | 0 | Moteur concordant |
| meteorology — Météorologie | 20 / 30 | 16 | 266 / 0 | 0 | Moteur concordant |
| communications — Communications | 8 / 12 | 8 | 136 / 0 | 0 | Moteur concordant |
| navigation — Navigation | 20 / 50 | 17 | 273 / 0 | 0 | Moteur concordant |
| principles_of_flight — Principes du vol | 12 / 18 | 11 | 172 / 0 | 0 | Moteur concordant |
| operational_procedures — Procédures opérationnelles | 12 / 18 | 10 | 164 / 0 | 0 | Moteur concordant |
| flight_performance_planning — Performances et préparation du vol | 12 / 18 | 12 | 194 / 0 | 0 | Moteur concordant |
| aircraft_general — Connaissance générale de l’aéronef | 12 / 18 | 18 | 299 / 0 | 0 | Moteur concordant |

Le déficit est seulement le nombre de QCM manquants pour un tirage sans répétition ; zéro ne prouve ni la couverture ni la difficulté attendue.

### Droit aérien

Chapitres : `LAPL_AIRLAW_001` — L’OACI, ses annexes et l’application des règles; `LAPL_AIRLAW_002` — Licences PPL et LAPL : obtenir, exercer, maintenir; `LAPL_AIRLAW_003` — Navigabilité, immatriculation et assurance de l’aéronef; `LAPL_AIRLAW_004` — Espaces aériens : volumes, limites et accès; `LAPL_AIRLAW_005` — Vol à vue et vol aux instruments : règles et conditions; `LAPL_AIRLAW_006` — Règles de l’air : responsabilité, vigilance et rencontres; `LAPL_AIRLAW_007` — Le plan de vol : quand, comment, jusqu’à la clôture; `LAPL_AIRLAW_008` — Services de la circulation aérienne et clairances; `LAPL_AIRLAW_009` — Urgence, détresse et imprévus : les règles; `LAPL_AIRLAW_010` — Documents de bord et responsabilités avant le vol; `LAPL_AIRLAW_011` — Minima VMC : visibilité et distance aux nuages; `LAPL_AIRLAW_012` — Priorités et prévention des abordages; `LAPL_AIRLAW_013` — Classes d’espace A à G, RMZ et TMZ; `LAPL_AIRLAW_014` — Aérodromes : pistes, marques, feux et panneaux; `LAPL_AIRLAW_015` — Signaux visuels et de circulation au sol; `LAPL_AIRLAW_016` — Interception, recherche et sauvetage, sûreté; `LAPL_AIRLAW_017` — Calage altimétrique, niveaux et transpondeur; `LAPL_AIRLAW_018` — Information aéronautique et notification des événements; `LAPL_AIRLAW_019` — Règles françaises utiles au pilote VFR; `LAPL_AIRLAW_020` — Circuit, contrôle d’aérodrome, AFIS et VFR spécial; `LAPL_AIRLAW_021` — Licences, qualifications et aptitude médicale; `LAPL_AIRLAW_022` — Convention de Chicago, OACI et statut des aéronefs.

**Revue à mener / approfondir :** Relire les règles à chaque amendement de SERA, de Part-FCL, de Part-NCO et de l’AIP : c’est la matière qui se périme le plus vite.

### Performance humaine

Chapitres : `LAPL_HP_001` — Aptitude, atmosphère, respiration et circulation; `LAPL_HP_002` — Attention, perception et prise de décision; `LAPL_HP_003` — Hypoxie, hyperventilation et vision en altitude; `LAPL_HP_004` — Système nerveux, audition, équilibre et désorientation; `LAPL_HP_005` — Voir et être vu : œil, exploration visuelle et illusions d’approche; `LAPL_HP_006` — Santé, barotraumatismes, alimentation et substances; `LAPL_HP_007` — Mémoire, erreur humaine et conscience de la situation; `LAPL_HP_008` — Personnalité, attitudes, stress et fatigue; `LAPL_OP_006` — Gestion des ressources, menaces et communication à bord.

**Revue à mener / approfondir :** Faire relire les seuils d’oxygène, d’alcool et de plongée par un instructeur ou un médecin aéronautique.

### Météorologie

Chapitres : `LAPL_MET_001` — L’atmosphère terrestre et l’atmosphère type; `LAPL_MET_002` — Altimétrie : calages, altitudes et erreurs; `LAPL_MET_003` — Température, humidité et changements d’état; `LAPL_MET_004` — Vent, pression et circulation générale; `LAPL_MET_005` — Nuages et précipitations; `LAPL_MET_006` — Brumes, brouillards et visibilité; `LAPL_MET_007` — Masses d’air et fronts; `LAPL_MET_008` — Orage, givrage et cisaillement : reconnaître le danger; `LAPL_MET_009` — METAR, TAF et SIGMET : décoder et décider; `LAPL_MET_010` — Météo du vol VFR : dossier, analyse et décision; `LAPL_MET_011` — Anticyclones, dépressions et situations types; `LAPL_MET_012` — Vents locaux, ondes, turbulence et montagne; `LAPL_MET_013` — Orages, lignes de grains, foudre et microrafales; `LAPL_MET_014` — Givrage : types, sévérité et stratégies; `LAPL_MET_015` — Observations et cartes : TEMSI, WINTEM, isobares; `LAPL_MET_016` — Stabilité, gradients adiabatiques et inversions.

**Revue à mener / approfondir :** Comparer chaque année les exemples de METAR, TAF, TEMSI et WINTEM au guide aviation de Météo-France.

### Communications

Chapitres : `LAPL_COM_001` — Construire un appel et collationner; `LAPL_COM_002` — Panne radio et communications d’urgence; `LAPL_COM_003` — Alphabet, nombres, heures et mots normalisés; `LAPL_COM_004` — Fréquences VHF, stations, abréviations et codes Q; `LAPL_COM_005` — Indicatifs, catégories de messages et essais radio; `LAPL_COM_006` — Un vol VFR à la radio, du parking au parking; `LAPL_OP_004` — Communiquer sur un aérodrome et en route; `LAPL_RAD_001` — Comprendre une clairance et la collationner.

**Revue à mener / approfondir :** Un QCM ne valide pas la compétence orale : la pratique de la phraséologie reste à faire avec un instructeur.

### Navigation

Chapitres : `LAPL_NAV_001` — Navigation LAPL : vent et route; `LAPL_NAV_002` — Distances, directions, route et cap; `LAPL_NAV_003` — Lire la carte aéronautique; `LAPL_NAV_004` — Navigation à l’estime; `LAPL_NAV_005` — VOR, NDB et DME : lire et se situer; `LAPL_NAV_006` — GNSS : principe, précision et pièges; `LAPL_NAV_007` — Journal de navigation et calculs de vol; `LAPL_NAV_008` — Navigation à vue : repères et égarement; `LAPL_NAV_009` — Construire une navigation VFR; `LAPL_NAV_011` — La Terre, les coordonnées et le temps; `LAPL_NAV_012` — Magnétisme, compas et conversions de cap; `LAPL_NAV_013` — Projections : Mercator et Lambert; `LAPL_NAV_014` — Ondes, VDF, NDB et ADF; `LAPL_NAV_015` — VOR et DME : radiales, erreurs et portée; `LAPL_NAV_016` — Radar, SSR et transpondeur; `LAPL_NAV_017` — Calculateur : vitesses, altitudes et conversions; `LAPL_NAV_018` — Lire la carte aéronautique au 1/500 000.

**Revue à mener / approfondir :** Faire vérifier les exercices de carte et de triangle des vitesses avec le matériel admis à l’examen (rapporteur, computeur).

### Principes du vol

Chapitres : `LAPL_POF_001` — Lois de base et forces aérodynamiques; `LAPL_POF_002` — Décrochage, virage et facteur de charge; `LAPL_POF_003` — Stabilité longitudinale, finesse et effet de sol; `LAPL_POF_004` — Profil, forme de l’aile et répartition des pressions; `LAPL_POF_005` — Coefficients, tourbillons marginaux et traînées; `LAPL_POF_006` — Couche limite, décrochage et vrille; `LAPL_POF_007` — Volets, becs et contamination de la voilure; `LAPL_POF_008` — Gouvernes, lacet inverse et stabilité latérale; `LAPL_POF_009` — Domaine de vol : limites, V-n, rafales et flutter; `LAPL_POF_010` — Hélice : traction et effets sur l’avion; `LAPL_POF_011` — Mécanique du vol : palier, montée, descente, plané, virage.

**Revue à mener / approfondir :** Faire relire les courbes et les facteurs de charge par un instructeur.

### Procédures opérationnelles

Chapitres : `LAPL_EMG_001` — Se dérouter : décider, calculer, annoncer; `LAPL_OP_001` — Préparer le vol et inspecter l’avion; `LAPL_OP_002` — Rouler et décoller; `LAPL_OP_003` — Approche, atterrissage et remise de gaz; `LAPL_OP_005` — Pannes et urgences en vol; `LAPL_OP_007` — Règles d’exploitation : Part-NCO; `LAPL_OP_008` — Feu et fumée : reconnaître et agir; `LAPL_OP_009` — Turbulence de sillage et cisaillement de vent; `LAPL_OP_010` — Atterrissage d’urgence, de précaution, amerrissage, évacuation; `LAPL_OP_011` — Pistes contaminées, bruit et incursions sur piste.

**Revue à mener / approfondir :** Relire les procédures de sillage, de contamination des pistes et d’urgence à chaque amendement.

### Performances et préparation du vol

Chapitres : `LAPL_AC_006` — Performances : décider avant de décoller; `LAPL_FP_001` — Calculer le carburant et les réserves; `LAPL_FP_002` — Le plan de vol OACI et son dépôt; `LAPL_FP_003` — Suivre le vol et replanifier; `LAPL_FP_004` — Préparer le vol : carte VAC, AIP, NOTAM et espaces; `LAPL_MB_001` — Calculer la masse et le centrage; `LAPL_MB_002` — Devis de masse et enveloppe de centrage; `LAPL_MB_003` — Documents, limites et méthode graphique; `LAPL_PERF_001` — Lire et interpoler un tableau de performances; `LAPL_PERF_002` — Monter : taux, pente et altitude-densité; `LAPL_PERF_003` — Décollage et atterrissage : distances, facteurs et marges; `LAPL_PERF_004` — Croisière : autonomie, distance franchissable et plané.

**Revue à mener / approfondir :** Les tableaux et enveloppes sont des exercices : ils ne remplacent pas le manuel de vol de l’avion utilisé.

### Connaissance générale de l’aéronef

Chapitres : `LAPL_AC_001` — Cellule : structure, matériaux et efforts; `LAPL_AC_002` — Le moteur à pistons : principe et surveillance; `LAPL_AC_003` — Circuits carburant, électrique et hydraulique; `LAPL_AC_004` — Instruments de base : principe et lecture; `LAPL_AC_005` — Équipements radio et surveillance à bord; `LAPL_AC_007` — Commandes de vol : du manche à la gouverne; `LAPL_AC_008` — Limitations : lire et respecter le manuel de vol; `LAPL_AC_009` — Électricité : bases, batterie, alternateur et protections; `LAPL_AC_010` — Carburant, carburation et givrage carburateur; `LAPL_AC_011` — Allumage, lubrification et refroidissement; `LAPL_AC_012` — Hélice, réglages et conduite du moteur; `LAPL_AC_013` — Train, freins, pneus, hydraulique et antigivrage; `LAPL_INS_001` — Vitesses : de l’indication au sol; `LAPL_INS_002` — Recouper les instruments et détecter une panne; `LAPL_INS_003` — Le compas magnétique; `LAPL_INS_004` — Les instruments gyroscopiques; `LAPL_INS_005` — Altimètre, variomètre et anémomètre : erreurs et blocages; `LAPL_INS_006` — Instruments moteur, jauges, alarmes et écrans.

**Revue à mener / approfondir :** Les limites citées sont des ordres de grandeur : le manuel de vol de l’avion utilisé fait foi.

## CPL(A)

| Matière | Officiel Q / min | Chapitres | QCM / révision | Déficit numérique QCM | Format déclaré |
|---|---:|---:|---:|---:|---|
| 010 — Droit aérien | 33 / 45 | 23 | 350 / 10 | 0 | Moteur concordant |
| 021 — Cellule, systèmes et moteurs | 60 / 90 | 32 | 524 / 9 | 0 | Moteur concordant |
| 022 — Instrumentation | 40 / 60 | 20 | 287 / 26 | 0 | Moteur concordant |
| 031 — Masse et centrage | 21 / 60 | 9 | 132 / 3 | 0 | Moteur concordant |
| 032 — Performances avion | 28 / 75 | 11 | 155 / 15 | 0 | Moteur concordant |
| 033 — Préparation et suivi du vol | 33 / 90 | 13 | 200 / 10 | 0 | Moteur concordant |
| 040 — Performance humaine | 35 / 60 | 19 | 295 / 8 | 0 | Moteur concordant |
| 050 — Météorologie | 63 / 90 | 32 | 485 / 17 | 0 | Moteur concordant |
| 061 — Navigation générale | 45 / 120 | 14 | 270 / 0 | 0 | Moteur concordant |
| 062 — Radionavigation | 22 / 30 | 10 | 180 / 0 | 0 | Moteur concordant |
| 070 — Procédures opérationnelles | 30 / 60 | 14 | 246 / 4 | 0 | Moteur concordant |
| 081 — Principes du vol avion | 37 / 75 | 23 | 396 / 17 | 0 | Moteur concordant |
| 090 — Communications | 34 / 60 | 11 | 200 / 0 | 0 | Moteur concordant |

Le déficit est seulement le nombre de QCM manquants pour un tirage sans répétition ; zéro ne prouve ni la couverture ni la difficulté attendue.

### Droit aérien

Chapitres : `CPL_010_101` — Conventions et organisations internationales; `CPL_010_102` — Navigabilité, immatriculation et licences professionnelles; `CPL_010_103` — Licences, aptitude médicale et opérations aériennes; `CPL_010_104` — Règles de l’air : plan de vol, position, panne radio; `CPL_010_106` — Règles de l’air : priorités, signaux, plan de vol et clairance; `CPL_010_107` — Vol à vue et interception; `CPL_010_111` — Calage altimétrique : les règles de base; `CPL_010_112` — Calage altimétrique : du poste de pilotage au contrôle; `CPL_010_113` — Pistes parallèles, transpondeur et ACAS; `CPL_010_114` — Espaces aériens et services de la circulation aérienne; `CPL_010_115` — Information de vol, ATIS, clairances et régulation; `CPL_010_116` — Service d’alerte, RNP, routes ATS et technique du Mach; `CPL_010_117` — Comptes rendus, turbulence de sillage et séparations particulières; `CPL_010_119` — Arrivées, départs et séparation près des aérodromes; `CPL_010_120` — Contrôle d’aérodrome, radar et service consultatif; `CPL_010_121` — Urgences, panne de communication et cas particuliers; `CPL_010_122` — L’information aéronautique : AIP, NOTAM, AIRAC et AIC; `CPL_010_123` — Aérodromes : données, piste et voies de circulation; `CPL_010_124` — Aérodromes : signaux, marques, feux et balises; `CPL_010_125` — Aérodromes : panneaux, obstacles et zones fermées; `CPL_010_126` — Aérodromes : secours, avitaillement et distances déclarées; `CPL_010_127` — Facilitation et sûreté; `CPL_010_128` — Recherche et sauvetage, enquêtes et comptes rendus.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Cellule, systèmes et moteurs

Chapitres : `CPL_021_101` — Conception, charges, fatigue et entretien; `CPL_021_102` — Structure de l’avion; `CPL_021_103` — Hydraulique : principes et liquides; `CPL_021_104` — Hydraulique : circuits de transport et pannes; `CPL_021_105` — Train d’atterrissage et orientation au sol; `CPL_021_106` — Freins, roues et pneus; `CPL_021_107` — Commandes de vol primaires; `CPL_021_108` — Commandes de vol secondaires; `CPL_021_109` — Commandes de vol électriques (fly-by-wire); `CPL_021_110` — Prélèvement d’air et conditionnement; `CPL_021_111` — Pressurisation; `CPL_021_112` — Protection contre le givre; `CPL_021_113` — Circuit de carburant; `CPL_021_114` — Électricité : les bases, continu et alternatif; `CPL_021_115` — Champ magnétique, protection des circuits et logique; `CPL_021_116` — Batteries et moteurs électriques; `CPL_021_117` — Génération électrique : du 28 V continu au 400 Hz; `CPL_021_118` — Distribution électrique : barres, pannes et protections; `CPL_021_119` — Moteur à pistons : cycle, carburants et pompes; `CPL_021_120` — Carburateur, injection et mélange; `CPL_021_121` — Moteur à pistons : refroidissement, huile et allumage; `CPL_021_122` — Hélices à pas variable : régulation, drapeau et inversion; `CPL_021_123` — Moteur à pistons : performances, suralimentation et conduite; `CPL_021_124` — Réacteur : poussée, types de moteurs, rendements et entrée d’air; `CPL_021_125` — Réacteur : compresseur, diffuseur, décrochage et pompage; `CPL_021_126` — Réacteur : chambre de combustion, turbine et tuyère; `CPL_021_127` — Réacteur : carburant, régulation, huile et accessoires; `CPL_021_128` — Allumage, démarrage et inversion de poussée; `CPL_021_129` — Conduite et surveillance du réacteur; `CPL_021_130` — Performances du réacteur et groupe auxiliaire (APU); `CPL_021_131` — Protection contre le feu, la fumée et la pluie; `CPL_021_132` — Circuits d’oxygène.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Instrumentation

Chapitres : `CPL_022_001` — Circuit pitot-statique : interpréter une panne; `CPL_022_101` — Capteurs de pression, de température et de carburant; `CPL_022_102` — Capteurs de régime, de poussée, de couple et de vibrations; `CPL_022_103` — Pressions, températures et centrale aérodynamique (ADC); `CPL_022_104` — Altimètre et variomètre : principes, erreurs et pannes; `CPL_022_105` — Anémomètre : corrections, pannes et vitesse douteuse; `CPL_022_106` — Incidence et machmètre; `CPL_022_107` — Magnétisme, compas et vanne de flux; `CPL_022_108` — Gyroscopes, horizon artificiel et directionnel; `CPL_022_109` — Indicateur de virage, compas gyromagnétique et AHRS; `CPL_022_111` — Pilote automatique : fonctions, modes et pièges; `CPL_022_112` — Directeur de vol, annonces de modes et protections; `CPL_022_113` — Pilote automatique : boucles, modes et limites; `CPL_022_115` — Compensation automatique et amortisseur de lacet; `CPL_022_119` — Alarmes, alerte d’altitude et radioaltimètre; `CPL_022_120` — Système anti-abordage : ACAS II et TCAS II; `CPL_022_121` — Alarmes de décrochage, de survitesse et de décollage; `CPL_022_123` — Écrans de vol : EFIS, secours et écran principal (PFD); `CPL_022_124` — Écran de navigation (ND), rôle du FMS et tablette (EFB); `CPL_022_126` — Enregistreurs de vol, surveillance de l’avion et analyse des vols.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Masse et centrage

Chapitres : `CPL_031_001` — Chargement et déplacement du centrage; `CPL_031_101` — Pourquoi limiter la masse et le centrage; `CPL_031_102` — Masses et limites : les définitions; `CPL_031_103` — Calculer les masses et la charge offerte; `CPL_031_104` — Lire la documentation de masse et de centrage; `CPL_031_105` — Pesée, masse à vide et configuration du jour; `CPL_031_106` — Calculer le centre de gravité et remplir le devis; `CPL_031_107` — Déplacer, ajouter ou retirer une charge; `CPL_031_109` — Fret : planchers, répartition et arrimage.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Performances avion

Chapitres : `CPL_032_001` — Performances : tableaux et marges; `CPL_032_101` — Règles et classes de performances; `CPL_032_102` — Les bases : pentes, distances, puissance et facteurs; `CPL_032_103` — Vol en palier, rayon d’action et autonomie; `CPL_032_104` — Montée et descente : angle, taux et vitesses; `CPL_032_105` — Classe B : vitesses, exigences de montée et panne de moteur; `CPL_032_106` — Classe B, décollage : distances, piste, hélice et vent; `CPL_032_107` — Classe B : atterrissage et trajectoire de décollage; `CPL_032_108` — Lire les abaques de classe B : décollage; `CPL_032_109` — Lire les abaques de classe B : montée et atterrissage; `CPL_032_112` — Pistes mouillées et contaminées.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Préparation et suivi du vol

Chapitres : `CPL_033_001` — Bilan carburant et suivi du vol; `CPL_033_101` — Choisir une route à vue et lire la carte; `CPL_033_102` — Altitudes, distances et points d’une route à vue; `CPL_033_103` — Remplir le journal de navigation à vue; `CPL_033_108` — Carburant : unités, autonomie et règles de base; `CPL_033_109` — Politique de carburant : étape et réserve de route; `CPL_033_110` — Politique de carburant : réserve finale, supplément et total; `CPL_033_112` — NOTAM et disponibilité des moyens avant le vol; `CPL_033_113` — Dossier météo : mettre à jour le plan de vol; `CPL_033_114` — Point équitemps et point de non-retour; `CPL_033_115` — Remplir et décoder le plan de vol OACI; `CPL_033_116` — Suivre la route, le temps et le carburant en vol; `CPL_033_117` — Suivi en vol, carburant à protéger et déroutement.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Performance humaine

Chapitres : `CPL_040_001` — Menaces, erreurs et décisions; `CPL_040_101` — Facteurs humains, TEM et culture de sécurité; `CPL_040_102` — Respiration, circulation et tension artérielle; `CPL_040_103` — Hypoxie, hyperventilation et perte de pressurisation; `CPL_040_104` — Décompression, accélérations et monoxyde de carbone; `CPL_040_105` — Les sens, l’œil et la vision en vol; `CPL_040_106` — L’oreille : audition, bruit, équilibre et mal de l’air; `CPL_040_107` — Illusions et désorientation spatiale; `CPL_040_108` — Sommeil, horloge interne et environnement de haute altitude; `CPL_040_109` — Petits maux, hygiène de vie et maladies en escale; `CPL_040_110` — Tabac, alcool, médicaments, fumées et incapacité en vol; `CPL_040_111` — Attention, vigilance et perception; `CPL_040_112` — Mémoire, apprentissage et motivation; `CPL_040_113` — Erreur humaine et conscience de la situation; `CPL_040_114` — Décision, risque et communication; `CPL_040_115` — Travailler en équipage : procédures, groupe et autorité; `CPL_040_116` — Personnalité, attitudes et niveau d’activation; `CPL_040_117` — Le stress : causes, effets et limites; `CPL_040_118` — Fatigue, gestion du stress et automatisation.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Météorologie

Chapitres : `CPL_050_101` — L’atmosphère : composition, couches et température; `CPL_050_102` — Échanges de chaleur et inversions de température; `CPL_050_103` — Pression, masse volumique et atmosphère type; `CPL_050_104` — Altimétrie : calages, altitude vraie et niveaux sûrs; `CPL_050_105` — Le vent : mesure, causes et frottement; `CPL_050_106` — Circulation générale et vents locaux; `CPL_050_107` — Ondes orographiques et types de turbulence; `CPL_050_108` — Courants-jets et effets de la turbulence; `CPL_050_109` — Humidité de l’air et changements d’état de l’eau; `CPL_050_110` — Transformations adiabatiques et stabilité; `CPL_050_111` — Nuages : formation, classification et conditions de vol; `CPL_050_112` — Brouillard, brume et brume sèche; `CPL_050_113` — Précipitations : formation, types et dangers; `CPL_050_114` — Masses d’air : origine, classement et évolution; `CPL_050_115` — Fronts chauds et fronts froids; `CPL_050_116` — Secteur chaud, traîne, occlusions et vie d’une perturbation; `CPL_050_117` — Anticyclones, dorsales, dépressions sans front et thalwegs; `CPL_050_118` — Centres d’action, cyclones tropicaux, tornades et stratosphère; `CPL_050_119` — Climats, alizés et zone de convergence intertropicale; `CPL_050_120` — Moussons, ondes d’est, tempêtes de sable et invasions froides; `CPL_050_121` — Situations types et vents régionaux; `CPL_050_122` — Givrage : conditions, intensité, dangers et parades; `CPL_050_123` — Givrage : glace claire, givre blanc, givre mixte et gelée blanche; `CPL_050_124` — Orages : formation, dangers, foudre et évitement; `CPL_050_125` — Cisaillement de vent, inversions et dangers du relief; `CPL_050_126` — Ce qui réduit la visibilité : de la bruine au soleil bas; `CPL_050_127` — Observer le vent, la visibilité et la portée visuelle de piste; `CPL_050_128` — Observer le temps présent, les nuages et la température; `CPL_050_129` — Radiosondage, satellite, radar et comptes rendus d’équipage; `CPL_050_130` — Messages et avertissements pour préparer le vol; `CPL_050_131` — Cartes météorologiques et services; `CPL_050_132` — Cartes d’altitude, points de grille, avis de cyclone et VOLMET HF.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Navigation générale

Chapitres : `CPL_061_101` — La Terre, la latitude et la longitude; `CPL_061_102` — Directions : vrai, magnétique, compas, dérive et 1 pour 60; `CPL_061_103` — Distances : unités, méridiens, parallèles et milles air; `CPL_061_104` — Vitesses : CAS, TAS, Mach, vitesse sol et pentes; `CPL_061_105` — Triangle des vitesses; `CPL_061_106` — Navigation à l’estime; `CPL_061_107` — Navigation en montée et en descente; `CPL_061_108` — Navigation à vue : repères et lecture de carte; `CPL_061_109` — Navigation à vue : techniques, relief et égarement; `CPL_061_110` — Grands cercles et loxodromies; `CPL_061_111` — Cartes aéronautiques : exigences, échelle et tracés; `CPL_061_112` — Projection de Mercator directe; `CPL_061_113` — Projections de Lambert et stéréographique polaire; `CPL_061_114` — Heures, fuseaux et soleil.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Radionavigation

Chapitres : `CPL_062_101` — Ondes radio : fréquence, phase et modulation; `CPL_062_102` — Antennes et propagation des ondes radio; `CPL_062_103` — Goniométrie au sol (VDF) et radiobalise NDB; `CPL_062_104` — ADF : lire, suivre un relèvement, connaître ses erreurs; `CPL_062_105` — VOR et VOR Doppler; `CPL_062_106` — DME : distance, vitesse sol et arc; `CPL_062_110` — Radar secondaire et transpondeur; `CPL_062_111` — GNSS : constellations, segments et signaux; `CPL_062_112` — GNSS : calcul de la position, intégrité et erreurs; `CPL_062_113` — GNSS : systèmes de renforcement GBAS, SBAS et ABAS.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Procédures opérationnelles

Chapitres : `CPL_070_101` — Annexe 6 et règles générales d’exploitation; `CPL_070_102` — Exploitant certifié et procédures d’exploitation (1); `CPL_070_103` — Procédures d’exploitation (2); `CPL_070_105` — Instruments et équipements de vol; `CPL_070_106` — Équipements de sécurité et de communication; `CPL_070_107` — Équipage de conduite et équipage de cabine; `CPL_070_108` — Temps de vol, temps de service et repos; `CPL_070_113` — Manuel d’exploitation, MEL et opérations spécialisées; `CPL_070_114` — Givrage au sol et en vol : protéger, contrôler, décider; `CPL_070_115` — Risque aviaire et réduction du bruit; `CPL_070_116` — Feu, fumée et décompression; `CPL_070_117` — Cisaillement de vent, sillage et pistes contaminées; `CPL_070_118` — Sûreté, atterrissage d’urgence, évacuation et vidange de carburant; `CPL_070_119` — Marchandises dangereuses.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Principes du vol avion

Chapitres : `CPL_081_001` — Virage, facteur de charge et décrochage; `CPL_081_101` — Lois de l’air : unités, pressions et écoulement; `CPL_081_102` — Le profil : géométrie, forces et moment; `CPL_081_103` — La forme de l’aile : dimensions, angles et vrillage; `CPL_081_104` — Écoulement autour du profil et coefficients; `CPL_081_105` — L’air autour de l’avion et la traînée induite; `CPL_081_106` — Traînée totale, effet de sol et vitesse en palier; `CPL_081_107` — Volets, becs et générateurs de tourbillons; `CPL_081_108` — Spoilers, aérofreins, givre et vieillissement; `CPL_081_111` — Le décrochage : mécanisme et vitesse; `CPL_081_112` — Décrochage : alarme, récupération et cas particuliers; `CPL_081_113` — Vrille, tremblement et perte de contrôle; `CPL_081_114` — Équilibre et stabilité longitudinale; `CPL_081_115` — Centrage, courbes de moment et effort au manche; `CPL_081_116` — Stabilité de route, stabilité latérale et roulis hollandais; `CPL_081_117` — Contrôle en tangage, en lacet et en roulis; `CPL_081_118` — Efforts aux commandes, compensation et commandes électriques; `CPL_081_119` — Limites de vol, manœuvres et rafales; `CPL_081_120` — Hélice : du couple à la traction; `CPL_081_121` — Hélice : panne, absorption de puissance et effets secondaires; `CPL_081_122` — Forces en palier, en montée, en descente et en plané; `CPL_081_123` — Virage coordonné et points de la polaire; `CPL_081_124` — Vol avec un moteur en panne.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Communications

Chapitres : `CPL_090_001` — Clairances et boucle de collationnement; `CPL_090_101` — Termes, abréviations, code Q et priorité des messages; `CPL_090_102` — Transmettre lettres, nombres et heures; `CPL_090_103` — Mots et expressions conventionnels; `CPL_090_104` — Indicatifs d’appel des stations et des aéronefs; `CPL_090_105` — Collationnement, transfert, essais et niveaux; `CPL_090_106` — Messages par liaison de données; `CPL_090_107` — Météo à la radio et code Morse; `CPL_090_108` — Panne de communication; `CPL_090_109` — Détresse et urgence; `CPL_090_110` — Propagation en VHF et fréquences.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

## ATPL(A)

| Matière | Officiel Q / min | Chapitres | QCM / révision | Déficit numérique QCM | Format déclaré |
|---|---:|---:|---:|---:|---|
| 010 — Droit aérien | 44 / 60 | 28 | 435 / 0 | 0 | Moteur concordant |
| 021 — Cellule, systèmes et moteurs | 80 / 120 | 34 | 563 / 0 | 0 | Moteur concordant |
| 022 — Instrumentation | 60 / 90 | 27 | 430 / 0 | 0 | Moteur concordant |
| 031 — Masse et centrage | 25 / 75 | 10 | 150 / 0 | 0 | Moteur concordant |
| 032 — Performances avion | 45 / 120 | 19 | 293 / 0 | 0 | Moteur concordant |
| 033 — Préparation et suivi du vol | 42 / 120 | 18 | 290 / 0 | 0 | Moteur concordant |
| 040 — Performance humaine | 48 / 90 | 18 | 288 / 0 | 0 | Moteur concordant |
| 050 — Météorologie | 84 / 120 | 32 | 501 / 1 | 0 | Moteur concordant |
| 061 — Navigation générale | 55 / 135 | 15 | 285 / 0 | 0 | Moteur concordant |
| 062 — Radionavigation | 66 / 90 | 17 | 307 / 3 | 0 | Moteur concordant |
| 070 — Procédures opérationnelles | 42 / 75 | 19 | 343 / 0 | 0 | Moteur concordant |
| 081 — Principes du vol avion | 46 / 90 | 24 | 437 / 0 | 0 | Moteur concordant |
| 090 — Communications | 34 / 60 | 11 | 200 / 0 | 0 | Moteur concordant |

Le déficit est seulement le nombre de QCM manquants pour un tirage sans répétition ; zéro ne prouve ni la couverture ni la difficulté attendue.

### Droit aérien

Chapitres : `ATPL_010_101` — Conventions et organisations internationales; `ATPL_010_102` — Navigabilité, immatriculation et licences professionnelles; `ATPL_010_103` — Licences, aptitude médicale et opérations aériennes; `ATPL_010_104` — Règles de l’air : plan de vol, position, panne radio; `ATPL_010_105` — Vol IFR : préparation, niveaux et changement de règles; `ATPL_010_106` — Règles de l’air : priorités, signaux, plan de vol et clairance; `ATPL_010_107` — Vol à vue et interception; `ATPL_010_108` — Départs aux instruments et critères d’approche; `ATPL_010_109` — Segments d’approche et approche interrompue; `ATPL_010_110` — Manœuvre à vue et circuit d’attente; `ATPL_010_111` — Calage altimétrique : les règles de base; `ATPL_010_112` — Calage altimétrique : du poste de pilotage au contrôle; `ATPL_010_113` — Pistes parallèles, transpondeur et ACAS; `ATPL_010_114` — Espaces aériens et services de la circulation aérienne; `ATPL_010_115` — Information de vol, ATIS, clairances et régulation; `ATPL_010_116` — Service d’alerte, RNP, routes ATS et technique du Mach; `ATPL_010_117` — Comptes rendus, turbulence de sillage et séparations particulières; `ATPL_010_118` — Séparation des vols aux instruments; `ATPL_010_119` — Arrivées, départs et séparation près des aérodromes; `ATPL_010_120` — Contrôle d’aérodrome, radar et service consultatif; `ATPL_010_121` — Urgences, panne de communication et cas particuliers; `ATPL_010_122` — L’information aéronautique : AIP, NOTAM, AIRAC et AIC; `ATPL_010_123` — Aérodromes : données, piste et voies de circulation; `ATPL_010_124` — Aérodromes : signaux, marques, feux et balises; `ATPL_010_125` — Aérodromes : panneaux, obstacles et zones fermées; `ATPL_010_126` — Aérodromes : secours, avitaillement et distances déclarées; `ATPL_010_127` — Facilitation et sûreté; `ATPL_010_128` — Recherche et sauvetage, enquêtes et comptes rendus.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Cellule, systèmes et moteurs

Chapitres : `ATPL_021_001` — Turbines : cycle et surveillance; `ATPL_021_002` — Pressurisation : pression, altitude cabine et surveillance; `ATPL_021_101` — Conception, charges, fatigue et entretien; `ATPL_021_102` — Structure de l’avion; `ATPL_021_103` — Hydraulique : principes et liquides; `ATPL_021_104` — Hydraulique : circuits de transport et pannes; `ATPL_021_105` — Train d’atterrissage et orientation au sol; `ATPL_021_106` — Freins, roues et pneus; `ATPL_021_107` — Commandes de vol primaires; `ATPL_021_108` — Commandes de vol secondaires; `ATPL_021_109` — Commandes de vol électriques (fly-by-wire); `ATPL_021_110` — Prélèvement d’air et conditionnement; `ATPL_021_111` — Pressurisation; `ATPL_021_112` — Protection contre le givre; `ATPL_021_113` — Circuit de carburant; `ATPL_021_114` — Électricité : les bases, continu et alternatif; `ATPL_021_115` — Champ magnétique, protection des circuits et logique; `ATPL_021_116` — Batteries et moteurs électriques; `ATPL_021_117` — Génération électrique : du 28 V continu au 400 Hz; `ATPL_021_118` — Distribution électrique : barres, pannes et protections; `ATPL_021_119` — Moteur à pistons : cycle, carburants et pompes; `ATPL_021_120` — Carburateur, injection et mélange; `ATPL_021_121` — Moteur à pistons : refroidissement, huile et allumage; `ATPL_021_122` — Hélices à pas variable : régulation, drapeau et inversion; `ATPL_021_123` — Moteur à pistons : performances, suralimentation et conduite; `ATPL_021_124` — Réacteur : poussée, types de moteurs, rendements et entrée d’air; `ATPL_021_125` — Réacteur : compresseur, diffuseur, décrochage et pompage; `ATPL_021_126` — Réacteur : chambre de combustion, turbine et tuyère; `ATPL_021_127` — Réacteur : carburant, régulation, huile et accessoires; `ATPL_021_128` — Allumage, démarrage et inversion de poussée; `ATPL_021_129` — Conduite et surveillance du réacteur; `ATPL_021_130` — Performances du réacteur et groupe auxiliaire (APU); `ATPL_021_131` — Protection contre le feu, la fumée et la pluie; `ATPL_021_132` — Circuits d’oxygène.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Instrumentation

Chapitres : `ATPL_022_001` — Vitesses air, Mach et données aérodynamiques; `ATPL_022_101` — Capteurs de pression, de température et de carburant; `ATPL_022_102` — Capteurs de régime, de poussée, de couple et de vibrations; `ATPL_022_103` — Pressions, températures et centrale aérodynamique (ADC); `ATPL_022_104` — Altimètre et variomètre : principes, erreurs et pannes; `ATPL_022_105` — Anémomètre : corrections, pannes et vitesse douteuse; `ATPL_022_106` — Incidence et machmètre; `ATPL_022_107` — Magnétisme, compas et vanne de flux; `ATPL_022_108` — Gyroscopes, horizon artificiel et directionnel; `ATPL_022_109` — Indicateur de virage, compas gyromagnétique et AHRS; `ATPL_022_110` — Navigation inertielle; `ATPL_022_111` — Pilote automatique : fonctions, modes et pièges; `ATPL_022_112` — Directeur de vol, annonces de modes et protections; `ATPL_022_113` — Pilote automatique : boucles, modes et limites; `ATPL_022_114` — Automanette et atterrissage automatique; `ATPL_022_115` — Compensation automatique et amortisseur de lacet; `ATPL_022_116` — Liaison de données : ACARS, CPDLC, ADS-C et FANS; `ATPL_022_117` — FMS : rôle, architecture et bases de données; `ATPL_022_118` — FMS : prévisions, position, CDU et calculateurs de bord; `ATPL_022_119` — Alarmes, alerte d’altitude et radioaltimètre; `ATPL_022_120` — Système anti-abordage : ACAS II et TCAS II; `ATPL_022_121` — Alarmes de décrochage, de survitesse et de décollage; `ATPL_022_122` — Avertisseur de proximité du sol (GPWS, TAWS); `ATPL_022_123` — Écrans de vol : EFIS, secours et écran principal (PFD); `ATPL_022_124` — Écran de navigation (ND), rôle du FMS et tablette (EFB); `ATPL_022_125` — Écrans moteur, tablette de vol, collimateur et vision artificielle; `ATPL_022_126` — Enregistreurs de vol, surveillance de l’avion et analyse des vols.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Masse et centrage

Chapitres : `ATPL_031_001` — Masses opérationnelles et évolution du centrage; `ATPL_031_101` — Pourquoi limiter la masse et le centrage; `ATPL_031_102` — Masses et limites : les définitions; `ATPL_031_103` — Calculer les masses et la charge offerte; `ATPL_031_104` — Lire la documentation de masse et de centrage; `ATPL_031_105` — Pesée, masse à vide et configuration du jour; `ATPL_031_106` — Calculer le centre de gravité et remplir le devis; `ATPL_031_107` — Déplacer, ajouter ou retirer une charge; `ATPL_031_108` — Devis de masse et de centrage d’un avion de transport; `ATPL_031_109` — Fret : planchers, répartition et arrimage.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Performances avion

Chapitres : `ATPL_032_101` — Règles et classes de performances; `ATPL_032_102` — Les bases : pentes, distances, puissance et facteurs; `ATPL_032_103` — Vol en palier, rayon d’action et autonomie; `ATPL_032_104` — Montée et descente : angle, taux et vitesses; `ATPL_032_105` — Classe B : vitesses, exigences de montée et panne de moteur; `ATPL_032_106` — Classe B, décollage : distances, piste, hélice et vent; `ATPL_032_107` — Classe B : atterrissage et trajectoire de décollage; `ATPL_032_108` — Lire les abaques de classe B : décollage; `ATPL_032_109` — Lire les abaques de classe B : montée et atterrissage; `ATPL_032_110` — Classe A, décollage : vitesses, distances et facteurs; `ATPL_032_111` — Accélération-arrêt et longueur de piste équilibrée; `ATPL_032_112` — Pistes mouillées et contaminées; `ATPL_032_113` — Montée initiale, obstacles et masse maximale au décollage; `ATPL_032_114` — Poussée réduite, choix des volets et énergie de freinage; `ATPL_032_115` — Classe A : montée, croisière et indice de coût; `ATPL_032_116` — Classe A : panne d’un moteur en route et descente; `ATPL_032_117` — Classe A : approche, remise de gaz et atterrissage; `ATPL_032_118` — Lire les abaques de classe A : décollage; `ATPL_032_119` — Lire les abaques de classe A : descente progressive et atterrissage.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Préparation et suivi du vol

Chapitres : `ATPL_033_001` — Point équitemps et point de retour; `ATPL_033_101` — Choisir une route à vue et lire la carte; `ATPL_033_102` — Altitudes, distances et points d’une route à vue; `ATPL_033_103` — Remplir le journal de navigation à vue; `ATPL_033_104` — Routes ATS et cartes en route; `ATPL_033_105` — Altitudes minimales de vol IFR; `ATPL_033_106` — Départs, arrivées et cartes d’approche; `ATPL_033_107` — Remplir le journal de navigation IFR; `ATPL_033_108` — Carburant : unités, autonomie et règles de base; `ATPL_033_109` — Politique de carburant : étape et réserve de route; `ATPL_033_110` — Politique de carburant : réserve finale, supplément et total; `ATPL_033_111` — Carburant : réserve réduite, aérodrome isolé, emport économique; `ATPL_033_112` — NOTAM et disponibilité des moyens avant le vol; `ATPL_033_113` — Dossier météo : mettre à jour le plan de vol; `ATPL_033_114` — Point équitemps et point de non-retour; `ATPL_033_115` — Remplir et décoder le plan de vol OACI; `ATPL_033_116` — Suivre la route, le temps et le carburant en vol; `ATPL_033_117` — Suivi en vol, carburant à protéger et déroutement.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Performance humaine

Chapitres : `ATPL_040_101` — Facteurs humains, TEM et culture de sécurité; `ATPL_040_102` — Respiration, circulation et tension artérielle; `ATPL_040_103` — Hypoxie, hyperventilation et perte de pressurisation; `ATPL_040_104` — Décompression, accélérations et monoxyde de carbone; `ATPL_040_105` — Les sens, l’œil et la vision en vol; `ATPL_040_106` — L’oreille : audition, bruit, équilibre et mal de l’air; `ATPL_040_107` — Illusions et désorientation spatiale; `ATPL_040_108` — Sommeil, horloge interne et environnement de haute altitude; `ATPL_040_109` — Petits maux, hygiène de vie et maladies en escale; `ATPL_040_110` — Tabac, alcool, médicaments, fumées et incapacité en vol; `ATPL_040_111` — Attention, vigilance et perception; `ATPL_040_112` — Mémoire, apprentissage et motivation; `ATPL_040_113` — Erreur humaine et conscience de la situation; `ATPL_040_114` — Décision, risque et communication; `ATPL_040_115` — Travailler en équipage : procédures, groupe et autorité; `ATPL_040_116` — Personnalité, attitudes et niveau d’activation; `ATPL_040_117` — Le stress : causes, effets et limites; `ATPL_040_118` — Fatigue, gestion du stress et automatisation.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Météorologie

Chapitres : `ATPL_050_101` — L’atmosphère : composition, couches et température; `ATPL_050_102` — Échanges de chaleur et inversions de température; `ATPL_050_103` — Pression, masse volumique et atmosphère type; `ATPL_050_104` — Altimétrie : calages, altitude vraie et niveaux sûrs; `ATPL_050_105` — Le vent : mesure, causes et frottement; `ATPL_050_106` — Circulation générale et vents locaux; `ATPL_050_107` — Ondes orographiques et types de turbulence; `ATPL_050_108` — Courants-jets et effets de la turbulence; `ATPL_050_109` — Humidité de l’air et changements d’état de l’eau; `ATPL_050_110` — Transformations adiabatiques et stabilité; `ATPL_050_111` — Nuages : formation, classification et conditions de vol; `ATPL_050_112` — Brouillard, brume et brume sèche; `ATPL_050_113` — Précipitations : formation, types et dangers; `ATPL_050_114` — Masses d’air : origine, classement et évolution; `ATPL_050_115` — Fronts chauds et fronts froids; `ATPL_050_116` — Secteur chaud, traîne, occlusions et vie d’une perturbation; `ATPL_050_117` — Anticyclones, dorsales, dépressions sans front et thalwegs; `ATPL_050_118` — Centres d’action, cyclones tropicaux, tornades et stratosphère; `ATPL_050_119` — Climats, alizés et zone de convergence intertropicale; `ATPL_050_120` — Moussons, ondes d’est, tempêtes de sable et invasions froides; `ATPL_050_121` — Situations types et vents régionaux; `ATPL_050_122` — Givrage : conditions, intensité, dangers et parades; `ATPL_050_123` — Givrage : glace claire, givre blanc, givre mixte et gelée blanche; `ATPL_050_124` — Orages : formation, dangers, foudre et évitement; `ATPL_050_125` — Cisaillement de vent, inversions et dangers du relief; `ATPL_050_126` — Ce qui réduit la visibilité : de la bruine au soleil bas; `ATPL_050_127` — Observer le vent, la visibilité et la portée visuelle de piste; `ATPL_050_128` — Observer le temps présent, les nuages et la température; `ATPL_050_129` — Radiosondage, satellite, radar et comptes rendus d’équipage; `ATPL_050_130` — Messages et avertissements pour préparer le vol; `ATPL_050_131` — Cartes météorologiques et services; `ATPL_050_132` — Cartes d’altitude, points de grille, avis de cyclone et VOLMET HF.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Navigation générale

Chapitres : `ATPL_061_001` — Coordonnées, routes et temps UTC; `ATPL_061_101` — La Terre, la latitude et la longitude; `ATPL_061_102` — Directions : vrai, magnétique, compas, dérive et 1 pour 60; `ATPL_061_103` — Distances : unités, méridiens, parallèles et milles air; `ATPL_061_104` — Vitesses : CAS, TAS, Mach, vitesse sol et pentes; `ATPL_061_105` — Triangle des vitesses; `ATPL_061_106` — Navigation à l’estime; `ATPL_061_107` — Navigation en montée et en descente; `ATPL_061_108` — Navigation à vue : repères et lecture de carte; `ATPL_061_109` — Navigation à vue : techniques, relief et égarement; `ATPL_061_110` — Grands cercles et loxodromies; `ATPL_061_111` — Cartes aéronautiques : exigences, échelle et tracés; `ATPL_061_112` — Projection de Mercator directe; `ATPL_061_113` — Projections de Lambert et stéréographique polaire; `ATPL_061_114` — Heures, fuseaux et soleil.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Radionavigation

Chapitres : `ATPL_062_101` — Ondes radio : fréquence, phase et modulation; `ATPL_062_102` — Antennes et propagation des ondes radio; `ATPL_062_103` — Goniométrie au sol (VDF) et radiobalise NDB; `ATPL_062_104` — ADF : lire, suivre un relèvement, connaître ses erreurs; `ATPL_062_105` — VOR et VOR Doppler; `ATPL_062_106` — DME : distance, vitesse sol et arc; `ATPL_062_107` — ILS : principe et lecture des indications; `ATPL_062_108` — ILS : couverture, catégories et erreurs ; MLS; `ATPL_062_109` — Radar au sol et radar météorologique de bord; `ATPL_062_110` — Radar secondaire et transpondeur; `ATPL_062_111` — GNSS : constellations, segments et signaux; `ATPL_062_112` — GNSS : calcul de la position, intégrité et erreurs; `ATPL_062_113` — GNSS : systèmes de renforcement GBAS, SBAS et ABAS; `ATPL_062_114` — Navigation fondée sur les performances (PBN) : le concept; `ATPL_062_115` — PBN : spécifications RNAV et RNP; `ATPL_062_116` — PBN : trajectoires, erreurs et surveillance; `ATPL_062_117` — PBN : exigences de chaque spécification.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Procédures opérationnelles

Chapitres : `ATPL_070_101` — Annexe 6 et règles générales d’exploitation; `ATPL_070_102` — Exploitant certifié et procédures d’exploitation (1); `ATPL_070_103` — Procédures d’exploitation (2); `ATPL_070_104` — Opérations tout temps; `ATPL_070_105` — Instruments et équipements de vol; `ATPL_070_106` — Équipements de sécurité et de communication; `ATPL_070_107` — Équipage de conduite et équipage de cabine; `ATPL_070_108` — Temps de vol, temps de service et repos; `ATPL_070_109` — Vols long-courriers et vols polaires; `ATPL_070_110` — Atlantique Nord : espace, routes organisées et clairance; `ATPL_070_111` — Atlantique Nord : procédures en vol et imprévus; `ATPL_070_112` — ETOPS : voler loin d’une piste avec deux moteurs; `ATPL_070_113` — Manuel d’exploitation, MEL et opérations spécialisées; `ATPL_070_114` — Givrage au sol et en vol : protéger, contrôler, décider; `ATPL_070_115` — Risque aviaire et réduction du bruit; `ATPL_070_116` — Feu, fumée et décompression; `ATPL_070_117` — Cisaillement de vent, sillage et pistes contaminées; `ATPL_070_118` — Sûreté, atterrissage d’urgence, évacuation et vidange de carburant; `ATPL_070_119` — Marchandises dangereuses.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Principes du vol avion

Chapitres : `ATPL_081_101` — Lois de l’air : unités, pressions et écoulement; `ATPL_081_102` — Le profil : géométrie, forces et moment; `ATPL_081_103` — La forme de l’aile : dimensions, angles et vrillage; `ATPL_081_104` — Écoulement autour du profil et coefficients; `ATPL_081_105` — L’air autour de l’avion et la traînée induite; `ATPL_081_106` — Traînée totale, effet de sol et vitesse en palier; `ATPL_081_107` — Volets, becs et générateurs de tourbillons; `ATPL_081_108` — Spoilers, aérofreins, givre et vieillissement; `ATPL_081_109` — Nombre de Mach, compressibilité et ondes de choc; `ATPL_081_110` — Au-delà du Mach critique : portance, traînée, moment; `ATPL_081_111` — Le décrochage : mécanisme et vitesse; `ATPL_081_112` — Décrochage : alarme, récupération et cas particuliers; `ATPL_081_113` — Vrille, tremblement et perte de contrôle; `ATPL_081_114` — Équilibre et stabilité longitudinale; `ATPL_081_115` — Centrage, courbes de moment et effort au manche; `ATPL_081_116` — Stabilité de route, stabilité latérale et roulis hollandais; `ATPL_081_117` — Contrôle en tangage, en lacet et en roulis; `ATPL_081_118` — Efforts aux commandes, compensation et commandes électriques; `ATPL_081_119` — Limites de vol, manœuvres et rafales; `ATPL_081_120` — Hélice : du couple à la traction; `ATPL_081_121` — Hélice : panne, absorption de puissance et effets secondaires; `ATPL_081_122` — Forces en palier, en montée, en descente et en plané; `ATPL_081_123` — Virage coordonné et points de la polaire; `ATPL_081_124` — Vol avec un moteur en panne.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Communications

Chapitres : `ATPL_090_001` — Clairances et boucle de collationnement; `ATPL_090_101` — Termes, abréviations, code Q et priorité des messages; `ATPL_090_102` — Transmettre lettres, nombres et heures; `ATPL_090_103` — Mots et expressions conventionnels; `ATPL_090_104` — Indicatifs d’appel des stations et des aéronefs; `ATPL_090_105` — Collationnement, transfert, essais et niveaux; `ATPL_090_106` — Messages par liaison de données; `ATPL_090_107` — Météo à la radio et code Morse; `ATPL_090_108` — Panne de communication; `ATPL_090_109` — Détresse et urgence; `ATPL_090_110` — Propagation en VHF et fréquences.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

## IR(A)

| Matière | Officiel Q / min | Chapitres | QCM / révision | Déficit numérique QCM | Format déclaré |
|---|---:|---:|---:|---:|---|
| 010 — Droit aérien | 30 / 45 | 22 | 323 / 7 | 0 | Moteur concordant |
| 022 — Instrumentation | 20 / 30 | 15 | 214 / 11 | 0 | Moteur concordant |
| 033 — Préparation et suivi du vol | 27 / 75 | 10 | 149 / 11 | 0 | Moteur concordant |
| 040 — Performance humaine | 35 / 60 | 17 | 266 / 2 | 0 | Moteur concordant |
| 050 — Météorologie | 63 / 90 | 29 | 433 / 24 | 0 | Moteur concordant |
| 062 — Radionavigation | 44 / 60 | 19 | 337 / 3 | 0 | Moteur concordant |
| 090 — Communications | 34 / 60 | 11 | 200 / 0 | 0 | Moteur concordant |

Le déficit est seulement le nombre de QCM manquants pour un tirage sans répétition ; zéro ne prouve ni la couverture ni la difficulté attendue.

### Droit aérien

Chapitres : `IR_010_001` — Règles IFR : minima, clairance et changement de régime; `IR_010_103` — Licences, aptitude médicale et opérations aériennes; `IR_010_104` — Règles de l’air : plan de vol, position, panne radio; `IR_010_105` — Vol IFR : préparation, niveaux et changement de règles; `IR_010_108` — Départs aux instruments et critères d’approche; `IR_010_109` — Segments d’approche et approche interrompue; `IR_010_110` — Manœuvre à vue et circuit d’attente; `IR_010_111` — Calage altimétrique : les règles de base; `IR_010_112` — Calage altimétrique : du poste de pilotage au contrôle; `IR_010_113` — Pistes parallèles, transpondeur et ACAS; `IR_010_114` — Espaces aériens et services de la circulation aérienne; `IR_010_115` — Information de vol, ATIS, clairances et régulation; `IR_010_117` — Comptes rendus, turbulence de sillage et séparations particulières; `IR_010_118` — Séparation des vols aux instruments; `IR_010_119` — Arrivées, départs et séparation près des aérodromes; `IR_010_120` — Contrôle d’aérodrome, radar et service consultatif; `IR_010_121` — Urgences, panne de communication et cas particuliers; `IR_010_122` — L’information aéronautique : AIP, NOTAM, AIRAC et AIC; `IR_010_123` — Aérodromes : données, piste et voies de circulation; `IR_010_124` — Aérodromes : signaux, marques, feux et balises; `IR_010_125` — Aérodromes : panneaux, obstacles et zones fermées; `IR_010_126` — Aérodromes : secours, avitaillement et distances déclarées.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Instrumentation

Chapitres : `IR_022_001` — Altimétrie et circuit statique; `IR_022_103` — Pressions, températures et centrale aérodynamique (ADC); `IR_022_104` — Altimètre et variomètre : principes, erreurs et pannes; `IR_022_105` — Anémomètre : corrections, pannes et vitesse douteuse; `IR_022_107` — Magnétisme, compas et vanne de flux; `IR_022_108` — Gyroscopes, horizon artificiel et directionnel; `IR_022_109` — Indicateur de virage, compas gyromagnétique et AHRS; `IR_022_111` — Pilote automatique : fonctions, modes et pièges; `IR_022_112` — Directeur de vol, annonces de modes et protections; `IR_022_117` — FMS : rôle, architecture et bases de données; `IR_022_118` — FMS : prévisions, position, CDU et calculateurs de bord; `IR_022_119` — Alarmes, alerte d’altitude et radioaltimètre; `IR_022_120` — Système anti-abordage : ACAS II et TCAS II; `IR_022_123` — Écrans de vol : EFIS, secours et écran principal (PFD); `IR_022_124` — Écran de navigation (ND), rôle du FMS et tablette (EFB).

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Préparation et suivi du vol

Chapitres : `IR_033_001` — Préparer et actualiser un bilan IFR; `IR_033_104` — Routes ATS et cartes en route; `IR_033_105` — Altitudes minimales de vol IFR; `IR_033_106` — Départs, arrivées et cartes d’approche; `IR_033_107` — Remplir le journal de navigation IFR; `IR_033_108` — Carburant : unités, autonomie et règles de base; `IR_033_112` — NOTAM et disponibilité des moyens avant le vol; `IR_033_113` — Dossier météo : mettre à jour le plan de vol; `IR_033_115` — Remplir et décoder le plan de vol OACI; `IR_033_116` — Suivre la route, le temps et le carburant en vol.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Performance humaine

Chapitres : `IR_040_001` — Perception, désorientation et capacités en IMC; `IR_040_101` — Facteurs humains, TEM et culture de sécurité; `IR_040_102` — Respiration, circulation et tension artérielle; `IR_040_103` — Hypoxie, hyperventilation et perte de pressurisation; `IR_040_104` — Décompression, accélérations et monoxyde de carbone; `IR_040_105` — Les sens, l’œil et la vision en vol; `IR_040_106` — L’oreille : audition, bruit, équilibre et mal de l’air; `IR_040_107` — Illusions et désorientation spatiale; `IR_040_109` — Petits maux, hygiène de vie et maladies en escale; `IR_040_110` — Tabac, alcool, médicaments, fumées et incapacité en vol; `IR_040_111` — Attention, vigilance et perception; `IR_040_112` — Mémoire, apprentissage et motivation; `IR_040_113` — Erreur humaine et conscience de la situation; `IR_040_114` — Décision, risque et communication; `IR_040_116` — Personnalité, attitudes et niveau d’activation; `IR_040_117` — Le stress : causes, effets et limites; `IR_040_118` — Fatigue, gestion du stress et automatisation.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Météorologie

Chapitres : `IR_050_001` — Givrage : reconnaître et décider; `IR_050_101` — L’atmosphère : composition, couches et température; `IR_050_102` — Échanges de chaleur et inversions de température; `IR_050_103` — Pression, masse volumique et atmosphère type; `IR_050_104` — Altimétrie : calages, altitude vraie et niveaux sûrs; `IR_050_105` — Le vent : mesure, causes et frottement; `IR_050_106` — Circulation générale et vents locaux; `IR_050_107` — Ondes orographiques et types de turbulence; `IR_050_108` — Courants-jets et effets de la turbulence; `IR_050_109` — Humidité de l’air et changements d’état de l’eau; `IR_050_110` — Transformations adiabatiques et stabilité; `IR_050_111` — Nuages : formation, classification et conditions de vol; `IR_050_112` — Brouillard, brume et brume sèche; `IR_050_113` — Précipitations : formation, types et dangers; `IR_050_114` — Masses d’air : origine, classement et évolution; `IR_050_115` — Fronts chauds et fronts froids; `IR_050_116` — Secteur chaud, traîne, occlusions et vie d’une perturbation; `IR_050_117` — Anticyclones, dorsales, dépressions sans front et thalwegs; `IR_050_121` — Situations types et vents régionaux; `IR_050_122` — Givrage : conditions, intensité, dangers et parades; `IR_050_123` — Givrage : glace claire, givre blanc, givre mixte et gelée blanche; `IR_050_124` — Orages : formation, dangers, foudre et évitement; `IR_050_125` — Cisaillement de vent, inversions et dangers du relief; `IR_050_126` — Ce qui réduit la visibilité : de la bruine au soleil bas; `IR_050_127` — Observer le vent, la visibilité et la portée visuelle de piste; `IR_050_128` — Observer le temps présent, les nuages et la température; `IR_050_129` — Radiosondage, satellite, radar et comptes rendus d’équipage; `IR_050_130` — Messages et avertissements pour préparer le vol; `IR_050_131` — Cartes météorologiques et services.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Radionavigation

Chapitres : `IR_062_001` — VOR et distance oblique DME; `IR_062_002` — ILS : guidage et profil de descente; `IR_062_101` — Ondes radio : fréquence, phase et modulation; `IR_062_102` — Antennes et propagation des ondes radio; `IR_062_103` — Goniométrie au sol (VDF) et radiobalise NDB; `IR_062_104` — ADF : lire, suivre un relèvement, connaître ses erreurs; `IR_062_105` — VOR et VOR Doppler; `IR_062_106` — DME : distance, vitesse sol et arc; `IR_062_107` — ILS : principe et lecture des indications; `IR_062_108` — ILS : couverture, catégories et erreurs ; MLS; `IR_062_109` — Radar au sol et radar météorologique de bord; `IR_062_110` — Radar secondaire et transpondeur; `IR_062_111` — GNSS : constellations, segments et signaux; `IR_062_112` — GNSS : calcul de la position, intégrité et erreurs; `IR_062_113` — GNSS : systèmes de renforcement GBAS, SBAS et ABAS; `IR_062_114` — Navigation fondée sur les performances (PBN) : le concept; `IR_062_115` — PBN : spécifications RNAV et RNP; `IR_062_116` — PBN : trajectoires, erreurs et surveillance; `IR_062_117` — PBN : exigences de chaque spécification.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

### Communications

Chapitres : `IR_090_001` — Clairances et boucle de collationnement; `IR_090_101` — Termes, abréviations, code Q et priorité des messages; `IR_090_102` — Transmettre lettres, nombres et heures; `IR_090_103` — Mots et expressions conventionnels; `IR_090_104` — Indicatifs d’appel des stations et des aéronefs; `IR_090_105` — Collationnement, transfert, essais et niveaux; `IR_090_106` — Messages par liaison de données; `IR_090_107` — Météo à la radio et code Morse; `IR_090_108` — Panne de communication; `IR_090_109` — Détresse et urgence; `IR_090_110` — Propagation en VHF et fréquences.

**Revue à mener / approfondir :** Le programme de la matière est enseigné et interrogé (tests de `scripts/seed/test_professional_content.py`) ; faire relire par un instructeur, et à chaque amendement des textes cités.

## Contrôles reproductibles

```text
python scripts/seed/audit_exam_alignment.py
python scripts/seed/test_licence_content.py
python scripts/seed/test_ppl_alignment.py
node --test web/frontend-react/tests/*.test.mjs
```

51 couples parcours/matière examinés. 0 incohérence(s) structurelle(s) ou de quota détectée(s).

## Suite nécessaire

1. PPL/LAPL : faire relire les cours et les questions par un instructeur, matière par matière.
2. CPL, IR et ATPL : rattacher concepts et questions aux objectifs du programme, puis compléter les matières absentes.
3. Étendre l’examen blanc à ces parcours quand leur banque dépasse le format officiel.

