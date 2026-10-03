# Journal AIRLAW_013 — 3 octobre 2026

Sources ouvertes avant rédaction : EASA SERA, révision août 2025. Chaque lien article a répondu HTTP 200 et son ancre a été lue. Consolidation EUR-Lex non lue : page anti-robot, réserve conservée. Pas d’affirmation de vigueur au 2 octobre 2026, pas de règle nationale ajoutée. AMC = moyens acceptables de conformité ; GM = indications, pas règles supplémentaires.

Cours utile conservé et 15 questions maintenues. Nouveau dossier volume/horaire en Q2, dossier mixte IFR/VFR en Q4–5, distracteurs faibles remplacés. Références corrigées de SERA.6001(c)-(d) vers (a)(3)-(4) et de (e)-(g) vers (a)(5)-(7) ; Q10 est (a)(4). Aucun vrai/faux initial présent. Les absences de règle universelle, la lecture combinée RMZ/TMZ et les conclusions pédagogiques sont non confirmées comme règles autonomes. Aucune différence de privilèges PPL/LAPL ni règle nationale ajoutée.

Source PPL puis générateurs existants, sorties capturées avant publication limitée au dérivé du chapitre et aux SQL. lapl.md et son index restent inchangés jusqu’à C. Aucune modification 001–010 ou générateur. Tables/journal hors commit de contenu.

## Resultat du commit et des tests

commit 42c002f6a60037f273b3ba610d378b9d0b0ccf2e
Author: Angfr95 <cartebleue34@gmail.com>
Date:   Sat Oct 3 08:04:28 2026 +0200

    feat(airlaw): reprendre les dossiers de classes ATS du chapitre 013

 .../lapl/air_law/LAPL_AIRLAW_013_application.json  | 404 +++++++++++++-------
 .../fr/ppl/air_law/PPL_AIRLAW_013_application.json | 406 ++++++++++++++-------
 scripts/seed/lapl_content.sql                      | 254 ++++++++++---
 scripts/seed/ppl_content.sql                       | 252 ++++++++++---
 .../illustrations/en/ppl-airlaw-013-exercise.svg   |  12 +
 .../illustrations/ppl-airlaw-013-exercise.svg      |  12 +
 .../units/imperial/en/ppl-airlaw-013-exercise.svg  |  12 +
 .../units/imperial/ppl-airlaw-013-exercise.svg     |  12 +
 .../units/us/en/ppl-airlaw-013-exercise.svg        |  12 +
 .../units/us/ppl-airlaw-013-exercise.svg           |  12 +
 10 files changed, 1020 insertions(+), 368 deletions(-)

Test scripts/seed/test_licence_content.py : quatre echecs identiques au HEAD exporte b30a35d, aucun nouveau ; details dans .local/baseline-tests.md et .local/echecs-preexistants.md. Aucune correction des echecs preexistants.
