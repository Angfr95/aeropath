# Journal AIRLAW_011 — 3 octobre 2026

Sources ouvertes avant rédaction : EASA SERA, révision août 2025. Chaque lien article a répondu HTTP 200 et son ancre a été lue. Consolidation EUR-Lex non lue : page anti-robot, réserve conservée. Pas d’affirmation de vigueur au 2 octobre 2026, pas de règle nationale ajoutée. AMC = moyens acceptables de conformité ; GM = indications, pas règles supplémentaires.

Cours initial conservé, 15 QCM conservés dans leur structure, aucune question vrai/faux présente à supprimer. Q7 et Q11 reprenaient les exemples résolus : remplacées par dossiers distincts. Distracteurs faibles remplacés, corrections explicitées avec erreurs nommables. Q14 est pédagogique non confirmée comme obligation. Pas de différence de privilèges PPL/LAPL enseignée : SERA est le référentiel des dossiers.

Source PPL puis générateurs existants, sorties capturées avant publication limitée au dérivé du chapitre et aux SQL. lapl.md et son index restent inchangés jusqu’à C. Aucune modification 001–010 ou générateur. Tables/journal hors commit de contenu.

## Resultat du commit et des tests

commit 93d5b0aec5bab8ca43aedebd0b10f00894bb4b3d
Author: Angfr95 <cartebleue34@gmail.com>
Date:   Sat Oct 3 07:52:51 2026 +0200

    feat(airlaw): reprendre les exercices de minima VMC du chapitre 011

 .../lapl/air_law/LAPL_AIRLAW_011_application.json  | 437 +++++++++++++-------
 .../fr/ppl/air_law/PPL_AIRLAW_011_application.json | 439 ++++++++++++++-------
 scripts/seed/lapl_content.sql                      | 246 +++++++++---
 scripts/seed/ppl_content.sql                       | 244 +++++++++---
 .../illustrations/en/ppl-airlaw-011-exercise.svg   |  11 +
 .../illustrations/ppl-airlaw-011-exercise.svg      |  11 +
 .../units/imperial/en/ppl-airlaw-011-exercise.svg  |  11 +
 .../units/imperial/ppl-airlaw-011-exercise.svg     |  11 +
 .../units/us/en/ppl-airlaw-011-exercise.svg        |  11 +
 .../units/us/ppl-airlaw-011-exercise.svg           |  11 +
 10 files changed, 1046 insertions(+), 386 deletions(-)

Test scripts/seed/test_licence_content.py : quatre echecs identiques au HEAD exporte b30a35d, aucun nouveau ; details dans .local/baseline-tests.md et .local/echecs-preexistants.md. Aucune correction des echecs preexistants.
