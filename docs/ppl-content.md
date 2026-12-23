# Contenu PPL(A)

Les premiers chapitres LAPL, CPL, ATPL et IR sont documentés dans
[Organisation des parcours PPL, LAPL, CPL, ATPL et IR](licences/README.md).

Le catalogue contient **123 leçons et 2 034 questions en français et en anglais** :
1 964 QCM à quatre choix, qui alimentent les épreuves blanches, et 70 affirmations
vrai/faux de révision, gardées dans sept leçons plus anciennes.

| Épreuve | Leçons | QCM | Questions par épreuve | Épreuves sans répétition |
|---|---:|---:|---:|---:|
| Droit aérien | 22 | 280 | 20 | 14,0 |
| Performance humaine | 9 | 135 | 12 | 11,2 |
| Météorologie | 16 | 240 | 20 | 12,0 |
| Communications | 7 | 105 | 8 | 13,1 |
| Navigation | 16 | 240 | 20 | 12,0 |
| Principes du vol | 11 | 165 | 12 | 13,8 |
| Procédures opérationnelles | 10 | 150 | 12 | 12,5 |
| Performances et préparation | 12 | 180 | 12 | 15,0 |
| Connaissance de l’aéronef | 18 | 270 | 12 | 22,5 |

Le programme commun PPL/LAPL (AMC1 FCL.210 ; FCL.215, colonne avion) compte
187 rubriques, listées dans `scripts/seed/ppl_syllabus.json`. Chaque section de cours et
chaque question cite sa rubrique (`syllabus_items`, `syllabus_item`). Un test échoue si une
rubrique n’est plus enseignée, ou si elle a moins de trois questions.

Les numéros de chapitre suivent la date d’écriture. L’ordre affiché à l’élève est celui de
`scripts/seed/ppl_teaching_order.json` : y ajouter chaque nouveau chapitre, à sa place.

Une rubrique traitée n’est pas une rubrique certifiée : la relecture par un instructeur
reste à faire. Les exemples de navigation et de performances ne sont pas des données à
utiliser pour préparer un vol réel.

## Statut éditorial et références

L’[audit d’adéquation aux examens du 18 septembre 2026](ppl-official-alignment-audit.md)
a conduit à un [lot de corrections et à un mode examen blanc](ppl-alignment-changes.md).
Les erreurs ciblées et le format des épreuves ont été repris. Le lot du 22 décembre 2026,
en bas de page, traite toutes les rubriques du programme ; la validation pédagogique
externe reste à établir.

Les nouveaux fichiers portent `content_status: draft`, un périmètre
« PPL(A), France / cadre européen » et leurs références. Ils nécessitent une
validation par un instructeur avant d'être présentés comme un cours approuvé.
Les trois leçons anciennes ont été reprises dans le lot d’alignement de septembre 2026.
Les cours, énoncés, choix et corrections sont disponibles en français et en anglais.
La traduction conserve le cadre France / européen et le statut éditorial initial.

Références de départ consultées le 15 septembre 2026 :

- [EASA, Aircrew et programme Part-FCL](https://www.easa.europa.eu/en/downloads/115485/en)
- [EASA, SERA](https://www.easa.europa.eu/en/document-library/easy-access-rules/easy-access-rules-standardised-european-rules-air)
- [EASA, Air Operations et Part-NCO](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596)
- [Météo-France, Guide aviation](https://aviation.meteo.fr/documentation/guide_aviation.pdf)
- [FAA, Pilot’s Handbook of Aeronautical Knowledge](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak)
- [FAA, Airplane Flying Handbook](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/airplane_handbook)
- [SIA, publications aéronautiques françaises](https://www.sia.aviation-civile.gouv.fr/)

Les références FAA servent aux notions techniques générales ; les règles
américaines ne sont pas présentées comme des règles européennes. Les liens vers
les manuels techniques constituent aussi des pistes d'approfondissement.

## Sources des contenus et import local

La source éditable est `content/fr/ppl/**/*.json`, au format déjà utilisé par le
projet. Modifier ces fichiers puis régénérer le SQL :

```powershell
python scripts/seed/ppl_content.py
docker cp scripts/seed/ppl_content.sql aeropath-local-postgres-1:/tmp/ppl_content.sql
docker compose -p aeropath-local -f compose.local.yml exec -T postgres psql -U aeropath -d aeropath -v ON_ERROR_STOP=1 -f /tmp/ppl_content.sql
```

Le nouvel import est transactionnel et utilise `ON CONFLICT (id) DO UPDATE`.
Il conserve la méthode de calcul des identifiants existants. Il ne supprime
aucune question, leçon, donnée personnelle, progression ou configuration.
Les catégories sont normalisées selon les identifiants déjà utilisés par
l'interface, par exemple `airlaw`, `aircraft_general` et `meteorology`.
Retirer un fichier source ne supprime donc pas automatiquement sa ligne en base.

Ne pas substituer à cette commande l'ancien seed global : celui-ci contient
des suppressions de données et répond à un autre usage.

## Illustration et affichage

Chaque leçon s’ouvre sur un schéma de synthèse, repris sous la correction de ses questions.
100 QCM demandent en plus de lire une annexe : carte, abaque, instrument, METAR, courbe…

| Dessin | Où il est décrit |
|---|---|
| Schéma de synthèse, un par leçon | textes dans `metadata.illustration`, dessin dans `scripts/illustrations/chapters/` |
| Annexes et figures de cours (118) | `figures` du JSON de la leçon, dessin dans `scripts/illustrations/figures/` |

Une figure est décrite par ses données (`kind` et `params`) : le français, l’anglais et les
unités en découlent, et un test compare le fichier SVG à ce que son dessin produirait.
Les points d’une annexe se nomment P, Q, R, S : le site affiche déjà A, B, C, D devant les choix.
Le site attend les SVG dans `web/frontend-react/public/illustrations/`.

Après une modification d’un JSON ou d’un dessin, relancer dans cet ordre :

```powershell
python scripts/seed/ppl_exam_index.py                       # matière et rubrique de chaque question
python scripts/seed/lapl_content.py                         # le LAPL reprend le contenu PPL
python scripts/illustrations/lesson_images.py               # schémas de chapters/ et annexes de figures/
python scripts/illustrations/ppl_altimetry_pedagogy.py      # annexe d’une question de PPL_MET_002
python scripts/illustrations/lapl_illustrations.py
node scripts/illustrations/ppl_unit_variants.mjs
python scripts/seed/ppl_content.py                          # SQL
python -m unittest discover -s scripts/seed -p "test_*.py"
```

Le rendu autorise les SVG du répertoire public `illustrations` et les liens HTTPS
des références, tout en continuant à échapper le HTML brut.

[Ouvrir Commandes de vol en local](http://localhost:3000/lessons/PPL/aircraft_general/40f1e143-0000-4000-8000-000040f1e143)

## Validation

Un quiz de leçon tire quinze questions de la banque de la leçon, dans un ordre aléatoire
(`QuizSize`, `internal/learning/engine.go`). 119 leçons ont quinze questions ; 2 en ont davantage
(25), et leur quiz change d’une fois à l’autre. Chaque question possède une correction
expliquée, et sa source quand elle porte sur une règle. L'import exige au moins quinze
questions et refuse les énoncés dupliqués dans une même leçon. L’identifiant d’une question
dépend de sa section et de sa place : ajouter en fin de liste.

Le bouton « Refaire ce quiz » reprend les mêmes questions avec un score remis
à zéro. Le quiz permet de revenir à sa leçon. Les corrections affichent le texte
de la bonne réponse ; les envois multiples pendant une correction sont bloqués.
Les erreurs de chargement et de correction restent visibles et permettent de
réessayer. L'accès sans compte est conservé ; seul un compte connecté alimente
l'historique des réponses.

Tests du parcours : `node --test tests/quizStore.test.mjs tests/renderMarkdown.test.mjs`
depuis `web/frontend-react`, et `go test ./internal/learning ./internal/transport/http
./internal/transport/middleware` depuis la racine.

- Le générateur vérifie JSON, identifiants uniques, concepts et réponses attendues.
- Les tests du rendu Markdown couvrent images locales et refus d'URL exécutables.
- La compilation du frontend passe.
- Le lot quiz du 16 septembre 2026 a été importé : 56 quiz publics de cinq
  questions contrôlés, 310 questions vérifiées via 620 réponses invitées
  (une juste et une fausse par question). Les corrections correspondent aux
  sources JSON, les identifiants existants sont conservés et les empreintes
  des comptes, historiques et progressions sont inchangées après ces essais.
- Le premier import a été répété sans doublons : 50 leçons, 186 questions,
  2 comptes préexistants conservés et historique inchangé.
- Les endpoints publics de détail et de quiz du premier lot ont été vérifiés.
- Le deuxième lot a été importé le 16 septembre 2026. Les empreintes des
  comptes, historiques, progressions et données de gamification sont identiques
  avant et après l'import. Les calculs d'exemple et les prérequis ont été vérifiés.

La progression des lots et les prochaines priorités sont consignées dans
[le suivi du programme](ppl-course-roadmap.md).

Cette validation technique ne vaut pas validation pédagogique ou réglementaire.

## Anglais

Le menu de langue sélectionne les titres, le contenu, les choix et les corrections.
Les illustrations anglaises sont dans `web/frontend-react/public/illustrations/en`.
Les positions A–D restent identiques entre langues ; `answer_key` reste canonique.
Une traduction manquante revient au français. Le changement de langue ne remet
pas le quiz à zéro.

Appliquer `scripts/migrations/006_question_options_en.sql` avant l'import SQL.
Les dessins de `chapters/` et de `figures/` portent leurs deux langues : une seule commande,
`python scripts/illustrations/lesson_images.py`, écrit les SVG français et anglais.

Les tests `tests/learningLocale.test.mjs` couvrent la conservation des positions,
le repli et la présence des traductions et SVG pour les 123 leçons et 2 034 questions.

Validation du 17 septembre 2026 : import bilingue effectué, 56 quiz et 310
questions contrôlés via API, 620 réponses invitées justes/fausses validées.
Identifiants, comptes et progressions inchangés. Les 66 SVG anglais ont été
rendus et contrôlés sans chevauchement de texte détecté. Compilation et tests
frontend/Go réussis.

## Langue et unités indépendantes

La barre de navigation contient deux sélecteurs distincts, également accessibles
via le menu sur petit écran. Les préférences sont conservées localement dans
`aeropath_lang` et `aeropath_units`, y compris sans compte.

Profils : métrique, américain (US gal) et britannique (imp gal). Les profils
US et britannique ajoutent les équivalences arrondies de kg, kg·m, L, L/h, m
et cm à côté des valeurs originales. Les expressions de calcul, les positions
des réponses et les unités aéronautiques usuelles restent explicites. Les
équivalences ne changent pas la réglementation du cours.

Les variantes SVG comprennent un tableau d’équivalences sous le schéma.
Régénération : `node scripts/illustrations/ppl_unit_variants.mjs`, après toute
modification des schémas ou du convertisseur : chaque schéma FR/EN reçoit deux variantes,
américaine et britannique.

Tests : `node --test tests/measurementSystem.test.mjs` depuis le frontend.
La traduction espagnole est en cours : le choix de l’espagnol utilise le repli
français quand le contenu traduit manque. Ce sélecteur ne constitue pas une
validation de complétude de chaque langue proposée.

## Extension à quinze questions par leçon — 17 septembre 2026

Les 56 banques contiennent chacune 15 questions, soit 840 au total. Les trois
anciennes banques de réglementation conservent leurs 15 questions. Dans les
53 autres leçons, dix affirmations vrai/faux bilingues complètent les cinq QCM
existants, avec une justification issue du cours et une correction illustrée.
Huit nouveaux schémas de calcul portent à 18 les SVG spécifiques aux énoncés.
Les identifiants des questions précédentes sont conservés ; les quiz de leçon,
les sessions aléatoires et les sessions par thème proposent 15 questions.

Après modification des SVG, régénérer dans cet ordre : illustrations de quiz,
illustrations anglaises, variantes d’unités, puis SQL de contenu.

Validation locale : 56 quiz de 15 questions, 840 questions et 1 680 réponses
invitées vérifiés via API. Comptes, historiques et progressions inchangés.
Les 148 SVG FR/EN et 296 variantes d’unités passent le contrôle de débordement.
Tests Go et frontend et compilation de production réussis.

## Lot d’alignement — 22 septembre 2026

Cinq leçons et 75 QCM ajoutés ; trois leçons réglementaires corrigées.
[Modifications, vérifications et limites](ppl-alignment-changes.md).
[Ouvrir les neuf épreuves d’entraînement](http://localhost:3000/ppl-exam).


## Lot du 22 septembre 2026 — priorités et espaces

Deux leçons FR/EN supplémentaires : `PPL_AIRLAW_012` (prévention des collisions,
priorités, dépassement, finale et barres d’arrêt) et `PPL_AIRLAW_013` (classes,
services ATS, clairances, RMZ et TMZ). Chacune contient quatre sections,
15 QCM originaux à quatre choix, des explications bilingues et un SVG de synthèse
repris dans les corrections. Les SVG existent aussi avec les profils US et britannique.

Les références précises SERA.3201, SERA.3210, SERA.6001 et SERA.6005 sont
attachées aux concepts et questions ; consultation EASA du 22 septembre 2026.
La banque atteint 63 leçons et 945 questions, dont 415 QCM utilisables en examen
blanc et 530 vrai/faux de révision. Le choix de langue ou d’unités ne change pas
le cadre réglementaire européen. Les signaux, l’ensemble des procédures locales
et les autres lacunes de l’audit restent à compléter ; validation instructeur à obtenir.

## Lot du 22 décembre 2026 — programme complet

But : qu’un candidat puisse réviser tout le programme PPL/LAPL sur le site.

- Les 187 rubriques du programme sont enseignées et interrogées.
- 58 leçons nouvelles ; les 63 anciennes ont été relues et, pour la plupart, récrites.
- 1 964 QCM originaux : de quoi composer au moins 11 épreuves sans répétition dans chaque matière.
- 400 réponses calculées portent leur formule (`check`) et sont recalculées par les tests.
- Relecture interne à l’aveugle : chaque question a été résolue sans voir la clé, puis corrigée
  si besoin ; les questions modifiées ont été résolues une seconde fois. Elle ne remplace pas
  la relecture d’un instructeur.
- La correction d’une épreuve blanche renvoie à la leçon de la question.
- Épreuves blanches LAPL : `/api/lapl/exam-papers`, mêmes quotas que le PPL.

Restent à faire : la relecture par un instructeur, et une source officielle pour les
affirmations listées dans [les points à vérifier](licences/points-a-verifier-2026-12-22.md).
