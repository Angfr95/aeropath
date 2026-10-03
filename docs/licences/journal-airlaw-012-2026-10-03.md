# Journal AIRLAW_012 — 3 octobre 2026

Sources ouvertes avant rédaction : EASA SERA, révision août 2025. Chaque lien article a répondu HTTP 200 et son ancre a été lue. Consolidation EUR-Lex non lue : page anti-robot, réserve conservée. Pas d’affirmation de vigueur au 2 octobre 2026, pas de règle nationale ajoutée. AMC = moyens acceptables de conformité ; GM = indications, pas règles supplémentaires.

Cours initial et explications exactes utiles conservés. Q2 réutilisait le cas résolu nord/est : remplacée par est/sud. Q7 ajoute un dossier géométrique distinct ; la définition de dépassement est expliquée avant l’évaluation. Distracteurs faibles remplacés, bonnes questions conservées. Aucun vrai/faux initial présent. Q14 clarification = conseil pédagogique non confirmé comme obligation autonome. GM de panne lu et présenté comme indication. Pas de règle nationale ni de différence de privilèges LAPL/PPL ajoutée.

Source PPL puis générateurs existants, sorties capturées avant publication limitée au dérivé du chapitre et aux SQL. lapl.md et son index restent inchangés jusqu’à C. Aucune modification 001–010 ou générateur. Tables/journal hors commit de contenu.

## Resultat du commit et des tests

commit 275e738a4e13f2c2dea0f970b6cb36e5fddfd342
Author: Angfr95 <cartebleue34@gmail.com>
Date:   Sat Oct 3 07:58:37 2026 +0200

    feat(airlaw): reprendre les dossiers de priorite du chapitre 012

 .../lapl/air_law/LAPL_AIRLAW_012_application.json  | 410 +++++++++++++-------
 .../fr/ppl/air_law/PPL_AIRLAW_012_application.json | 412 ++++++++++++++-------
 scripts/seed/lapl_content.sql                      | 254 ++++++++++---
 scripts/seed/ppl_content.sql                       | 252 ++++++++++---
 .../illustrations/en/ppl-airlaw-012-exercise.svg   |  12 +
 .../illustrations/ppl-airlaw-012-exercise.svg      |  12 +
 .../units/imperial/en/ppl-airlaw-012-exercise.svg  |  12 +
 .../units/imperial/ppl-airlaw-012-exercise.svg     |  12 +
 .../units/us/en/ppl-airlaw-012-exercise.svg        |  12 +
 .../units/us/ppl-airlaw-012-exercise.svg           |  12 +
 10 files changed, 1026 insertions(+), 374 deletions(-)

Test scripts/seed/test_licence_content.py : quatre echecs identiques au HEAD exporte b30a35d, aucun nouveau ; details dans .local/baseline-tests.md et .local/echecs-preexistants.md. Aucune correction des echecs preexistants.
