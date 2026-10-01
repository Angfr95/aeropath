-- IR content only. Preserves accounts, progress and answer history.
BEGIN;
SET LOCAL standard_conforming_strings = on;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Règles IFR : minima, clairance et changement de régime', 'IFR rules: minima, clearance and changing flight rules', '**Objectif :** L''élève peut choisir la règle IFR applicable à un dossier, calculer un plancher sous hypothèses explicites et distinguer météo, minimum, équipement, clairance et changement de régime.

## Séparer régime et conditions

![IR_010_001](/illustrations/ir-010-001.svg)

IFR désigne les règles suivies ; IMC décrit les conditions météorologiques. Un vol IFR peut donc rester IFR en VMC. Avant tout vol IFR, SERA.2010 impose une préparation comprenant les informations météo disponibles, les besoins de carburant/énergie et une solution alternative. Une clairance ATC ne remplace ni cette préparation ni la vérification de l’équipement et des qualifications.

### Ne pas confondre les vérifications
Préparer un tableau avec une ligne pour les conditions météo, une pour les règles suivies, une pour l''équipement et une pour l''autorisation. Une ligne favorable ne remplit pas les autres. Un vol local IFR reste concerné par la préparation ; une visibilité favorable n''atteste pas l''équipement de navigation requis sur toute la route.

**Cas guidé sans calcul :** le dossier météo est favorable mais la disponibilité d''une aide nécessaire n''a pas été vérifiée. Le problème restant porte sur la faisabilité de la route ; refaire seulement la lecture de visibilité ne résout pas cette inconnue. Rechercher la donnée pertinente et revoir le projet si nécessaire.

## Appliquer le minimum pertinent

Hors besoins du décollage ou de l’atterrissage et autorisation spécifique de l’autorité, SERA.5015(b) impose le minimum établi par l’État survolé. Là où aucun tel minimum n’existe, la règle prévoit 2 000 ft au-dessus de l’obstacle le plus élevé situé à moins de 8 km de la position estimée en région montagneuse ou au-dessus d’un relief élevé, et 1 000 ft ailleurs. Tenir compte de la précision de navigation. Ce calcul n’est ni une altitude minimale d’approche ni un niveau de vol automatiquement autorisé.

### Choisir avant d''additionner
Identifier d''abord phase de vol, éventuelle exception, minimum établi et nature du terrain. La règle subsidiaire n''est pas une méthode permettant d''abaisser un minimum établi. Un obstacle est donné par son altitude sommitale AMSL ; une hauteur de pylône au-dessus du sol doit être reliée à l''altitude de sa base avant comparaison.

Le rayon est une distance horizontale en kilomètres. Ne pas le remplacer par des NM ou par une distance le long de la route. La précision de navigation réalisable affecte la position estimée : un symbole fin à l''écran ne constitue pas une garantie d''exactitude. Si une incertitude peut faire entrer un obstacle dans la zone pertinente, on ne l''écarte pas sur la seule distance nominale ; il faut traiter cette incertitude avec les données et méthodes applicables.

## Traiter un scénario complet

Exemple : en région non montagneuse, sans minimum établi par l’État ni exception, le plus haut obstacle dans le rayon prescrit culmine à 2 400 ft AMSL. Le plancher résultant est 3 400 ft AMSL. Avec un obstacle à 6 200 ft en montagne, il devient 8 200 ft AMSL. Ensuite seulement, vérifier les autres contraintes : niveau utilisable, calage, route, espace et clairance. Une altitude ainsi calculée ne garantit pas réception radio ou franchissement d’obstacles hors de la zone considérée.

### Lire un dossier puis expliciter sa limite
Pour un dossier d''obstacles, vérifier les unités, retenir le plus haut obstacle dans la zone pertinente, appliquer la branche justifiée, puis exprimer le résultat avec sa référence. Conserver les obstacles hors de la zone dans le dossier : leur exclusion d''un calcul ponctuel ne les rend pas sans effet sur la suite du trajet.

Les exemples chiffrés précédents illustrent l''addition d''une marge ; les annexes des questions imposent d''abord un choix d''obstacles. Dans ces annexes, inventaire complet et incertitude négligée sont des hypothèses pédagogiques explicites, pas des propriétés générales d''une carte.

Un plancher ne fixe pas à lui seul le niveau de croisière, le calage ou une autorisation. Pour une incompatibilité détectée en préparation, résoudre route/niveau/clairance avant d''exécuter le projet. Un calcul ponctuel ne valide pas tout le corridor et n''est pas une procédure d''approche.

## Changer de régime explicitement

L’entrée en espace contrôlé en IFR exige la clairance appropriée avant l’entrée. Le dépôt d’un plan de vol ne vaut pas clairance. L’annulation IFR est initiée par le commandant de bord, notifiée à l’organisme ATS avec les modifications du plan de vol. Un bref passage en VMC ne suffit pas : le pilote doit prévoir et vouloir poursuivre pendant une période raisonnable en VMC ininterrompues. Une annulation IFR ne dispense pas des règles VFR ni des autorisations propres à l’espace.

### Une décision explicite, avec les conditions de la suite
Une observation VMC renseigne le présent ; l''annulation exige aussi l''intention et la prévision de poursuivre dans ces conditions pendant une période raisonnable. Il n''existe pas dans cette règle un nombre de minutes à inventer. Une trouée connue pour être temporaire ne remplit pas le raisonnement demandé.

SERA.5015(c)(3) prévoit un message initié par le commandant de bord comportant « CANCELLING MY IFR FLIGHT », avec les modifications éventuelles du plan de vol ; l''ATS n''invite pas directement ou indirectement à ce changement. Ne pas assimiler « je vois le sol », une demande de renseignement météo ou l''accusé de réception ATS à l''initiative du changement.

Après changement, vérifier règles VFR, accès à l''espace, trajectoire et poursuite du plan. Une annulation IFR n''est pas, par elle-même, une autorisation de pénétrer tout espace ni un compte rendu d''arrivée. Conserver les distinctions entre régime, autorisations applicables et formalités de clôture.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 010 comporte 30 questions en 45 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [EASA SERA.2005, 2010 et 5015](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807)
- [EASA SERA.8015 — clairances](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can select the IFR rule applicable to a dossier, calculate a floor under explicit assumptions and distinguish weather, minimum level, equipment, clearance and a change of flight rules.

## Separate rules from conditions

![IR_010_001](/illustrations/en/ir-010-001.svg)

IFR identifies the rules followed; IMC describes meteorological conditions. An IFR flight may therefore remain IFR in VMC. Before every IFR flight, SERA.2010 requires preparation including available weather information, fuel/energy requirements and an alternative course of action. An ATC clearance replaces neither that preparation nor checks of equipment and qualifications.

### Keep checks distinct
Use separate rows for weather, flight rules, equipment and clearance. A favourable row does not satisfy the others. Local IFR still requires preparation; favourable visibility does not establish required navigation equipment throughout the route.

**Guided case without calculation:** weather is favourable, but availability of a required aid has not been checked. The unresolved issue concerns route feasibility; merely rereading visibility does not resolve it. Obtain the relevant information and revise the plan if necessary.

## Apply the relevant minimum

Except as necessary for take-off or landing or specifically authorised by the authority, SERA.5015(b) requires the minimum established by the State overflown. Where no such minimum exists, the rule specifies 2,000 ft above the highest obstacle within 8 km of estimated position over high terrain or in mountainous areas, and 1,000 ft elsewhere. Consider navigation accuracy. This calculation is neither an approach minimum nor an automatically cleared flight level.

### Select before adding
First identify flight phase, any exception, an established minimum and terrain type. The fallback rule is not a method for lowering an established minimum. An obstacle is given by its top elevation AMSL; mast height above ground must be combined with base elevation before comparison.

Radius is horizontal distance in kilometres. Do not replace it with NM or along-route distance. Achievable navigation accuracy affects estimated position: a thin display symbol does not guarantee accuracy. If uncertainty can bring an obstacle into the relevant area, nominal distance alone cannot exclude it; account for uncertainty using applicable data and methods.

## Work through a complete scenario

Example: in a non-mountainous area with no State-established minimum or exception, the highest obstacle in the required radius is 2,400 ft AMSL. The resulting floor is 3,400 ft AMSL. With a 6,200 ft obstacle in mountainous terrain, it is 8,200 ft AMSL. Then check other constraints: usable level, pressure setting, route, airspace and clearance. This calculated altitude does not guarantee radio reception or obstacle clearance outside the area considered.

### Read a dossier and state its limit
For an obstacle dossier, check units, select the highest obstacle in the relevant area, apply the justified branch, then state the result with its reference. Retain obstacles outside that area in the dossier: exclusion from one point calculation does not remove their significance farther along the route.

The preceding numerical examples demonstrate adding a margin; question annexes first require obstacle selection. In those annexes, a complete inventory and neglected uncertainty are explicit training assumptions, not general properties of a chart.

A floor alone does not set cruising level, pressure setting or clearance. Resolve a route/level/clearance incompatibility found during planning before executing the plan. A point calculation validates neither the whole corridor nor an approach procedure.

## Change rules explicitly

Entering controlled airspace under IFR requires the appropriate clearance before entry. Filing a flight plan is not a clearance. IFR cancellation is initiated by the pilot-in-command and notified to ATS with flight-plan changes. A brief period in VMC is insufficient: the pilot must anticipate and intend continued uninterrupted VMC for a reasonable period. IFR cancellation does not remove VFR requirements or airspace-specific clearances.

### An explicit decision, with conditions for the remainder
A VMC observation describes the present; cancellation also requires intent and expectation of continuing in those conditions for a reasonable period. The rule does not supply a number of minutes to invent. A known temporary clear patch does not satisfy that reasoning.

SERA.5015(c)(3) requires a message initiated by the pilot-in-command containing “CANCELLING MY IFR FLIGHT”, with any flight-plan changes; ATS does not invite that change directly or indirectly. Do not equate “ground in sight”, a weather-information request or the ATS acknowledgement with initiating the change.

After changing rules, check VFR requirements, airspace access, trajectory and continuation of the plan. IFR cancellation does not itself authorise entry into every airspace or constitute an arrival report. Keep flight rules, applicable clearances and closure formalities distinct.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 010 has 30 questions in 45 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807)
- [Reference 4](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 45, '["IR", "mcq-four-options"]', '["L''élève peut choisir la règle IFR applicable à un dossier, calculer un plancher sous hypothèses explicites et distinguer météo, minimum, équipement, clairance et changement de régime."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5719-0000-4000-8000-0000713f5719', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Séparer régime et conditions', 3, 3, 'Après sortie de couche, les conditions VMC sont confirmées. Le vol conserve son régime IFR et sa clairance. Comment décrire correctement sa situation ?', 'After leaving cloud, VMC are confirmed. The flight retains IFR and its clearance. How is its situation correctly described?', '["VFR avec clairance IFR résiduelle", "IFR avec plan de vol désormais clôturé", "VFR dès constat de visibilité suffisante", "IFR en VMC, deux notions distinctes"]', '["VFR with a residual IFR clearance", "IFR with the flight plan now closed", "VFR once sufficient visibility is observed", "IFR in VMC, two distinct concepts"]', 'IFR en VMC, deux notions distinctes', 'La météo peut changer sans changer les règles suivies. Les deux réponses VFR déduisent un changement de régime de la météo seule ; la clôture du plan est une autre formalité. L’énoncé précise que le régime reste IFR.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Weather may change without changing flight rules. Both VFR options infer a rules change from weather alone; plan closure is a separate formality. The question explicitly retains IFR.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f571a-0000-4000-8000-0000713f571a', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Séparer régime et conditions', 3, 3, 'Vol IFR local prévu. Quel ensemble répond à la préparation visée par SERA.2010(b), parmi ces dossiers proposés ?', 'A local IFR flight is planned. Which set meets the preparation addressed by SERA.2010(b), among these proposed dossiers?', '["Plan de vol accepté, équipement et météo confiés au contrôle", "Informations utiles, météo disponible, besoins et solution alternative", "Météo de départ et clairance, sans examiner une solution alternative", "Carburant et route, météo déduite de la courte durée prévue"]', '["Accepted flight plan, equipment and weather left to ATC", "Relevant information, available weather, requirements and alternative action", "Departure weather and clearance, without considering an alternative", "Fuel and route, weather inferred from the short planned duration"]', 'Informations utiles, météo disponible, besoins et solution alternative', 'Le caractère local ne supprime pas la préparation IFR. Le dossier météo/clairance omet le repli ; la courte durée ne fournit pas une étude météo ; l’acceptation du plan ne transfère pas les vérifications du pilote à l’ATC. Les autres exigences propres au vol restent applicables.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Local operation does not remove IFR preparation. The weather/clearance dossier omits alternatives; short duration is not a weather study; plan acceptance does not transfer pilot checks to ATC. Other flight-specific requirements remain applicable.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f571b-0000-4000-8000-0000713f571b', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Séparer régime et conditions', 3, 3, 'En préparation, route IFR autorisée mais équipement requis indisponible ; aucune substitution approuvée n’est établie. Quelle action résout la contradiction ?', 'During planning, the IFR route is cleared but required equipment is unavailable; no approved substitution has been established. Which action resolves the conflict?', '["Rechercher une route compatible et faire adapter l’autorisation", "Conserver la route en créditant la clairance comme aptitude technique", "Conserver la route en prévoyant une navigation à vue en VMC", "Changer la source affichée sans établir son admissibilité sur la route"]', '["Find a compatible route and have the clearance amended", "Retain the route treating clearance as technical capability", "Retain the route planning visual navigation in forecast VMC", "Change displayed source without establishing route eligibility"]', 'Rechercher une route compatible et faire adapter l’autorisation', 'Il faut établir une route compatible avec les moyens disponibles et obtenir la clairance correspondante avant son exécution. La clairance existante ne crée pas la capacité manquante ; les VMC prévues ne dispensent pas des exigences de la route IFR retenue ; afficher une autre source ne prouve pas que sa substitution est approuvée. Les données ne permettent pas de désigner une route de remplacement précise.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Establish a route compatible with available equipment and obtain the corresponding clearance before flying it. The existing clearance does not create the missing capability; forecast VMC do not waive requirements for the retained IFR route; displaying another source does not establish approved substitution. The inputs do not identify a specific replacement route.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5add-0000-4000-8000-0000713f5add', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Appliquer le minimum pertinent', 3, 3, 'Minimum IFR établi par l’État pour le secteur : 4 900 ft AMSL. Une addition obstacle + marge subsidiaire donnerait 3 100 ft. Hors exception, quelle référence retenir pour ce minimum ?', 'State-established IFR minimum for the sector: 4,900 ft AMSL. An obstacle-plus-fallback-margin calculation would give 3,100 ft. Absent exceptions, which reference governs this minimum?', '["3 900 ft, minimum établi moins marge subsidiaire", "5 900 ft, minimum établi plus marge subsidiaire", "4 900 ft, minimum établi", "3 100 ft, résultat local plus précis"]', '["3,900 ft, established minimum minus fallback margin", "5,900 ft, established minimum plus fallback margin", "4,900 ft, established minimum", "3,100 ft, more precise local result"]', '4 900 ft, minimum établi', 'La branche subsidiaire s’emploie en l’absence de minimum établi : la référence donnée est donc 4 900 ft AMSL. 3 100 substitue un calcul ponctuel au minimum établi ; 3 900 = 4 900 − 1 000 retire à tort une marge supposée récupérable ; 5 900 = 4 900 + 1 000 ajoute la marge subsidiaire à un minimum déjà établi. Les autres limitations ne sont pas évaluées ici.

![IR_010_001](/illustrations/ir-010-001.svg)', 'The fallback branch applies in the absence of an established minimum: the supplied reference is therefore 4,900 ft AMSL. 3,100 substitutes a point calculation for that minimum; 3,900 = 4,900 − 1,000 wrongly removes an assumed recoverable margin; 5,900 = 4,900 + 1,000 adds the fallback margin to an already established minimum. Other limitations are not evaluated here.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5ade-0000-4000-8000-0000713f5ade', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Appliquer le minimum pertinent', 3, 3, 'Sans minimum établi ni exception, hors relief élevé ou montagne, quel couple marge / rayon correspond à SERA.5015(b) ?', 'With no established minimum or exception, outside high or mountainous terrain, which margin/radius pair corresponds to SERA.5015(b)?', '["1 000 ft / 8 km", "1 000 ft / 8 NM", "2 000 ft / 8 km", "1 000 ft / diamètre de 8 km"]', '["1,000 ft / 8 km", "1,000 ft / 8 NM", "2,000 ft / 8 km", "1,000 ft / 8 km diameter"]', '1 000 ft / 8 km', 'La branche fournie emploie 1 000 ft au-dessus du plus haut obstacle dans un rayon de 8 km. Les NM changent l’unité ; 2 000 ft appartient à la branche montagne/relief élevé ; un diamètre de 8 km réduirait le rayon de moitié. Ce sont des valeurs de règle, distinctes des données fictives des exercices.

![IR_010_001](/illustrations/ir-010-001.svg)', 'The stated branch uses 1,000 ft above the highest obstacle within an 8 km radius. NM changes the unit; 2,000 ft belongs to high/mountainous terrain; an 8 km diameter would halve the radius. These are rule values, distinct from fictional exercise inputs.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5adf-0000-4000-8000-0000713f5adf', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Appliquer le minimum pertinent', 3, 3, 'Région montagneuse, sans minimum établi ni exception ; inventaire complet, position certaine. Dans le rayon prescrit, le plus haut obstacle est un mât de 640 ft au-dessus d’une base à 6 710 ft AMSL. Quel plancher résulte de cette seule règle ?', 'Mountainous area, no established minimum or exception; complete inventory and certain position. Within the prescribed radius, the highest obstacle is a mast 640 ft above a base at 6,710 ft AMSL. What floor follows from this rule alone?', '["8 350 ft AMSL", "8 710 ft AMSL", "2 640 ft AMSL", "9 350 ft AMSL"]', '["8,350 ft AMSL", "8,710 ft AMSL", "2,640 ft AMSL", "9,350 ft AMSL"]', '9 350 ft AMSL', 'Sommet : 6 710 + 640 = 7 350 ft AMSL ; plancher : 7 350 + 2 000 = 9 350 ft AMSL. 8 350 utilise la marge non montagneuse ; 8 710 = 6 710 + 2 000 omet le mât ; 2 640 = 640 + 2 000 omet l’altitude de sa base. Vérification : 9 350 − 7 350 = 2 000 ft de marge. Le résultat ne constitue pas une clairance de croisière.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Top elevation: 6,710 + 640 = 7,350 ft AMSL; floor: 7,350 + 2,000 = 9,350 ft AMSL. 8,350 uses the non-mountainous margin; 8,710 = 6,710 + 2,000 omits the mast; 2,640 = 640 + 2,000 omits base elevation. Check: 9,350 − 7,350 = 2,000 ft obstacle clearance. The result is not a cruising clearance.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5ae0-0000-4000-8000-0000713f5ae0', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Appliquer le minimum pertinent', 3, 3, 'Obstacle à 8,4 km de la position affichée ; l’incertitude admise peut déplacer la position de 0,7 km vers cet obstacle. Quelle conclusion sur son exclusion est fondée ?', 'Obstacle 8.4 km from displayed position; admitted uncertainty can shift position 0.7 km towards it. Which conclusion about exclusion is justified?', '["Le rayon devient 8 NM pour tenir compte de l’incertitude", "L’exclusion sur la distance nominale seule n’est pas établie", "L’obstacle est exclu puisque 8,4 dépasse le rayon nominal", "L’incertitude augmente forcément la distance à 9,1 km"]', '["The radius becomes 8 NM to account for uncertainty", "Nominal distance alone does not establish exclusion", "The obstacle is excluded because 8.4 exceeds nominal radius", "Uncertainty necessarily increases distance to 9.1 km"]', 'L’exclusion sur la distance nominale seule n’est pas établie', 'Une position admissible peut rapprocher l’obstacle à 8,4−0,7 = 7,7 km. L’exclure sur l’affichage seul ignore cette possibilité ; 9,1 ne retient que le sens favorable ; remplacer km par NM invente une règle. Traiter la précision réalisable, sans déduire ici une méthode universelle de majoration du rayon.

![IR_010_001](/illustrations/ir-010-001.svg)', 'An admitted position can bring the obstacle to 8.4−0.7 = 7.7 km. Excluding it from display alone ignores that possibility; 9.1 uses only the favourable direction; changing km to NM invents a rule. Account for achievable accuracy without deriving a universal radius-increase method here.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5ea2-0000-4000-8000-0000713f5ea2', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Traiter un scénario complet', 3, 3, 'Annexe : hors relief élevé ou montagne, aucun minimum établi ni exception. Inventaire complet et incertitude de position négligée pour cet exercice. Quel plancher ponctuel AMSL résulte de SERA.5015(b) ?

![IR_010_001](/illustrations/ir-010-001-obstacles.svg)', 'Annex: outside high/mountainous terrain, no established minimum or exception. Complete inventory and position uncertainty neglected for this exercise. Which pointwise AMSL floor follows from SERA.5015(b)?

![IR_010_001](/illustrations/en/ir-010-001-obstacles.svg)', '["5 680 ft", "5 150 ft", "4 150 ft", "3 670 ft"]', '["5,680 ft", "5,150 ft", "4,150 ft", "3,670 ft"]', '4 150 ft', 'A et B sont dans 8 km ; B est le plus haut : 3 150 + 1 000 = 4 150 ft AMSL. 3 670 = 2 670 + 1 000 retient A ; 5 680 = 4 680 + 1 000 retient C hors du rayon à ce point ; 5 150 = 3 150 + 2 000 applique la marge montagne. Vérification : 4 150 − 3 150 = 1 000 ft. L’exclusion ponctuelle de C ne le rend pas sans effet ailleurs sur la route.

![IR_010_001](/illustrations/ir-010-001.svg)', 'A and B are within 8 km; B is highest: 3,150 + 1,000 = 4,150 ft AMSL. 3,670 = 2,670 + 1,000 selects A; 5,680 = 4,680 + 1,000 selects C outside the radius at this point; 5,150 = 3,150 + 2,000 uses the mountainous margin. Check: 4,150 − 3,150 = 1,000 ft. Excluding C at this point does not remove its significance elsewhere along the route.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5ea3-0000-4000-8000-0000713f5ea3', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Traiter un scénario complet', 3, 3, 'Même annexe, mais un minimum IFR de secteur établi par l’État de 6 300 ft AMSL est désormais donné. Hors exception, que change cette information ?

![IR_010_001](/illustrations/ir-010-001-obstacles.svg)', 'Same annex, but a State-established sector IFR minimum of 6,300 ft AMSL is now supplied. Absent exceptions, what does this change?

![IR_010_001](/illustrations/en/ir-010-001-obstacles.svg)', '["Le plancher subsidiaire reste prioritaire car les obstacles sont connus", "Ajouter la marge subsidiaire au minimum établi devient nécessaire", "Le minimum établi vaut aussi clairance de voler à cette altitude", "Le minimum établi devient la référence de cette vérification"]', '["The fallback floor stays primary because obstacles are known", "Adding the fallback margin to the established minimum becomes necessary", "The established minimum also clears flight at that altitude", "The established minimum becomes the reference for this check"]', 'Le minimum établi devient la référence de cette vérification', 'La nouvelle donnée change la branche applicable : retenir le minimum établi de 6 300 ft AMSL pour cette vérification. L’inventaire ne permet pas de le remplacer par le plancher subsidiaire ; ajouter la marge subsidiaire compterait une protection supplémentaire non demandée par cette branche ; un minimum publié n’est pas une autorisation ATC. La suite exige encore les autres vérifications de niveau et de clairance.

![IR_010_001](/illustrations/ir-010-001.svg)', 'The new input changes the applicable branch: use the established minimum of 6,300 ft AMSL for this check. The inventory does not permit replacing it with the fallback floor; adding the fallback margin would impose extra protection not required by this branch; a published minimum is not ATC permission. Other level and clearance checks still follow.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('713f5ea4-0000-4000-8000-0000713f5ea4', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Traiter un scénario complet', 3, 3, 'Préparation d’un segment contrôlé : niveau envisagé 5 500 ft, minimum applicable 6 100 ft, demande de 6 500 ft encore sans réponse. Quel état du dossier est correct ?', 'Planning a controlled segment: proposed level 5,500 ft, applicable minimum 6,100 ft, request for 6,500 ft still unanswered. Which dossier status is correct?', '["Incompatibilité à résoudre avant exécution du segment", "Projet validé dès envoi de la demande de niveau supérieur", "Projet validé parce que 6 500 dépasse le minimum", "Projet validé par arrondi du minimum au niveau envisagé"]', '["Conflict to resolve before executing the segment", "Plan validated when the higher-level request is sent", "Plan validated because 6,500 exceeds the minimum", "Plan validated by rounding the minimum to the proposed level"]', 'Incompatibilité à résoudre avant exécution du segment', '5 500 est sous le minimum ; 6 500 pourrait satisfaire ce seul seuil mais reste une demande. Envoyer une demande ne l’autorise pas ; le calcul de marge ne remplace pas la réponse ; arrondir vers le niveau envisagé masque l’incompatibilité. Le cas porte sur la préparation, pas une instruction de maintenir une altitude dangereuse.

![IR_010_001](/illustrations/ir-010-001.svg)', '5,500 is below minimum; 6,500 could satisfy that threshold alone but remains a request. Sending a request does not clear it; margin calculation does not replace the response; rounding to the proposed level hides the conflict. This is planning, not an instruction to maintain an unsafe altitude.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('36ac7514-0000-4000-8000-000036ac7514', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Traiter un scénario complet', 3, 3, 'Dossier « route/approche », avion entre T et R en espace contrôlé, hors urgence. Toutes les valeurs sont des altitudes AMSL sous la même référence. Quelle lecture sépare correctement minimum de route, altitude d’approche et clairance reçue ?

![IR_010_001](/illustrations/ir-010-001-route.svg)', 'Route/approach dossier, aircraft between T and R in controlled airspace, no emergency. All values are AMSL altitudes using the same reference. Which reading correctly separates route minimum, approach altitude and received clearance?

![IR_010_001](/illustrations/en/ir-010-001-route.svg)', '["Descendre à 5 700 ft en route ; le minimum publié vaut autorisation", "Descendre à 3 100 ft avant R ; la préparation de l’approche vaut accord", "Maintenir 6 000 ft ; la suite d’approche exige conditions et clairance", "Maintenir 6 000 ft jusqu’à R ; son passage autorise ensuite 3 100 ft"]', '["Descend to 5,700 ft en route; the published minimum grants permission", "Descend to 3,100 ft before R; briefing the approach grants permission", "Maintain 6,000 ft; approach continuation needs conditions and clearance", "Maintain 6,000 ft to R; passing it then authorises 3,100 ft"]', 'Maintenir 6 000 ft ; la suite d’approche exige conditions et clairance', 'La clairance reçue impose 6 000 ft ; le minimum de route de 5 700 ft n’autorise pas de lui-même une descente. Les 3 100 ft concernent le segment d’approche R–F, pas la route T–R : charger ou préparer la carte ne vaut pas clairance. Passer R ne crée pas non plus une autorisation de descente. Obtenir les instructions appropriées et vérifier les conditions du segment avant la transition. Le dossier ne fournit ni une trajectoire de descente validée ni une clairance d’approche implicite.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Received clearance requires 6,000 ft; the 5,700 ft route minimum does not itself authorise descent. The 3,100 ft value concerns approach segment R–F, not route T–R: loading or briefing the chart is not clearance. Passing R does not create descent permission either. Obtain appropriate instructions and verify segment conditions before transition. The dossier supplies neither a validated descent trajectory nor implied approach clearance.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('36ace974-0000-4000-8000-000036ace974', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Changer de régime explicitement', 3, 3, 'Plan IFR accepté, radio établie, aucune clairance pour pénétrer l’espace contrôlé. Quelle démarche vise directement l’autorisation manquante ?', 'IFR plan accepted, radio contact established, no clearance to enter controlled airspace. Which action directly seeks the missing permission?', '["Actualiser l’heure estimée au point d’entrée", "Demander la clairance appropriée avant l’entrée", "Confirmer la fréquence active et l’indicatif", "Confirmer que le plan accepté contient cette route"]', '["Update estimated time at the entry point", "Request appropriate clearance before entry", "Confirm active frequency and callsign", "Confirm that the accepted plan contains this route"]', 'Demander la clairance appropriée avant l’entrée', 'La demande de clairance traite l’autorisation manquante ; il faut l’obtenir avant l’entrée. Estimée, contact et contenu du plan sont des informations utiles mais ne constituent pas cette autorisation. Ne pas confondre préparation des données et accord reçu.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Requesting clearance addresses missing permission; it must be obtained before entry. Estimate, contact and plan contents are useful information but do not constitute that permission. Distinguish preparing information from receiving authorisation.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('36ace975-0000-4000-8000-000036ace975', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Changer de régime explicitement', 3, 3, 'Les conditions de poursuite VFR sont établies et le commandant décide le changement. Quel élément caractérise l’initiative d’annulation IFR prévue par SERA.5015(c) ?', 'Conditions for VFR continuation are established and the pilot-in-command decides to change. Which element characterises IFR cancellation initiative under SERA.5015(c)?', '["Message explicite du commandant avec modifications du plan", "Annonce de sol en vue sans préciser le régime voulu", "Accusé de réception ATS pris comme initiative du pilote", "Message de clôture du plan pris comme changement de régime"]', '["Explicit pilot-in-command message with flight-plan changes", "Ground-in-sight report without stating intended rules", "ATS acknowledgement treated as pilot initiative", "Flight-plan closure message treated as a change of rules"]', 'Message explicite du commandant avec modifications du plan', 'Le commandant exprime spécifiquement l’annulation IFR et les modifications éventuelles du plan. Sol en vue décrit une observation ; l’accusé ATS répond au changement, ne l’initie pas ; la clôture du plan est une formalité distincte, pas le message de changement de régime. Employer l’expression prévue et les procédures applicables.

![IR_010_001](/illustrations/ir-010-001.svg)', 'The pilot-in-command specifically states IFR cancellation and any flight-plan changes. Ground in sight describes an observation; ATS acknowledgement responds to, rather than initiates, the change; flight-plan closure is a separate formality, not the flight-rules change message. Use the prescribed expression and applicable procedures.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('36ace976-0000-4000-8000-000036ace976', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Changer de régime explicitement', 3, 3, 'Vol IFR dans une trouée ; retour en IMC prévu sur le segment suivant. Quel élément empêche de fonder l’annulation sur cette seule observation ?', 'IFR flight in a clear patch; IMC expected again on the next segment. What prevents basing cancellation on this observation alone?', '["Absence de preuve que l’avion se trouve hors espace contrôlé", "Absence de prévision de VMC ininterrompues pour la suite raisonnable", "Absence d’un délai réglementaire fixe à chronométrer dans la trouée", "Absence d’une invitation du contrôle à changer de régime"]', '["No proof that the aircraft is outside controlled airspace", "No expectation of uninterrupted VMC for a reasonable continuation", "No fixed regulatory interval timed in the clear patch", "No ATC invitation to change flight rules"]', 'Absence de prévision de VMC ininterrompues pour la suite raisonnable', 'Le retour IMC prévu contredit la continuité attendue. Inventer un délai fixe ne répond pas à la règle ; l’ATS ne doit pas inviter à l’annulation ; être hors espace contrôlé n’est pas la condition météorologique recherchée. L’observation locale ne décrit pas la suite du vol.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Expected IMC contradicts the required expectation of continuity. Inventing a fixed interval does not address the rule; ATS should not invite cancellation; being outside controlled airspace is not the meteorological condition at issue. Local observation does not describe the remainder.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('36ace977-0000-4000-8000-000036ace977', '2056367a-0000-4000-8000-00002056367a', 'IR', 'airlaw', 'airlaw', 'Changer de régime explicitement', 3, 3, 'Après annulation IFR, un trajet VFR projeté traverse un espace dont la clairance VFR est requise et non encore obtenue. Quelle conclusion garde séparées les deux décisions ?', 'After IFR cancellation, the planned VFR route crosses airspace requiring a VFR clearance that has not yet been obtained. Which conclusion keeps the two decisions separate?', '["Utiliser l’annulation IFR comme autorisation VFR de pénétration", "Déduire l’accord du maintien du contact avec le même contrôleur", "Considérer le plan modifié comme autorisation d’accès", "Obtenir l’autorisation applicable ou revoir le trajet avant l’entrée"]', '["Use IFR cancellation as VFR entry permission", "Infer permission from continued contact with the same controller", "Treat the amended plan as access permission", "Obtain applicable clearance or revise the route before entry"]', 'Obtenir l’autorisation applicable ou revoir le trajet avant l’entrée', 'Le changement de régime ne remplit pas l’exigence d’accès donnée. Annulation et modification du plan ne sont pas la clairance manquante ; conserver le contact avec un contrôleur n’établit pas à lui seul cette autorisation. Les conditions VFR et les autres contraintes restent à vérifier.

![IR_010_001](/illustrations/ir-010-001.svg)', 'Changing flight rules does not satisfy the stated entry requirement. Cancellation and plan amendment are not the missing clearance; continued contact with a controller does not by itself establish permission. VFR conditions and other constraints still require checking.

![IR_010_001](/illustrations/en/ir-010-001.svg)', '["IR", "exam-mcq", "exam-subject:010"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Clairances et boucle de collationnement', 'Clearances and the readback loop', '**Objectif :** L’élève peut reconstruire les instructions applicables à son avion, comparer clairance, collationnement et exécution, puis formuler une clarification ou une impossibilité en conservant les limites de l’autorisation.

## Identifier le destinataire

![IR_090_001](/illustrations/ir-090-001.svg)

Avant une émission, écouter pour éviter de couper une transmission. Vérifier que la clairance concerne son indicatif, particulièrement lorsque deux indicatifs se ressemblent. Une transmission partiellement entendue ne doit pas être reconstruite à partir de ce que l’on attendait : demander la répétition du passage manquant. Employer la phraséologie publiée et une parole claire ; ce chapitre travaille la compréhension, sans remplacer un entraînement oral.

### Tenir un état des instructions
Préparer une grille mentale ou écrite : destinataire, route/cap, niveau, vitesse, calage, code et canal. Une instruction ultérieure remplace les éléments qu''elle modifie ; ne pas recopier tous les éléments d''un message adressé à un autre avion. Une donnée masquée reste inconnue même si elle paraît prévisible.

Exemple fictif : AER321 a reçu cap 250, 4 000 ft, 170 kt. AER312 reçoit ensuite cap 280. Le cap d''AER321 reste 250 : la dernière valeur entendue sur la fréquence n''est pas nécessairement sa dernière instruction. Si seul le destinataire est masqué, faire lever le doute avant d''attribuer la nouvelle instruction. L''abréviation d''un indicatif d''immatriculation peut être initiée par le sol dans les conditions SERA ; un indicatif exploitant + numéro de vol comme AER321 ne s''abrège pas.

## Collationner les éléments de sécurité

SERA.8015(e) impose le collationnement des clairances de route et des autorisations ou instructions relatives aux pistes, notamment entrée, traversée et maintien avant piste. Sont aussi concernés piste en service, calage altimétrique, code SSR, nouveau canal de communication, niveau, cap, vitesse et niveau de transition. Un simple accusé de réception ne remplace pas ces éléments. Inclure son indicatif selon la procédure de radiotéléphonie ; le contrôleur écoute et corrige les écarts.

### Détecter omission et substitution
Exemple écrit : « AER321, cap 250, maintenez 4 000 ft, QNH 1014, code 4251 ». Réponse analysée : « Cap 250, maintenons 4 000 ft, QNH 1041, AER321 ». Deux défauts distincts : QNH substitué et code omis. Un contrôle qui ne vérifie que le nombre d''éléments peut manquer la substitution ; un contrôle qui ne compare que les valeurs présentes peut manquer l''omission. La boucle doit permettre de corriger les deux.

ROGER accuse réception sans répéter les valeurs ; WILCO n''est pas un substitut au collationnement requis. STANDBY n''accorde aucune demande en attente. Les nombres écrits dans les exercices ne dispensent pas de la prononciation réglementaire en entraînement oral.

### Comparer trois traces
L’instruction reçue, la réponse émise et le réglage effectué sont trois traces distinctes. Un réglage juste ne répare pas une valeur mal collationnée : le contrôleur a entendu autre chose. Inversement, un collationnement fidèle ne prouve pas que le sélecteur affiche la bonne valeur. Vérifier chaque paramètre et chaque action dans les trois traces ; un élément absent du collationnement n’est pas la même erreur qu’une valeur substituée au réglage.

## Fermer la boucle

Exemple pédagogique, hors phraséologie complète : AER123 reçoit cap 270, maintien 3 000 ft, QNH 1016. Son collationnement indique par erreur 2 000 ft. Le contrôleur doit corriger cet écart ; le pilote doit comprendre et collationner la correction. Une absence de correction entendue ne justifie pas de conserver un doute. En cas de clairance impossible à respecter, informer l’ATC et demander une solution adaptée, sans accepter silencieusement.

### Corriger sans perdre les éléments inchangés
Reprendre le cas AER321 : cap 250, 4 000 ft, 170 kt. Puis « cap 260, correction, cap 270 ». Le cap corrigé est 270 ; niveau et vitesse ne sont pas modifiés par cette seule correction. Un collationnement « cap 260 » conserve une version explicitement corrigée. Une correction du contrôleur doit être comprise et répétée ; s''il manque la valeur corrigée, demander sa répétition.

**Travail sans les réponses :** noter les trois paramètres, barrer uniquement ceux qui changent, puis relire l''état obtenu. Ensuite analyser le dialogue dans les QCM avec de nouveaux indicatifs et chiffres. Ne pas confondre l''état autorisé avec l''état réel de l''avion : le premier décrit l''instruction, le second exige surveillance et exécution.

### Un désaccord reçu ne fournit pas la valeur manquante
Dans une correction de collationnement, « NÉGATIF, JE RÉPÈTE » (NEGATIVE, I SAY AGAIN) annonce la version correcte qui suit ; « RÉPÉTEZ » (SAY AGAIN) demande une répétition. Si la version correcte est masquée, on sait qu’il y a un écart sans connaître sa résolution. Noter séparément la dernière instruction confirmée et la modification à clarifier ; demander la partie manquante sans présenter la valeur rejetée comme confirmée. La tenue de cette trace ne remplace pas le pilotage ni la prise en compte d’une urgence réelle.

## Distinguer les autorisations

Une autorisation de roulage vers un point d’attente ne constitue pas une autorisation de traverser la piste. Une clairance d’approche ne constitue pas une autorisation d’atterrir. Préparer le changement de fréquence, vérifier le canal assigné et établir le contact requis. Si le contact échoue, appliquer les procédures de communication et de panne pertinentes ; ne pas inventer une nouvelle clairance. Le pilote reste responsable de la conduite sûre du vol.

### Identifier une limite, une condition et une impossibilité
« Roulez point d''attente piste 18 » ne décrit pas une traversée ; « alignez-vous et attendez » n''autorise pas le décollage. Lorsqu''une clairance conditionnelle est utilisée selon les règles applicables, sa condition fait partie de son sens : identifier le trafic concerné et conserver cette condition au collationnement. Une condition non comprise ne doit pas devenir une autorisation inconditionnelle.

**Cas de contrainte :** une vitesse demandée est sous la vitesse minimale applicable à la configuration donnée. Informer l''ATC avec UNABLE, la raison et une valeur réalisable proposée ; ne pas accepter puis improviser une autre vitesse en silence. Si un changement de canal échoue, rechercher le contact selon les procédures prévues, en conservant la distinction entre communication et clairance. La charge de travail ne justifie pas de transformer une supposition en donnée confirmée.

### Une demande reste une demande
Une consigne de l’exploitation ou une préférence du client peut conduire à demander une autre route ; elle ne modifie pas la clairance ATC. De même, une proposition de vitesse réalisable reste à traiter avec l’ATC : le fait de la transmettre ne la rend pas assignée. Séparer ce qui est souhaité, faisable et autorisé évite qu’une pression d’horaire devienne une permission supposée. Les contraintes de sécurité et les procédures applicables restent à vérifier.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 090 comporte 34 questions en 60 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [EASA SERA.8015 — clairances et collationnement](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888)
- [Référence pédagogique vérifiée](https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf)
- [EASA SERA — procédures vocales, indicatifs et corrections (section 14)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9832)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can reconstruct the instructions applicable to their aircraft, compare clearance, readback and execution, then communicate uncertainty or inability while preserving clearance limits.

## Identify the addressee

![IR_090_001](/illustrations/en/ir-090-001.svg)

Listen before transmitting to avoid interrupting another transmission. Check that the clearance addresses your callsign, particularly when similar callsigns share the frequency. Do not reconstruct a partly heard transmission from what you expected: request repetition of the missing part. Use published phraseology and clear speech; this chapter practises comprehension and does not replace oral training.

### Maintain an instruction state
Use a mental or written grid: addressee, route/heading, level, speed, setting, code and channel. A later instruction replaces the items it amends; do not copy items from another aircraft''s message. A blocked item remains unknown even when predictable.

Fictional example: AER321 has heading 250, 4,000 ft and 170 kt. AER312 then receives heading 280. AER321 keeps 250: the latest number heard is not necessarily its latest instruction. If only the addressee is blocked, resolve that uncertainty before assigning the amendment. Ground may initiate a registration abbreviation under SERA conditions; an operator-plus-flight-number callsign such as AER321 is not abbreviated.

## Read back safety-related elements

SERA.8015(e) requires readback of route clearances and runway clearances or instructions, including entry, crossing and holding short. The runway in use, altimeter setting, SSR code, newly assigned communication channel, level, heading, speed and transition level are also included. A simple acknowledgement does not replace these elements. Include your callsign in accordance with radiotelephony procedure; the controller listens and corrects discrepancies.

### Detect omission and substitution
Written example: “AER321, heading 250, maintain 4,000 ft, QNH 1014, squawk 4251”. Analysed reply: “Heading 250, maintaining 4,000 ft, QNH 1041, AER321”. Two defects: substituted QNH and omitted code. Counting items alone may miss substitution; comparing only stated values may miss omission. The loop must repair both.

ROGER acknowledges receipt without repeating values; WILCO does not substitute for required readback. STANDBY grants no pending request. Printed numbers do not replace prescribed pronunciation in oral practice.

### Compare three records
The received instruction, transmitted reply and actual selection are separate records. A correct selection does not repair an incorrect readback: the controller heard something else. Conversely, accurate readback does not prove that the selector shows the correct value. Check each parameter and action across all three records; an item missing from readback is a different error from a substituted selection.

## Close the loop

Training example, not complete phraseology: AER123 receives heading 270, maintain 3,000 ft, QNH 1016. Its readback incorrectly states 2,000 ft. The controller must correct the discrepancy; the pilot must understand and read back the correction. Not hearing a correction does not resolve an existing doubt. If unable to comply with a clearance, inform ATC and request a suitable alternative rather than silently accepting.

### Correct without losing unchanged items
Return to AER321: heading 250, 4,000 ft, 170 kt. Then “heading 260, correction, heading 270”. Corrected heading is 270; this correction alone does not change level or speed. Reading back 260 retains a version explicitly corrected. An ATC correction must be understood and read back; request repetition if its value is missing.

**Work before seeing answers:** record the three parameters, cross out only amended ones and read the resulting state. Then analyse MCQ exchanges with new callsigns and numbers. Distinguish the cleared state from actual aircraft state: the first describes instructions, the second needs monitoring and execution.

### Hearing disagreement does not supply the missing value
In a readback correction, “NEGATIVE, I SAY AGAIN” introduces the correct version that follows; “SAY AGAIN” requests repetition. If the correct version is blocked, the discrepancy is known but its resolution is not. Record the last confirmed instruction separately from the amendment awaiting clarification; request the missing part without presenting the rejected value as confirmed. Keeping this record does not replace aircraft control or responding to an actual emergency.

## Distinguish authorisations

Taxi clearance to a holding point is not clearance to cross the runway. Approach clearance is not landing clearance. Prepare a frequency change, verify the assigned channel and establish the required contact. If contact fails, apply the relevant communication and failure procedures; do not invent a new clearance. The pilot remains responsible for safe conduct of the flight.

### Identify a limit, condition and inability
“Taxi holding point runway 18” does not clear a crossing; “line up and wait” does not clear take-off. Where conditional clearance is used under applicable rules, the condition is part of its meaning: identify the relevant traffic and retain the condition in readback. An unclear condition must not become unconditional permission.

**Constraint case:** an assigned speed is below the applicable minimum for the stated configuration. Report UNABLE, the reason and a proposed achievable value rather than accepting and silently using another speed. If a channel change fails, seek contact under the prescribed procedures while keeping communication separate from clearance. Workload does not turn an assumption into confirmed information.

### A request remains a request
An operations message or customer preference may prompt a route request; it does not amend an ATC clearance. Likewise, a proposed achievable speed still needs to be resolved with ATC: transmitting it does not make it assigned. Separating what is desired, feasible and cleared prevents schedule pressure from becoming assumed permission. Safety constraints and applicable procedures still need checking.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 090 has 34 questions in 60 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888)
- [Reference 4](https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf)
- [Reference 5](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9832)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 45, '["IR", "mcq-four-options"]', '["L’élève peut reconstruire les instructions applicables à son avion, comparer clairance, collationnement et exécution, puis formuler une clarification ou une impossibilité en conservant les limites de l’autorisation."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00594c19-0000-4000-8000-000000594c19', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Identifier le destinataire', 3, 3, 'AER684 a quitté le cap 195 pour le cap 205 sur instruction ATC. Le message suivant, clairement reçu, est « AER648, cap 225 ». Quel cap reste assigné à AER684 ?', 'AER684 changed from heading 195 to 205 on ATC instruction. The next clearly received message is “AER648, heading 225”. Which heading remains assigned to AER684?', '["205, dernière instruction adressée à AER684", "225, dernière valeur entendue sur la fréquence", "225, après collationnement sous l’indicatif AER684", "195, retour à l’instruction précédant le cap 205"]', '["205, latest instruction addressed to AER684", "225, latest value heard on the frequency", "225, after reading back with callsign AER684", "195, reverting to the instruction preceding 205"]', '205, dernière instruction adressée à AER684', '205 reste assigné : AER648 est un autre destinataire. Choisir 225 parce qu’il est récent confond fréquence et destinataire ; le collationner sous son propre indicatif ne transfère pas l’instruction. Revenir à 195 réactive une instruction déjà remplacée. Aucun nouveau cap pour AER684 ne figure dans ce message.

![IR_090_001](/illustrations/ir-090-001.svg)', '205 remains assigned: AER648 is another addressee. Choosing 225 because it is recent confuses frequency with addressee; reading it back under your own callsign does not transfer the instruction. Reverting to 195 revives a superseded instruction. This message contains no new heading for AER684.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00594c1a-0000-4000-8000-000000594c1a', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Identifier le destinataire', 3, 3, 'AER684 reçoit « cap 200, descendez [masqué], QNH 1006 ». Le briefing prévoyait 6 500 ft ; le trafic précédent a reçu 4 500 ft. Quel message restitue les éléments connus sans inventer le niveau ?', 'AER684 receives “heading 200, descend [blocked], QNH 1006”. The briefing expected 6,500 ft; preceding traffic received 4,500 ft. Which message preserves known items without inventing the level?', '["Cap 200, descendons 6 500 ft, QNH 1006, AER684", "Cap 200, descendons 4 500 ft, QNH 1006, AER684", "Cap 200, descente commencée, répétez le niveau, QNH 1006, AER684", "Cap 200, QNH 1006, répétez le niveau de descente, AER684"]', '["Heading 200, descending 6,500 ft, QNH 1006, AER684", "Heading 200, descending 4,500 ft, QNH 1006, AER684", "Heading 200, descent started, say again level, QNH 1006, AER684", "Heading 200, QNH 1006, say again descent level, AER684"]', 'Cap 200, QNH 1006, répétez le niveau de descente, AER684', 'Demander le niveau manquant permet de compléter le collationnement sans substituer une attente à une donnée. 6 500 ft vient du briefing, non de la clairance ; 4 500 ft appartient à un autre avion. Commencer une descente avec une limite inconnue ne résout pas cette absence. Le dossier ne permet pas de déterminer le niveau voulu.

![IR_090_001](/illustrations/ir-090-001.svg)', 'Requesting the missing level allows readback to be completed without substituting an expectation for a received value. 6,500 ft comes from the briefing, not clearance; 4,500 ft belongs to another aircraft. Starting descent with an unknown limit does not resolve the omission. The intended level cannot be determined from this dossier.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00594c1b-0000-4000-8000-000000594c1b', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Identifier le destinataire', 3, 3, 'AER684, autorisé au FL080, demande FL100. L’ATC répond STANDBY. AER648 est ensuite autorisé au FL120. Quelle trace représente correctement la situation d’AER684 ?', 'AER684, cleared at FL080, requests FL100. ATC replies STANDBY. AER648 is subsequently cleared to FL120. Which record correctly represents AER684’s situation?', '["FL120 autorisé ; FL100 remplacé par la séquence ATC", "FL080 autorisé ; demande de FL100 considérée refusée", "FL080 autorisé ; FL100 demandé, réponse en attente", "FL100 autorisé ; FL080 devient le niveau précédent"]', '["FL120 cleared; FL100 replaced by the ATC sequence", "FL080 cleared; FL100 request recorded as denied", "FL080 cleared; FL100 requested, response pending", "FL100 cleared; FL080 becomes the previous level"]', 'FL080 autorisé ; FL100 demandé, réponse en attente', 'STANDBY laisse la demande en attente : FL080 reste l’instruction applicable. Inscrire FL100 comme autorisé confond demande et accord ; inscrire FL120 attribue la clairance d’AER648 au mauvais avion. Enregistrer un refus confond attente et réponse négative. Aucun délai automatique d’acceptation n’est établi.

![IR_090_001](/illustrations/ir-090-001.svg)', 'STANDBY leaves the request pending: FL080 remains the applicable instruction. Recording FL100 as cleared confuses request with approval; recording FL120 assigns AER648’s clearance to the wrong aircraft. Recording denial confuses waiting with a negative response. No automatic acceptance delay is established.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00594fdd-0000-4000-8000-000000594fdd', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Instruction : cap 230, maintenez 5 000 ft, QNH 1008, AER452. Quel collationnement est complet et fidèle ?', 'Instruction: heading 230, maintain 5,000 ft, QNH 1008, AER452. Which readback is complete and accurate?', '["Cap 230, QNH 1008, AER452", "Cap 230, maintenons 5 000 ft, QNH 1008, AER452", "Cap 230, maintenons 5 000 ft, AER452", "Cap 230, maintenons 5 000 ft, QNH 1018, AER452"]', '["Heading 230, QNH 1008, AER452", "Heading 230, maintaining 5,000 ft, QNH 1008, AER452", "Heading 230, maintaining 5,000 ft, AER452", "Heading 230, maintaining 5,000 ft, QNH 1018, AER452"]', 'Cap 230, maintenons 5 000 ft, QNH 1008, AER452', 'Comparer présence et valeur de chaque élément. Deux réponses omettent calage ou niveau ; une autre remplace 1008 par 1018. La bonne identification seule ne rend pas ces réponses complètes.

![IR_090_001](/illustrations/ir-090-001.svg)', 'Check both presence and value of every item. Two replies omit setting or level; another substitutes 1018 for 1008. Correct identification alone does not make them complete.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00594fde-0000-4000-8000-000000594fde', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Code assigné 4621. Le pilote sélectionne 4621 mais annonce 4612. Quel écart reste à traiter ?', 'Assigned squawk 4621. The pilot selects 4621 but reads back 4612. What discrepancy remains?', '["Le code collationné doit être corrigé à 4621", "Aucun puisque le code sélectionné est correct", "Changer la sélection à 4612 pour l''accorder au message", "Attendre le prochain contact pour répéter le code 4621"]', '["The read-back code must be corrected to 4621", "None because the selected code is correct", "Select 4612 to match the reply", "Wait until the next contact to repeat squawk 4621"]', 'Le code collationné doit être corrigé à 4621', 'Le réglage 4621 respecte l’instruction, mais l’ATC a entendu 4612 : corriger le collationnement maintenant. « Aucun écart » confond exécution et communication ; sélectionner 4612 alignerait l’action sur une erreur verbale ; attendre le prochain contact laisse la boucle actuelle ouverte. Rien dans ce dossier n’établit une panne du transpondeur.

![IR_090_001](/illustrations/ir-090-001.svg)', 'Selection 4621 matches the instruction, but ATC heard 4612: correct the readback now. “No discrepancy” confuses execution with communication; selecting 4612 would align the action with a verbal error; waiting for the next contact leaves the current loop open. This dossier does not establish transponder failure.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00594fdf-0000-4000-8000-000000594fdf', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'L’ATC assigne le canal 128.305 ; le pilote collationne 128.350 et l’a présélectionné. Le transfert n’a pas encore eu lieu. Quelle suite ferme les deux écarts ?', 'ATC assigns channel 128.305; the pilot reads back 128.350 and has preselected it. Transfer has not occurred yet. Which sequence closes both discrepancies?', '["Corriger la sélection à 128.305, puis transférer sans corriger la réponse", "Répéter 128.350 pour confirmer la présélection, puis établir le contact", "Collationner 128.305, puis transférer sur le canal déjà présélectionné", "Corriger le collationnement et la sélection à 128.305, puis établir le contact"]', '["Correct selection to 128.305, then transfer without correcting the reply", "Repeat 128.350 to confirm preselection, then establish contact", "Read back 128.305, then transfer on the already preselected channel", "Correct readback and selection to 128.305, then establish contact"]', 'Corriger le collationnement et la sélection à 128.305, puis établir le contact', 'L’instruction fournit la référence : 128.305. Corriger seulement le réglage laisse l’ATC avec un collationnement erroné ; répéter 128.350 prend la présélection pour autorité ; corriger seulement la parole laisse un mauvais canal prêt à être activé. Après cohérence des deux traces, établir le contact requis. Le choix correct ne prouve pas encore que la liaison fonctionne.

![IR_090_001](/illustrations/ir-090-001.svg)', 'The instruction supplies the reference: 128.305. Correcting selection alone leaves ATC with an incorrect readback; repeating 128.350 treats preselection as authority; correcting speech alone leaves the wrong channel ready for activation. Once both records agree, establish the required contact. Correct selection does not yet prove that communication works.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00594fe0-0000-4000-8000-000000594fe0', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Au roulage, l’ATC dit « AER684, via B, maintenez avant piste 27 ». Le pilote répond « via B, traversons 27, AER684 ». Il est encore avant le point d’attente ; aucun autre message ATC. Quelle suite rétablit le sens de l’instruction ?', 'While taxiing, ATC says “AER684, via B, hold short runway 27”. The pilot replies “via B, crossing 27, AER684”. The aircraft is still before the holding point; no further ATC message. Which sequence restores the instruction’s meaning?', '["Annoncer « alignons 27 » ; attendre sur la piste avant tout décollage", "Répéter « via B, traversons 27 » ; entrer si aucune correction ne vient", "Corriger « via B, maintenons avant 27 » ; respecter le point d’attente", "Confirmer « piste 27 » ; poursuivre la traversée déjà collationnée"]', '["Report “lining up 27”; wait on the runway before taking off", "Repeat “via B, crossing 27”; enter if no correction is heard", "Correct to “via B, holding short 27”; respect the holding point", "Confirm “runway 27”; continue the crossing already read back"]', 'Corriger « via B, maintenons avant 27 » ; respecter le point d’attente', 'L’erreur porte sur l’action autorisée : maintien avant piste remplacé par traversée. Répéter seulement le numéro ne répare pas le verbe ; l’alignement est une autre entrée non autorisée ; le silence après une réponse erronée ne crée pas une permission. Corriger et respecter le point d’attente ferme la boucle sans empiéter sur la piste. Une éventuelle traversée exigerait une autorisation appropriée.

![IR_090_001](/illustrations/ir-090-001.svg)', 'The error concerns the authorised action: hold short was replaced with crossing. Repeating the number alone does not repair the verb; line-up is another unauthorised entry; silence after an incorrect reply does not create permission. Correcting and respecting the holding point closes the loop without entering the runway. A later crossing would require appropriate clearance.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('005953a2-0000-4000-8000-0000005953a2', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'État initial AER684 : cap 095, 5 500 ft, 165 kt. L’ATC lui dit de monter à 6 500 ft, puis donne cap 145 et 155 kt à AER648. AER684 demande direct LUMET ; réponse STANDBY. L’ATC lui assigne ensuite cap 105. Quel état retenir ? LUMET est un point fictif ; aucun autre changement.', 'Initial AER684 state: heading 095, 5,500 ft, 165 kt. ATC instructs it to climb to 6,500 ft, then assigns heading 145 and 155 kt to AER648. AER684 requests direct LUMET; reply STANDBY. ATC then assigns it heading 105. Which state applies? LUMET is fictional; no other amendments.', '["Direct LUMET / 6 500 ft / 165 kt ; cap 105 écarté", "Cap 105 / 6 500 ft / 165 kt ; direct en attente", "Cap 105 / 5 500 ft / 165 kt ; direct en attente", "Cap 105 / 6 500 ft / 155 kt ; direct en attente"]', '["Direct LUMET / 6,500 ft / 165 kt; heading 105 discarded", "Heading 105 / 6,500 ft / 165 kt; direct request pending", "Heading 105 / 5,500 ft / 165 kt; direct request pending", "Heading 105 / 6,500 ft / 155 kt; direct request pending"]', 'Cap 105 / 6 500 ft / 165 kt ; direct en attente', 'Suivre chaque destinataire et chaque paramètre : AER684 reçoit 6 500 ft puis cap 105 ; sa vitesse 165 n’est pas modifiée. 5 500 omet la montée ; 155 importe la vitesse d’AER648 ; direct LUMET transforme une demande en clairance malgré STANDBY. Le tableau décrit les instructions, pas l’altitude déjà atteinte ni la trajectoire réelle.

![IR_090_001](/illustrations/ir-090-001.svg)', 'Track addressee and parameter: AER684 receives 6,500 ft and then heading 105; its speed 165 is unchanged. 5,500 misses the climb; 155 imports AER648’s speed; direct LUMET turns a request into clearance despite STANDBY. This record describes instructions, not the altitude already reached or actual flight path.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('005953a3-0000-4000-8000-0000005953a3', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'Dossier : l’ATC assigne cap 165, QNH 1020 et canal 134.080. Le pilote collationne « QNH 1020, 134.080, AER684 ». Les sélecteurs affichent cap 165, QNH 1020 et canal présélectionné 134.800. Quels écarts restent à fermer avant transfert ?', 'Dossier: ATC assigns heading 165, QNH 1020 and channel 134.080. The pilot reads back “QNH 1020, 134.080, AER684”. Selectors show heading 165, QNH 1020 and preselected channel 134.800. Which discrepancies remain before transfer?', '["Cap omis dans la réponse ; canal incorrect au sélecteur", "Cap omis dans la réponse ; canal incorrect dans la réponse", "Cap correctement collationné ; canal incorrect au sélecteur", "Cap omis dans la réponse ; canal validé par la réponse"]', '["Heading omitted from reply; incorrect channel selection", "Heading omitted from reply; incorrect channel in reply", "Heading correctly read back; incorrect channel selection", "Heading omitted from reply; channel validated by reply"]', 'Cap omis dans la réponse ; canal incorrect au sélecteur', 'Comparer séparément instruction/réponse et instruction/réglage. Le cap 165 est réglé mais absent de la réponse ; le canal est correctement répété, mais 134.800 remplace 134.080 au sélecteur. Dire « canal incorrect dans la réponse » localise mal l’erreur ; dire « cap collationné » confond sélecteur et parole ; valider le canal par la seule réponse ignore le réglage. Le QNH ne présente aucun écart documenté.

![IR_090_001](/illustrations/ir-090-001.svg)', 'Compare instruction/reply separately from instruction/selection. Heading 165 is selected but missing from the reply; the channel was correctly repeated, but 134.800 replaces 134.080 on the selector. “Incorrect channel in reply” mislocates the error; “heading read back” confuses selection with speech; validating the channel from the reply alone ignores selection. No QNH discrepancy is documented.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('005953a4-0000-4000-8000-0000005953a4', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'Mise en situation de transport à la demande : un client insiste pour arriver plus tôt. Dans la configuration imposée pour cet exercice, la vitesse minimale est 142 kt ; l’ATC demande 135 kt pour séquencement. 145 kt est réalisable, sans changement de configuration possible maintenant. Quel message distingue contrainte et proposition ?', 'On-demand transport scenario: a customer presses for an earlier arrival. In the configuration fixed for this exercise, minimum speed is 142 kt; ATC requests 135 kt for sequencing. 145 kt is achievable, with no configuration change available now. Which message distinguishes constraint from proposal?', '["Maintenons 145, minimum 142 ; 145 accepté, AER684", "Réduisons 135, minimum 142 ; demanderons 145 ensuite, AER684", "ROGER 135, minimum 142 ; attendons vos instructions, AER684", "UNABLE 135, minimum 142 ; demandons 145 kt, AER684"]', '["Maintaining 145, minimum 142; 145 accepted, AER684", "Reducing 135, minimum 142; will request 145 later, AER684", "ROGER 135, minimum 142; awaiting instructions, AER684", "UNABLE 135, minimum 142; request 145 kt, AER684"]', 'UNABLE 135, minimum 142 ; demandons 145 kt, AER684', '135 est inférieur au minimum fourni : annoncer UNABLE, donner la contrainte et proposer 145 permet à l’ATC de chercher une autre solution. « 145 accepté » transforme une proposition en accord ; « réduisons 135 » annonce une action incompatible avec la limite ; ROGER accuse réception sans exprimer clairement l’impossibilité ni résoudre l’instruction. 145 est faisable dans le dossier, pas encore assigné. Ni l’horaire ni cette proposition ne prouvent la compatibilité avec le trafic ; aucune urgence n’est décrite.

![IR_090_001](/illustrations/ir-090-001.svg)', '135 is below the supplied minimum: stating UNABLE, giving the constraint and proposing 145 lets ATC seek another solution. “145 accepted” turns a proposal into agreement; “reducing 135” announces action incompatible with the limit; ROGER acknowledges receipt without clearly stating inability or resolving the instruction. 145 is feasible in this dossier, not yet assigned. Neither the schedule nor this proposal establishes traffic compatibility; no emergency is described.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0ad12014-0000-4000-8000-00000ad12014', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'Après votre collationnement « descendons 4 500 ft », l’ATC répond « négatif, je répète, descendez [masqué] ». La fiche prévoyait 6 500 ft. Quelle conclusion et quelle demande sont justifiées par le message reçu ?', 'After your readback “descending 4,500 ft”, ATC replies “negative, I say again, descend [blocked]”. The briefing expected 6,500 ft. Which conclusion and request are supported by the received message?', '["6 500 ft confirmé par le briefing ; collationner cette valeur", "Descente annulée par « négatif » ; annoncer la fin de descente", "Écart confirmé, niveau corrigé inconnu ; demander sa répétition", "4 500 ft confirmé faute de remplacement ; annoncer la poursuite"]', '["6,500 ft confirmed by the briefing; read back that value", "Descent cancelled by “negative”; report stopping descent", "Discrepancy confirmed, corrected level unknown; request repetition", "4,500 ft confirmed without replacement; report continuing"]', 'Écart confirmé, niveau corrigé inconnu ; demander sa répétition', 'Le contrôleur corrige le collationnement et annonce une descente, mais le niveau est masqué. Le rejet invalide 4 500 comme valeur confirmée par cet échange ; le briefing ne fournit pas la correction ; « négatif » n’annule pas à lui seul toute descente alors que « descendez » est reçu. Demander le niveau manquant. Ce fragment ne permet ni de chiffrer le niveau corrigé ni de connaître la position verticale réelle.

![IR_090_001](/illustrations/ir-090-001.svg)', 'The controller corrects the readback and states descent, but the level is blocked. Rejection prevents treating 4,500 as confirmed by this exchange; the briefing does not supply the correction; “negative” alone does not cancel all descent when “descend” was received. Request the missing level. This fragment establishes neither the corrected level nor the aircraft’s actual vertical position.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0ad19474-0000-4000-8000-00000ad19474', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Distinguer les autorisations', 3, 3, 'Au point d''attente, autorisation « alignez-vous piste 32 et attendez ». Quelle limite doit rester dans la réponse ?', 'At the holding point, clearance “line up runway 32 and wait”. Which limit must remain in the reply?', '["Traverser 32 vers la voie opposée", "Attendre après alignement ; pas de décollage autorisé", "Maintenir avant la piste malgré l''alignement demandé", "Décoller après le précédent trafic sans autre instruction"]', '["Cross 32 to the opposite taxiway", "Wait after line-up; no take-off clearance", "Hold short despite the line-up instruction", "Take off after preceding traffic without further instruction"]', 'Attendre après alignement ; pas de décollage autorisé', 'Alignement, traversée et décollage sont des actions distinctes. « Attendez » limite l’autorisation à l’alignement suivi d’une attente : la traversée substitue une autre action, le maintien avant piste réduit à tort la portée comprise, et le passage du précédent trafic n’ajoute pas une autorisation de décoller. Cette lecture du message ne dispense pas de vérifier que l’action peut être exécutée en sécurité.

![IR_090_001](/illustrations/ir-090-001.svg)', 'Line-up, crossing and take-off are distinct actions. “Wait” limits clearance to lining up and waiting: crossing substitutes another action, holding short incorrectly narrows the understood scope, and preceding traffic passing does not add take-off clearance. Understanding the message does not remove the need to check that the action can be executed safely.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0ad19475-0000-4000-8000-00000ad19475', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Distinguer les autorisations', 3, 3, 'Clairance d''approche reçue ; plus tard « continuez l''approche ». Aucune autorisation d''atterrir. Quel état inscrire ?', 'Approach clearance received; later “continue approach”. No landing clearance. Which state applies?', '["Approche autorisée, atterrissage encore non autorisé", "Atterrissage autorisé par la deuxième transmission", "Approche annulée en l''absence de clairance d''atterrir", "Atterrissage autorisé si la piste est visuellement libre"]', '["Approach cleared, landing not yet cleared", "Landing cleared by the second transmission", "Approach cancelled without landing clearance", "Landing cleared if runway visually clear"]', 'Approche autorisée, atterrissage encore non autorisé', 'La clairance d’approche reste valable ; « continuez » n’accorde pas l’atterrissage distinct. Lui attribuer cette portée ajoute une autorisation absente ; annuler l’approche confond deux autorisations ; voir une piste libre ne remplace pas la clairance d’atterrir. La hauteur, la stabilisation et le trafic ne sont pas fournis : ce dossier ne tranche pas une décision réelle de poursuite ou de remise de gaz.

![IR_090_001](/illustrations/ir-090-001.svg)', 'Approach clearance remains valid; “continue” does not grant separate landing clearance. Giving it that scope adds missing authorisation; cancelling the approach confuses two clearances; seeing an empty runway does not replace landing clearance. Height, stabilisation and traffic are not provided: this dossier cannot settle an actual continue-or-go-around decision.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0ad0abb8-0000-4000-8000-00000ad0abb8', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Clairance conditionnelle correctement émise à AER684 : derrière le bimoteur en courte finale, alignez-vous piste 24 derrière. Ce trafic est identifié sans ambiguïté par le pilote et le contrôleur et sera le premier à passer devant l’avion. Quel collationnement conserve action et condition ?', 'A conditional clearance is properly issued to AER684: behind the twin on short final, line up runway 24 behind. Pilot and controller unambiguously identify that traffic, which will be the first to pass in front of the aircraft. Which readback preserves action and condition?', '["Alignons piste 24, bimoteur en finale en vue, AER684", "Derrière le bimoteur en finale, traversons 24 derrière, AER684", "Derrière le bimoteur en finale, décollons 24 derrière, AER684", "Derrière le bimoteur en finale, alignons 24 derrière, AER684"]', '["Lining up runway 24, twin on final in sight, AER684", "Behind the twin on final, crossing 24 behind, AER684", "Behind the twin on final, taking off 24 behind, AER684", "Behind the twin on final, lining up 24 behind, AER684"]', 'Derrière le bimoteur en finale, alignons 24 derrière, AER684', 'La bonne réponse conserve le trafic conditionnant, l’alignement et « derrière ». Signaler le trafic en vue sans conserver la condition ne dit pas que l’alignement attendra son passage ; traversée et décollage substituent chacun une autre action. La condition porte sur le trafic précisément identifié : voir un autre avion ne la remplit pas. Ce collationnement n’autorise pas un départ après alignement.

![IR_090_001](/illustrations/ir-090-001.svg)', 'The correct reply retains the conditioning traffic, line-up and “behind”. Reporting traffic in sight without retaining the condition does not state that line-up will await its passage; crossing and take-off each substitute another action. The condition concerns the specifically identified traffic: seeing a different aircraft does not satisfy it. This readback does not clear departure after line-up.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0ad19477-0000-4000-8000-00000ad19477', '2dfcfb72-0000-4000-8000-00002dfcfb72', 'IR', 'communications', 'communications', 'Distinguer les autorisations', 3, 3, 'Lire le journal radio en annexe : messages pédagogiques abrégés, aucun autre amendement. À 10:45, quelle synthèse distingue les paramètres encore confirmés et la correction à obtenir pour AER736 ? Il s’agit de reconstruire l’instruction, pas de choisir une manœuvre à partir de la seule annexe.

![IR_090_001 — journal radio](/illustrations/ir-090-001-radio-log.svg)', 'Read the attached radio log: abbreviated training messages, no other amendments. At 10:45, which summary distinguishes still-confirmed parameters from the correction required for AER736? Reconstruct the instruction; do not select a manoeuvre from the annex alone.

![IR_090_001 — radio log](/illustrations/en/ir-090-001-radio-log.svg)', '["Nouveau cap inconnu / 7 500 ft / 175 kt ; redemander le cap", "Nouveau cap inconnu / 8 500 ft / 185 kt ; redemander le cap", "Nouveau cap inconnu / 7 500 ft / 185 kt ; redemander le cap", "Nouveau cap 095 / 7 500 ft / 185 kt ; confirmer le collationnement"]', '["New heading unknown / 7,500 ft / 175 kt; request heading again", "New heading unknown / 8,500 ft / 185 kt; request heading again", "New heading unknown / 7,500 ft / 185 kt; request heading again", "New heading 095 / 7,500 ft / 185 kt; confirm the readback"]', 'Nouveau cap inconnu / 7 500 ft / 185 kt ; redemander le cap', '10:42 remplace l’altitude initiale par 7 500 ft et donne cap 075. La vitesse 175 à 10:43 concerne AER763 : AER736 garde 185. À 10:44 le nouveau cap est masqué ; le collationnement 095 est rejeté à 10:45 et la correction reste masquée. Donc nouvelle valeur inconnue, à redemander, sans effacer les paramètres confirmés. 095 transforme une réponse rejetée en instruction ; 175 mélange les indicatifs ; 8 500 oublie la modification d’altitude. Le dernier cap entièrement reçu est 075, mais il ne fournit pas la valeur du nouvel amendement. L’annexe ne montre ni cap réel ni altitude atteinte.

![IR_090_001](/illustrations/ir-090-001.svg)', '10:42 replaces the initial altitude with 7,500 ft and assigns heading 075. Speed 175 at 10:43 addresses AER763: AER736 retains 185. At 10:44 the new heading is blocked; readback 095 is rejected at 10:45 and the correction remains blocked. The new value is therefore unknown and must be requested without erasing confirmed parameters. 095 turns a rejected reply into an instruction; 175 mixes callsigns; 8,500 misses the altitude amendment. The last fully received heading is 075, but it does not supply the new amendment’s value. The annex shows neither actual heading nor achieved altitude.

![IR_090_001](/illustrations/en/ir-090-001.svg)', '["IR", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Préparer et actualiser un bilan IFR', 'Prepare and update an IFR flight log', '**Objectif :** L''élève peut reconstruire un bilan IFR au même instant de référence, prévoir l''arrivée avec des données nouvelles et justifier une option sans masquer une allocation ou une incertitude.

## Construire le journal de navigation

![IR_033_001](/illustrations/ir-033-001.svg)

### Choisir la bonne référence avant de calculer
Un journal IFR rassemble route utilisable, distances, niveaux, vent, vitesses sol, durées et carburant. Au stade de la préparation, une route prévue ne constitue pas encore une clairance. En vol, distinguer ce qui est prévu, autorisé et réellement effectué. Noter l''instant auquel se rapportent distance et carburant restant ; additionner une phase déjà effectuée à un trajet restant la compterait deux fois.

La vitesse sol relie déplacement sur la carte et durée : temps en heures = distance en NM / GS en kt. La TAS décrit le déplacement dans l''air ; le vent transforme ce mouvement en déplacement au sol. Pour un vent axial, soustraire le vent de face ; avec vent de travers, utiliser le triangle des vitesses. Une GS observée vaut distance réellement parcourue / durée ; elle ne démontre pas que le vent restera identique sur le segment suivant.

### Exemple guidé : un segment, hypothèses explicites
Segment fictif de 91,2 NM à GS constante 144 kt, débit constant 39 L/h, sans autre phase incluse. Durée = 91,2/144 h = 0,6333… h, soit 38 min. Consommation = (91,2/144) × 39 = 24,7 L. Vérification indépendante : 24,7/39 × 144 redonne 91,2 NM. La distance est au sol et le débit correspond au régime donné. Ne pas écrire les minutes comme des centièmes d''heure.

Pour plusieurs segments, calculer chaque durée et chaque consommation avant addition. Une moyenne simple des vitesses n''est généralement pas la vitesse moyenne du trajet. Pour une heure limite, calculer d''abord la durée disponible, puis comparer au temps requis ; conserver la précision avant l''arrondi demandé.

## Séparer les allocations de carburant

### Séparer une quantité mesurée d''un engagement du plan
Le carburant total comprend l''inutilisable. Le carburant utilisable l''exclut déjà : ne pas retrancher l''inutilisable une seconde fois. Une allocation décrit un besoin ou une quantité à conserver ; elle n''est pas un réservoir supplémentaire. La marge sur un plan n''est pas le carburant prévu à l''arrivée.

Établir une ligne par phase et vérifier les inclusions : roulage, montée, croisière, descente, approche, autres allocations et quantité protégée. Un total trajet peut déjà contenir montée et descente. Ajouter de nouveau leurs fiches crée un double comptage ; ajouter une marge volontaire distincte doit être annoncé comme tel. Les besoins réels dépendent du régime d''exploitation, de l''avion et des conditions : aucune quantité de ce chapitre ne fixe une réserve réglementaire universelle.

### Les cinq allocations du dossier
Le dossier pédagogique emploie cinq lignes, dont il faut connaître les limites :
- **Roulage :** consommation avant décollage, selon les inclusions données.
- **Trajet :** consommation du décollage à l’atterrissage à destination ; montée, croisière, descente et approche sont comprises seulement comme le précise la fiche. Une approche indiquée séparément doit être ajoutée une seule fois.
- **Aléa :** allocation pour les écarts de consommation envisagés dans le plan ; elle ne remplace pas la réserve finale.
- **Dégagement :** besoin de rejoindre le dégagement depuis la destination, en tenant compte de l’approche interrompue puis du trajet, de l’approche et de l’atterrissage selon le scénario fourni.
- **Réserve finale :** quantité planifiée à protéger à l’atterrissage de référence, destination ou dégagement selon le plan ; ce n’est pas une marge disponible pour prolonger volontairement le vol normal.
Ces cinq postes structurent l’exercice, pas une liste exhaustive des exigences de toute exploitation. Les quantités sont fournies, sans leur attribuer un minimum réglementaire en litres. Vérifier les postes complémentaires, les inclusions et le régime applicable pour un vol réel. Pour le cadre Part-NCO, NCO.OP.125(b) et AMC3 NCO.OP.125(b) distinguent la réserve finale des aléas utilisables en exploitation normale.

### Options légitimes et protection de la réserve
Recalculer depuis la position actuelle, choisir un autre terrain approprié ou obtenir une route plus courte peut être légitime après vérification des contraintes. Conserver volontairement un projet qui prévoit d’entamer la réserve finale n’est pas une option admissible de planification normale. Une urgence réelle exige les actions et communications applicables ; elle ne se traite pas en déclarant fictivement cette réserve « disponible ». Une quantité de dégagement ne devient pas libre par simple changement d’étiquette : il faut replanifier et satisfaire les exigences du nouveau projet.

### Deux lectures du même bilan
En préparation : excédent = utilisable au départ − somme des allocations du plan. En vol : arrivée prévue = utilisable restant − consommations futures jusqu''à cette arrivée. Comparer ensuite cette arrivée aux quantités qui doivent encore être protégées. Écrire ce qui est déjà inclus évite de soustraire une réserve deux fois ou de la transformer silencieusement en carburant d''attente.

Pour trouver une durée supplémentaire maximale sous les seules hypothèses de l''exercice : retrancher d''abord trajet futur et quantité protégée du restant, puis diviser le solde par le débit d''attente. Un solde négatif n''autorise aucune attente ; un solde positif ne garantit ni autorisation ATC ni terrain approprié.

## Réviser les estimées en vol

### Actualiser sans retirer deux fois le passé
Comparer prévu et constaté au même point. Consommé déduit = utilisable au départ − utilisable restant constaté. Surconsommation = consommé déduit − consommé prévu ; son pourcentage, lorsqu''il est demandé par rapport au prévu, utilise le prévu au dénominateur. Une différence arithmétique ne diagnostique pas une fuite : vérifier les données et traiter toute anomalie selon les procédures de l''avion.

Si le carburant restant est déjà constaté, une surconsommation passée est déjà reflétée dans ce nombre. Prévoir l''arrivée en retranchant les besoins futurs, pas en retirant encore l''écart passé. En revanche, cet écart peut conduire à réviser un débit futur si les conditions qui l''expliquent vont persister. Une moyenne passée ne prouve pas ce débit futur après changement de puissance ou de niveau.

### Conserver l''incertitude
Si la donnée utilisable est un intervalle, propager ses deux bornes dans le calcul. Pour garantir un critère dans les hypothèses fournies, utiliser la borne défavorable ; la moyenne de deux indications n''est pas automatiquement une mesure plus exacte. Si débit ou durée sont également incertains, le besoin futur doit être encadré lui aussi. Une marge calculée avec valeurs fixes n''exprime pas une précision de jauge.

L''actualisation porte aussi sur l''heure : une nouvelle GS change la durée, le carburant et éventuellement la disponibilité à l''arrivée. Ne pas valider ces trois aspects à des instants différents.

## Vérifier la faisabilité du projet

### Décider sur plusieurs contraintes
Construire une ligne par option : route autorisée et utilisable, durée, consommation jusqu''à l''arrivée, carburant d''arrivée, protection, météo, procédure, équipement, piste et performances. Éliminer une incompatibilité explicite avant de classer les durées. Un raccourci affiché par le navigateur peut être calculable sans être autorisé. Une arrivée riche en carburant ne rend pas une piste disponible.

Une fermeture annoncée impose de comparer une heure d''arrivée avec la limite donnée, en précisant si celle-ci est incluse. Si un besoin d''approche est une quantité séparée, préciser également si son temps est inclus dans la durée : quantité et temps sont deux informations distinctes.

Une inconnue doit rester une inconnue. Si l''aptitude du terrain n''est pas établie, rechercher météo, disponibilité et performances pertinentes au lieu de déduire l''aptitude de la proximité. Une option peut satisfaire le critère carburant sans être une décision opérationnelle complète. Les protections fictives de ce chapitre ne définissent pas les seuils des messages MINIMUM FUEL ou MAYDAY FUEL.

**À restituer sans le cours :** nommer l''instant et les inclusions, reconstruire une prévision, expliquer une erreur de double comptage et citer la donnée manquante qui empêcherait de conclure. Les annexes de questions sont des dossiers différents de l''exemple guidé.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 033 comporte 27 questions en 75 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [EASA — NCO.OP.125(b), AMC3 : protection de la réserve finale (révision mars 2026)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can reconstruct an IFR balance at a common reference instant, forecast arrival using new data and justify an option without hiding an allocation or uncertainty.

## Build the navigation log

![IR_033_001](/illustrations/en/ir-033-001.svg)

### Choose the reference before calculating
An IFR log combines usable route, distances, levels, wind, groundspeeds, times and fuel. During planning, a proposed route is not yet a clearance. In flight, distinguish planned, cleared and actually flown. Record the instant to which distance and remaining fuel refer; adding a completed phase to the remaining journey counts it twice.

Groundspeed links map displacement and time: hours = distance in NM / GS in kt. TAS describes motion through the air; wind transforms this into motion over the ground. For axial wind, subtract headwind; for crosswind, use the velocity triangle. Observed GS is actual distance covered / elapsed time; it does not prove wind will remain unchanged on the next segment.

### Worked example: one segment, explicit assumptions
A fictional 91.2 NM segment at constant GS 144 kt, constant flow 39 L/h, with no other phase included. Time = 91.2/144 h = 0.6333… h, or 38 min. Burn = (91.2/144) × 39 = 24.7 L. Independent check: 24.7/39 × 144 gives 91.2 NM again. Distance is over the ground and flow corresponds to the stated power setting. Do not write minutes as hundredths of an hour.

For several segments, calculate each time and burn before summing. A simple average of speeds is generally not the journey''s average speed. For a time limit, first calculate available time, then compare with required time; retain precision until the requested rounding.

## Separate fuel allocations

### Separate a measured quantity from a planning commitment
Total fuel includes unusable fuel. Usable fuel already excludes it: do not subtract unusable fuel again. An allocation describes a requirement or an amount to retain; it is not an extra tank. Surplus over a plan is not predicted arrival fuel.

Use one line per phase and check inclusions: taxi, climb, cruise, descent, approach, other allocations and protected quantity. A trip total may already include climb and descent. Adding their separate worksheets again double counts them; any deliberately added margin must be identified separately. Actual requirements depend on operating regime, aircraft and conditions: no quantity in this chapter defines a universal regulatory reserve.

### The five dossier allocations
The training dossier uses five lines, with defined boundaries:
- **Taxi:** consumption before take-off, with the stated inclusions.
- **Trip:** consumption from take-off to landing at destination; climb, cruise, descent and approach are included as specified by the worksheet. Add a separately stated approach only once.
- **Contingency:** an allowance for consumption deviations considered in the plan; it does not replace final reserve.
- **Alternate:** the requirement to reach the alternate from destination, accounting for a missed approach followed by the route, approach and landing as specified in the scenario.
- **Final reserve:** the planned quantity protected at the reference landing, at destination or alternate according to the plan; it is not spare fuel for deliberately extending normal flight.
These five items structure the exercise, rather than exhaust every operating requirement. Quantities are supplied without assigning a universal regulatory minimum in litres. Check additional items, inclusions and the applicable operating regime for an actual flight. In the Part-NCO framework, NCO.OP.125(b) and AMC3 NCO.OP.125(b) distinguish final reserve from contingency fuel available in normal operations.

### Legitimate options and reserve protection
Recalculating from current position, selecting another suitable aerodrome or obtaining a shorter route may be legitimate after checking constraints. Deliberately retaining a plan that predicts using final reserve is not an admissible normal planning option. An actual emergency requires applicable actions and communications; it cannot be resolved by relabelling the reserve as available. Alternate fuel does not become spare merely by renaming it: replan and meet the requirements of the revised operation.

### Two views of the same balance
Before departure: surplus = usable departure fuel minus all plan allocations. In flight: predicted arrival = usable remaining minus future consumption to that arrival. Then compare arrival fuel with quantities still to be protected. Stating inclusions avoids subtracting reserve twice or silently converting it into holding fuel.

To find maximum additional time under the exercise assumptions alone: first subtract future trip burn and protected quantity from remaining fuel, then divide the surplus by holding flow. A negative surplus permits no hold; a positive one guarantees neither ATC clearance nor aerodrome suitability.

## Revise estimates in flight

### Update without subtracting the past twice
Compare plan and observation at the same point. Inferred burn = usable departure fuel minus observed usable remaining. Excess burn = inferred burn minus planned burn; a percentage relative to plan uses planned burn as denominator. An arithmetic difference does not diagnose a leak: check inputs and treat anomalies under aircraft procedures.

When remaining fuel has already been observed, past excess burn is already reflected in that number. Predict arrival by subtracting future requirements, without subtracting the past discrepancy again. However, that discrepancy may justify revising future flow if its cause will persist. A historical average does not establish future flow after a power or level change.

### Retain uncertainty
If usable fuel is given as an interval, propagate both bounds. To guarantee an exercise criterion, use the adverse bound; averaging two indications does not automatically yield a more accurate measurement. If flow or time is also uncertain, future consumption must also be bounded. A margin calculated using fixed numbers does not state gauge accuracy.

Update time as well: new GS changes duration, fuel and possibly availability on arrival. Do not validate these three aspects at different reference instants.

## Check plan feasibility

### Decide against several constraints
Use one line per option: cleared and usable route, time, consumption to arrival, arrival fuel, protection, weather, procedure, equipment, runway and performance. Reject an explicit incompatibility before ranking times. A shortcut displayed by the navigator may be calculable without being cleared. Arriving with ample fuel does not make a runway available.

A stated closure requires comparing arrival time with the given limit, specifying whether that limit is inclusive. If approach fuel is a separate quantity, also establish whether approach time is included in the duration: fuel and time are separate inputs.

An unknown must remain unknown. If aerodrome suitability is not established, obtain relevant weather, availability and performance information instead of inferring suitability from proximity. An option can satisfy the fuel criterion without being a complete operational decision. Fictional protected quantities here do not define MINIMUM FUEL or MAYDAY FUEL message thresholds.

**Recall without the lesson:** identify the instant and inclusions, reconstruct a forecast, explain a double-counting error and state the missing information that would prevent a conclusion. Question annexes use different cases from the worked example.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 033 has 27 questions in 75 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 55, '["IR", "mcq-four-options"]', '["L''élève peut reconstruire un bilan IFR au même instant de référence, prévoir l''arrivée avec des données nouvelles et justifier une option sans masquer une allocation ou une incertitude."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67451c79-0000-4000-8000-000067451c79', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Construire le journal de navigation', 3, 3, 'Une fiche donne un carburant « restant utilisable » au point de contrôle. Que représente cette donnée avant les soustractions de planification ?', 'A worksheet gives “usable remaining fuel” at a checkpoint. What does this mean before planning subtractions?', '["Le contenu utilisable, protections encore comprises", "Le solde libre après toutes les protections", "Le contenu total, inutilisable encore compris", "La seule quantité nécessaire jusqu’au terrain"]', '["Usable contents, including fuel still protected", "Free surplus after all protected quantities", "Total contents, still including unusable fuel", "Only the fuel required to reach the aerodrome"]', 'Le contenu utilisable, protections encore comprises', 'La mesure décrit ce qui peut alimenter le moteur ; une allocation reste à l’intérieur de ce contenu. Le solde libre retire déjà les engagements, le total inclut l’inutilisable, le besoin futur est une prévision : trois grandeurs distinctes.

![IR_033_001](/illustrations/ir-033-001.svg)', 'The quantity describes fuel available to the engine; allocated fuel remains part of those contents. Free surplus already deducts commitments, total includes unusable fuel, and future requirement is a forecast: three different quantities.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67451c7a-0000-4000-8000-000067451c7a', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Construire le journal de navigation', 3, 3, 'À 16:47 UTC, il reste 63 NM à GS constante 108 kt jusqu’au point X. Aucun délai ajouté. Quelle heure de passage obtient-on, arrondie à la minute ?', 'At 16:47 UTC, 63 NM remain at constant GS 108 kt to point X. No added delay. What passage time is obtained, rounded to the minute?', '["18:30 UTC", "17:50 UTC", "17:22 UTC", "17:45 UTC"]', '["18:30 UTC", "17:50 UTC", "17:22 UTC", "17:45 UTC"]', '17:22 UTC', '63/108 × 60 = 35 min ; 16:47 + 35 = 17:22. 17:45 prend 0,58 h pour 58 min ; 18:30 inverse le rapport distance/vitesse, obtenant environ 103 min ; 17:50 traite les 63 NM comme 63 min. Cette heure dépend de la GS constante supposée.

![IR_033_001](/illustrations/ir-033-001.svg)', '63/108 × 60 = 35 min; 16:47 + 35 = 17:22. 17:45 treats 0.58 h as 58 min; 18:30 reverses distance/speed, yielding about 103 min; 17:50 treats 63 NM as 63 min. This time depends on the assumed constant GS.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67451c7b-0000-4000-8000-000067451c7b', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Construire le journal de navigation', 3, 3, 'Deux segments : 66 NM à 132 kt sol et 32 L/h ; puis 77 NM à 154 kt sol et 28 L/h. Aucun autre poste inclus. Quel couple durée totale / consommation ?', 'Two segments: 66 NM at GS 132 kt and 32 L/h; then 77 NM at GS 154 kt and 28 L/h. No other item included. Which total time / fuel pair?', '["60 min / 32 L", "30 min / 30 L", "60 min / 28 L", "60 min / 30 L"]', '["60 min / 32 L", "30 min / 30 L", "60 min / 28 L", "60 min / 30 L"]', '60 min / 30 L', 'Chaque segment prend une demi-heure : 16 L puis 14 L, donc 60 min et 30 L. 32 L applique le premier débit aux deux phases ; 28 L applique le second aux deux ; 30 min omet une durée tout en additionnant les consommations. Ce total ne comprend pas roulage ni autres allocations.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Each segment takes half an hour: 16 L then 14 L, giving 60 min and 30 L. 32 L applies the first flow throughout; 28 L applies the second throughout; 30 min omits one duration while adding both burns. Taxi and other allocations are excluded.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67451c7c-0000-4000-8000-000067451c7c', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Construire le journal de navigation', 3, 3, 'Le suivi donne 64 NM parcourus en 24 min, TAS 176 kt. Quelle valeur employer comme GS observée de ce segment ?', 'Monitoring shows 64 NM covered in 24 min, TAS 176 kt. Which value is the observed GS for this segment?', '["266,67 kt", "160 kt", "176 kt", "2,67 kt"]', '["266.67 kt", "160 kt", "176 kt", "2.67 kt"]', '160 kt', '64 × 60/24 = 160 kt. 176 confond TAS et GS ; 2,67 est le résultat en NM/min étiqueté à tort kt ; 266,67 traite 24 min comme 0,24 h. Cette observation n’établit pas la GS future.

![IR_033_001](/illustrations/ir-033-001.svg)', '64 × 60/24 = 160 kt. 176 confuses TAS with GS; 2.67 is NM/min incorrectly labelled kt; 266.67 treats 24 min as 0.24 h. This observation does not establish future GS.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('6745203e-0000-4000-8000-00006745203e', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Séparer les allocations de carburant', 3, 3, 'Avant départ : 158 L au total, dont 7 L inutilisables. Plan complet fourni : 137 L utilisables, protections incluses. Quelle marge sur ce plan ?', 'Before departure: 158 L total, including 7 L unusable. Supplied complete plan: 137 L usable, protected quantities included. What surplus remains over this plan?', '["21 L", "7 L", "28 L", "14 L"]', '["21 L", "7 L", "28 L", "14 L"]', '14 L', 'Utilisable = 158 − 7 = 151 L ; marge = 151 − 137 = 14 L. 21 L inclut l’inutilisable ; 7 L le retire deux fois ; 28 L l’ajoute au total. Contrôle : 137 + 14 + 7 = 158 L. Les allocations fournies ne sont pas des minima universels.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Usable = 158 − 7 = 151 L; surplus = 151 − 137 = 14 L. 21 L includes unusable fuel; 7 L subtracts it twice; 28 L adds it to total. Check: 137 + 14 + 7 = 158 L. The supplied allocations are not universal minima.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('6745203f-0000-4000-8000-00006745203f', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Séparer les allocations de carburant', 3, 3, 'Annexe « journal » : les deux segments couvrent tout le trajet décollage–atterrissage à destination, approche incluse ; les quatre autres allocations sont distinctes. Avant roulage, 118 L utilisables. Quel couple besoin total / marge sur le plan est correct ?

![IR_033_001](/illustrations/ir-033-001-log.svg)', 'Log annex: the two segments cover the entire take-off-to-destination-landing trip, including approach; the other four allocations are separate. Before taxi, 118 L usable. Which total requirement / plan surplus pair is correct?

![IR_033_001](/illustrations/en/ir-033-001-log.svg)', '["111 L / 7 L", "107 L / 11 L", "80 L / 38 L", "88 L / 30 L"]', '["111 L / 7 L", "107 L / 11 L", "80 L / 38 L", "88 L / 30 L"]', '111 L / 7 L', 'Premier segment : 58/116 = 0,5 h ; 0,5 × 34 = 17 L. Second : 81/108 = 0,75 h ; 0,75 × 36 = 27 L. Trajet = 44 L ; besoin = 4 + 44 + 9 + 23 + 31 = 111 L ; marge = 118 − 111 = 7 L. 107/11 omet le roulage ; 80/38 omet la réserve finale ; 88/30 omet le dégagement. Contrôle : 7 + 31 + 23 + 9 + 44 + 4 = 118. Ces quantités fictives ne démontrent pas la conformité d’un vol réel.

![IR_033_001](/illustrations/ir-033-001.svg)', 'First segment: 58/116 = 0.5 h; 0.5 × 34 = 17 L. Second: 81/108 = 0.75 h; 0.75 × 36 = 27 L. Trip = 44 L; requirement = 4 + 44 + 9 + 23 + 31 = 111 L; surplus = 118 − 111 = 7 L. 107/11 omits taxi; 80/38 omits final reserve; 88/30 omits alternate. Check: 7 + 31 + 23 + 9 + 44 + 4 = 118. These fictional quantities do not establish compliance of an actual flight.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67452040-0000-4000-8000-000067452040', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Séparer les allocations de carburant', 3, 3, 'Un plan distingue carburant prévu à l’arrivée et quantité protégée à cette arrivée. Quelle opération donne la marge sur cette protection ?', 'A plan distinguishes predicted arrival fuel from the amount protected at that arrival. Which operation gives the surplus above that protection?', '["Besoin futur moins protection", "Arrivée prévue moins protection", "Restant actuel moins protection", "Arrivée prévue plus protection"]', '["Future requirement minus protection", "Predicted arrival minus protection", "Current remaining minus protection", "Predicted arrival plus protection"]', 'Arrivée prévue moins protection', 'La marge compare deux quantités au même instant. Le restant actuel omet la consommation future ; additionner la protection la transforme en gain fictif ; le besoin futur est ce qui sera consommé, pas ce qui restera. Les autres contraintes restent à vérifier.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Surplus compares two quantities at the same instant. Current remaining omits future burn; adding protection turns it into a fictional gain; future requirement is fuel to be consumed, not fuel that will remain. Other constraints still require checking.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67452041-0000-4000-8000-000067452041', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Séparer les allocations de carburant', 3, 3, 'Au point de décision : 92 L utilisables, besoin jusqu’à l’arrivée hors attente 46 L, protection à l’arrivée 28 L. Attente à 24 L/h constants. Durée maximale arithmétique d’attente, protection incluse à la limite ?', 'At the decision point: 92 L usable, requirement to arrival excluding holding 46 L, arrival protection 28 L. Holding at constant 24 L/h. Maximum arithmetic holding time, equality with protection permitted?', '["70 min", "18 min", "45 min", "115 min"]', '["70 min", "18 min", "45 min", "115 min"]', '45 min', 'Solde d’attente = 92−46−28 = 18 L ; 18/24 × 60 = 45 min. 115 min oublie la protection ; 70 min convertit la protection elle-même en durée ; 18 confond litres et minutes. C’est une limite du modèle, pas une autorisation d’attendre jusque-là.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Holding surplus = 92−46−28 = 18 L; 18/24 × 60 = 45 min. 115 min omits protection; 70 min converts protected fuel itself into time; 18 confuses litres with minutes. This is a model limit, not permission to hold until then.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67452403-0000-4000-8000-000067452403', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Réviser les estimées en vol', 3, 3, 'À un point commun, surconsommation passée constatée 8 L ; restant utilisable fiable 74 L. Besoin futur révisé 37 L, protection 22 L. Quelle marge prévue ?', 'At a common point, past excess burn is 8 L; reliable usable remaining is 74 L. Revised future requirement 37 L, protection 22 L. What predicted surplus remains?', '["15 L", "7 L", "23 L", "37 L"]', '["15 L", "7 L", "23 L", "37 L"]', '15 L', 'Arrivée = 74−37 = 37 L ; marge = 37−22 = 15 L. 7 retire encore les 8 L déjà reflétés dans le restant ; 23 les rajoute comme s’ils étaient disponibles ; 37 confond arrivée et marge. Le besoin futur est déjà révisé dans l’énoncé.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Arrival = 74−37 = 37 L; surplus = 37−22 = 15 L. 7 subtracts the 8 L already reflected in remaining fuel again; 23 adds it back as if available; 37 confuses arrival with surplus. Future requirement is already revised in the question.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('67452404-0000-4000-8000-000067452404', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Réviser les estimées en vol', 3, 3, 'Départ utilisable 156 L ; restant fiable 96 L. Le plan prévoyait 48 L consommés à ce même point. Surconsommation relative au prévu ?', 'Usable departure fuel 156 L; reliable remaining 96 L. The plan expected 48 L consumed at this same point. Excess burn relative to planned burn?', '["20 %", "12 %", "125 %", "25 %"]', '["20 %", "12 %", "125 %", "25 %"]', '25 %', 'Consommé = 156−96 = 60 L ; excès = 60−48 = 12 L ; 12/48 × 100 = 25 %. 20 % utilise le consommé réel comme dénominateur ; 12 % confond quantité et pourcentage ; 125 % est le consommé total rapporté au prévu, pas son excès. Le calcul ne prouve pas une fuite.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Burn = 156−96 = 60 L; excess = 60−48 = 12 L; 12/48 × 100 = 25%. 20% uses actual burn as denominator; 12% confuses quantity with percentage; 125% is total burn relative to plan, not the excess. This calculation does not prove a leak.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('015f5bb4-0000-4000-8000-0000015f5bb4', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Réviser les estimées en vol', 3, 3, 'Annexe « décision » : à 14:06 UTC, 73 L utilisables ; réserve finale fournie à protéger à l’atterrissage 29 L. Ajouter au trajet tabulé une approche de 5 min consommant 8 L. Quelle option de planification normale satisfait les contraintes fournies, avec sa marge au-dessus de la réserve ?

![IR_033_001](/illustrations/ir-033-001-options.svg)', 'Decision annex: at 14:06 UTC, 73 L usable; supplied final reserve to protect at landing 29 L. Add a 5-minute approach consuming 8 L to each tabulated route. Which normal planning option meets the supplied constraints, with its surplus above reserve?

![IR_033_001](/illustrations/en/ir-033-001-options.svg)', '["C, marge 16 L", "C, marge 8 L", "A, marge 21,8 L", "B, marge 4 L"]', '["C, surplus 16 L", "C, surplus 8 L", "A, surplus 21.8 L", "B, surplus 4 L"]', 'C, marge 8 L', 'A : 90/100 = 0,9 h, soit 54 min et 43,2 L ; arrivée à 15:05 avec 73 − 43,2 − 8 = 21,8 L. Ce restant est inférieur aux 29 L protégés : marge −7,2 L ; l’option A est exclue du plan normal même si le terrain est ouvert. B : 76/114 h = 40 min, 32 L ; arrivée à 14:51, après 14:45, malgré 73 − 32 − 8 − 29 = 4 L de marge. C : 70/120 h = 35 min, 28 L ; arrivée à 14:46 ; restant 37 L, marge 73 − 28 − 8 − 29 = 8 L. C/16 omet l’approche. C est admissible sous les seules hypothèses fournies ; une réserve entamée n’est pas une marge négociable.

![IR_033_001](/illustrations/ir-033-001.svg)', 'A: 90/100 = 0.9 h, or 54 min and 43.2 L; arrival 15:05 with 73 − 43.2 − 8 = 21.8 L. This is below the protected 29 L: surplus −7.2 L; A is excluded from the normal plan even though open. B: 76/114 h = 40 min, 32 L; arrival 14:51, after 14:45, despite 73 − 32 − 8 − 29 = 4 L surplus. C: 70/120 h = 35 min, 28 L; arrival 14:46; remaining 37 L, surplus 73 − 28 − 8 − 29 = 8 L. C/16 omits approach. C is admissible under the supplied assumptions alone; using final reserve is not a negotiable margin.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('015f5bb5-0000-4000-8000-0000015f5bb5', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Réviser les estimées en vol', 3, 3, 'Même annexe « décision », cas indépendant : l’aptitude de la piste C devient inconnue ; A entamerait la réserve finale et B sera fermé à l’arrivée. Le bilan carburant C est inchangé. Quelle information manque pour conserver C comme option admissible ?

![IR_033_001](/illustrations/ir-033-001-options.svg)', 'Same decision annex, independent case: C runway suitability becomes unknown; A would use final reserve and B will be closed on arrival. C fuel balance is unchanged. What information is missing to retain C as an admissible option?

![IR_033_001](/illustrations/en/ir-033-001-options.svg)', '["La capacité maximale des réservoirs au départ", "La marge de carburant calculée pour le terrain A", "La compatibilité piste/performances à l’arrivée", "La consommation passée avant le point actuel"]', '["Maximum tank capacity at departure", "Calculated fuel surplus for aerodrome A", "Runway/performance compatibility on arrival", "Past burn before the current point"]', 'La compatibilité piste/performances à l’arrivée', 'Il faut vérifier la compatibilité piste/performances de C aux conditions d’arrivée. La consommation passée est déjà reflétée dans le restant ; la capacité maximale ne fournit pas de carburant en vol ; calculer le bilan de A ne corrige pas son insuffisance par rapport à la réserve. Le carburant seul ne permet pas encore de confirmer une option complète.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Check C runway/performance compatibility at arrival conditions. Past burn is already reflected in remaining fuel; maximum tank capacity does not supply fuel in flight; calculating A fuel balance does not resolve its reserve shortfall. Fuel alone does not yet confirm a complete option.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('015f5bb6-0000-4000-8000-0000015f5bb6', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Réviser les estimées en vol', 3, 3, 'Restant utilisable encadré entre 62 et 70 L ; futur trajet 29 L et approche séparée 7 L, fixés par hypothèse. Protection 28 L. Quelle conclusion couvre tout l’intervalle ?', 'Usable remaining bounded between 62 and 70 L; future route 29 L and separate approach 7 L, fixed by assumption. Protection 28 L. Which conclusion covers the entire interval?', '["Marge de +2 L : retenir le milieu de l’intervalle", "Marge de +6 L : retenir la borne supérieure", "Marge entre +5 et +13 L : critère garanti", "Marge entre −2 et +6 L : critère non garanti"]', '["Surplus +2 L: use the interval midpoint", "Surplus +6 L: use the upper bound", "Surplus +5 to +13 L: criterion guaranteed", "Surplus −2 to +6 L: criterion not guaranteed"]', 'Marge entre −2 et +6 L : critère non garanti', 'Besoin futur 29+7 = 36 L ; marge = restant−36−28, donc −2 à +6 L. +2 utilise arbitrairement le milieu, +6 la borne favorable ; +5 à +13 omet l’approche. Un intervalle qui traverse zéro ne garantit pas la protection. Il faut réduire l’incertitude ou revoir les options.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Future requirement 29+7 = 36 L; surplus = remaining−36−28, hence −2 to +6 L. +2 arbitrarily uses the midpoint, +6 the favourable bound; +5 to +13 omits approach. An interval crossing zero does not guarantee protection. Reduce uncertainty or reassess options.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('015fd016-0000-4000-8000-0000015fd016', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Vérifier la faisabilité du projet', 3, 3, 'Une route directe est compatible avec relief et performances et économise 17 L, mais la clairance actuelle impose le détour. Quelle base retenir pour le bilan engagé avant réponse ATC ?', 'A direct route satisfies terrain and performance constraints and saves 17 L, but the current clearance requires the longer route. Which basis should the committed fuel plan retain before ATC replies?', '["Le détour avec le gain direct retiré de la protection", "Le détour autorisé ; direct comme option conditionnelle", "Le direct calculé ; gain déjà disponible au bilan", "Le détour en réaffectant le dégagement sans replanification"]', '["Longer route with saving deducted from protection", "Cleared longer route; direct as conditional option", "Calculated direct route; saving already available", "Longer route with alternate fuel reassigned without replanning"]', 'Le détour autorisé ; direct comme option conditionnelle', 'Le détour autorisé reste la base ; le direct est une option conditionnelle à une clairance adaptée. Créditer son économie avant accord suppose une permission non reçue ; diminuer la protection masque le déficit ; réaffecter le dégagement sans replanifier ignore les exigences du projet. Une route plus courte ou un nouveau terrain peuvent devenir des solutions après validation des contraintes.

![IR_033_001](/illustrations/ir-033-001.svg)', 'The cleared longer route remains the basis; direct is conditional on amended clearance. Crediting its saving before agreement assumes permission not received; reducing protection hides the deficit; reassigning alternate fuel without replanning ignores plan requirements. A shorter route or new aerodrome may become a solution after validating constraints.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('015fd017-0000-4000-8000-0000015fd017', '23ea2e3b-0000-4000-8000-000023ea2e3b', 'IR', 'flight_planning', 'flight_planning', 'Vérifier la faisabilité du projet', 3, 3, 'Une moyenne passée de 42 L/h a été obtenue en montée. La suite sera au régime de croisière, temps restant établi. Quelle donnée permet de choisir le débit futur sans assimiler les deux phases ?', 'A historical average of 42 L/h was obtained in climb. The remainder uses cruise power, with remaining time established. Which input allows selection of future flow without equating the phases?', '["Le débit au régime et aux conditions futurs", "La moyenne passée avec une majoration forfaitaire", "Le débit de croisière à un autre niveau sans correction", "Le carburant restant divisé par le temps déjà écoulé"]', '["Flow for the future power setting and conditions", "Historical average with an arbitrary increment", "Cruise flow at another level without correction", "Remaining fuel divided by time already elapsed"]', 'Le débit au régime et aux conditions futurs', 'Choisir une donnée applicable au régime et aux conditions futurs, issue des données de l’avion et recoupée en vol. Majorer arbitrairement le passé ne démontre pas sa représentativité ; un autre niveau peut modifier le débit ; restant divisé par temps écoulé mélange un stock avec la durée passée. Sans donnée applicable, une prévision précise ne peut pas être justifiée.

![IR_033_001](/illustrations/ir-033-001.svg)', 'Select an input applicable to future power and conditions, from aircraft data and cross-checked in flight. Arbitrarily increasing historical flow does not establish representativeness; another level may change flow; remaining fuel divided by elapsed time mixes a stock with past duration. Without an applicable input, a precise forecast cannot be justified.

![IR_033_001](/illustrations/en/ir-033-001.svg)', '["IR", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Perception, désorientation et capacités en IMC', 'Perception, disorientation and capability in IMC', '**Objectif :** L''élève peut relier une illusion à son mécanisme, distinguer observation et diagnostic, puis hiérarchiser surveillance, recoupement et tâches dans un dossier IMC.

## Recouper les références

![IR_040_001](/illustrations/ir-040-001.svg)

Sans horizon extérieur fiable, les sensations corporelles ne suffisent pas à connaître l’attitude. Les canaux semi-circulaires répondent aux accélérations angulaires ; une rotation prolongée peut ne plus être ressentie. Les organes otolithiques répondent à l’accélération résultante, sans distinguer parfaitement gravité et accélération linéaire. Maintenir un circuit de surveillance des instruments fiables, recouper leurs indications et appliquer la procédure de panne si elles divergent.

### Observation, mécanisme, limite
Séparer « je ressens une rotation » de « l’avion tourne » : la première proposition est une sensation, la seconde exige une référence fiable. Les canaux renseignent sur un changement de rotation, pas sur une inclinaison absolue. Les otolithes ne séparent pas à eux seuls gravité et accélération linéaire ; une interprétation erronée peut donc sembler convaincante.

Deux écrans peuvent recevoir le même capteur. Leur accord est alors deux affichages d’une même mesure, pas deux confirmations indépendantes. Avant de départager une divergence, identifier capteurs, alimentations, drapeaux et indications disponibles selon l’installation. Ni une majorité d’écrans ni une sensation rassurante ne suffit à désigner l’instrument juste.

## Reconnaître les illusions

Une accélération longitudinale peut être perçue comme une augmentation de l’assiette : c’est l’illusion somatogravique. Pousser pour corriger cette sensation sans vérifier les instruments peut abaisser dangereusement la trajectoire. Après un virage prolongé, la remise à plat peut donner une impression de virage opposé. Un mouvement brusque de tête pendant une rotation peut déclencher une illusion de Coriolis. Ces mécanismes justifient l’entraînement instrumental et des mouvements de tête mesurés.

### Comparer des déclencheurs
En entraînement simulé, un pilote suit une impression de rotation après retour aux ailes horizontales et remet de l’inclinaison : la commande recrée le mouvement qu’il voulait supprimer. Relier la sensation à la séquence avant de commander, puis conserver la référence instrumentale recoupée. Cet exemple explique une erreur, pas une procédure de récupération universelle.

L’autocinésie correspond à l’impression de mouvement d’un point lumineux fixe observé isolément ; une largeur de piste inhabituelle peut fausser l’appréciation de hauteur. Ces illusions visuelles n’ont pas le même déclencheur qu’un mouvement de tête en rotation. La description d’un déclencheur rend un mécanisme plausible ; elle ne démontre pas l’absence simultanée de panne.

## Distinguer les mécanismes respiratoires

L’hypoxie est un manque d’oxygène utilisable par les tissus ; elle peut altérer le jugement avant que le pilote identifie le problème. En altitude, la baisse de pression réduit la pression partielle d’oxygène sans diminuer fortement sa proportion dans l’air. L’hyperventilation élimine trop de CO₂ ; certains symptômes ressemblent à ceux de l’hypoxie. Ne pas conclure au stress seul : assurer le pilotage, appliquer les procédures d’oxygène et de descente pertinentes. Le CO, incolore et inodore, gêne le transport d’oxygène ; sa présence peut provenir d’une fuite d’échappement.

### Des symptômes ne sont pas un diagnostic
Manque d’oxygène disponible, perte excessive de CO₂ et perturbation du transport d’oxygène sont des mécanismes différents. Leur ressemblance clinique interdit de conclure au stress par simple élimination intuitive. L’absence d’odeur ne teste pas la présence de CO. Protéger d’abord la conduite du vol et appliquer les procédures pertinentes sans attendre de connaître la cause exacte ; les données médicales d’un QCM ne remplacent pas une évaluation médicale.

## Préserver l’attention

La fixation sur une indication fait négliger d’autres paramètres ; un balayage structuré limite ce risque. Une alarme doit être analysée avec la trajectoire et des indications recoupées, sans ignorer ses procédures. Fatigue et charge de travail réduisent les ressources disponibles. Préparer les changements avant les phases chargées, différer ce qui peut attendre et demander de l’aide ou du temps. En cas de symptômes compatibles avec une contamination, appliquer la procédure de l’avion et atterrir dès que possible en sécurité ; ne pas attendre une preuve olfactive.

### Hiérarchiser et vérifier le résultat
Une tâche peut être utile sans être urgente. Exemple guidé : en croisière stabilisée, une saisie administrative interrompt une vérification ; l’item restant devient incertain. Différer la saisie, reprendre au point prévu par la procédure et vérifier l’état réel évite de transformer le souvenir d’une intention en confirmation.

Une sélection de mode n’est pas sa confirmation. Vérifier mode actif et trajectoire obtenue, puis revenir aux autres paramètres. Si les tâches dépassent les ressources disponibles, simplifier, différer ce qui peut l’être et demander de l’aide ou du temps. Un pilote automatique fonctionnel peut aider selon ses limites, mais ne remplace ni surveillance ni recoupement.

Dans une chronologie, repérer la tâche qui monopolise l’attention et le paramètre qui cesse d’être surveillé. Une succession temporelle rend une hypothèse cohérente, sans prouver une causalité exclusive. Restituer les faits, la barrière possible et ce qui manque pour conclure.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 040 comporte 35 questions en 60 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA AIM — medical facts for pilots](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can connect an illusion with its mechanism, distinguish observation from diagnosis, and prioritise monitoring, cross-checking and tasks in an IMC case.

## Cross-check references

![IR_040_001](/illustrations/en/ir-040-001.svg)

Without a reliable external horizon, bodily sensations cannot reliably establish attitude. Semicircular canals respond to angular acceleration; prolonged rotation may cease to be sensed. Otolith organs respond to resultant acceleration without perfectly distinguishing gravity from linear acceleration. Maintain a scan of reliable instruments, cross-check indications and follow failure procedures if they disagree.

### Observation, mechanism, limit
Separate “I feel rotation” from “the aircraft is turning”: the first is a sensation, the second requires a reliable reference. The canals signal changing rotation, not absolute bank. Otoliths cannot by themselves separate gravity from linear acceleration, so a mistaken interpretation can feel convincing.

Two screens may receive the same sensor. Their agreement then represents two displays of one measurement, not two independent confirmations. Before resolving disagreement, identify sensors, power supplies, flags and available indications for the installation. Neither a screen majority nor a reassuring sensation identifies the correct instrument.

## Recognise illusions

Longitudinal acceleration can be perceived as increasing pitch: the somatogravic illusion. Pushing to correct that sensation without checking instruments can dangerously lower the flight path. After a prolonged turn, levelling the wings may feel like turning in the opposite direction. An abrupt head movement during rotation may trigger a Coriolis illusion. These mechanisms support instrument training and restrained head movements.

### Compare triggers
In simulated training, a pilot follows a turning sensation after returning to wings level and reapplies bank: the input recreates the motion the pilot intended to remove. Relate sensation to the sequence before making an input, retaining cross-checked instrument references. This example explains an error, not a universal recovery procedure.

Autokinesis is the apparent movement of an isolated stationary light; unfamiliar runway width may distort perceived height. These visual illusions do not have the same trigger as head movement during rotation. A described trigger makes a mechanism plausible; it does not demonstrate absence of a simultaneous failure.

## Distinguish respiratory mechanisms

Hypoxia is insufficient oxygen available to tissues; it can impair judgement before the pilot recognises the problem. At altitude, reduced pressure lowers oxygen partial pressure without greatly changing its proportion in air. Hyperventilation removes too much CO₂; some symptoms resemble hypoxia. Do not assume stress alone: maintain aircraft control and apply relevant oxygen and descent procedures. Colourless, odourless CO impairs oxygen transport and may enter through an exhaust leak.

### Symptoms are not a diagnosis
Insufficient available oxygen, excessive CO₂ loss and impaired oxygen transport are different mechanisms. Similar symptoms prevent concluding stress by intuitive elimination. Absence of odour does not test for CO. First protect flight control and follow relevant procedures without waiting to identify the exact cause; medical information in a question does not replace medical assessment.

## Preserve attention

Fixation on one indication neglects other parameters; a structured scan limits this risk. Analyse a warning with flight-path information and cross-checked indications, while following its procedures. Fatigue and workload reduce available resources. Prepare changes before busy phases, defer non-essential work and request help or time. For symptoms compatible with contamination, follow aircraft procedures and land as soon as safely possible; do not wait for an odour as proof.

### Prioritise and verify the result
A task can be useful without being urgent. Worked example: in stable cruise, an administrative entry interrupts a check, leaving an item uncertain. Deferring the entry, resuming at the point required by procedure and verifying actual state avoids turning memory of an intention into confirmation.

Selecting a mode does not confirm it. Check the active mode and resulting flight path, then return to other parameters. When tasks exceed available resources, simplify, defer what can wait and request help or time. A functioning autopilot can help within its limitations but does not replace monitoring or cross-checking.

In a timeline, identify the task monopolising attention and the parameter no longer monitored. Temporal sequence makes a hypothesis consistent without proving exclusive causation. State the facts, a possible barrier and what remains unknown.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 040 has 35 questions in 60 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 45, '["IR", "mcq-four-options"]', '["L''élève peut relier une illusion à son mécanisme, distinguer observation et diagnostic, puis hiérarchiser surveillance, recoupement et tâches dans un dossier IMC."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e912f9-0000-4000-8000-000066e912f9', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Recouper les références', 3, 3, 'En IMC stabilisé, une sensation de vol à plat contredit une référence d’attitude recoupée comme fiable. Quel poids attribuer à cette sensation ?', 'In stable IMC, a wings-level sensation conflicts with an attitude reference cross-checked as reliable. How should that sensation be weighted?', '["Une mesure de roulis à moyenner avec l’écran", "Une confirmation du cap si elle reste stable", "Une mesure d’inclinaison après adaptation", "Un signal subjectif à confronter aux références"]', '["A roll measurement to average with the display", "A heading confirmation if it remains stable", "A bank measurement after adaptation", "A subjective signal to compare with references"]', 'Un signal subjectif à confronter aux références', 'La sensation n’est pas une mesure absolue d’attitude. La moyenner avec l’écran mélange des informations de nature différente ; la stabilité ressentie ne mesure pas le cap ; l’adaptation peut justement masquer une rotation. L’hypothèse de référence fiable est fournie, pas déduite de l’écran seul.

![IR_040_001](/illustrations/ir-040-001.svg)', 'Sensation is not an absolute attitude measurement. Averaging it with a display mixes different types of information; a stable sensation does not measure heading; adaptation may mask rotation. Reference reliability is supplied as an assumption, not inferred from the screen alone.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e912fa-0000-4000-8000-000066e912fa', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Recouper les références', 3, 3, 'Les canaux semi-circulaires répondent principalement aux…', 'Semicircular canals primarily respond to…', '["Vitesses angulaires maintenues", "Accélérations angulaires", "Accélérations linéaires", "Inclinaisons par rapport à la verticale"]', '["Sustained angular velocities", "Angular accelerations", "Linear accelerations", "Tilt relative to the vertical"]', 'Accélérations angulaires', 'Les canaux répondent aux accélérations angulaires. Les accélérations linéaires et la résultante gravitaire concernent les otolithes ; l’inclinaison n’est pas mesurée absolument par les canaux ; en rotation maintenue, l’adaptation réduit la sensation. Distinguer variation de rotation et rotation constante.

![IR_040_001](/illustrations/ir-040-001.svg)', 'The canals respond to angular acceleration. Linear acceleration and the gravity resultant concern otoliths; canals do not measure absolute tilt; adaptation reduces sensation during sustained rotation. Distinguish changing rotation from constant rotation.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e912fb-0000-4000-8000-000066e912fb', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Recouper les références', 3, 3, 'Pourquoi une accélération longitudinale peut-elle être prise pour un changement d’assiette ?', 'Why can longitudinal acceleration be mistaken for a pitch change?', '["Les otolithes répondent à la résultante gravité-accélération", "Les canaux confondent vitesse sol et vitesse de rotation", "Les otolithes séparent gravité et accélération longitudinale", "La rétine mesure directement l’accélération longitudinale"]', '["Otoliths respond to combined gravity and acceleration", "The canals confuse groundspeed and rotation rate", "Otoliths separate gravity from longitudinal acceleration", "The retina directly measures longitudinal acceleration"]', 'Les otolithes répondent à la résultante gravité-accélération', 'La résultante peut être interprétée comme une inclinaison du corps. Séparer gravité et accélération décrit précisément ce que les otolithes seuls ne peuvent pas faire. Les canaux renseignent sur l’accélération angulaire, pas la GS ; la rétine reçoit une scène visuelle, pas une mesure directe de l’accélération.

![IR_040_001](/illustrations/ir-040-001.svg)', 'The resultant may be interpreted as body tilt. Separating gravity from acceleration is exactly what otoliths alone cannot do. Canals signal angular acceleration, not GS; the retina receives a visual scene, not a direct acceleration measurement.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e916bd-0000-4000-8000-000066e916bd', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Reconnaître les illusions', 3, 3, 'Au décollage de nuit sans horizon, une forte accélération longitudinale peut créer l’impression…', 'During a night take-off without a visible horizon, strong forward acceleration can create the impression of…', '["Une rotation en roulis", "Une diminution du taux de virage", "Une assiette plus cabrée", "Une assiette plus piquée"]', '["A rolling rotation", "A decrease in turn rate", "A more nose-up attitude", "A more nose-down attitude"]', 'Une assiette plus cabrée', 'Une accélération vers l’avant peut être interprétée comme une inclinaison vers l’arrière, donc un cabré. Le piqué inverse le sens de cet effet ; roulis et variation de virage relèvent d’un autre axe ou type de mouvement. La sensation ne prouve pas un changement réel d’assiette.

![IR_040_001](/illustrations/ir-040-001.svg)', 'Forward acceleration may be interpreted as backward tilt, hence pitch-up. Pitch-down reverses that effect; roll and changing turn rate refer to a different axis or motion. The sensation does not prove an actual pitch change.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e916be-0000-4000-8000-000066e916be', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Reconnaître les illusions', 3, 3, 'En accélération IMC, le pilote ressent un cabré excessif alors que les instruments fiables montrent l’assiette prévue. Quel danger présente une poussée fondée sur la seule sensation ?', 'During acceleration in IMC, the pilot feels excessive pitch-up while reliable instruments show the intended attitude. What risk comes from pushing based solely on sensation?', '["Corriger une inclinaison latérale par l’action longitudinale", "Abaisser la trajectoire alors que l’assiette était correcte", "Augmenter l’incidence pour compenser un cabré réel", "Rétablir l’assiette en annulant l’accélération ressentie"]', '["Correcting lateral bank with longitudinal input", "Lowering the flight path when attitude was correct", "Increasing angle of attack to offset actual pitch-up", "Restoring attitude by cancelling the felt acceleration"]', 'Abaisser la trajectoire alors que l’assiette était correcte', 'Pousser sur une illusion peut abaisser une trajectoire initialement correcte. Augmenter l’incidence décrit un autre effet que celui attendu de la poussée ; annuler la sensation ne garantit pas l’assiette ; une action longitudinale ne corrige pas une inclinaison latérale. Les instruments sont fiables par hypothèse.

![IR_040_001](/illustrations/ir-040-001.svg)', 'Pushing in response to an illusion can lower an initially correct flight path. Increasing angle of attack describes a different effect from the expected push response; cancelling sensation does not establish correct attitude; longitudinal input does not correct lateral bank. Instruments are reliable by assumption.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e916bf-0000-4000-8000-000066e916bf', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Reconnaître les illusions', 3, 3, 'Après un virage prolongé à gauche, le pilote remet les ailes horizontales selon des instruments recoupés. Quelle sensation transitoire est compatible avec l’adaptation vestibulaire ?', 'After a prolonged left turn, the pilot levels the wings using cross-checked instruments. Which transient sensation is consistent with vestibular adaptation?', '["Une accélération vers l’avant", "Un cabré dû à l’accélération longitudinale", "Un mouvement apparent d’un point lumineux", "Une rotation vers la droite"]', '["A forward acceleration", "Pitch-up from longitudinal acceleration", "Apparent movement of a light point", "A rightward rotation"]', 'Une rotation vers la droite', 'La sortie du virage stimule un système adapté à la rotation précédente : une rotation opposée peut être ressentie. Accélération vers l’avant et cabré somatogravique supposent une accélération linéaire non fournie ; le point lumineux relève d’une illusion visuelle. Ne pas recréer le virage pour supprimer cette impression.

![IR_040_001](/illustrations/ir-040-001.svg)', 'Rollout stimulates a system adapted to the previous rotation: an opposite turn may be felt. Forward acceleration and somatogravic pitch-up require linear acceleration not supplied; a light point concerns a visual illusion. Do not recreate the turn to remove this sensation.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e916c0-0000-4000-8000-000066e916c0', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Reconnaître les illusions', 3, 3, 'En virage IMC prolongé, le pilote baisse brusquement la tête vers une carte et perçoit un basculement complexe. Mécanisme le plus évocateur ?', 'During a prolonged IMC turn, the pilot abruptly looks down at a chart and senses complex tumbling. Most suggestive mechanism?', '["Illusion de largeur de piste", "Illusion somatogravique par seule accélération rectiligne", "Illusion de Coriolis", "Autocinésie d’un point lumineux fixe"]', '["Runway-width illusion", "Somatogravic illusion from straight-line acceleration alone", "Coriolis illusion", "Autokinesis of a stationary light"]', 'Illusion de Coriolis', 'Le mouvement de tête pendant la rotation stimule plusieurs axes vestibulaires : mécanisme de Coriolis. La largeur de piste et l’autocinésie sont des illusions visuelles ; la première concerne une perspective, la seconde un point lumineux isolé. L’illusion somatogravique relève d’une accélération linéaire. Le scénario rend un mécanisme évocateur sans exclure une panne simultanée.

![IR_040_001](/illustrations/ir-040-001.svg)', 'Head movement during rotation stimulates multiple vestibular axes: the Coriolis mechanism. Runway width and autokinesis are visual illusions: the former concerns perspective, the latter an isolated light. Somatogravic illusion concerns linear acceleration. The scenario suggests a mechanism without excluding a simultaneous failure.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e91a82-0000-4000-8000-000066e91a82', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Distinguer les mécanismes respiratoires', 3, 3, 'En altitude, la cause de l’hypoxie hypoxique est surtout…', 'At altitude, hypoxic hypoxia is primarily caused by…', '["La baisse de pression partielle d’oxygène", "La baisse de proportion d’oxygène dans l’air", "La fixation du CO sur l’hémoglobine", "La baisse du CO₂ par ventilation excessive"]', '["Reduced oxygen partial pressure", "Reduced oxygen fraction in air", "CO binding to haemoglobin", "CO₂ loss through excessive ventilation"]', 'La baisse de pression partielle d’oxygène', 'En altitude, la fraction d’oxygène reste voisine tandis que la pression baisse : sa pression partielle baisse. La fraction confond composition et pression ; le CO décrit une altération du transport, l’hyperventilation une perte de CO₂. Ces autres mécanismes n’expliquent pas l’hypoxie hypoxique liée à l’altitude.

![IR_040_001](/illustrations/ir-040-001.svg)', 'At altitude oxygen fraction remains similar while pressure falls, reducing partial pressure. The fraction option confuses composition with pressure; CO describes impaired transport, hyperventilation describes CO₂ loss. Those other mechanisms do not explain altitude-related hypoxic hypoxia.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e91a83-0000-4000-8000-000066e91a83', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Distinguer les mécanismes respiratoires', 3, 3, 'Une ventilation excessive par rapport aux besoins métaboliques provoque notamment…', 'Ventilation excessive relative to metabolic needs particularly causes…', '["Une accumulation de CO₂", "Une fixation du CO sur l’hémoglobine", "Une baisse de la fraction d’oxygène ambiant", "Une élimination excessive de CO₂"]', '["CO₂ accumulation", "CO binding to haemoglobin", "Reduced ambient oxygen fraction", "Excessive CO₂ loss"]', 'Une élimination excessive de CO₂', 'Ventiler au-delà des besoins élimine trop de CO₂ ; l’accumulation inverse le mécanisme. La fixation du CO concerne une contamination différente ; la composition de l’air ambiant ne découle pas du rythme respiratoire. Des symptômes proches ne rendent pas les causes interchangeables.

![IR_040_001](/illustrations/ir-040-001.svg)', 'Ventilation exceeding demand removes too much CO₂; accumulation reverses the mechanism. CO binding concerns a different contamination; ambient air composition does not follow from breathing rate. Similar symptoms do not make causes interchangeable.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('66e91a84-0000-4000-8000-000066e91a84', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Distinguer les mécanismes respiratoires', 3, 3, 'En montée non pressurisée, un pilote inquiet respire vite et commet des erreurs inhabituelles. Oxygénation non vérifiée. Quelle conclusion respecte les données ?', 'During an unpressurised climb, an anxious pilot breathes rapidly and makes unusual errors. Oxygenation has not been checked. Which conclusion respects the data?', '["La montée identifie l’hypoxie et écarte l’hyperventilation", "Plusieurs mécanismes restent possibles ; protéger le vol et vérifier", "Le stress explique les erreurs ; vérifier après la montée", "La respiration rapide démontre une oxygénation suffisante"]', '["The climb identifies hypoxia and excludes hyperventilation", "Several mechanisms remain possible; protect flight and check", "Stress explains the errors; check after completing the climb", "Rapid breathing demonstrates sufficient oxygenation"]', 'Plusieurs mécanismes restent possibles ; protéger le vol et vérifier', 'Anxiété, erreurs et respiration rapide ne distinguent pas les mécanismes. Attribuer au stress ferme trop tôt le diagnostic ; respirer vite ne prouve pas l’apport d’oxygène ; l’altitude n’exclut pas une hyperventilation simultanée. Maintenir le pilotage, appliquer les procédures pertinentes et rechercher les informations sans attendre un diagnostic certain.

![IR_040_001](/illustrations/ir-040-001.svg)', 'Anxiety, errors and rapid breathing do not distinguish mechanisms. Attributing them to stress closes the diagnosis prematurely; rapid breathing does not prove oxygen delivery; altitude does not exclude simultaneous hyperventilation. Maintain flight control, apply relevant procedures and seek information without waiting for diagnostic certainty.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('763a3534-0000-4000-8000-0000763a3534', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Distinguer les mécanismes respiratoires', 3, 3, 'Pourquoi une contamination au CO peut-elle entraîner une hypoxie même à basse altitude ?', 'Why can CO contamination cause hypoxia even at low altitude?', '["Le CO gêne le transport d’oxygène par l’hémoglobine", "Le CO diminue la pression partielle ambiante par dépressurisation", "Le CO augmente l’élimination de CO₂ par ventilation", "Le CO réduit la fraction d’oxygène comme une montée"]', '["CO impairs oxygen transport by haemoglobin", "CO lowers ambient partial pressure by depressurisation", "CO increases CO₂ removal through ventilation", "CO lowers oxygen fraction like a climb"]', 'Le CO gêne le transport d’oxygène par l’hémoglobine', 'Le mécanisme porte sur le transport vers les tissus malgré une pression ambiante normale. La dépressurisation concerne une autre cause ; la ventilation et le CO₂ décrivent l’hyperventilation ; une montée réduit la pression partielle sans réduire ainsi la fraction d’oxygène.

![IR_040_001](/illustrations/ir-040-001.svg)', 'The mechanism concerns transport to tissues despite normal ambient pressure. Depressurisation concerns another cause; ventilation and CO₂ describe hyperventilation; a climb lowers partial pressure without thus reducing oxygen fraction.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('763aa994-0000-4000-8000-0000763aa994', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Préserver l’attention', 3, 3, 'Deux occupants ressentent des céphalées après utilisation du chauffage, sans odeur remarquée. Que vaut ce dernier indice pour évaluer une contamination au CO ?', 'Two occupants develop headaches after heater use, with no odour noticed. What value does this last observation have when assessing CO contamination?', '["Il limite le risque au seul occupant le plus sensible", "Il prouve que la ventilation a éliminé le contaminant", "Il ne permet pas d’écarter le CO, qui est inodore", "Il privilégie le stress, faute d’odeur d’échappement"]', '["It limits risk to the more sensitive occupant", "It proves ventilation has removed the contaminant", "It cannot exclude CO, which is odourless", "It favours stress because exhaust odour is absent"]', 'Il ne permet pas d’écarter le CO, qui est inodore', 'Le CO est inodore : l’absence d’odeur n’est pas un test négatif. Attribuer au stress ignore l’exposition commune ; une sensibilité différente n’exclut personne ; l’absence d’odeur ne mesure pas l’efficacité de la ventilation. Symptômes et chronologie ne prouvent pas la cause, mais justifient les procédures pertinentes sans attendre une preuve olfactive.

![IR_040_001](/illustrations/ir-040-001.svg)', 'CO is odourless: absence of odour is not a negative test. Attributing symptoms to stress ignores shared exposure; different sensitivity excludes nobody; absence of odour does not measure ventilation effectiveness. Symptoms and timing do not prove cause but warrant relevant procedures without waiting for smell as proof.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('763aa995-0000-4000-8000-0000763aa995', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Préserver l’attention', 3, 3, 'Annexe, chronologie : quelle hypothèse explique le mieux l’écart non détecté, sans prétendre identifier une panne ?

![IR_040_001](/illustrations/ir-040-001-timeline.svg)', 'Annex timeline: which hypothesis best explains the undetected deviation without claiming to identify a failure?

![IR_040_001](/illustrations/en/ir-040-001-timeline.svg)', '["Confusion de niveau après réception d’une nouvelle clairance", "Attention captée par la saisie, surveillance interrompue", "Erreur de référence altimétrique après un nouveau calage", "Interprétation vestibulaire d’une accélération longitudinale"]', '["Level confusion after receiving a new clearance", "Attention captured by entry, monitoring interrupted", "Altimeter reference error after a new pressure setting", "Vestibular interpretation of longitudinal acceleration"]', 'Attention captée par la saisie, surveillance interrompue', 'La chronologie associe saisie prolongée, absence de recoupement noté et écart découvert tard : une fixation attentionnelle est l’hypothèse la mieux étayée. Aucun nouveau calage n’est documenté pour étayer une erreur de référence ; aucune accélération longitudinale n’est décrite pour étayer une illusion somatogravique ; aucune nouvelle clairance ne soutient une confusion de niveau. Ces absences d’information n’excluent pas une panne ni une autre cause. Il manque notamment des indications instrumentales recoupées pour établir la cause technique de l’écart.

![IR_040_001](/illustrations/ir-040-001.svg)', 'The timeline combines prolonged entry, no recorded cross-check and late detection: attentional fixation is the best-supported hypothesis. No new pressure setting is documented to support a reference error; no longitudinal acceleration is described to support a somatogravic illusion; no new clearance supports level confusion. These information gaps do not exclude a failure or another cause. In particular, cross-checked instrument indications are missing to establish the technical cause of the deviation.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('763aa996-0000-4000-8000-0000763aa996', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Préserver l’attention', 3, 3, 'Même chronologie, pilote seul, changement radio différable et pilote automatique indisponible. Quelle barrière traite directement la perte de surveillance ?

![IR_040_001](/illustrations/ir-040-001-timeline.svg)', 'Same timeline, single pilot, radio change can be deferred and autopilot unavailable. Which barrier directly addresses lost monitoring?

![IR_040_001](/illustrations/en/ir-040-001-timeline.svg)', '["Achever la saisie puis comparer les paramètres mémorisés", "Accélérer la saisie pour réduire la période sans balayage", "Répéter le dernier niveau reçu tout en poursuivant la saisie", "Interrompre la saisie, reprendre la trajectoire et demander du temps"]', '["Finish entry then compare remembered parameters", "Enter faster to shorten the period without scanning", "Repeat the last assigned level while continuing entry", "Interrupt entry, resume flight-path monitoring and request time"]', 'Interrompre la saisie, reprendre la trajectoire et demander du temps', 'La tâche est différable : rétablir la surveillance traite le mécanisme observé. Achever d’abord prolonge l’exposition ; saisir plus vite conserve l’absence de surveillance ; réciter une instruction ne mesure pas l’état réel. L’indisponibilité du pilote automatique exclut d’en faire la barrière de ce cas.

![IR_040_001](/illustrations/ir-040-001.svg)', 'The task can wait: restoring monitoring addresses the observed mechanism. Finishing first prolongs exposure; faster entry still omits monitoring; reciting an instruction does not measure actual state. Autopilot unavailability prevents using it as the barrier in this case.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('763aa997-0000-4000-8000-0000763aa997', '2574c057-0000-4000-8000-00002574c057', 'IR', 'human_performance', 'human_performance', 'Préserver l’attention', 3, 3, 'Annexe, capteurs : les afficheurs A et B concordent, C diverge ; validité des sources non établie. Quelle conclusion est justifiée avant les vérifications prévues par l’installation ?

![IR_040_001](/illustrations/ir-040-001-sources.svg)', 'Annex sensors: displays A and B agree, C disagrees; source validity is not established. Which conclusion is justified before installation-specific checks?

![IR_040_001](/illustrations/en/ir-040-001-sources.svg)', '["L’indépendance de C établit une panne de la source S", "La moyenne A/B/C établit l’inclinaison réelle", "L’accord A/B ne départage pas à lui seul les sources", "La majorité A/B établit une panne de la source T"]', '["C independence establishes failure of source S", "The A/B/C average establishes actual bank", "A/B agreement alone does not resolve source validity", "The A/B majority establishes failure of source T"]', 'L’accord A/B ne départage pas à lui seul les sources', 'A et B reçoivent S : compter deux écrans comme deux sources est une fausse majorité. C reçoit T mais indépendance ne signifie pas exactitude. La moyenne mélange des indications incompatibles sans modèle d’erreur. Rechercher validité et recoupements prévus, conserver la conduite du vol ; l’annexe ne désigne pas le capteur juste.

![IR_040_001](/illustrations/ir-040-001.svg)', 'A and B receive S: counting two screens as two sources creates a false majority. C receives T, but independence does not establish accuracy. Averaging mixes incompatible indications without an error model. Seek prescribed validity checks and cross-checks while maintaining flight control; the annex does not identify the correct sensor.

![IR_040_001](/illustrations/en/ir-040-001.svg)', '["IR", "exam-mcq", "exam-subject:040"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Altimétrie et circuit statique', 'Altimetry and the static system', '**Objectif :** Distinguer altitude et hauteur ; contrôler le signe d’une erreur de calage ; expliquer les effets du froid ; diagnostiquer une statique piégée par rapport à l’altitude du blocage.

## Choisir la référence

![IR_022_001](/illustrations/ir-022-001.svg)

### Identifier la grandeur avant de calculer

L’altimètre transforme une pression statique en indication selon une loi d’atmosphère et un calage. Il ne mesure pas directement la distance au sol. Distinguer trois références :

- **QNH :** altitude AMSL approximative, sans suppression des erreurs instrumentales ou de température.
- **QFE :** hauteur par rapport au repère associé au QFE, pas au terrain instantanément survolé.
- **1013,25 hPa :** altitude-pression servant aux niveaux de vol. Un même niveau ne correspond pas partout à une altitude vraie constante.

**Exemple résolu.** Aérodrome à 600 ft AMSL, avion 900 ft au-dessus de son repère. Erreurs négligées, QFE donne 900 ft et QNH donne 600 + 900 = **1 500 ft**. Un relief voisin à 1 200 ft AMSL ne laisserait que 300 ft de hauteur. L’indication QNH seule ne décrit donc pas la marge terrain.

**Vérifier sa compréhension.** Au QFE de cet aérodrome, que représente l’indication au-dessus d’une vallée ? Toujours la hauteur par rapport au repère QFE, pas au fond de vallée. Employer les transitions et calages publiés pour le vol concerné.

## Quantifier une erreur de calage

### Calculer, puis contrôler le signe

À pression statique constante, augmenter le calage augmente l’indication. Pour les exercices près du niveau de la mer, on impose **27 ft par hPa**. Ce coefficient n’est pas une correction universelle en altitude.

1. Écart de calage = calage affiché − QNH correct.
2. Erreur d’indication = écart signé × 27.
3. Indication au bon QNH = indication initiale − erreur.

**Exemple résolu.** QNH correct 1000 hPa, calage 1010 hPa, indication 3 000 ft. Écart : +10 hPa ; erreur : +270 ft ; indication corrigée : 3 000 − 270 = **2 730 ft**. Ce résultat n’est pas encore une altitude vraie corrigée de la température.

**Contrôle inverse.** Passer de 1000 à 1010 hPa à position inchangée ferait monter l’indication. Il est donc cohérent de retrancher 270 ft lorsque l’ancien calage était trop élevé. Ajouter 270 ft aggraverait l’erreur.

**Application autonome.** QNH correct 1008 hPa, calage 1000 hPa, indication 2 400 ft. Avant de lire la solution, prévoir si le bon calage donnera plus ou moins. Solution : écart −8 hPa, erreur −216 ft, indication corrigée **2 616 ft**.

## Pression et température réelles

### Séparer deux causes d’erreur

Une variation de pression et une température différente du modèle sont deux problèmes distincts. Vers une pression plus basse sans recalage, l’indication peut surestimer l’altitude. Avec un QNH correct mais de l’air plus froid que le modèle, les surfaces de pression sont plus rapprochées : au-dessus du repère, l’altitude vraie peut aussi être inférieure à l’indiquée.

**Méthode.** Vérifier successivement le QNH pertinent, le repère de l’indication et la nécessité d’une correction de température selon la procédure applicable. Un bon QNH ne répond qu’à la première question.

**Situation.** Le QNH a été confirmé, mais une correction de basse température est requise sur une altitude publiée. Augmenter arbitrairement le QNH changerait la référence de toutes les indications. Utiliser la méthode publiée, identifier les altitudes concernées et respecter les exigences de coordination associées. Aucun coefficient de température universel n’est fourni ici.

**Erreur à éviter.** Les 2 730 ft de l’exemple précédent ne sont pas une hauteur disponible au-dessus de n’importe quel obstacle : le calcul corrige un calage, pas la température, le terrain ou une marge réglementaire.

## Identifier une obstruction statique

### Raisonner à partir des pressions

Dans ce modèle classique, la statique est entièrement piégée et le Pitot reste libre. L’anémomètre compare la pression totale présente à la statique piégée. Comparer l’altitude actuelle à **l’altitude du blocage**, pas seulement constater une montée ou une descente. On suppose une atmosphère stable où la pression diminue avec l’altitude.

- **Au-dessus du blocage :** statique piégée trop élevée, différence de pression trop faible, sous-indication de vitesse par rapport à une statique correcte.
- **Au-dessous :** statique piégée trop faible, différence trop grande, surindication.
- **À la même altitude, pression extérieure inchangée :** pas d’erreur due à ce seul écart.

L’altimètre reste à l’indication du blocage si son calage est inchangé. Le variomètre revient vers zéro après son transitoire. Les trois instruments peuvent partager la même panne : trois indications ne sont pas nécessairement trois sources indépendantes.

**Contre-exemple.** Blocage à 5 000 ft, montée à 7 000 ft puis descente à 6 000 ft. Malgré la descente, l’anémomètre **sous-indique encore** : l’avion reste au-dessus du blocage. À 4 000 ft, il surindiquerait dans le même modèle.

**Diagnostic.** Recouper avec les sources indépendantes disponibles et appliquer la procédure de l’avion. Une statique de secours peut avoir ses propres corrections. Le radioaltimètre mesure une hauteur terrain ; il ne remplace pas automatiquement l’altitude barométrique publiée. Ce chapitre enseigne un raisonnement, pas une procédure d’urgence universelle.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 022 comporte 20 questions en 30 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA PHAK, chapitre 8 — Flight Instruments](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf)
- [FAA AIM 7-2 — erreurs altimétriques ; procédures US hors périmètre](https://www.faa.gov/air_traffic/publications/aim_html/chap7_section_2.html)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** Distinguish altitude from height; check the sign of a setting error; explain cold-air effects; diagnose trapped static pressure relative to blockage altitude.

## Select the reference

![IR_022_001](/illustrations/en/ir-022-001.svg)

### Identify the quantity before calculating

An altimeter converts static pressure into an indication using an atmospheric model and a setting. It does not directly measure distance above ground. Distinguish three references:

- **QNH:** approximate AMSL altitude, without eliminating instrument or temperature errors.
- **QFE:** height above the associated QFE datum, not terrain immediately below.
- **1013.25 hPa:** pressure altitude used for flight levels. A given level does not represent a constant true altitude everywhere.

**Worked example.** Aerodrome 600 ft AMSL, aircraft 900 ft above its datum. Neglecting errors, QFE gives 900 ft and QNH gives 600 + 900 = **1,500 ft**. Nearby terrain at 1,200 ft AMSL would leave only 300 ft of height. QNH indication alone therefore does not describe terrain margin.

**Check understanding.** Using that aerodrome’s QFE above a valley, what does the indication represent? Height above the QFE datum, not the valley floor. Use the transition and setting procedures published for the flight.

## Quantify a setting error

### Calculate, then check the sign

At constant static pressure, increasing the setting increases the indication. For these near-sea-level exercises, use **27 ft per hPa**. This coefficient is not a universal altitude correction.

1. Setting difference = selected setting minus correct QNH.
2. Indication error = signed difference × 27.
3. Correct-QNH indication = original indication minus error.

**Worked example.** Correct QNH 1000 hPa, setting 1010 hPa, indication 3,000 ft. Difference: +10 hPa; error: +270 ft; corrected indication: 3,000 − 270 = **2,730 ft**. This is not yet a temperature-corrected true altitude.

**Reverse check.** Selecting 1010 instead of 1000 hPa at unchanged position would raise the indication. Subtracting 270 ft when the old setting was too high is therefore consistent. Adding 270 ft would worsen the error.

**Independent application.** Correct QNH 1008 hPa, setting 1000 hPa, indication 2,400 ft. Before reading the solution, predict whether the correct setting gives more or less. Solution: difference −8 hPa, error −216 ft, corrected indication **2,616 ft**.

## Actual pressure and temperature

### Separate two causes of error

A pressure change and a temperature departure from the model are different problems. Moving towards lower pressure without resetting may cause altitude overreading. With correct QNH but air colder than the model, pressure surfaces are closer together: above the datum, true altitude may also be below indicated altitude.

**Method.** Check the relevant QNH, the indication’s datum, and whether the applicable procedure requires a temperature correction. Correct QNH answers only the first question.

**Scenario.** QNH has been confirmed, but a published altitude requires cold-temperature correction. Arbitrarily increasing QNH would change the reference for every indication. Use the published method, identify the affected altitudes and comply with associated coordination requirements. No universal temperature coefficient is supplied here.

**Avoid this mistake.** The preceding example’s 2,730 ft is not clearance above any obstacle: the calculation corrects a setting, not temperature, terrain or a regulatory margin.

## Identify static blockage

### Reason from the pressures

In this conventional model, static pressure is fully trapped and the pitot remains open. The ASI compares current total pressure with trapped static pressure. Compare current altitude with **blockage altitude**, rather than just noting climb or descent. Assume a stable atmosphere with pressure decreasing as altitude increases.

- **Above blockage altitude:** trapped static pressure too high, measured difference too small, airspeed underreading compared with correct static pressure.
- **Below:** trapped static pressure too low, difference too large, overreading.
- **Same altitude, unchanged outside pressure:** no error from this difference alone.

The altimeter stays at the blockage indication if its setting is unchanged. The VSI returns towards zero after its transient. All three may share the same fault: three indications do not necessarily represent three independent sources.

**Counterexample.** Blockage at 5,000 ft, climb to 7,000 ft, then descent to 6,000 ft. Despite descending, the ASI **still underreads**: the aircraft remains above blockage altitude. At 4,000 ft it would overread in this model.

**Diagnosis.** Cross-check available independent sources and follow the aircraft procedure. An alternate static source may require its own corrections. Radio altimetry measures terrain height; it does not automatically replace published barometric altitude. This chapter teaches reasoning, not a universal emergency procedure.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 022 has 20 questions in 30 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf)
- [Reference 4](https://www.faa.gov/air_traffic/publications/aim_html/chap7_section_2.html)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 45, '["IR", "mcq-four-options"]', '["Distinguer altitude et hauteur ; contrôler le signe d’une erreur de calage ; expliquer les effets du froid ; diagnostiquer une statique piégée par rapport à l’altitude du blocage."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f7743a-0000-4000-8000-000079f7743a', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Quantifier une erreur de calage', 3, 3, 'À pression statique constante, calage de 1000 à 1010 hPa. Modèle près du niveau de la mer : 27 ft/hPa. Variation d’indication ?

![IR_022_001](/illustrations/ir-022-001.svg)', 'At constant static pressure, setting changes from 1000 to 1010 hPa. Near-sea-level model: 27 ft/hPa. Indication change?

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["+270 ft", "−270 ft", "+27 ft", "−27 ft"]', '["+270 ft", "−270 ft", "+27 ft", "−27 ft"]', '+270 ft', '10 × 27 = 270 ft. Augmenter le calage augmente l’indication ; −270 inverse le sens et 27 oublie le facteur 10.

![IR_022_001](/illustrations/ir-022-001.svg)', '10 × 27 = 270 ft. Raising the setting raises the indication; −270 reverses the sign and 27 misses the factor of 10.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f7707a-0000-4000-8000-000079f7707a', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Choisir la référence', 3, 3, 'Aérodrome à 600 ft AMSL, avion 900 ft au-dessus de son repère. Erreurs négligées : quelle paire QNH/QFE attend-on ?', 'Aerodrome 600 ft AMSL, aircraft 900 ft above its datum. Neglecting errors, which QNH/QFE pair is expected?', '["900 ft / 1 500 ft", "900 ft / 300 ft", "1 500 ft / 600 ft", "1 500 ft / 900 ft"]', '["900 ft / 1,500 ft", "900 ft / 300 ft", "1,500 ft / 600 ft", "1,500 ft / 900 ft"]', '1 500 ft / 900 ft', 'QNH : 600 + 900 = 1 500 ft AMSL ; QFE : 900 ft au-dessus du repère. Inverser les deux confond altitude et hauteur.

![IR_022_001](/illustrations/ir-022-001.svg)', 'QNH: 600 + 900 = 1,500 ft AMSL; QFE: 900 ft above the datum. Swapping them confuses altitude and height.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f7707b-0000-4000-8000-000079f7707b', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Choisir la référence', 3, 3, 'Au calage standard, FL 70 représente…', 'At standard setting, FL 70 represents…', '["Toujours 7 000 ft d’altitude vraie AMSL", "7 000 ft au-dessus du repère QFE", "7 000 ft d’altitude-pression à 1013,25 hPa", "7 000 ft de hauteur terrain"]', '["Always 7,000 ft true AMSL altitude", "7,000 ft above the QFE datum", "7,000 ft pressure altitude at 1013.25 hPa", "7,000 ft terrain height"]', '7 000 ft d’altitude-pression à 1013,25 hPa', 'Le niveau utilise la référence standard, pas une hauteur terrain ni une altitude vraie constante.

![IR_022_001](/illustrations/ir-022-001.svg)', 'A flight level uses the standard reference, not terrain height or constant true altitude.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f7707c-0000-4000-8000-000079f7707c', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Choisir la référence', 3, 3, 'Au QFE d’un aérodrome, l’avion survole une vallée plus basse. À quoi l’indication se rapporte-t-elle ?', 'Using an aerodrome QFE, the aircraft crosses a lower valley. What is the indication referenced to?', '["À la référence 1013,25 hPa", "Au repère de ce QFE", "Au terrain sous l’avion", "Au niveau moyen de la mer"]', '["The 1013.25 hPa reference", "That QFE datum", "Terrain below the aircraft", "Mean sea level"]', 'Au repère de ce QFE', 'Le repère QFE ne se déplace pas avec le relief. Cette indication n’est pas une mesure directe de hauteur terrain.

![IR_022_001](/illustrations/ir-022-001.svg)', 'The QFE datum does not move with terrain. This indication is not a direct terrain-height measurement.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f7743e-0000-4000-8000-000079f7743e', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Quantifier une erreur de calage', 3, 3, 'QNH réel 1000 hPa, calage 1010 hPa. Avec 27 ft/hPa, l’indication comparée au bon calage est…', 'Actual QNH 1000 hPa, setting 1010 hPa. At 27 ft/hPa, indication compared with correct setting is…', '["Environ 270 ft trop haute", "Environ 270 ft trop basse", "Environ 27 ft trop haute", "Environ 27 ft trop basse"]', '["About 270 ft too high", "About 270 ft too low", "About 27 ft too high", "About 27 ft too low"]', 'Environ 270 ft trop haute', 'Écart : 1010 − 1000 = +10 hPa. Le calage trop élevé produit une surestimation de 270 ft ; 27 ft ne correspond qu’à 1 hPa.

![IR_022_001](/illustrations/ir-022-001.svg)', 'Difference: 1010 − 1000 = +10 hPa. The excessive setting produces 270 ft overreading; 27 ft corresponds to only 1 hPa.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f7743f-0000-4000-8000-000079f7743f', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Quantifier une erreur de calage', 3, 3, 'Une indication de 3 000 ft surestime de 270 ft celle au bon QNH. Indication corrigée du seul calage ?', 'An indication of 3,000 ft overreads the correct-QNH indication by 270 ft. Setting-corrected indication?', '["3 270 ft", "2 970 ft", "3 000 ft", "2 730 ft"]', '["3,270 ft", "2,970 ft", "3,000 ft", "2,730 ft"]', '2 730 ft', 'Retrancher la surestimation : 3 000 − 270 = 2 730 ft. Ajouter 270 aggrave l’erreur ; cela ne corrige pas la température.

![IR_022_001](/illustrations/ir-022-001.svg)', 'Subtract the overreading: 3,000 − 270 = 2,730 ft. Adding 270 worsens the error; this does not correct temperature.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f77801-0000-4000-8000-000079f77801', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Pression et température réelles', 3, 3, 'L’avion conserve la même indication et le même calage vers une pression plus basse. Quel risque anticiper ?', 'The aircraft keeps the same indication and setting towards lower pressure. Which risk should be anticipated?', '["Une hauteur terrain nécessairement constante", "Une compensation automatique par l’altimètre", "Une altitude vraie plus basse que ne le suggère l’indication", "Une altitude vraie nécessairement plus haute"]', '["Terrain height necessarily constant", "Automatic compensation by the altimeter", "True altitude lower than the indication suggests", "True altitude necessarily higher"]', 'Une altitude vraie plus basse que ne le suggère l’indication', 'Le calage devenu trop élevé surestime l’altitude. Une indication constante ne garantit ni altitude vraie ni marge terrain constantes.

![IR_022_001](/illustrations/ir-022-001.svg)', 'The now-excessive setting overreads altitude. Constant indication guarantees neither constant true altitude nor terrain clearance.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f77802-0000-4000-8000-000079f77802', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Pression et température réelles', 3, 3, 'QNH correct, air plus froid que le modèle, avion au-dessus du repère : pourquoi une correction publiée peut-elle rester nécessaire ?', 'Correct QNH, air colder than the model, aircraft above the datum: why may a published correction still be needed?', '["Le QNH devient automatiquement un QFE", "L’altitude vraie peut être inférieure à l’indiquée", "Le QNH correct impose une altitude vraie identique", "L’altitude vraie est nécessairement supérieure"]', '["QNH automatically becomes QFE", "True altitude may be below indicated altitude", "Correct QNH forces true and indicated altitude to match", "True altitude must be higher"]', 'L’altitude vraie peut être inférieure à l’indiquée', 'Le QNH correct n’annule pas l’effet de la température sur l’épaisseur des couches de pression et ne transforme pas la référence en QFE.

![IR_022_001](/illustrations/ir-022-001.svg)', 'Correct QNH does not remove temperature effects on pressure-layer thickness or turn the reference into QFE.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f77803-0000-4000-8000-000079f77803', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Pression et température réelles', 3, 3, 'Une procédure requiert une correction de basse température. Quelle méthode retenir ?', 'A procedure requires cold-temperature correction. Which method should be used?', '["La méthode publiée pour les altitudes concernées", "Augmenter arbitrairement le QNH de toute l’approche", "Appliquer 27 ft par degré Celsius", "Remplacer les altitudes par des hauteurs radioaltimétriques"]', '["The published method for the affected altitudes", "Arbitrarily raise QNH for the whole approach", "Apply 27 ft per degree Celsius", "Replace altitudes with radio-altimeter heights"]', 'La méthode publiée pour les altitudes concernées', '27 ft/hPa concerne le calage, pas la température. Changer de repère ou de grandeur ne remplace pas la correction publiée.

![IR_022_001](/illustrations/ir-022-001.svg)', '27 ft/hPa concerns setting, not temperature. Changing datum or quantity does not replace the published correction.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('79f77bc5-0000-4000-8000-000079f77bc5', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Identifier une obstruction statique', 3, 3, 'Statique piégée à 5 000 ft, calage inchangé, avion maintenant à 6 000 ft. Dans ce modèle classique, que fait l’altimètre ?', 'Static trapped at 5,000 ft, unchanged setting, aircraft now at 6,000 ft. In this conventional model, what does the altimeter do?', '["Il suit la montée avec un retard constant", "Il revient progressivement à zéro", "Il affiche l’altitude-pression correcte malgré le blocage", "Il reste à l’indication du blocage"]', '["It follows the climb with constant lag", "It gradually returns to zero", "It shows correct pressure altitude despite blockage", "It stays at the blockage indication"]', 'Il reste à l’indication du blocage', 'La pression appliquée et le calage restent fixes. Une indication figée ne doit pas être confondue avec un décalage qui continuerait à suivre la montée.

![IR_022_001](/illustrations/ir-022-001.svg)', 'Applied pressure and setting remain fixed. A frozen indication is not an offset that continues to follow the climb.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('44f7fc13-0000-4000-8000-000044f7fc13', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Identifier une obstruction statique', 3, 3, 'La statique d’un variomètre classique est entièrement piégée. Après le transitoire, que peut-il indiquer malgré une montée réelle ?', 'A conventional VSI has fully trapped static pressure. After the transient, what may it indicate despite an actual climb?', '["Le dernier taux de montée indéfiniment", "Un taux de descente égal au taux réel de montée", "Zéro", "Le taux réel de montée"]', '["The last climb rate indefinitely", "A descent rate equal to actual climb rate", "Zero", "Actual climb rate"]', 'Zéro', 'Après égalisation interne, il n’y a plus de variation de pression à mesurer. Ne pas confondre ce comportement avec l’altimètre figé.

![IR_022_001](/illustrations/ir-022-001.svg)', 'After internal equalisation, no pressure change remains to measure. Do not confuse this behaviour with the frozen altimeter.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('44f7fc14-0000-4000-8000-000044f7fc14', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Identifier une obstruction statique', 3, 3, 'Statique piégée à 5 000 ft, Pitot libre. Après 7 000 ft, l’avion descend à 6 000 ft. Atmosphère stable : erreur de vitesse par rapport à une statique correcte ?', 'Static trapped at 5,000 ft, pitot open. After reaching 7,000 ft, the aircraft descends to 6,000 ft. Stable atmosphere: airspeed error compared with correct static pressure?', '["Erreur indépendante de l’altitude du blocage", "Sous-indication", "Surindication", "Aucune erreur car l’avion descend"]', '["Error independent of blockage altitude", "Underreading", "Overreading", "No error because the aircraft descends"]', 'Sous-indication', '6 000 ft reste au-dessus de 5 000 ft : statique piégée trop élevée, différence mesurée trop faible. Le sens de déplacement ne suffit pas à conclure.

![IR_022_001](/illustrations/ir-022-001.svg)', '6,000 ft remains above 5,000 ft: trapped static too high, measured difference too small. Direction of motion alone cannot determine the error.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('44f7fc15-0000-4000-8000-000044f7fc15', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Identifier une obstruction statique', 3, 3, 'Statique piégée à 5 000 ft, Pitot libre, avion à 4 000 ft. Atmosphère stable : erreur de vitesse par rapport à une statique correcte ?', 'Static trapped at 5,000 ft, pitot open, aircraft at 4,000 ft. Stable atmosphere: airspeed error compared with correct static pressure?', '["Surindication", "Sous-indication", "Aucune erreur car le Pitot est libre", "Vitesse nécessairement figée à celle du blocage"]', '["Overreading", "Underreading", "No error because the pitot is open", "Airspeed necessarily frozen at blockage value"]', 'Surindication', 'Au-dessous du blocage, statique piégée trop faible et différence mesurée trop grande. Un Pitot libre ne corrige pas une référence statique erronée.

![IR_022_001](/illustrations/ir-022-001.svg)', 'Below blockage altitude, trapped static is too low and measured difference too large. An open pitot cannot correct an erroneous static reference.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('44f7fc16-0000-4000-8000-000044f7fc16', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Identifier une obstruction statique', 3, 3, 'Après sélection d’une statique de secours, les indications changent légèrement. Quelle interprétation retenir ?', 'After selecting alternate static, indications change slightly. Which interpretation is appropriate?', '["Tout changement prouve une panne de la source de secours", "Les indications deviennent exactes sans correction", "Il faut toujours modifier le QNH d’une valeur fixe", "La nouvelle source peut nécessiter les corrections du manuel"]', '["Any change proves the alternate source has failed", "Indications become exact without correction", "QNH must always be changed by a fixed amount", "The new source may require manual corrections"]', 'La nouvelle source peut nécessiter les corrections du manuel', 'La pression dépend de l’installation : utiliser ses corrections et sa procédure. Le changement seul ne prouve ni exactitude parfaite ni panne certaine.

![IR_022_001](/illustrations/ir-022-001.svg)', 'Pressure depends on the installation: use its corrections and procedure. Change alone proves neither perfect accuracy nor definite failure.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('44f7fc17-0000-4000-8000-000044f7fc17', '22273e1b-0000-4000-8000-000022273e1b', 'IR', 'instrumentation', 'instrumentation', 'Identifier une obstruction statique', 3, 3, 'Une procédure impose une altitude barométrique AMSL. Peut-on y substituer directement une hauteur radioaltimétrique fiable ?', 'A procedure specifies barometric AMSL altitude. Can a reliable radio-altimeter height be substituted directly?', '["Oui, si le QNH a été confirmé", "Oui, en descente stabilisée", "Non, les repères diffèrent", "Oui, une mesure fiable a toujours le même repère"]', '["Yes, if QNH has been confirmed", "Yes, in a steady descent", "No, the datums differ", "Yes, a reliable measurement always has the same datum"]', 'Non, les repères diffèrent', 'La radioaltimétrie mesure une hauteur terrain. Fiabilité de la mesure et pertinence de la grandeur sont deux vérifications différentes.

![IR_022_001](/illustrations/ir-022-001.svg)', 'Radio altimetry measures terrain height. Measurement reliability and relevance of the quantity are separate checks.

![IR_022_001](/illustrations/en/ir-022-001.svg)', '["IR", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Givrage : reconnaître et décider', 'Icing: recognition and decisions', '**Objectif :** Expliquer les mécanismes et limites de protection, distinguer observation et conclusion, puis comparer des sorties sous contraintes d’altitude, de carburant et de performances.

## Identifier les conditions

![IR_050_001](/illustrations/ir-050-001.svg)

### Objectifs et méthode

Expliquer le mécanisme avant de choisir une action : quelles données observez-vous, que permettent-elles de conclure et que manque-t-il ? À la fin du chapitre, vous devez pouvoir relier les conditions au dépôt, distinguer protection et domaine approuvé, puis comparer des issues. Les exemples sont fictifs ; les actions propres à un avion viennent de son manuel de vol.

### Relier eau, température et exposition

Une goutte en surfusion reste liquide sous 0 °C et peut geler à l’impact. Pour raisonner sur l’accumulation, examiner ensemble eau liquide disponible, température, taille des gouttes et durée d’exposition. Deux zones à −5 °C ne présentent donc pas nécessairement le même risque. Cette comparaison concerne le givrage de cellule par impact ; elle ne décrit pas tous les mécanismes de givrage.

**Exemple guidé :** à −6 °C, l’avion traverse de l’air sec, puis une couche contenant des gouttes liquides. La température reste identique mais l’exposition change. Comparer uniquement les températures ferait manquer l’apparition d’un ingrédient du dépôt.

### Lire un profil vertical

Une couche positive peut faire fondre des précipitations qui entrent ensuite dans une couche froide en restant liquides. Une température positive au sol ne décrit pas toute la trajectoire. L’isotherme 0 °C est un repère : une inversion peut produire plusieurs franchissements. Croiser le profil, les nuages, les précipitations et la validité des observations.

**Auto-évaluation :** « −8 °C à 7 000 ft » suffit-il à quantifier le dépôt ? Non : il manque notamment l’eau liquide, les gouttes, l’exposition et les caractéristiques de l’avion. Une température favorable au mécanisme n’est pas une mesure de l’accumulation.

## Distinguer les dépôts

### Décrire avant d’interpréter

Le givre blanc est généralement opaque et rugueux : une congélation rapide emprisonne de l’air. Un dépôt plus transparent peut se former lorsque l’eau s’étale avant de geler : c’est le verglas. Le dépôt mixte combine des caractéristiques des deux. Ces descriptions expliquent un mécanisme ; elles ne constituent pas un classement universel de dangerosité.

Noter le lieu du dépôt, son évolution et les changements de comportement. Blanc ne signifie pas bénin ; peu visible ne signifie pas absent. Une observation partielle ne permet pas de déduire l’état de toutes les surfaces.

### Grosses gouttes et zones protégées

Les grosses gouttes surfondues peuvent atteindre des zones derrière les surfaces protégées. Pluie ou bruine verglaçante demandent donc une attention particulière au domaine approuvé. Distinguer système installé, système fonctionnel et conditions comprises dans les limitations : aucune de ces informations ne remplace les deux autres.

**Cas guidé :** le dégivrage nettoie sa zone, mais une bande de glace apparaît plus en arrière. L’observation est une accumulation hors de la zone protégée. Elle ne prouve pas, à elle seule, une panne électrique : le système peut fonctionner sans maîtriser cette exposition. Appliquer les procédures associées et organiser la sortie selon le manuel, sans attendre une identification parfaite des gouttes.

**Vérification personnelle :** pouvez-vous expliquer pourquoi « le bord d’attaque est propre » ne prouve pas « l’avion est protégé partout » ? Le premier constat ne porte que sur une zone ; la conclusion étend abusivement son périmètre.

## Comprendre les effets

### Une dégradation de forme, pas seulement de masse

Rugosité et déformation du profil perturbent l’écoulement. La traînée peut augmenter et la portance maximale diminuer ; les caractéristiques de décrochage peuvent changer. La masse de glace ne décrit donc pas à elle seule le problème. Une faible épaisseur visible ne permet pas de calculer une marge de sécurité.

**Cas guidé :** à altitude, configuration et puissance inchangées, la vitesse diminue pendant une accumulation observée. Une augmentation de traînée est une explication cohérente à vérifier. Cette tendance ne donne pas une nouvelle vitesse de décrochage : il manque les données de l’avion. Recouper les indications et appliquer les procédures, sans inventer une majoration universelle en nœuds.

### Un paramètre stable peut masquer la tendance

Le pilote automatique peut maintenir l’altitude alors que les marges se dégradent. L’altitude stable ne mesure ni l’état de surface ni la marge de vitesse. Surveiller les paramètres et respecter les limitations d’utilisation du pilote automatique propres à l’avion ; ce chapitre ne prescrit pas de procédure universelle de déconnexion ou de récupération.

Sondes, hélices, entrées d’air et empennages peuvent aussi être affectés. Un pitot chauffé ne démontre pas la protection de l’aile. Une IAS cohérente peut coexister avec une aérodynamique dégradée. Ne pas transposer indistinctement une procédure de décrochage d’aile à une anomalie d’empennage : les actions viennent de la procédure adaptée à l’avion et aux symptômes.

## Préparer une sortie

### Comparer des options sous contraintes

L’antigivrage vise à prévenir l’accumulation ; le dégivrage à retirer le dépôt. Leur emploi dépend du système. Attendre arbitrairement une épaisseur ou transposer le cycle d’un autre avion n’est pas une méthode générale.

Commencer par éliminer les issues incompatibles avec relief, performances, limitations, météo ou carburant. Comparer ensuite le temps d’exposition des options restantes. Une clairance disponible ne démontre pas la faisabilité ; une trajectoire calculée ne constitue pas une clairance.

**Exemple guidé, profils fixes :** A conduit en air clair à 6 NM, à 6 500 ft, alors que le minimum applicable est 7 000 ft. B conduit en air clair à 18 NM, à 8 000 ft, avec le même minimum. GS 120 kt pour les deux ; toutes les autres contraintes sont vérifiées pour B. A demanderait 60 × 6/120 = 3 minutes mais viole le minimum. B demande 9 minutes et satisfait les données. Choisir d’abord le temps le plus court ferait retenir une option incompatible. Ces nombres ne sont pas une procédure opérationnelle.

### Réévaluer avec les observations

Si le dépôt contredit la prévision, actualiser la décision avec position, niveau, heure, évolution et effets observés. Un compte rendu ancien, à un autre niveau ou d’un autre avion ne garantit pas vos conditions. L’absence de compte rendu n’est pas une observation d’absence de glace.

**À restituer sans le cours :** séparer observation et interprétation ; expliquer pourquoi un système fonctionnel peut ne pas suffire ; éliminer une issue incompatible avant de comparer les temps ; préciser les données encore inconnues. Une réponse justifiée nomme les informations utilisées et les limites de sa conclusion.

### Exercice de transfert : ne pas laisser le temps décider seul
Dans un dossier nouveau, construire une ligne par option : altitude prévue et minimum, domaine de l''avion, météo jusqu''à la sortie, distance, GS, carburant nécessaire et disponible. Éliminer une option incompatible avant de classer les durées. Si une donnée manque, écrire « inconnue », pas « favorable ».

**Contre-exemple guidé :** C demande 7 minutes, mais ses performances de montée dans les conditions prévues ne sont pas établies ; D demande 11 minutes et ses contraintes sont vérifiées. Les seules durées ne démontrent pas que C est réalisable. La donnée à rechercher concerne précisément sa montée. Si les deux trajets sont admissibles selon les hypothèses, le temps peut aider à comparer l''exposition ; il ne quantifie pas à lui seul la gravité du dépôt. Les exercices suivants changent distances, vitesses et contraintes ; ils ne prescrivent pas de trajectoire réelle.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 050 comporte 63 questions en 90 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA AC 91-74B — mécanismes et effets du givrage, référence technique](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf)
- [FAA AIM 7 — dépôts et observations, référence technique](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html)
- [EASA Air Operations — conditions givrantes](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** Explain mechanisms and protection limits, distinguish observation from inference, and compare exits under altitude, fuel and performance constraints.

## Identify conditions

![IR_050_001](/illustrations/en/ir-050-001.svg)

### Objectives and method

Explain the mechanism before choosing an action: what do you observe, what can you conclude and what is missing? By the end, relate conditions to accumulation, distinguish protection from the approved envelope, and compare escape options. Examples are fictional; aircraft-specific actions come from its flight manual.

### Link water, temperature and exposure

A supercooled droplet remains liquid below 0 °C and may freeze on impact. Consider available liquid water, temperature, droplet size and exposure time together. Two areas at −5 °C need not present the same risk. This comparison concerns impact icing on the airframe, not every icing mechanism.

**Worked example:** at −6 °C, an aircraft crosses dry air, then a layer containing liquid droplets. Temperature remains unchanged but exposure changes. Comparing temperature alone misses the appearance of an ingredient for accumulation.

### Read a vertical profile

A warm layer can melt precipitation, which then enters a cold layer while remaining liquid. Positive surface temperature does not describe the entire flight path. The freezing level is a reference: an inversion may produce several crossings. Cross-check the profile, clouds, precipitation and observation validity.

**Self-check:** is “−8 °C at 7,000 ft” enough to quantify a deposit? No: liquid water, droplets, exposure and aircraft characteristics are among the missing inputs. A temperature favourable to the mechanism is not a measurement of accumulation.

## Distinguish deposits

### Describe before interpreting

Rime is generally opaque and rough: rapid freezing traps air. A more transparent deposit can form when water spreads before freezing: clear ice. Mixed ice combines characteristics of both. These descriptions explain a mechanism; they are not a universal ranking of danger.

Note deposit location, development and changes in aircraft behaviour. White does not mean harmless; hard to see does not mean absent. Partial observation cannot establish the condition of every surface.

### Large droplets and protected areas

Supercooled large droplets can reach areas aft of protected surfaces. Freezing rain or drizzle therefore requires particular attention to the approved envelope. Distinguish installed equipment, functioning equipment and conditions within limitations: none substitutes for the other two.

**Worked case:** de-icing clears its own area, but a band of ice appears farther aft. The observation is accumulation outside the protected area. Alone, it does not prove electrical failure: the system may function without controlling this exposure. Apply the relevant procedures and arrange an exit according to the manual without waiting for perfect droplet identification.

**Self-check:** why does “the leading edge is clear” not prove “the aircraft is protected everywhere”? The first observation covers one area; the conclusion unjustifiably extends its scope.

## Understand effects

### A change in shape, not just mass

Roughness and altered aerofoil shape disturb airflow. Drag may increase and maximum lift decrease; stall characteristics may change. Ice mass alone therefore does not describe the problem. A thin visible deposit cannot quantify a safety margin.

**Worked case:** at unchanged altitude, configuration and power, speed decreases during observed accumulation. Increased drag is a consistent explanation to check. The trend does not supply a new stall speed: aircraft data are missing. Cross-check indications and apply procedures rather than inventing a universal increment in knots.

### One stable parameter can hide the trend

Autopilot may maintain altitude while margins deteriorate. Stable altitude measures neither surface condition nor airspeed margin. Monitor parameters and respect aircraft-specific autopilot limitations; this chapter prescribes no universal disconnection or recovery procedure.

Probes, propellers, intakes and tail surfaces may also be affected. A heated pitot does not establish wing protection. Consistent IAS may coexist with degraded aerodynamics. Do not indiscriminately transfer a wing-stall procedure to a tailplane anomaly: use procedures appropriate to the aircraft and symptoms.

## Plan an exit

### Compare options against constraints

Anti-icing aims to prevent accumulation; de-icing removes deposits. Operation depends on system design. Arbitrarily waiting for a thickness or copying another aircraft’s cycle is not a general method.

First reject exits incompatible with terrain, performance, limitations, weather or fuel. Then compare exposure time for the remaining options. An available clearance does not establish feasibility; a calculated path is not a clearance.

**Worked example, fixed profiles:** A reaches clear air 6 NM away at 6,500 ft, but the applicable minimum is 7,000 ft. B reaches clear air 18 NM away at 8,000 ft with the same minimum. GS is 120 kt for both; all other constraints are verified for B. A would take 60 × 6/120 = 3 minutes but violates the minimum. B takes 9 minutes and meets the inputs. Selecting the shortest time first would favour an incompatible option. These numbers are not an operational procedure.

### Reassess using observations

If accumulation contradicts the forecast, update the decision using position, level, time, trend and observed effects. An old report, another level or another aircraft cannot guarantee your conditions. No report is not an observation of no ice.

**Recall without the lesson:** separate observation and interpretation; explain why functioning equipment may not suffice; reject an incompatible exit before comparing times; identify missing information. A justified answer names the inputs used and the limits of its conclusion.

### Transfer exercise: time alone must not decide
For a new brief, create one row per option: planned altitude and minimum, aircraft approval, weather to exit, distance, GS, required and available fuel. Eliminate an incompatible option before ranking durations. Mark missing information “unknown”, not “favourable”.

**Worked counterexample:** C takes seven minutes but climb performance in the expected conditions is unestablished; D takes eleven minutes with verified constraints. Durations alone do not establish C''s feasibility. The missing evidence concerns its climb. If both routes are admissible under the assumptions, time can help compare exposure; it does not alone quantify deposit severity. The following exercises change distances, speeds and constraints; they do not prescribe real trajectories.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 050 has 63 questions in 90 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf)
- [Reference 4](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html)
- [Reference 5](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 50, '["IR", "mcq-four-options"]', '["Expliquer les mécanismes et limites de protection, distinguer observation et conclusion, puis comparer des sorties sous contraintes d’altitude, de carburant et de performances."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc5199-0000-4000-8000-000038cc5199', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Identifier les conditions', 3, 3, 'Deux segments sont à −6 °C : A en air sec sans précipitations, B dans un nuage contenant des gouttes liquides. Pour le givrage de cellule par impact, quelle comparaison est justifiée ?', 'Two legs are at −6 °C: A in dry air without precipitation, B in cloud containing liquid droplets. Which comparison is justified for impact icing on the airframe?', '["B fournit l’eau liquide nécessaire ; la température seule ne suffit pas", "Le risque est identique puisque la température est identique", "A présente le plus de risque car l’air sec refroidit davantage", "B présente un risque seulement après congélation des gouttes en cristaux"]', '["B supplies the required liquid water; temperature alone is insufficient", "Risk is identical because temperature is identical", "A presents greater risk because dry air cools more", "B poses a risk only after droplets freeze into crystals"]', 'B fournit l’eau liquide nécessaire ; la température seule ne suffit pas', 'La différence utile est l’eau liquide en B. Les gouttes peuvent rester liquides sous 0 °C puis geler à l’impact. Une égalité de température ne donne pas une égalité d’exposition ; attendre des cristaux confond l’état avant et après congélation.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The useful difference is liquid water in B. Droplets may remain liquid below freezing, then freeze on impact. Equal temperature does not mean equal exposure; waiting for crystals confuses states before and after freezing.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc519a-0000-4000-8000-000038cc519a', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Identifier les conditions', 3, 3, 'L’isotherme 0 °C est prévu à 5 000 ft, mais un profil local révèle une inversion. Quelle information évalue le mieux une couche à 7 000 ft ?', 'The freezing level is forecast at 5,000 ft, but a local profile shows an inversion. Which information best assesses a layer at 7,000 ft?', '["Un gradient standard appliqué uniquement aux 2 000 ft d’écart", "La température au sol extrapolée sans considérer l’inversion", "La première altitude de 0 °C prise comme frontière unique", "Le profil de température et l’eau liquide à ce niveau"]', '["A standard lapse rate applied only to the 2,000 ft difference", "Surface temperature extrapolated without considering the inversion", "The first 0 °C altitude treated as the only boundary", "Temperature profile and liquid water at that level"]', 'Le profil de température et l’eau liquide à ce niveau', 'L’inversion peut produire plusieurs passages à 0 °C. Il faut examiner la couche visée, avec son eau liquide. Les autres choix remplacent le profil réel par une simplification qui écarte précisément la donnée nouvelle.

![IR_050_001](/illustrations/ir-050-001.svg)', 'An inversion may produce several crossings of 0 °C. Examine the target layer and its liquid water. The other choices replace the actual profile with a simplification that discards the new evidence.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc519b-0000-4000-8000-000038cc519b', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Identifier les conditions', 3, 3, 'Deux observations à −5 °C : A, dix minutes dans un nuage ; B, cinq minutes dans un autre. Quelle donnée supplémentaire est nécessaire pour comparer les dépôts, à avion identique ?', 'Two observations at −5 °C: A, ten minutes in cloud; B, five minutes in another cloud. What additional data is needed to compare deposits on the same aircraft type?', '["Seulement l''égalité de température", "Seulement l''altitude pression de chaque vol", "Eau liquide et caractéristiques des gouttes dans chaque nuage", "Seulement la durée totale déjà fournie"]', '["Only the equal temperature", "Only each flight''s pressure altitude", "Liquid water and droplet characteristics in each cloud", "Only the total duration already supplied"]', 'Eau liquide et caractéristiques des gouttes dans chaque nuage', 'L''exposition est plus longue en A mais les nuages ne sont pas caractérisés. Une accumulation dépend aussi de l''eau et des gouttes ; ni température égale ni altitude seule ne rend les taux de dépôt comparables.

![IR_050_001](/illustrations/ir-050-001.svg)', 'Exposure is longer in A, but the clouds are uncharacterised. Accumulation also depends on water and droplets; equal temperature or altitude alone cannot establish comparable deposition rates.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc519c-0000-4000-8000-000038cc519c', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Identifier les conditions', 3, 3, 'De la pluie traverse une couche positive puis une couche sous 0 °C en restant liquide. Quelle interprétation décrit le danger d’impact ?', 'Rain crosses an above-freezing layer, then a subzero layer while remaining liquid. Which interpretation describes the impact hazard?', '["Le risque dépend uniquement de la température à l’aérodrome", "Les gouttes surfondues peuvent geler sur les surfaces rencontrées", "La couche chaude supprime le risque dans la couche froide suivante", "La pluie devient nécessairement neige dès le passage sous 0 °C"]', '["Risk depends only on temperature at the aerodrome", "Supercooled drops may freeze on surfaces they strike", "The warm layer removes risk in the following cold layer", "Rain necessarily becomes snow as soon as it crosses below 0 °C"]', 'Les gouttes surfondues peuvent geler sur les surfaces rencontrées', 'L’eau reste liquide d’après l’énoncé : elle est surfondue dans la couche froide. La couche chaude précédente ne protège pas la suite du trajet. La température au sol ne décrit pas ce profil vertical.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The stem says the water remains liquid: it is supercooled in the cold layer. The preceding warm layer does not protect the rest of the route. Surface temperature does not describe this vertical profile.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc555e-0000-4000-8000-000038cc555e', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Distinguer les dépôts', 3, 3, 'Un dépôt devient blanc, opaque et rugueux. Quel mécanisme est le plus compatible avec cette observation ?', 'A deposit becomes white, opaque and rough. Which mechanism best matches this observation?', '["Une congélation rapide emprisonnant de l’air", "Un étalement prolongé avant congélation donnant surtout une couche transparente", "Une fonte complète suivie d’évaporation sans dépôt", "Une condensation liquide restant au-dessus de 0 °C"]', '["Rapid freezing trapping air", "Prolonged spreading before freezing, mainly producing a transparent layer", "Complete melting followed by evaporation without a deposit", "Liquid condensation remaining above 0 °C"]', 'Une congélation rapide emprisonnant de l’air', 'L’aspect évoque le givre blanc. L’étalement avant congélation correspond plutôt au verglas. Identifier le mécanisme n’autorise pas à classer le dépôt comme bénin : position, forme et effets restent à examiner.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The appearance suggests rime. Spreading before freezing is more characteristic of clear ice. Identifying the mechanism does not make the deposit harmless: location, shape and effects still matter.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc555f-0000-4000-8000-000038cc555f', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Distinguer les dépôts', 3, 3, 'Un dépôt transparent est difficile à distinguer sur une surface mal éclairée. Quelle conclusion est fondée ?', 'A transparent deposit is difficult to distinguish on a poorly lit surface. Which conclusion is justified?', '["Une faible visibilité du dépôt indique une faible accumulation", "Un dépôt transparent est moins dangereux à toute épaisseur", "L’absence de rugosité visible prouve le maintien du profil initial", "La visibilité du dépôt ne quantifie pas sa gravité"]', '["Poor deposit visibility indicates little accumulation", "A transparent deposit is less hazardous at every thickness", "No visible roughness proves the original profile is maintained", "Deposit visibility does not quantify severity"]', 'La visibilité du dépôt ne quantifie pas sa gravité', 'Éclairage et aspect limitent l’observation. Celle-ci ne mesure ni épaisseur, ni géométrie, ni effets. Les autres propositions transforment une difficulté de détection en preuve de sécurité ; il faut poursuivre la surveillance adaptée.

![IR_050_001](/illustrations/ir-050-001.svg)', 'Lighting and appearance limit observation. It measures neither thickness, geometry nor effects. The other choices turn detection difficulty into evidence of safety; appropriate monitoring must continue.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc5560-0000-4000-8000-000038cc5560', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Distinguer les dépôts', 3, 3, 'Le dégivrage nettoie sa zone, mais une bande de glace apparaît derrière la surface protégée. Quelle interprétation doit guider la réévaluation ?', 'De-icing clears its own area, but a band of ice appears aft of the protected surface. Which interpretation should guide reassessment?', '["La bande prouve nécessairement une panne électrique du dégivrage", "La protection des sondes compense cette accumulation", "L’accumulation peut dépasser la zone que le système protège", "Le nettoyage du bord d’attaque prouve la maîtrise du dépôt total"]', '["The band necessarily proves an electrical de-icing failure", "Probe protection compensates for this accumulation", "Accumulation may extend beyond the area protected by the system", "A clear leading edge proves control of the entire deposit"]', 'L’accumulation peut dépasser la zone que le système protège', 'Le système peut fonctionner localement sans maîtriser les zones arrière. Appliquer les procédures et réévaluer la sortie ; cette observation ne diagnostique pas à elle seule une panne électrique ni un type exact de gouttes.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The system may work locally without controlling aft areas. Apply procedures and reassess the exit; this observation alone diagnoses neither electrical failure nor an exact droplet type.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc5561-0000-4000-8000-000038cc5561', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Distinguer les dépôts', 3, 3, 'Exercice de préparation : le manuel de l’avion exclut la pluie verglaçante. Le trajet prévu en rencontre, mais tous les équipements fonctionnent. Quelle décision respecte ces données ?', 'Planning exercise: the aircraft manual excludes freezing rain. The planned route encounters it, but all equipment works. Which decision respects these inputs?', '["Remplacer la restriction par un compte rendu favorable d’un autre type d’avion", "Modifier le projet pour éviter les conditions exclues", "Garder le trajet en activant tous les équipements plus tôt", "Garder le trajet si l’exposition dure moins de cinq minutes"]', '["Replace the restriction with a favourable report from another aircraft type", "Change the plan to avoid the excluded conditions", "Keep the route and activate all equipment earlier", "Keep the route if exposure lasts under five minutes"]', 'Modifier le projet pour éviter les conditions exclues', 'La restriction est explicite : équipement fonctionnel ne signifie pas domaine illimité. Ni un délai inventé de cinq minutes ni l’expérience d’un autre avion ne modifient ce manuel. La décision se prend ici avant exposition.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The restriction is explicit: functioning equipment does not mean an unlimited envelope. Neither an invented five-minute allowance nor another aircraft’s experience changes the manual. This decision is made before exposure.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc5923-0000-4000-8000-000038cc5923', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Comprendre les effets', 3, 3, 'En accumulation observée, altitude, configuration et puissance restent constantes tandis que l''IAS baisse. Quel raisonnement distingue effet possible et preuve ?', 'During observed accumulation, altitude, configuration and power stay constant while IAS falls. Which reasoning separates a possible effect from proof?', '["Une hausse de traînée est cohérente, à recouper avec les autres paramètres", "La baisse d''IAS mesure directement la nouvelle vitesse de décrochage", "La baisse d''IAS quantifie à elle seule la masse de glace", "L''altitude constante prouve que la portance maximale est inchangée"]', '["Increased drag is consistent and needs cross-checking", "Falling IAS directly measures the new stall speed", "Falling IAS alone quantifies ice mass", "Constant altitude proves maximum lift is unchanged"]', 'Une hausse de traînée est cohérente, à recouper avec les autres paramètres', 'La tendance est compatible avec une augmentation de traînée mais ne fournit ni vitesse de décrochage ni masse déposée. Maintenir la portance nécessaire au palier ne mesure pas la portance maximale disponible.

![IR_050_001](/illustrations/ir-icing-effects.svg)', 'The trend is consistent with increased drag but supplies neither stall speed nor deposited mass. Maintaining lift needed for level flight does not measure maximum available lift.

![IR_050_001](/illustrations/en/ir-icing-effects.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('38cc5924-0000-4000-8000-000038cc5924', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Comprendre les effets', 3, 3, 'Sous pilote automatique, l’altitude reste stable mais l’IAS décroît pendant une accumulation. Que démontre l’altitude stable ?', 'On autopilot, altitude remains stable but IAS decreases during accumulation. What does stable altitude establish?', '["Une marge au décrochage constante", "L’absence d’effet aérodynamique puisque la trajectoire est tenue", "L’efficacité de tous les dispositifs de protection", "Seulement le maintien d’altitude observé, pas celui des marges"]', '["A constant stall margin", "No aerodynamic effect because the flight path is maintained", "Effectiveness of all protection systems", "Only observed altitude holding, not preservation of margins"]', 'Seulement le maintien d’altitude observé, pas celui des marges', 'Un paramètre maintenu peut masquer la tendance des autres. La baisse d’IAS doit être recoupée et traitée selon les procédures de l’avion. L’altitude ne mesure ni le dépôt ni la marge de vitesse.

![IR_050_001](/illustrations/ir-icing-effects.svg)', 'One maintained parameter can hide trends in others. Decreasing IAS must be cross-checked and handled under aircraft procedures. Altitude measures neither accumulation nor airspeed margin.

![IR_050_001](/illustrations/en/ir-icing-effects.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('60beca94-0000-4000-8000-000060beca94', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Comprendre les effets', 3, 3, 'Deux chaînes IAS indépendantes concordent et les sondes sont chauffées. Une aile présente une contamination visible. Quelle question reste non résolue par cet accord instrumental ?', 'Two independent IAS chains agree and probes are heated. A wing is visibly contaminated. Which question remains unresolved by instrument agreement?', '["La présence de contamination signalée dans l''énoncé", "La valeur numérique affichée par chaque chaîne", "La marge aérodynamique de l''aile contaminée", "La concordance actuelle entre les deux IAS"]', '["Presence of the stated visible contamination", "The numerical value displayed by each chain", "Aerodynamic margin of the contaminated wing", "Current agreement between both IAS values"]', 'La marge aérodynamique de l''aile contaminée', 'L''accord renseigne sur la cohérence des mesures, pas sur la portance maximale du profil contaminé. Les autres propositions sont des observations déjà données, non l''inconnue à préserver dans le raisonnement.

![IR_050_001](/illustrations/ir-icing-effects.svg)', 'Agreement informs measurement consistency, not the contaminated aerofoil''s maximum lift. The other choices are already supplied observations, not the remaining unknown.

![IR_050_001](/illustrations/en/ir-icing-effects.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('60bf3ef4-0000-4000-8000-000060bf3ef4', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Préparer une sortie', 3, 3, 'Un manuel prescrit l’activation d’un système avant l’entrée dans les conditions concernées. Quel raisonnement respecte la consigne ?', 'A manual requires system activation before entering the relevant conditions. Which reasoning respects the instruction?', '["Retarder l’activation jusqu’à une baisse mesurable de vitesse", "Prévenir l’accumulation en suivant le déclenchement prescrit", "Attendre une épaisseur visible pour confirmer l’utilité du système", "Transposer le cycle d’un autre avion équipé de boudins"]', '["Delay activation until measurable speed loss", "Prevent accumulation using the prescribed activation trigger", "Wait for visible thickness to confirm the system is useful", "Copy the cycle from another aircraft equipped with boots"]', 'Prévenir l’accumulation en suivant le déclenchement prescrit', 'Le déclenchement est fourni : ne pas le remplacer par un seuil personnel. Attendre glace ou perte de vitesse transforme la prévention en réaction tardive. Les systèmes n’ont pas tous les mêmes procédures.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The activation trigger is supplied: do not replace it with a personal threshold. Waiting for ice or speed loss turns prevention into a late reaction. Different systems need not use the same procedures.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('60bf3ef5-0000-4000-8000-000060bf3ef5', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Préparer une sortie', 3, 3, 'La prévision annonçait peu de risque, mais une accumulation nouvelle s’étend hors des zones protégées. Quel élément impose de réexaminer le plan ?', 'The forecast suggested little risk, but new accumulation extends beyond protected areas. Which evidence calls for reassessment of the plan?', '["L’observation actuelle et son évolution sur cet avion", "L’absence de signalement une heure auparavant", "Le seul classement peu risqué retenu au briefing", "Le fonctionnement apparent du système dans sa zone"]', '["Current observation and its trend on this aircraft", "No report one hour earlier", "Only the low-risk classification used in the briefing", "The system apparently working in its own area"]', 'L’observation actuelle et son évolution sur cet avion', 'L’observation remet en cause les hypothèses du plan. Appliquer les procédures et réévaluer la sortie sans attendre une nouvelle prévision. Un système actif et un ancien compte rendu ne neutralisent pas le dépôt constaté.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The observation challenges assumptions behind the plan. Apply procedures and reassess the exit without waiting for a new forecast. An active system and an old report do not negate the deposit observed.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('60bf3ef6-0000-4000-8000-000060bf3ef6', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Préparer une sortie', 3, 3, 'Sorties fictives, profils fixes : A 12 NM à GS 120 kt, altitude 6 500 ft/minimum 7 000 ; B 21 NM à GS 140 kt, 8 000/7 000 ; C 16 NM à GS 120 kt, 8 000/7 000, consommation 10 kg. Carburant utilisable pour ces segments après protection des besoins ultérieurs : 8 kg ; B consomme 7 kg. Météo, performances et autres contraintes vérifiées. Quelle option satisfait altitude et carburant ?

![IR_050_001](/illustrations/ir-050-001.svg)', 'Fictional exits, fixed profiles: A 12 NM at GS 120 kt, altitude 6,500 ft/minimum 7,000; B 21 NM at GS 140 kt, 8,000/7,000; C 16 NM at GS 120 kt, 8,000/7,000, consumption 10 kg. Fuel usable for these segments after protecting later requirements: 8 kg; B uses 7 kg. Weather, performance and other constraints checked. Which meets altitude and fuel limits?

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["A, 6 minutes", "C, 8 minutes", "B, 21 minutes", "B, 9 minutes"]', '["A, 6 minutes", "C, 8 minutes", "B, 21 minutes", "B, 9 minutes"]', 'B, 9 minutes', 'A viole le minimum ; C exige 10 kg pour 8 disponibles. B respecte les deux contraintes et demande 60 × 21/140 = 9 minutes. La durée la plus courte n''est pas la première sélection ; les besoins ultérieurs sont protégés par hypothèse, pas supposés nuls.

![IR_050_001](/illustrations/ir-050-001.svg)', 'A violates the minimum; C needs 10 kg with 8 available. B meets both constraints and takes 60 × 21/140 = 9 minutes. Shortest time is not the first filter; later fuel requirements are protected by assumption, not assumed zero.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('60bf3ef7-0000-4000-8000-000060bf3ef7', '272998f6-0000-4000-8000-0000272998f6', 'IR', 'meteorology', 'meteorology', 'Préparer une sortie', 3, 3, 'Route A sort du nuage en 5 minutes mais exige une montée dont la faisabilité en conditions givrantes n''est pas établie. B sort en 10 minutes avec contraintes vérifiées. Que manque-t-il pour comparer A comme option admissible ?', 'Route A exits cloud in five minutes but requires a climb whose feasibility in icing is unestablished. B exits in ten minutes with constraints checked. What is missing before treating A as admissible?', '["Un compte rendu favorable d''un autre avion à un autre niveau", "La confirmation que cinq minutes sont inférieures à dix", "La capacité de montée de cet avion dans ces conditions", "Un calcul plus précis des cinq minutes seulement"]', '["A favourable report from another aircraft at another level", "Confirmation that five minutes is less than ten", "This aircraft''s climb capability in those conditions", "Only a more precise five-minute calculation"]', 'La capacité de montée de cet avion dans ces conditions', 'La contrainte inconnue est la montée. Une durée avantageuse ou un compte rendu non représentatif ne l''établit pas. L''exercice ne demande pas d''inventer une performance ; conserver explicitement cette incertitude avant de comparer les options.

![IR_050_001](/illustrations/ir-050-001.svg)', 'The unknown constraint is climb capability. A shorter duration or unrepresentative report does not establish it. Do not invent performance; retain the uncertainty before comparing options.

![IR_050_001](/illustrations/en/ir-050-001.svg)', '["IR", "exam-mcq", "exam-subject:050"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'VOR et distance oblique DME', 'VOR and DME slant range', '**Objectif :** L''élève peut reconstruire radial et route sélectionnée, calculer une distance horizontale avec la bonne référence verticale et identifier les conclusions qu''un VOR/DME ne permet pas.

## Radial et route vers la station

![IR_062_001](/illustrations/ir-062-001.svg)

Un radial VOR est une direction depuis la station, généralement référencée au nord magnétique de la station. Un avion à l’est sur le radial 090 peut suivre une route 270 vers la station : radial et route suivie sont différents. Le cap dépend aussi du vent. Pour les exercices, tous les angles utilisent la même référence magnétique, sans écart de déclinaison entre avion et station. Identifier la station, vérifier sa disponibilité et la validité des indications avant emploi.

### Dessiner avant de choisir un cap
Tracer d''abord station → avion : c''est le radial. Inverser cette direction donne la route vers la station, sous la référence magnétique commune de l''exercice. Normaliser dans un tour complet. Le cap peut être différent pour corriger le vent ; il ne redéfinit pas le radial sur lequel l''avion se trouve. Un même cap est compatible avec plusieurs positions autour de la station.

**Méthode guidée :** marquer la position, tracer la route souhaitée, puis seulement envisager le cap de correction. Avec le vent inconnu, on peut déterminer une route géométrique sans déterminer le cap nécessaire.

## Interpréter TO/FROM

Sur le radial 090 et exactement sur l’axe, OBS 090 donne FROM ; OBS 270 donne TO, hors zone d’ambiguïté et avec signal valide. TO/FROM se rapporte à la route sélectionnée et à la position, pas au cap instantané. Une aiguille centrée ne prouve donc pas que l’avion se dirige vers la station. Vérifier ensemble route sélectionnée, drapeau TO/FROM, position et suivi de route. Ne pas déduire une autorisation de procédure de la seule présence d’un signal.

### Ce que TO/FROM compare
Sur l''axe sélectionné et hors ambiguïté, TO signifie que suivre la direction sélectionnée conduirait vers la station ; FROM correspond à la direction qui en éloigne. La question porte sur cette géométrie, pas sur ce que fait réellement l''avion. Changer seulement le cap ne change pas immédiatement la position ni l''OBS ; inverser l''OBS peut en revanche inverser TO/FROM à position fixe.

Une aiguille centrée situe l''avion sur la ligne sélectionnée dans les hypothèses fournies ; elle ne prouve ni le sens de déplacement ni l''identité de la station. Les exercices d''axe centré ne justifient pas une interprétation générale d''une aiguille déviée ou de la zone de passage station.

## Calculer la distance oblique

Le DME mesure la distance oblique entre les antennes. Dans le modèle géométrique local : s² = d² + h², avec s distance DME, d distance horizontale et h différence de hauteur entre avion et station, toutes dans la même unité. Exemple fictif : d = 3,1 NM et h = 0,85 NM donnent s ≈ 3,214 NM, arrondi au millième. À la verticale, s = h, pas zéro. Pour convertir la hauteur, utiliser 1 NM = 6 076 ft environ ; soustraire l’altitude de la station à celle de l’avion. Les arrondis de cet exercice ne sont pas une spécification de précision du récepteur.

### Retrouver la distance horizontale
La distance oblique est l''hypoténuse, donc jamais plus petite que la hauteur relative dans ce modèle. Pour chercher la distance horizontale : d = √(s² − h²), après conversion de h en NM. Soustraire directement h à s traite à tort un triangle comme une ligne.

Exemple guidé ci-dessus : 3,1² + 0,85² = 9,61 + 0,7225 = 10,3325 ; s = √10,3325 ≈ 3,214 NM. Pour vérifier sans perdre de précision, conserver s² = 10,3325 : 10,3325 − 0,7225 = 9,61, puis √9,61 = 3,1 NM. Ne pas réinjecter une distance prématurément arrondie comme si elle était exacte. La hauteur relative vient de l''altitude avion moins l''altitude de la station, pas de l''altitude AMSL seule. Dans les exercices, ces altitudes sont géométriques, de même référence ; erreurs et courbure terrestre sont négligées. Un radicand négatif indique des données ou hypothèses incompatibles, pas une distance horizontale négative.

## Reconnaître les limites

L’écart entre distance oblique et horizontale est surtout sensible près de la verticale et à grande hauteur relative. Le DME ne donne pas un cap. L’affichage de vitesse dérivé de la variation de distance ne représente pas nécessairement la vitesse sol : en arc à distance constante, l’avion se déplace alors que la distance varie peu. Même en route vers la station, l’effet de distance oblique devient important près de celle-ci. Un DME d’approche peut être installé ailleurs qu’au seuil : utiliser la référence publiée. Les principes techniques sont universels ; les procédures et autorisations restent celles du cadre EASA et des publications applicables.

### Interpréter un rapprochement et une référence
À hauteur constante, approcher la station réduit la distance horizontale, mais la composante verticale subsiste : le DME ne tend pas vers zéro au passage à la verticale. Pour une même hauteur, son écart relatif à l''horizontale devient plus important près de la station.

Le déplacement tangent à un arc peut laisser la distance constante : variation DME faible et vitesse sol élevée peuvent coexister. Il faut d''autres informations pour déduire la vitesse sol. Enfin, pour passer d''une distance station à une distance seuil, placer les points sur un croquis et traiter la hauteur ; n''appliquer aucun décalage fixe sans géométrie et référence publiées. Une identification incorrecte ne devient pas correcte parce que la distance paraît plausible.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 062 comporte 44 questions en 60 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA AIM — principes techniques VOR/DME uniquement](https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can reconstruct radial and selected course, calculate horizontal distance using the correct vertical reference and identify conclusions that VOR/DME indications do not support.

## Radial and course to the station

![IR_062_001](/illustrations/en/ir-062-001.svg)

A VOR radial is a direction from the station, normally referenced to station magnetic north. An aircraft east of the station on radial 090 can track 270 towards it: radial and flown course differ. Heading also depends on wind. Exercise angles use the same magnetic reference, with no variation difference between aircraft and station. Identify the station and check availability and indication validity before use.

### Draw before choosing a heading
First draw station → aircraft: that is the radial. Reverse that direction to obtain the inbound course under the exercise''s common magnetic reference. Normalise within a full circle. Heading may differ to correct for wind; it does not redefine the radial occupied. The same heading is compatible with several positions around the station.

**Guided method:** mark position, draw the intended track, then consider a wind-correction heading. With wind unknown, a geometric course can be determined without determining the required heading.

## Interpret TO/FROM

On radial 090 and exactly on the course line, OBS 090 gives FROM; OBS 270 gives TO, outside ambiguity areas with a valid signal. TO/FROM relates to selected course and position, not instantaneous heading. A centred needle therefore does not prove the aircraft is moving towards the station. Cross-check selected course, TO/FROM flag, position and tracking. Signal reception alone does not authorise a procedure.

### What TO/FROM compares
On the selected line and outside ambiguity areas, TO means following the selected direction would lead towards the station; FROM corresponds to the direction leading away. This describes geometry, not actual aircraft movement. Changing heading alone does not immediately change position or OBS; reversing OBS can reverse TO/FROM at fixed position.

A centred needle places the aircraft on the selected line under the supplied assumptions; it proves neither direction of motion nor station identity. These centred-line exercises do not establish a general interpretation of deflected needles or station-passage ambiguity.

## Calculate slant range

DME measures slant range between antennas. In the local geometric model: s² = d² + h², where s is DME range, d horizontal distance and h aircraft-to-station height difference, all in the same unit. Fictional example: d = 3.1 NM and h = 0.85 NM give s ≈ 3.214 NM, rounded to three decimal places. Directly overhead, s = h, not zero. For height conversion use approximately 1 NM = 6,076 ft; subtract station elevation from aircraft altitude. Exercise rounding is not a receiver accuracy specification.

### Recover horizontal distance
Slant range is the hypotenuse, so it cannot be smaller than relative height in this model. To find horizontal distance: d = √(s² − h²), after converting h to NM. Directly subtracting h from s treats a triangle as a straight line.

For the worked example above: 3.1² + 0.85² = 9.61 + 0.7225 = 10.3325; s = √10.3325 ≈ 3.214 NM. Check without losing precision by retaining s² = 10.3325: 10.3325 − 0.7225 = 9.61, then √9.61 = 3.1 NM. Do not feed a prematurely rounded distance back into the calculation as if exact. Relative height is aircraft altitude minus station elevation, not AMSL altitude alone. Exercise altitudes are geometric, use the same reference and neglect errors and Earth curvature. A negative radicand indicates incompatible inputs or assumptions, not negative horizontal distance.

## Recognise limitations

Slant-versus-horizontal difference is most noticeable near overhead and at large relative height. DME does not provide heading. Speed derived from changing range need not equal groundspeed: on a constant-range arc, the aircraft moves while range changes little. Even when tracking towards the station, slant geometry matters close to it. An approach DME may be located away from the threshold: use the published reference. Technical principles are universal; procedures and approvals remain those of the EASA framework and applicable publications.

### Interpret closure and reference
At constant height, approaching the station reduces horizontal distance but the vertical component remains: DME does not tend to zero directly overhead. For the same height, its relative difference from horizontal distance grows near the station.

Tangential motion along an arc can leave range unchanged: low DME range rate can coexist with high groundspeed. Other information is needed to infer groundspeed. Finally, to convert station distance into threshold distance, plot the points and account for height; apply no fixed offset without geometry and a published reference. Incorrect identification does not become correct because range looks plausible.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 062 has 44 questions in 60 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 50, '["IR", "mcq-four-options"]', '["L''élève peut reconstruire radial et route sélectionnée, calculer une distance horizontale avec la bonne référence verticale et identifier les conclusions qu''un VOR/DME ne permet pas."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('4184727b-0000-4000-8000-00004184727b', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Calculer la distance oblique', 3, 3, 'Annexe géométrique : altitudes géométriques de même référence, 1 NM = 6 076 ft ; erreurs négligées. Quelle distance horizontale sépare avion et station ?

![IR_062_001](/illustrations/ir-062-001-exercise.svg)', 'Geometry annex: geometric altitudes using the same reference, 1 NM = 6,076 ft; errors neglected. What horizontal distance separates aircraft and station?

![IR_062_001](/illustrations/en/ir-062-001-exercise.svg)', '["2,6 NM", "2,79 NM", "2,4 NM", "1,6 NM"]', '["2.6 NM", "2.79 NM", "2.4 NM", "1.6 NM"]', '2,4 NM', 'Hauteur relative = 6 876−800 = 6 076 ft = 1 NM ; d = √(2,6²−1²) = √5,76 = 2,4 NM. 1,6 soustrait les longueurs ; 2,6 assimile oblique et horizontale ; 2,79 ajoute les carrés au lieu de retirer h². Le modèle ne fixe pas la précision réelle du récepteur.

![IR_062_001](/illustrations/ir-062-001.svg)', 'Relative height = 6,876−800 = 6,076 ft = 1 NM; d = √(2.6²−1²) = √5.76 = 2.4 NM. 1.6 subtracts lengths; 2.6 equates slant and horizontal ranges; 2.79 adds squares instead of subtracting h². The model does not specify actual receiver accuracy.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41846afa-0000-4000-8000-000041846afa', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Radial et route vers la station', 3, 3, 'Sur le radial 225, même référence magnétique, quelle route mène vers la station ?', 'On radial 225, using one magnetic reference, which course leads towards the station?', '["045°", "225°", "135°", "315°"]', '["045°", "225°", "135°", "315°"]', '045°', '225−180 = 045. 225 garde la direction sortante ; 135 et 315 effectuent un quart de tour, pas un demi-tour. La route est déterminée, le cap exige le vent.

![IR_062_001](/illustrations/ir-062-001.svg)', '225−180 = 045. 225 retains the outbound direction; 135 and 315 make a quarter-turn instead of a half-turn. Course is determined; heading requires wind.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41846afb-0000-4000-8000-000041846afb', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Radial et route vers la station', 3, 3, 'Signal identifié valide, aiguille centrée, OBS 315 et FROM, hors ambiguïté. Quelle donnée est établie ?', 'Identified valid signal, centred needle, OBS 315 and FROM, outside ambiguity. What is established?', '["Route réellement suivie égale à 315", "Position sur le radial 315", "Position sur le radial 135", "Cap de l’avion égal à 315"]', '["Actual ground track equals 315", "Position on radial 315", "Position on radial 135", "Aircraft heading equals 315"]', 'Position sur le radial 315', 'FROM sur l’axe 315 situe l’avion sur le radial 315. 135 correspondrait au côté opposé avec TO ; cap et route réelle ne sont pas donnés par cet indicateur. Un avion peut être sur cet axe sans le suivre.

![IR_062_001](/illustrations/ir-062-001.svg)', 'FROM on selected line 315 places the aircraft on radial 315. 135 would be the opposite side with TO; heading and actual track are not supplied by this indication. An aircraft can lie on the line without following it.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41846afc-0000-4000-8000-000041846afc', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Radial et route vers la station', 3, 3, 'Pour suivre une route magnétique 130 vers le VOR, le vent impose un cap 125. Quelle paire radial occupé / route sol correspond à l’axe entrant, références communes ?', 'To track magnetic course 130 towards the VOR, wind requires heading 125. Which occupied radial / ground track pair corresponds to the inbound line, using common references?', '["130 / 130", "305 / 125", "310 / 125", "310 / 130"]', '["130 / 130", "305 / 125", "310 / 125", "310 / 130"]', '310 / 130', 'L’axe entrant 130 est sur le radial réciproque 310. 130/130 confond radial et route entrante ; 305/125 construit l’axe à partir du cap ; 310/125 conserve le radial mais confond cap et route. La correction de vent ne change pas la définition du radial.

![IR_062_001](/illustrations/ir-062-001.svg)', 'Inbound 130 lies on reciprocal radial 310. 130/130 confuses radial with inbound track; 305/125 constructs the line from heading; 310/125 retains radial but substitutes heading for track. Wind correction does not change radial definition.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41846ebe-0000-4000-8000-000041846ebe', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Interpréter TO/FROM', 3, 3, 'Avion sur radial 055, OBS 235, aiguille centrée et signal valide hors ambiguïté. Cap instantané 060. Quelle lecture TO/FROM est cohérente ?', 'Aircraft on radial 055, OBS 235, centred needle and valid signal outside ambiguity. Instantaneous heading 060. Which TO/FROM interpretation is consistent?', '["OFF, car le cap diffère de la route sélectionnée", "TO, donc la distance station diminue effectivement", "TO, car la route sélectionnée mène vers la station", "FROM, car le nez pointe vers le secteur sortant"]', '["OFF, because heading differs from selected course", "TO, therefore actual station range is decreasing", "TO, because selected course leads towards the station", "FROM, because the nose points towards the outbound sector"]', 'TO, car la route sélectionnée mène vers la station', '235 est réciproque de 055 : TO décrit la géométrie sélectionnée. Le cap n’impose ni FROM ni OFF ; la distance réelle dépend du mouvement et du vent, pas du drapeau seul. Affirmer que la distance diminue ajoute une conclusion non démontrée.

![IR_062_001](/illustrations/ir-062-001.svg)', '235 is reciprocal to 055: TO describes selected geometry. Heading imposes neither FROM nor OFF; actual range depends on motion and wind, not the flag alone. Claiming that range decreases adds an unsupported conclusion.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41846ebf-0000-4000-8000-000041846ebf', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Interpréter TO/FROM', 3, 3, 'Position fixe sur radial 145, signal valide hors ambiguïté. L’OBS passe de 325 à 145 et reste centré. Quelle séquence attend-on ?', 'Fixed position on radial 145, valid signal outside ambiguity. OBS changes from 325 to 145 and remains centred. Which sequence is expected?', '["FROM puis FROM", "TO puis FROM", "FROM puis TO", "TO puis TO"]', '["FROM then FROM", "TO then FROM", "FROM then TO", "TO then TO"]', 'TO puis FROM', '325 sélectionne la direction entrante, 145 la sortante. FROM/TO inverse les deux références ; TO/TO et FROM/FROM ignorent le retournement de l’OBS. La position n’a pas changé, seule la direction sélectionnée a changé.

![IR_062_001](/illustrations/ir-062-001.svg)', '325 selects inbound, 145 outbound. FROM/TO reverses the references; TO/TO and FROM/FROM ignore OBS reversal. Position has not changed; selected direction has.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41846ec0-0000-4000-8000-000041846ec0', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Interpréter TO/FROM', 3, 3, 'Pendant un bref changement de cap, on néglige le déplacement. Position, OBS et signal restent inchangés hors ambiguïté. Quel effet attendre sur TO/FROM ?', 'During a brief heading change, displacement is neglected. Position, OBS and signal stay unchanged outside ambiguity. What happens to TO/FROM?', '["Il reste déterminé par la même géométrie", "Il s’inverse dès que le nez passe l’axe", "Il suit le sens instantané du virage", "Il devient OFF pendant la rotation"]', '["It remains determined by the same geometry", "It reverses as the nose crosses the line", "It follows the instantaneous turn direction", "It becomes OFF during rotation"]', 'Il reste déterminé par la même géométrie', 'Le cap seul n’entre pas dans la géométrie TO/FROM. Inversion au passage du nez et suivi du virage confondent attitude/orientation avec position ; OFF concerne une validité non perdue par hypothèse. Le déplacement est explicitement négligé.

![IR_062_001](/illustrations/ir-062-001.svg)', 'Heading alone does not enter TO/FROM geometry. Reversal as the nose crosses and following the turn confuse orientation with position; OFF concerns validity, which is retained by assumption. Displacement is explicitly neglected.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41847282-0000-4000-8000-000041847282', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Calculer la distance oblique', 3, 3, 'À la verticale : avion 5 278 ft AMSL géométriques, station 2 240 ft AMSL ; 1 NM = 6 076 ft. DME idéal ?', 'Directly overhead: aircraft geometric altitude 5,278 ft AMSL, station 2,240 ft AMSL; 1 NM = 6,076 ft. Ideal DME?', '["0,87 NM", "1,24 NM", "0 NM", "0,50 NM"]', '["0.87 NM", "1.24 NM", "0 NM", "0.50 NM"]', '0,50 NM', 'Écart vertical = 3 038 ft, soit 0,50 NM. 0,87 emploie l’altitude avion seule ; 1,24 ajoute l’altitude station ; zéro confond distance oblique et horizontale. À la verticale, l’horizontale est nulle, pas l’oblique.

![IR_062_001](/illustrations/ir-062-001.svg)', 'Vertical separation = 3,038 ft, or 0.50 NM. 0.87 uses aircraft altitude alone; 1.24 adds station elevation; zero confuses slant with horizontal range. Overhead horizontal distance is zero, not slant range.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41847283-0000-4000-8000-000041847283', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Calculer la distance oblique', 3, 3, 'DME idéal 6,5 NM, différence de hauteur 2,5 NM ; modèle local. Distance horizontale ?', 'Ideal DME 6.5 NM, height difference 2.5 NM; local model. Horizontal distance?', '["9 NM", "6 NM", "4 NM", "6,96 NM"]', '["9 NM", "6 NM", "4 NM", "6.96 NM"]', '6 NM', '√(6,5²−2,5²) = √36 = 6. 4 soustrait directement les longueurs ; 6,96 ajoute leurs carrés ; 9 ajoute les longueurs. Contrôle : 6²+2,5² redonne 6,5². La distance horizontale doit être inférieure à l’oblique.

![IR_062_001](/illustrations/ir-062-001.svg)', '√(6.5²−2.5²) = √36 = 6. 4 directly subtracts lengths; 6.96 adds their squares; 9 adds lengths. Check: 6²+2.5² returns 6.5². Horizontal distance must be below slant range.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('41847284-0000-4000-8000-000041847284', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Calculer la distance oblique', 3, 3, 'Un dossier donne DME 0,7 NM et hauteur relative géométrique 1,2 NM. Erreurs supposées nulles. Quelle réponse respecte le modèle ?', 'A dossier gives DME 0.7 NM and geometric relative height 1.2 NM. Errors assumed zero. Which response respects the model?', '["Retenir 1,9 NM en additionnant les distances", "Retenir 1,39 NM en ajoutant les carrés", "Revoir données et références avant de calculer d", "Retenir 0,5 NM en prenant la différence positive"]', '["Use 1.9 NM from adding distances", "Use 1.39 NM from adding squares", "Recheck inputs and references before calculating d", "Use 0.5 NM from the positive difference"]', 'Revoir données et références avant de calculer d', 's²−h² = 0,49−1,44 est négatif : l’hypoténuse ne peut pas être plus petite que h. La différence positive masque l’incompatibilité ; somme et somme des carrés emploient une mauvaise relation. Le dossier ne permet pas d’accuser un capteur précis.

![IR_062_001](/illustrations/ir-062-001.svg)', 's²−h² = 0.49−1.44 is negative: the hypotenuse cannot be smaller than h. Positive difference hides the incompatibility; sum and sum of squares use the wrong relation. The dossier does not identify a particular faulty sensor.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('6f09dd34-0000-4000-8000-00006f09dd34', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Calculer la distance oblique', 3, 3, 'Pour un calcul DME local, altitudes géométriques avion 10 500 ft et station 1 386 ft AMSL ; 1 NM = 6 076 ft. Quelle hauteur relative en NM ?', 'For a local DME calculation, geometric altitudes are aircraft 10,500 ft and station 1,386 ft AMSL; 1 NM = 6,076 ft. Relative height in NM?', '["1,73 NM", "1,96 NM", "0,23 NM", "1,50 NM"]', '["1.73 NM", "1.96 NM", "0.23 NM", "1.50 NM"]', '1,50 NM', '(10 500−1 386)/6 076 = 1,50. 1,73 oublie l’altitude station ; 1,96 l’ajoute ; 0,23 convertit la station seule. Les altitudes doivent partager une référence, et non une simple unité commune.

![IR_062_001](/illustrations/ir-062-001.svg)', '(10,500−1,386)/6,076 = 1.50. 1.73 omits station elevation; 1.96 adds it; 0.23 converts station elevation alone. Altitudes need a common reference, not merely a common unit.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('6f0a5194-0000-4000-8000-00006f0a5194', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Reconnaître les limites', 3, 3, 'Deux positions ont la même hauteur relative : A éloignée de la station, B proche de la verticale. Où l’assimilation DME = distance horizontale produit-elle le plus grand écart relatif ?', 'Two positions have equal relative height: A far from the station, B near overhead. Where does equating DME with horizontal distance create the greatest relative discrepancy?', '["En B, où la hauteur pèse davantage dans l’oblique", "En A, où la distance horizontale est plus grande", "Écart relatif identique, puisque la hauteur est identique", "En celle dont le cap pointe le plus vers la station"]', '["At B, where height contributes more to slant range", "At A, where horizontal distance is greater", "Equal relative discrepancy because height is equal", "At whichever has heading closest to the station"]', 'En B, où la hauteur pèse davantage dans l’oblique', 's/d = √(1+(h/d)²) : à h fixée, réduire d augmente le rapport. A confond longueur totale et proportion verticale ; égalité ignore le dénominateur ; le cap n’intervient pas dans ce triangle. À la verticale exacte, le rapport à d n’est plus défini.

![IR_062_001](/illustrations/ir-062-001.svg)', 's/d = √(1+(h/d)²): at fixed h, reducing d increases the ratio. A confuses total length with vertical proportion; equality ignores the denominator; heading is absent from this triangle. Exactly overhead, the ratio to d is undefined.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('6f0a5195-0000-4000-8000-00006f0a5195', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Reconnaître les limites', 3, 3, 'Arc DME de rayon constant, hauteur constante ; la distance affichée reste stable tandis que l’avion se déplace. Quelle grandeur peut être proche de zéro sans que la GS le soit ?', 'Constant-radius DME arc at constant height; displayed range stays stable while the aircraft moves. Which quantity can be near zero without GS being near zero?', '["La vitesse tangentielle le long de l’arc", "La vitesse air corrigée du vent tangentiel", "Le taux de variation de distance à la station", "La distance totale parcourue le long de l’arc"]', '["Tangential speed along the arc", "Airspeed corrected for tangential wind", "Rate of change of distance to the station", "Total distance travelled along the arc"]', 'Le taux de variation de distance à la station', 'Le DME voit le rapprochement/éloignement, pas toute la composante tangentielle. Distance parcourue et vitesse tangentielle restent non nulles dans le scénario ; corriger la vitesse air du vent donnerait le mouvement sol, pas la variation radiale seule. Une GS chiffrée exige d’autres données.

![IR_062_001](/illustrations/ir-062-001.svg)', 'DME sees closure/recession, not the entire tangential component. Travelled distance and tangential speed remain non-zero here; correcting airspeed for wind gives ground motion, not radial change alone. Numerical GS needs other data.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('6f0a5196-0000-4000-8000-00006f0a5196', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Reconnaître les limites', 3, 3, 'Géométrie fictive en ligne : avion, seuil, station DME dans cet ordre. Hauteur relative négligée ; DME 5,2 NM, station 0,8 NM au-delà du seuil. Distance avion-seuil ?', 'Fictional collinear geometry: aircraft, threshold, DME station in that order. Relative height neglected; DME 5.2 NM, station 0.8 NM beyond threshold. Aircraft-to-threshold distance?', '["4,4 NM", "6,0 NM", "5,2 NM", "0,8 NM"]', '["4.4 NM", "6.0 NM", "5.2 NM", "0.8 NM"]', '4,4 NM', '5,2 inclut avion-seuil puis seuil-station : retirer 0,8 donne 4,4. 6 ajoute un tronçon déjà inclus ; 5,2 ignore le décalage ; 0,8 ne mesure que seuil-station. Le résultat dépend de cet ordre des points et de la hauteur négligée, pas d’une correction universelle.

![IR_062_001](/illustrations/ir-062-001.svg)', '5.2 includes aircraft-to-threshold plus threshold-to-station: subtract 0.8 to get 4.4. 6 adds an included segment; 5.2 ignores offset; 0.8 measures threshold-to-station only. The result depends on point order and neglected height, not a universal correction.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('6f0a5197-0000-4000-8000-00006f0a5197', '28faa097-0000-4000-8000-000028faa097', 'IR', 'navigation', 'navigation', 'Reconnaître les limites', 3, 3, 'Avant utilisation, distance plausible et aiguille stable, mais identification reçue différente de celle du dossier. Quelle vérification résout l’incertitude prioritaire ?', 'Before use, range is plausible and needle stable, but received identification differs from the dossier. Which check addresses the primary uncertainty?', '["Conserver la sélection si TO/FROM concorde avec le cap", "Vérifier installation sélectionnée, identification et données publiées", "Comparer seulement la distance avec le temps de vol prévu", "Recentrer l’aiguille pour confirmer l’identité de l’installation"]', '["Retain selection if TO/FROM agrees with heading", "Check selected facility, identification and published information", "Compare only range with expected flight time", "Centre the needle to confirm facility identity"]', 'Vérifier installation sélectionnée, identification et données publiées', 'La discordance porte sur l’identité : vérifier sélection et publication avant de fonder la navigation dessus. Une distance cohérente peut appartenir à une autre station ; centrer une aiguille ne vérifie pas l’identité ; TO/FROM ne se valide pas par le cap. Aucun diagnostic unique de panne n’est fourni.

![IR_062_001](/illustrations/ir-062-001.svg)', 'The discrepancy concerns identity: check selection and publication before basing navigation on it. A plausible distance may belong to another station; centring a needle does not verify identity; heading does not validate TO/FROM. No unique failure diagnosis is provided.

![IR_062_001](/illustrations/en/ir-062-001.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'ILS : guidage et profil de descente', 'ILS: guidance and descent profile', '**Objectif :** L''élève peut relier indications ILS, références de hauteur et taux de descente, interpréter un profil nouveau et distinguer calcul géométrique, guidage valide et autorisation.

## Distinguer les guidages

![IR_062_002](/illustrations/ir-062-002.svg)

Le localizer fournit un guidage latéral vers l’axe publié ; le glide path fournit le guidage vertical. Leur réception n’est ni une clairance ni une preuve que toutes les conditions de l’approche sont remplies. Vérifier carte en vigueur, identification, source sélectionnée, disponibilité des équipements et minima applicables. Le DME donne une distance à son installation, pas nécessairement au seuil. Les indications et modes de l’avion doivent correspondre à la procédure préparée.

### Séparer information, mode et autorisation
Le localizer renseigne l''écart latéral ; le glide path renseigne l''écart vertical. Un calcul barométrique donne une altitude, un DME une distance : ni l''un ni l''autre ne constitue à lui seul le guidage vertical ILS. Une aiguille centrée décrit une indication à cet instant ; elle ne prouve pas que le mode de suivi est engagé, que l''installation est identifiée ou que l''approche est autorisée.

Avant d''interpréter une capture, vérifier source sélectionnée, validité, mode armé/actif et trajectoire. « Armé » attend les conditions de capture ; « actif » désigne le mode qui commande selon l''installation. Toujours utiliser les indications et procédures propres à l''avion.

## Comprendre la géométrie

Exercice de pente constante 3°, sans arrondi, avec 1 NM = 6 076 ft et tan 3° ≈ 0,0524. Le gain de hauteur par NM horizontal vaut environ 318 ft. À 5 NM du point de référence géométrique, la hauteur au-dessus de ce point est environ 1 590 ft. Une altitude AMSL exige d’ajouter l’altitude du point ; ce calcul ne remplace pas les altitudes de la carte. La hauteur de franchissement du seuil doit être traitée explicitement lorsque le seuil est la référence.

### Identifier l''origine du profil
Le point où un modèle de pente coupe l''horizontale n''est pas nécessairement le seuil. Pour un profil fictif dont la hauteur au seuil est donnée, écrire : altitude géométrique = altitude du seuil + hauteur du profil au seuil + distance horizontale au seuil × gradient. Le gradient est une variation de hauteur par distance, pas un taux par minute. Omettre la hauteur au seuil abaisse tout le profil ; omettre l''altitude du seuil confond hauteur et altitude.

Le modèle concerne un point géométrique de référence, pas la hauteur des roues. Dans un exercice inverse, retrancher altitude du seuil et hauteur au seuil avant de diviser par le gradient. Pour comparer un écart, calculer d''abord l''altitude modèle au même point : une altitude plus élevée signifie au-dessus du modèle, pas une instruction de rattrapage.

Ne remplacer une distance horizontale au seuil par une lecture DME que si la géométrie et les hypothèses le permettent. La source, la référence et la composante oblique restent à vérifier. Un calcul exact sur la mauvaise distance reste faux.

## Relier vitesse sol et taux de descente

Pour conserver cette pente, taux de descente en ft/min = vitesse sol kt / 60 × 318. À 120 kt sol, il faut environ 636 ft/min ; à 150 kt, 795 ft/min. La règle mentale GS × 5 est une approximation plus grossière, pas la valeur exacte de ce modèle. Le vent change la vitesse sol et donc le taux requis. Une vitesse verticale fixe ne garantit pas le suivi du plan si la vitesse sol varie.

### Changer de vitesse sans changer de pente
Écrire les unités : kt / minutes par heure donne NM/min ; multiplier par ft/NM donne ft/min. À gradient fixé, le taux requis est proportionnel à la GS. Une TAS inchangée ne garantit pas une GS inchangée si le vent évolue.

Pour une durée donnée, perte de hauteur = valeur positive du taux de descente × durée en minutes. Si la GS augmente et que le taux reste trop faible, l''avion descend moins par NM et se retrouve au-dessus du modèle. Cette comparaison ne prescrit ni un taux de rattrapage ni une poursuite d''approche ; les critères de stabilité et procédures de l''avion restent applicables.

Pour plusieurs intervalles de GS constante, calculer chaque distance parcourue et chaque perte de hauteur, puis additionner. Une moyenne simple des GS donnerait trop de poids à un intervalle court ; une moyenne éventuelle doit être pondérée par les durées. Le changement instantané de GS, lorsqu’il est stipulé dans un exercice, idéalise la transition : ce calcul n’est pas une consigne de pilotage.

## Surveiller la validité et les limites

Les indications ILS sont angulaires : une même déviation angulaire correspond à une distance latérale plus petite près de la station. Des faux plans existent ; respecter la géométrie et l’altitude d’interception publiées, généralement en interceptant le plan depuis dessous. Une perturbation, un drapeau de panne ou un mauvais mode ne doit pas être ignoré. En cas de perte du guidage vertical, ne pas poursuivre automatiquement avec les minima ILS : appliquer les procédures, vérifier si une autre approche publiée est autorisée et préparée, sinon interrompre l’approche selon le cas.

### Interpréter les limites sans inventer une procédure
À angle identique, l''écart linéaire est proportionnel à la distance dans un modèle local : une demi-distance donne un demi-écart. Une déviation affichée n''est donc pas une distance latérale fixe. L''échelle et l''interprétation réelles dépendent de l''installation.

**Exemple de raisonnement guidé :** une indication apparaît alors que la source sélectionnée n''est pas celle du briefing. Comparer source, identification et procédure avant de conclure à une capture valide ; la présence du signal n''efface pas la discordance. Une explication technique plausible ne vaut pas validation opérationnelle.

La perte du guidage vertical ne crée ni une autorisation LOC ni ses conditions d''emploi. Distinguer existence d''une procédure publiée, préparation, autorisation, équipement et minima. Lorsque les conditions de continuation ne sont pas réunies, appliquer la procédure pertinente ; un taux calculé ne recrée pas le signal perdu.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 062 comporte 44 questions en 60 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA AIM — principes techniques ILS uniquement](https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html)

**Support de révision IR(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can connect ILS indications, height references and descent rate, interpret a new profile and distinguish geometric calculation, valid guidance and clearance.

## Distinguish guidance axes

![IR_062_002](/illustrations/en/ir-062-002.svg)

The localizer provides lateral guidance towards the published course; the glide path provides vertical guidance. Reception is neither a clearance nor proof that all approach conditions are met. Check current chart, identification, selected source, equipment availability and applicable minima. DME gives distance to its facility, not necessarily the threshold. Aircraft indications and modes must match the briefed procedure.

### Separate information, mode and clearance
Localizer indicates lateral deviation; glide path indicates vertical deviation. A barometric calculation gives altitude, DME gives range: neither alone constitutes ILS vertical guidance. A centred needle describes an indication at that instant; it does not prove tracking mode is engaged, the facility identified or the approach cleared.

Before interpreting capture, check selected source, validity, armed/active mode and flight path. “Armed” awaits capture conditions; “active” identifies the controlling mode for that installation. Use aircraft-specific indications and procedures.

## Understand the geometry

Constant 3° slope exercise, without flare, using 1 NM = 6,076 ft and tan 3° ≈ 0.0524. Height change per horizontal NM is approximately 318 ft. At 5 NM from the geometric reference point, height above that point is approximately 1,590 ft. AMSL altitude requires adding reference-point elevation; this calculation does not replace charted altitudes. Threshold crossing height must be treated explicitly when the threshold is the reference.

### Identify the profile origin
The point where a slope model meets the horizontal is not necessarily the threshold. For a fictional profile with stated height at threshold, write: geometric altitude = threshold elevation + profile height at threshold + horizontal distance to threshold × gradient. Gradient is height change per distance, not a rate per minute. Omitting threshold height lowers the whole profile; omitting elevation confuses height with altitude.

The model concerns a geometric reference point, not wheel height. For an inverse exercise, subtract threshold elevation and threshold height before dividing by gradient. To compare deviation, first calculate model altitude at the same point: higher altitude means above the model, not an instruction to regain it.

Substitute a DME reading for horizontal distance to threshold only where geometry and assumptions permit. Source, reference and slant component still require checking. An exact calculation using the wrong distance remains wrong.

## Relate groundspeed and descent rate

To maintain this slope, descent rate in ft/min = groundspeed kt / 60 × 318. At 120 kt GS, approximately 636 ft/min is required; at 150 kt, 795 ft/min. The mental GS × 5 rule is a coarser approximation, not the exact value in this model. Wind changes groundspeed and thus required rate. Fixed vertical speed does not guarantee slope tracking when groundspeed changes.

### Change speed without changing slope
Track units: knots divided by minutes per hour gives NM/min; multiplying by ft/NM gives ft/min. At fixed gradient, required descent rate is proportional to GS. Constant TAS does not guarantee constant GS when wind changes.

For a given time, height loss equals positive descent-rate magnitude multiplied by minutes. If GS increases while rate stays too low, the aircraft loses less height per NM and moves above the model. This comparison prescribes neither a recovery rate nor continuation; aircraft stabilisation criteria and procedures still apply.

For successive constant-GS intervals, calculate distance travelled and height loss in each, then add. A simple average of GS values would give too much weight to a short interval; any average must be weighted by time. An instantaneous GS change, when specified in an exercise, idealises the transition: this calculation is not a flying instruction.

## Monitor validity and limits

ILS indications are angular: the same angular deviation corresponds to less lateral distance near the station. False glide paths exist; respect published interception geometry and altitude, normally intercepting from below. Do not ignore disturbance, a failure flag or an incorrect mode. If vertical guidance is lost, do not automatically continue with ILS minima: follow procedures, verify whether another published approach is authorised and briefed, otherwise discontinue as appropriate.

### Interpret limits without inventing procedures
For identical angles, linear offset is proportional to distance in a local model: half the distance gives half the offset. Displayed deviation is therefore not a fixed lateral distance. Actual scaling and interpretation depend on the installation.

**Guided reasoning example:** an indication appears while the selected source differs from the briefing. Compare source, identification and procedure before concluding valid capture; signal presence does not erase the discrepancy. A plausible technical explanation is not operational validation.

Loss of vertical guidance creates neither a LOC clearance nor its conditions of use. Distinguish a published procedure, preparation, clearance, equipment and minima. When continuation conditions are not met, follow the relevant procedure; a calculated rate does not recreate the lost signal.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 062 has 44 questions in 60 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html)

**IR(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 2, 1, 50, '["IR", "mcq-four-options"]', '["L''élève peut relier indications ILS, références de hauteur et taux de descente, interpréter un profil nouveau et distinguer calcul géométrique, guidage valide et autorisation."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc8c1a-0000-4000-8000-00003afc8c1a', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Comprendre la géométrie', 3, 3, 'Sur l’annexe, quelle expression donne l’altitude géométrique du profil au point P ?

![IR_062_002](/illustrations/ir-062-002-profile.svg)', 'In the annex, which expression gives geometric profile altitude at P?

![IR_062_002](/illustrations/en/ir-062-002-profile.svg)', '["520 + 55 − 4,6 × 340", "520 + 55 + 4,6 × 340", "520 + 4,6 × 340", "55 + 4,6 × 340"]', '["520 + 55 − 4.6 × 340", "520 + 55 + 4.6 × 340", "520 + 4.6 × 340", "55 + 4.6 × 340"]', '520 + 55 + 4,6 × 340', 'L’altitude additionne altitude seuil, hauteur au seuil et élévation du profil en amont. « 520 + 4,6 × 340 » omet les 55 ft ; « 55 + 4,6 × 340 » donne une hauteur au-dessus du seuil ; soustraire le produit inverse le sens du profil. L’annexe est un modèle géométrique fictif.

![IR_062_002](/illustrations/ir-062-002.svg)', 'Altitude adds threshold elevation, threshold height and upstream profile rise. “520 + 4.6 × 340” omits 55 ft; “55 + 4.6 × 340” gives height above threshold; subtracting the product reverses profile direction. The annex is a fictional geometric model.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc885a-0000-4000-8000-00003afc885a', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Distinguer les guidages', 3, 3, 'Quelle association décrit les informations directement fournies par les deux composantes ILS ?', 'Which pair describes information directly supplied by the two ILS components?', '["Localizer : distance seuil ; glide path : altitude AMSL", "Localizer : cap avion ; glide path : taux en ft/min", "Localizer : écart vertical ; glide path : écart latéral", "Localizer : écart latéral ; glide path : écart vertical"]', '["Localizer: threshold distance; glide path: AMSL altitude", "Localizer: aircraft heading; glide path: rate in ft/min", "Localizer: vertical deviation; glide path: lateral deviation", "Localizer: lateral deviation; glide path: vertical deviation"]', 'Localizer : écart latéral ; glide path : écart vertical', 'Les composantes donnent des écarts par rapport aux axes de guidage. Distance et altitude exigent d’autres références ; cap et taux sont des paramètres de l’avion, pas ces écarts ; attribuer le vertical au localizer échange les deux axes. Une indication ne confirme pas la clairance.

![IR_062_002](/illustrations/ir-062-002.svg)', 'The components give deviations relative to guidance axes. Distance and altitude require other references; heading and rate are aircraft parameters, not these deviations; attributing vertical guidance to localizer exchanges the axes. An indication does not confirm clearance.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc885b-0000-4000-8000-00003afc885b', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Distinguer les guidages', 3, 3, 'Installation fictive : LOC actif, GS armé, ALT actif en vertical ; les aiguilles sont centrées momentanément. Quel mode vertical est confirmé par cette annonce ?', 'Fictional installation: LOC active, GS armed, ALT active vertically; needles momentarily centred. Which vertical mode is confirmed by this annunciation?', '["Suivi du glide path ; armé équivaut à actif", "Descente à taux fixe ; LOC commande le vertical", "Maintien d’altitude ; capture GS non confirmée", "Suivi du glide path ; centrage équivaut à capture"]', '["Glide-path tracking; armed equals active", "Fixed-rate descent; LOC commands vertical", "Altitude hold; GS capture not confirmed", "Glide-path tracking; centring equals capture"]', 'Maintien d’altitude ; capture GS non confirmée', 'ALT est déclaré actif ; GS est seulement armé. Centrage instantané et mode actif sont distincts ; armé attend les conditions de capture ; LOC est le guidage latéral. Lire les modes propres à l’installation, puis surveiller la trajectoire réelle.

![IR_062_002](/illustrations/ir-062-002.svg)', 'ALT is stated active; GS is only armed. Momentary centring and active mode differ; armed awaits capture conditions; LOC is lateral guidance. Read installation-specific modes, then monitor actual flight path.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc885c-0000-4000-8000-00003afc885c', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Distinguer les guidages', 3, 3, 'Guidage identifié et valide, approche préparée, mais aucune clairance d’approche reçue en espace contrôlé. Quelle action traite la condition encore manquante ?', 'Guidance identified and valid, approach briefed, but no approach clearance received in controlled airspace. Which action addresses the missing condition?', '["Obtenir la clairance en conservant les instructions en vigueur", "Engager la descente dès centrage puis annoncer la capture", "Considérer l’identification comme validation de la procédure", "Armer le mode approche pour remplacer la demande ATC"]', '["Obtain clearance while retaining current instructions", "Start descent on centring then report capture", "Treat identification as validation of the procedure", "Arm approach mode instead of requesting ATC clearance"]', 'Obtenir la clairance en conservant les instructions en vigueur', 'L’autorisation manque malgré les conditions techniques fournies. Descendre puis annoncer inverse l’ordre de la décision ; identification et armement ne sont pas des autorisations. La trajectoire reste régie par les instructions applicables jusqu’à modification autorisée.

![IR_062_002](/illustrations/ir-062-002.svg)', 'Clearance is missing despite the supplied technical conditions. Descending then reporting reverses the decision order; identification and arming are not clearances. Applicable instructions continue to govern the trajectory until authorised change.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc885d-0000-4000-8000-00003afc885d', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Distinguer les guidages', 3, 3, 'Un DME publié est au-delà du seuil, hauteur relative non négligeable. Quelle méthode peut fournir la distance horizontale avion-seuil pour le modèle ?', 'A published DME lies beyond the threshold, with non-negligible relative height. Which method can provide horizontal aircraft-to-threshold distance for the model?', '["Employer la lecture DME comme distance horizontale au seuil", "Retirer directement la hauteur relative à la lecture DME", "Traiter l’oblique puis le décalage selon la géométrie publiée", "Retirer seulement le décalage station-seuil à la lecture DME"]', '["Use the DME reading as horizontal threshold distance", "Subtract relative height directly from the DME reading", "Resolve slant range then offset using published geometry", "Subtract only station-threshold offset from the DME reading"]', 'Traiter l’oblique puis le décalage selon la géométrie publiée', 'Deux différences sont présentes : oblique/horizontale et station/seuil. La lecture brute ignore les deux ; retirer directement la hauteur remplace un triangle par une ligne ; retirer seulement le décalage ignore la hauteur non négligeable. Il faut les positions et références publiées pour effectuer les transformations.

![IR_062_002](/illustrations/ir-062-002.svg)', 'Two distinctions apply: slant/horizontal and station/threshold. Raw range ignores both; directly subtracting height replaces a triangle with a line; subtracting offset alone ignores the non-negligible height. Published positions and references are needed to make the transformations.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc8c1f-0000-4000-8000-00003afc8c1f', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Comprendre la géométrie', 3, 3, 'Annexe : à P, quelle altitude géométrique donne le modèle, en ft AMSL ?

![IR_062_002](/illustrations/ir-062-002-profile.svg)', 'Annex: at P, what geometric altitude does the model give, in ft AMSL?

![IR_062_002](/illustrations/en/ir-062-002-profile.svg)', '["1 564 ft", "2 139 ft", "2 084 ft", "1 619 ft"]', '["1,564 ft", "2,139 ft", "2,084 ft", "1,619 ft"]', '2 139 ft', '4,6 × 340 = 1 564 ; ajouter 55 et 520 donne 2 139. 2 084 omet la hauteur au seuil ; 1 619 omet l’altitude seuil ; 1 564 omet les deux. Le résultat concerne le point géométrique défini, pas les roues ni un minimum publié.

![IR_062_002](/illustrations/ir-062-002.svg)', '4.6 × 340 = 1,564; add 55 and 520 to obtain 2,139. 2,084 omits threshold height; 1,619 omits elevation; 1,564 omits both. The result concerns the defined geometric point, not wheels or a published minimum.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc8c20-0000-4000-8000-00003afc8c20', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Comprendre la géométrie', 3, 3, 'Même profil fictif : seuil 520 ft AMSL, hauteur au seuil 55 ft, gradient 340 ft/NM. À une altitude géométrique de 1 935 ft, quelle distance horizontale au seuil sur le profil ?', 'Same fictional profile: threshold 520 ft AMSL, threshold height 55 ft, gradient 340 ft/NM. At geometric altitude 1,935 ft, what horizontal threshold distance lies on the profile?', '["4,16 NM", "5,53 NM", "5,69 NM", "4,00 NM"]', '["4.16 NM", "5.53 NM", "5.69 NM", "4.00 NM"]', '4,00 NM', '(1 935−520−55)/340 = 4. 4,16 omet de retirer 55 ; 5,53 omet 520 ; 5,69 divise directement l’altitude par le gradient. Vérification : 4 × 340+55+520 = 1 935. Cela suppose être sur ce profil fictif.

![IR_062_002](/illustrations/ir-062-002.svg)', '(1,935−520−55)/340 = 4. 4.16 omits subtracting 55; 5.53 omits 520; 5.69 divides altitude directly by gradient. Check: 4 × 340+55+520 = 1,935. This assumes position on the fictional profile.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc8fe2-0000-4000-8000-00003afc8fe2', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Relier vitesse sol et taux de descente', 3, 3, 'Gradient donné 340 ft/NM, GS 132 kt constante. Valeur positive du taux de descente pour suivre ce gradient ?', 'Given gradient 340 ft/NM, constant GS 132 kt. Positive descent-rate magnitude to follow this gradient?', '["748 ft/min", "660 ft/min", "44 880 ft/min", "154,5 ft/min"]', '["748 ft/min", "660 ft/min", "44,880 ft/min", "154.5 ft/min"]', '748 ft/min', '132/60 = 2,2 NM/min ; ×340 = 748. 660 applique GS × 5 sans respecter le gradient donné ; 44 880 oublie la conversion horaire ; 154,5 divise par 2,2 au lieu de multiplier. Un taux calculé ne prouve pas une capture.

![IR_062_002](/illustrations/ir-062-002.svg)', '132/60 = 2.2 NM/min; ×340 = 748. 660 applies GS × 5 instead of the supplied gradient; 44,880 omits hourly conversion; 154.5 divides by 2.2 instead of multiplying. A computed rate does not prove capture.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc8fe3-0000-4000-8000-00003afc8fe3', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Relier vitesse sol et taux de descente', 3, 3, 'Le gradient reste 340 ft/NM, mais la GS passe de 132 à 168 kt. Quel taux positif faut-il maintenant pour conserver le profil ?', 'Gradient stays 340 ft/NM but GS changes from 132 to 168 kt. Which positive rate is now needed to retain the profile?', '["748 ft/min", "840 ft/min", "588 ft/min", "952 ft/min"]', '["748 ft/min", "840 ft/min", "588 ft/min", "952 ft/min"]', '952 ft/min', '168/60 ×340 = 952. 748 garde l’ancien taux ; 840 applique GS × 5 ; environ 588 multiplie l’ancien taux par 132/168 au lieu de 168/132. Ce résultat n’est pas une consigne de rattrapage d’un écart déjà accumulé.

![IR_062_002](/illustrations/ir-062-002.svg)', '168/60 ×340 = 952. 748 retains the old rate; 840 applies GS × 5; about 588 multiplies old rate by 132/168 instead of 168/132. This is not a command to recover an already accumulated deviation.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3afc8fe4-0000-4000-8000-00003afc8fe4', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Relier vitesse sol et taux de descente', 3, 3, 'Sur le profil fictif, la GS augmente alors que le taux de descente demeure celui de la GS précédente. Toutes autres conditions identiques, quelle tendance géométrique apparaît ?', 'On the fictional profile, GS increases while descent rate stays at its previous-GS value. Other conditions unchanged, which geometric trend appears?', '["Moins de hauteur perdue par NM ; passage au-dessous", "Moins de hauteur perdue par NM ; passage au-dessus", "Plus de hauteur perdue par NM ; passage au-dessous", "Même hauteur perdue par NM ; maintien du profil"]', '["Less height lost per NM; moving below", "Less height lost per NM; moving above", "More height lost per NM; moving below", "Same height lost per NM; remaining on profile"]', 'Moins de hauteur perdue par NM ; passage au-dessus', 'Plus de distance est parcourue pendant la même perte de hauteur : la pente réelle s’aplatit. « Plus de hauteur perdue par NM » inverse l’effet ; « même hauteur » confond taux et pente ; « moins de hauteur / au-dessous » trouve l’effet mais inverse le côté du plan. Les actions restent celles des procédures de l’avion.

![IR_062_002](/illustrations/ir-062-002.svg)', 'More distance is covered during the same height loss: actual slope becomes shallower. “More height lost per NM” reverses the effect; “same height” confuses rate and slope; “less height / below” gets the effect but reverses the side of the path. Actions remain aircraft-procedure dependent.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('24956bd4-0000-4000-8000-000024956bd4', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Relier vitesse sol et taux de descente', 3, 3, 'Modèle fictif à 340 ft/NM : suivi exact du profil, GS de 168 kt pendant 15 s puis 132 kt pendant 30 s, chacune constante sur son intervalle. Transition instantanée idéalisée. Quelle perte totale de hauteur ?', 'Fictional 340 ft/NM model: exact profile tracking, GS 168 kt for 15 s then 132 kt for 30 s, constant in each interval. Idealised instantaneous transition. What is the total height loss?', '["714 ft", "637,5 ft", "612 ft", "561 ft"]', '["714 ft", "637.5 ft", "612 ft", "561 ft"]', '612 ft', 'Premier intervalle : 168/60 × 340 = 952 ft/min ; perte 952 × 15/60 = 238 ft. Second : 132/60 × 340 = 748 ft/min ; perte 748 × 30/60 = 374 ft. Total = 612 ft. Contrôle par la distance : 168 × 15/3 600 + 132 × 30/3 600 = 1,8 NM ; 1,8 × 340 = 612 ft. 714 conserve le taux initial pendant les 45 s ; 561 applique le taux final pendant toute la durée ; 637,5 utilise la moyenne non pondérée des vitesses malgré des durées différentes. Cela ne prescrit ni transition réelle ni rattrapage.

![IR_062_002](/illustrations/ir-062-002.svg)', 'First interval: 168/60 × 340 = 952 ft/min; loss 952 × 15/60 = 238 ft. Second: 132/60 × 340 = 748 ft/min; loss 748 × 30/60 = 374 ft. Total = 612 ft. Distance check: 168 × 15/3,600 + 132 × 30/3,600 = 1.8 NM; 1.8 × 340 = 612 ft. 714 retains the initial rate throughout 45 s; 561 applies the final rate throughout; 637.5 uses an unweighted speed average despite unequal durations. This prescribes neither an actual transition nor deviation recovery.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2495e034-0000-4000-8000-00002495e034', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Surveiller la validité et les limites', 3, 3, 'Modèle angulaire local : même angle d’écart au localizer. À 8 NM de l’émetteur, l’écart latéral vaut 96 m. À 2 NM, quel écart correspond au même angle ?', 'Local angular model: same localizer deviation angle. At 8 NM from transmitter, lateral offset is 96 m. At 2 NM, what offset corresponds to the same angle?', '["24 m", "96 m", "384 m", "48 m"]', '["24 m", "96 m", "384 m", "48 m"]', '24 m', '96 ×2/8 = 24. 96 suppose une distance fixe par déviation ; 384 inverse le rapport des distances ; 48 ne réduit que de moitié au lieu d’un facteur quatre. Ce modèle ne définit pas une tolérance opérationnelle en mètres.

![IR_062_002](/illustrations/ir-062-002.svg)', '96 ×2/8 = 24. 96 assumes fixed distance per deviation; 384 reverses the distance ratio; 48 only halves instead of dividing by four. This model defines no operational tolerance in metres.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2495e035-0000-4000-8000-00002495e035', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Surveiller la validité et les limites', 3, 3, 'Hors géométrie d’interception publiée, une indication verticale devient centrée. Quelle vérification manque pour la considérer comme un guidage approprié à la procédure ?', 'Outside published interception geometry, a vertical indication becomes centred. Which check is missing before treating it as guidance appropriate to the procedure?', '["Présence simultanée d’un signal localizer seul", "Concordance position/altitude avec la géométrie publiée", "Stabilité du centrage pendant une seconde observation seule", "Accord du calcul GS × 5 avec le variomètre seul"]', '["Simultaneous presence of a localizer signal alone", "Position/altitude consistency with published geometry", "Stable centring during a second observation alone", "Agreement of GS × 5 with vertical speed alone"]', 'Concordance position/altitude avec la géométrie publiée', 'Un centrage hors géométrie peut correspondre à une interception inappropriée ; comparer position et altitude aux données publiées. Persistance du centrage ne valide pas le plan ; le calcul cinématique ne valide pas le signal ; le localizer ne confirme pas à lui seul le bon guidage vertical. Ne pas inventer une interception.

![IR_062_002](/illustrations/ir-062-002.svg)', 'Centring outside the geometry can reflect inappropriate interception; compare position and altitude with published data. Persistent centring does not validate the path; a kinematic calculation does not validate signal; localizer alone does not confirm correct vertical guidance. Do not invent an interception.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2495e036-0000-4000-8000-00002495e036', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Surveiller la validité et les limites', 3, 3, 'Le guidage vertical devient invalide en approche IMC. Le LOC reste valide ; aucune procédure alternative n’est préparée ni autorisée. Quel raisonnement respecte ces données ?', 'Vertical guidance becomes invalid during an IMC approach. LOC remains valid; no alternative procedure is briefed or cleared. Which reasoning respects these inputs?', '["Adopter les minima LOC trouvés au dernier moment puis poursuivre", "Poursuivre le profil précédent parce que le LOC est valide", "Appliquer la procédure d’interruption pertinente ; pas de bascule improvisée", "Conserver les minima ILS avec un taux géométrique calculé"]', '["Adopt LOC minima found at the last moment and continue", "Continue the previous profile because LOC remains valid", "Follow the relevant discontinuation procedure; no improvised switch", "Keep ILS minima with a calculated geometric rate"]', 'Appliquer la procédure d’interruption pertinente ; pas de bascule improvisée', 'La validité latérale ne rétablit pas le vertical. Un taux calculé ne remplace pas le guidage ; lire des minima ne réunit pas préparation et autorisation ; le profil précédent n’est plus une garantie. Appliquer la procédure de l’avion et de l’approche adaptée, sans imposer ici une manœuvre universelle.

![IR_062_002](/illustrations/ir-062-002.svg)', 'Lateral validity does not restore vertical guidance. A calculated rate does not replace guidance; reading minima does not establish briefing and clearance; the previous profile is no longer a guarantee. Follow applicable aircraft and approach procedures without imposing a universal manoeuvre here.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2494f779-0000-4000-8000-00002494f779', '28faa098-0000-4000-8000-000028faa098', 'IR', 'navigation', 'navigation', 'Comprendre la géométrie', 3, 3, 'Au point P de l’annexe, une vérification géométrique donne 2 139 ft AMSL ; une contrainte publiée applicable à ce même point impose au moins 2 200 ft. Que faire de cette discordance dans la préparation ?

![IR_062_002](/illustrations/ir-062-002-profile.svg)', 'At annex point P, a geometric check gives 2,139 ft AMSL; an applicable published constraint at that same point requires at least 2,200 ft. How should this discrepancy be handled during planning?

![IR_062_002](/illustrations/en/ir-062-002-profile.svg)', '["Retenir le résultat géométrique car il est calculé précisément", "Retirer les 55 ft de hauteur au seuil de la contrainte publiée", "Limiter la contrainte à la phase précédant la capture du plan", "Conserver la contrainte et vérifier modèle, point et références"]', '["Use the geometric result because it is calculated precisely", "Subtract the 55 ft threshold height from the published constraint", "Limit the constraint to the phase before glide-path capture", "Retain the constraint and check model, point and references"]', 'Conserver la contrainte et vérifier modèle, point et références', 'La contrainte est donnée comme applicable au point P : conserver au moins 2 200 ft et résoudre la discordance avant de valider le projet. La précision du calcul ne lui donne pas priorité ; retrancher 55 ft confond hauteur géométrique du profil et portée d’un minimum AMSL ; supposer la contrainte levée après capture ajoute une exception absente du dossier. Vérifier point, référence et hypothèses ; les données ne désignent pas à elles seules la source de l’erreur.

![IR_062_002](/illustrations/ir-062-002.svg)', 'The constraint is stated to apply at P: retain at least 2,200 ft and resolve the discrepancy before validating the plan. Calculation precision gives it no priority; subtracting 55 ft confuses profile geometry with the applicability of an AMSL minimum; assuming the constraint ends after capture invents an exception absent from the dossier. Check point, reference and assumptions; the inputs alone do not identify the source of error.

![IR_062_002](/illustrations/en/ir-062-002.svg)', '["IR", "exam-mcq", "exam-subject:062"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

COMMIT;
