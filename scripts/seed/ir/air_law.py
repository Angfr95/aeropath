"""IR 010: retained SERA rules applied to new contextual dossiers."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'IR_010_001',
                  'program': 'IR',
                  'subject': 'air_law',
                  'chapter_title': 'Règles IFR : minima, clairance et changement de régime',
                  'chapter_title_en': 'IFR rules: minima, clearance and changing flight rules',
                  'reference_checked_on': '2026-09-27',
                  'learning_objective': "L'élève peut choisir la règle IFR applicable à un dossier, calculer un "
                                        'plancher sous hypothèses explicites et distinguer météo, minimum, '
                                        'équipement, clairance et changement de régime.',
                  'learning_objective_en': 'The learner can select the IFR rule applicable to a dossier, '
                                           'calculate a floor under explicit assumptions and distinguish '
                                           'weather, minimum level, equipment, clearance and a change of flight '
                                           'rules.',
                  'estimated_duration_minutes': 45,
                  'difficulty': 'advanced',
                  'prerequisites': ['Altitude AMSL et hauteur au-dessus d’un obstacle / AMSL altitude and height '
                                    'above an obstacle',
                                    'IFR/VFR, IMC/VMC et espace contrôlé / IFR/VFR, IMC/VMC and controlled '
                                    'airspace'],
                  'exam_subject': '010',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010',
                  'official_subject_format': {'questions': 30,
                                              'minutes': 45,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'EASA SERA.2005, 2010 et 5015',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807'},
                              {'title': 'EASA SERA.8015 — clairances',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'IR(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['IR', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/ir-010-001.svg',
                                   'alt': 'Règles IFR : minima, clairance et changement de régime'}},
     'concepts': [{'concept_id': 'IR_010_001_C01',
                   'title': 'Séparer régime et conditions',
                   'title_en': 'Separate rules from conditions',
                   'content': '![IR_010_001](/illustrations/ir-010-001.svg)\n'
                              '\n'
                              'IFR désigne les règles suivies ; IMC décrit les conditions météorologiques. Un '
                              'vol IFR peut donc rester IFR en VMC. Avant tout vol IFR, SERA.2010 impose une '
                              'préparation comprenant les informations météo disponibles, les besoins de '
                              'carburant/énergie et une solution alternative. Une clairance ATC ne remplace ni '
                              'cette préparation ni la vérification de l’équipement et des qualifications.\n'
                              '\n'
                              '### Ne pas confondre les vérifications\n'
                              'Préparer un tableau avec une ligne pour les conditions météo, une pour les règles '
                              "suivies, une pour l'équipement et une pour l'autorisation. Une ligne favorable ne "
                              'remplit pas les autres. Un vol local IFR reste concerné par la préparation ; une '
                              "visibilité favorable n'atteste pas l'équipement de navigation requis sur toute la "
                              'route.\n'
                              '\n'
                              '**Cas guidé sans calcul :** le dossier météo est favorable mais la disponibilité '
                              "d'une aide nécessaire n'a pas été vérifiée. Le problème restant porte sur la "
                              'faisabilité de la route ; refaire seulement la lecture de visibilité ne résout '
                              'pas cette inconnue. Rechercher la donnée pertinente et revoir le projet si '
                              'nécessaire.',
                   'content_en': '![IR_010_001](/illustrations/en/ir-010-001.svg)\n'
                                 '\n'
                                 'IFR identifies the rules followed; IMC describes meteorological conditions. An '
                                 'IFR flight may therefore remain IFR in VMC. Before every IFR flight, SERA.2010 '
                                 'requires preparation including available weather information, fuel/energy '
                                 'requirements and an alternative course of action. An ATC clearance replaces '
                                 'neither that preparation nor checks of equipment and qualifications.\n'
                                 '\n'
                                 '### Keep checks distinct\n'
                                 'Use separate rows for weather, flight rules, equipment and clearance. A '
                                 'favourable row does not satisfy the others. Local IFR still requires '
                                 'preparation; favourable visibility does not establish required navigation '
                                 'equipment throughout the route.\n'
                                 '\n'
                                 '**Guided case without calculation:** weather is favourable, but availability '
                                 'of a required aid has not been checked. The unresolved issue concerns route '
                                 'feasibility; merely rereading visibility does not resolve it. Obtain the '
                                 'relevant information and revise the plan if necessary.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']},
                  {'concept_id': 'IR_010_001_C02',
                   'title': 'Appliquer le minimum pertinent',
                   'title_en': 'Apply the relevant minimum',
                   'content': 'Hors besoins du décollage ou de l’atterrissage et autorisation spécifique de '
                              'l’autorité, SERA.5015(b) impose le minimum établi par l’État survolé. Là où aucun '
                              'tel minimum n’existe, la règle prévoit 2 000 ft au-dessus de l’obstacle le plus '
                              'élevé situé à moins de 8 km de la position estimée en région montagneuse ou '
                              'au-dessus d’un relief élevé, et 1 000 ft ailleurs. Tenir compte de la précision '
                              'de navigation. Ce calcul n’est ni une altitude minimale d’approche ni un niveau '
                              'de vol automatiquement autorisé.\n'
                              '\n'
                              "### Choisir avant d'additionner\n"
                              "Identifier d'abord phase de vol, éventuelle exception, minimum établi et nature "
                              "du terrain. La règle subsidiaire n'est pas une méthode permettant d'abaisser un "
                              'minimum établi. Un obstacle est donné par son altitude sommitale AMSL ; une '
                              "hauteur de pylône au-dessus du sol doit être reliée à l'altitude de sa base avant "
                              'comparaison.\n'
                              '\n'
                              'Le rayon est une distance horizontale en kilomètres. Ne pas le remplacer par des '
                              'NM ou par une distance le long de la route. La précision de navigation réalisable '
                              "affecte la position estimée : un symbole fin à l'écran ne constitue pas une "
                              "garantie d'exactitude. Si une incertitude peut faire entrer un obstacle dans la "
                              "zone pertinente, on ne l'écarte pas sur la seule distance nominale ; il faut "
                              'traiter cette incertitude avec les données et méthodes applicables.',
                   'content_en': 'Except as necessary for take-off or landing or specifically authorised by the '
                                 'authority, SERA.5015(b) requires the minimum established by the State '
                                 'overflown. Where no such minimum exists, the rule specifies 2,000 ft above the '
                                 'highest obstacle within 8 km of estimated position over high terrain or in '
                                 'mountainous areas, and 1,000 ft elsewhere. Consider navigation accuracy. This '
                                 'calculation is neither an approach minimum nor an automatically cleared flight '
                                 'level.\n'
                                 '\n'
                                 '### Select before adding\n'
                                 'First identify flight phase, any exception, an established minimum and terrain '
                                 'type. The fallback rule is not a method for lowering an established minimum. '
                                 'An obstacle is given by its top elevation AMSL; mast height above ground must '
                                 'be combined with base elevation before comparison.\n'
                                 '\n'
                                 'Radius is horizontal distance in kilometres. Do not replace it with NM or '
                                 'along-route distance. Achievable navigation accuracy affects estimated '
                                 'position: a thin display symbol does not guarantee accuracy. If uncertainty '
                                 'can bring an obstacle into the relevant area, nominal distance alone cannot '
                                 'exclude it; account for uncertainty using applicable data and methods.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']},
                  {'concept_id': 'IR_010_001_C03',
                   'title': 'Traiter un scénario complet',
                   'title_en': 'Work through a complete scenario',
                   'content': 'Exemple : en région non montagneuse, sans minimum établi par l’État ni exception, '
                              'le plus haut obstacle dans le rayon prescrit culmine à 2 400 ft AMSL. Le plancher '
                              'résultant est 3 400 ft AMSL. Avec un obstacle à 6 200 ft en montagne, il devient '
                              '8 200 ft AMSL. Ensuite seulement, vérifier les autres contraintes : niveau '
                              'utilisable, calage, route, espace et clairance. Une altitude ainsi calculée ne '
                              'garantit pas réception radio ou franchissement d’obstacles hors de la zone '
                              'considérée.\n'
                              '\n'
                              '### Lire un dossier puis expliciter sa limite\n'
                              "Pour un dossier d'obstacles, vérifier les unités, retenir le plus haut obstacle "
                              'dans la zone pertinente, appliquer la branche justifiée, puis exprimer le '
                              'résultat avec sa référence. Conserver les obstacles hors de la zone dans le '
                              "dossier : leur exclusion d'un calcul ponctuel ne les rend pas sans effet sur la "
                              'suite du trajet.\n'
                              '\n'
                              "Les exemples chiffrés précédents illustrent l'addition d'une marge ; les annexes "
                              "des questions imposent d'abord un choix d'obstacles. Dans ces annexes, inventaire "
                              'complet et incertitude négligée sont des hypothèses pédagogiques explicites, pas '
                              "des propriétés générales d'une carte.\n"
                              '\n'
                              'Un plancher ne fixe pas à lui seul le niveau de croisière, le calage ou une '
                              'autorisation. Pour une incompatibilité détectée en préparation, résoudre '
                              "route/niveau/clairance avant d'exécuter le projet. Un calcul ponctuel ne valide "
                              "pas tout le corridor et n'est pas une procédure d'approche.",
                   'content_en': 'Example: in a non-mountainous area with no State-established minimum or '
                                 'exception, the highest obstacle in the required radius is 2,400 ft AMSL. The '
                                 'resulting floor is 3,400 ft AMSL. With a 6,200 ft obstacle in mountainous '
                                 'terrain, it is 8,200 ft AMSL. Then check other constraints: usable level, '
                                 'pressure setting, route, airspace and clearance. This calculated altitude does '
                                 'not guarantee radio reception or obstacle clearance outside the area '
                                 'considered.\n'
                                 '\n'
                                 '### Read a dossier and state its limit\n'
                                 'For an obstacle dossier, check units, select the highest obstacle in the '
                                 'relevant area, apply the justified branch, then state the result with its '
                                 'reference. Retain obstacles outside that area in the dossier: exclusion from '
                                 'one point calculation does not remove their significance farther along the '
                                 'route.\n'
                                 '\n'
                                 'The preceding numerical examples demonstrate adding a margin; question annexes '
                                 'first require obstacle selection. In those annexes, a complete inventory and '
                                 'neglected uncertainty are explicit training assumptions, not general '
                                 'properties of a chart.\n'
                                 '\n'
                                 'A floor alone does not set cruising level, pressure setting or clearance. '
                                 'Resolve a route/level/clearance incompatibility found during planning before '
                                 'executing the plan. A point calculation validates neither the whole corridor '
                                 'nor an approach procedure.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']},
                  {'concept_id': 'IR_010_001_C04',
                   'title': 'Changer de régime explicitement',
                   'title_en': 'Change rules explicitly',
                   'content': 'L’entrée en espace contrôlé en IFR exige la clairance appropriée avant l’entrée. '
                              'Le dépôt d’un plan de vol ne vaut pas clairance. L’annulation IFR est initiée par '
                              'le commandant de bord, notifiée à l’organisme ATS avec les modifications du plan '
                              'de vol. Un bref passage en VMC ne suffit pas : le pilote doit prévoir et vouloir '
                              'poursuivre pendant une période raisonnable en VMC ininterrompues. Une annulation '
                              'IFR ne dispense pas des règles VFR ni des autorisations propres à l’espace.\n'
                              '\n'
                              '### Une décision explicite, avec les conditions de la suite\n'
                              "Une observation VMC renseigne le présent ; l'annulation exige aussi l'intention "
                              'et la prévision de poursuivre dans ces conditions pendant une période '
                              "raisonnable. Il n'existe pas dans cette règle un nombre de minutes à inventer. "
                              'Une trouée connue pour être temporaire ne remplit pas le raisonnement demandé.\n'
                              '\n'
                              'SERA.5015(c)(3) prévoit un message initié par le commandant de bord comportant « '
                              'CANCELLING MY IFR FLIGHT », avec les modifications éventuelles du plan de vol ; '
                              "l'ATS n'invite pas directement ou indirectement à ce changement. Ne pas assimiler "
                              "« je vois le sol », une demande de renseignement météo ou l'accusé de réception "
                              "ATS à l'initiative du changement.\n"
                              '\n'
                              "Après changement, vérifier règles VFR, accès à l'espace, trajectoire et poursuite "
                              "du plan. Une annulation IFR n'est pas, par elle-même, une autorisation de "
                              "pénétrer tout espace ni un compte rendu d'arrivée. Conserver les distinctions "
                              'entre régime, autorisations applicables et formalités de clôture.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 010 comporte 30 questions en 45 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Entering controlled airspace under IFR requires the appropriate clearance '
                                 'before entry. Filing a flight plan is not a clearance. IFR cancellation is '
                                 'initiated by the pilot-in-command and notified to ATS with flight-plan '
                                 'changes. A brief period in VMC is insufficient: the pilot must anticipate and '
                                 'intend continued uninterrupted VMC for a reasonable period. IFR cancellation '
                                 'does not remove VFR requirements or airspace-specific clearances.\n'
                                 '\n'
                                 '### An explicit decision, with conditions for the remainder\n'
                                 'A VMC observation describes the present; cancellation also requires intent and '
                                 'expectation of continuing in those conditions for a reasonable period. The '
                                 'rule does not supply a number of minutes to invent. A known temporary clear '
                                 'patch does not satisfy that reasoning.\n'
                                 '\n'
                                 'SERA.5015(c)(3) requires a message initiated by the pilot-in-command '
                                 'containing “CANCELLING MY IFR FLIGHT”, with any flight-plan changes; ATS does '
                                 'not invite that change directly or indirectly. Do not equate “ground in '
                                 'sight”, a weather-information request or the ATS acknowledgement with '
                                 'initiating the change.\n'
                                 '\n'
                                 'After changing rules, check VFR requirements, airspace access, trajectory and '
                                 'continuation of the plan. IFR cancellation does not itself authorise entry '
                                 'into every airspace or constitute an arrival report. Keep flight rules, '
                                 'applicable clearances and closure formalities distinct.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 010 has 30 questions in 45 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_010_001_C01',
                    'concept_title': 'Séparer régime et conditions',
                    'level': 3,
                    'question': 'Après sortie de couche, les conditions VMC sont confirmées. Le vol conserve son '
                                'régime IFR et sa clairance. Comment décrire correctement sa situation ?',
                    'question_en': 'After leaving cloud, VMC are confirmed. The flight retains IFR and its '
                                   'clearance. How is its situation correctly described?',
                    'options': ['VFR avec clairance IFR résiduelle',
                                'IFR avec plan de vol désormais clôturé',
                                'VFR dès constat de visibilité suffisante',
                                'IFR en VMC, deux notions distinctes'],
                    'options_en': ['VFR with a residual IFR clearance',
                                   'IFR with the flight plan now closed',
                                   'VFR once sufficient visibility is observed',
                                   'IFR in VMC, two distinct concepts'],
                    'correct_answer': 'IFR en VMC, deux notions distinctes',
                    'explanation': 'La météo peut changer sans changer les règles suivies. Les deux réponses VFR '
                                   'déduisent un changement de régime de la météo seule ; la clôture du plan est '
                                   'une autre formalité. L’énoncé précise que le régime reste IFR.',
                    'explanation_en': 'Weather may change without changing flight rules. Both VFR options infer '
                                      'a rules change from weather alone; plan closure is a separate formality. '
                                      'The question explicitly retains IFR.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C01',
                    'concept_title': 'Séparer régime et conditions',
                    'level': 3,
                    'question': 'Vol IFR local prévu. Quel ensemble répond à la préparation visée par '
                                'SERA.2010(b), parmi ces dossiers proposés ?',
                    'question_en': 'A local IFR flight is planned. Which set meets the preparation addressed by '
                                   'SERA.2010(b), among these proposed dossiers?',
                    'options': ['Plan de vol accepté, équipement et météo confiés au contrôle',
                                'Informations utiles, météo disponible, besoins et solution alternative',
                                'Météo de départ et clairance, sans examiner une solution alternative',
                                'Carburant et route, météo déduite de la courte durée prévue'],
                    'options_en': ['Accepted flight plan, equipment and weather left to ATC',
                                   'Relevant information, available weather, requirements and alternative action',
                                   'Departure weather and clearance, without considering an alternative',
                                   'Fuel and route, weather inferred from the short planned duration'],
                    'correct_answer': 'Informations utiles, météo disponible, besoins et solution alternative',
                    'explanation': 'Le caractère local ne supprime pas la préparation IFR. Le dossier '
                                   'météo/clairance omet le repli ; la courte durée ne fournit pas une étude '
                                   'météo ; l’acceptation du plan ne transfère pas les vérifications du pilote à '
                                   'l’ATC. Les autres exigences propres au vol restent applicables.',
                    'explanation_en': 'Local operation does not remove IFR preparation. The weather/clearance '
                                      'dossier omits alternatives; short duration is not a weather study; plan '
                                      'acceptance does not transfer pilot checks to ATC. Other flight-specific '
                                      'requirements remain applicable.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C01',
                    'concept_title': 'Séparer régime et conditions',
                    'level': 3,
                    'question': 'En préparation, route IFR autorisée mais équipement requis indisponible ; '
                                'aucune substitution approuvée n’est établie. Quelle action résout la '
                                'contradiction ?',
                    'question_en': 'During planning, the IFR route is cleared but required equipment is '
                                   'unavailable; no approved substitution has been established. Which action '
                                   'resolves the conflict?',
                    'options': ['Rechercher une route compatible et faire adapter l’autorisation',
                                'Conserver la route en créditant la clairance comme aptitude technique',
                                'Conserver la route en prévoyant une navigation à vue en VMC',
                                'Changer la source affichée sans établir son admissibilité sur la route'],
                    'options_en': ['Find a compatible route and have the clearance amended',
                                   'Retain the route treating clearance as technical capability',
                                   'Retain the route planning visual navigation in forecast VMC',
                                   'Change displayed source without establishing route eligibility'],
                    'correct_answer': 'Rechercher une route compatible et faire adapter l’autorisation',
                    'explanation': 'Il faut établir une route compatible avec les moyens disponibles et obtenir '
                                   'la clairance correspondante avant son exécution. La clairance existante ne '
                                   'crée pas la capacité manquante ; les VMC prévues ne dispensent pas des '
                                   'exigences de la route IFR retenue ; afficher une autre source ne prouve pas '
                                   'que sa substitution est approuvée. Les données ne permettent pas de désigner '
                                   'une route de remplacement précise.',
                    'explanation_en': 'Establish a route compatible with available equipment and obtain the '
                                      'corresponding clearance before flying it. The existing clearance does not '
                                      'create the missing capability; forecast VMC do not waive requirements for '
                                      'the retained IFR route; displaying another source does not establish '
                                      'approved substitution. The inputs do not identify a specific replacement '
                                      'route.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Minimum IFR établi par l’État pour le secteur : 4 900 ft AMSL. Une addition '
                                'obstacle + marge subsidiaire donnerait 3 100 ft. Hors exception, quelle '
                                'référence retenir pour ce minimum ?',
                    'question_en': 'State-established IFR minimum for the sector: 4,900 ft AMSL. An '
                                   'obstacle-plus-fallback-margin calculation would give 3,100 ft. Absent '
                                   'exceptions, which reference governs this minimum?',
                    'options': ['3 900 ft, minimum établi moins marge subsidiaire',
                                '5 900 ft, minimum établi plus marge subsidiaire',
                                '4 900 ft, minimum établi',
                                '3 100 ft, résultat local plus précis'],
                    'options_en': ['3,900 ft, established minimum minus fallback margin',
                                   '5,900 ft, established minimum plus fallback margin',
                                   '4,900 ft, established minimum',
                                   '3,100 ft, more precise local result'],
                    'correct_answer': '4 900 ft, minimum établi',
                    'explanation': 'La branche subsidiaire s’emploie en l’absence de minimum établi : la '
                                   'référence donnée est donc 4 900 ft AMSL. 3 100 substitue un calcul ponctuel '
                                   'au minimum établi ; 3 900 = 4 900 − 1 000 retire à tort une marge supposée '
                                   'récupérable ; 5 900 = 4 900 + 1 000 ajoute la marge subsidiaire à un minimum '
                                   'déjà établi. Les autres limitations ne sont pas évaluées ici.',
                    'explanation_en': 'The fallback branch applies in the absence of an established minimum: the '
                                      'supplied reference is therefore 4,900 ft AMSL. 3,100 substitutes a point '
                                      'calculation for that minimum; 3,900 = 4,900 − 1,000 wrongly removes an '
                                      'assumed recoverable margin; 5,900 = 4,900 + 1,000 adds the fallback '
                                      'margin to an already established minimum. Other limitations are not '
                                      'evaluated here.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Sans minimum établi ni exception, hors relief élevé ou montagne, quel couple '
                                'marge / rayon correspond à SERA.5015(b) ?',
                    'question_en': 'With no established minimum or exception, outside high or mountainous '
                                   'terrain, which margin/radius pair corresponds to SERA.5015(b)?',
                    'options': ['1 000 ft / 8 km',
                                '1 000 ft / 8 NM',
                                '2 000 ft / 8 km',
                                '1 000 ft / diamètre de 8 km'],
                    'options_en': ['1,000 ft / 8 km',
                                   '1,000 ft / 8 NM',
                                   '2,000 ft / 8 km',
                                   '1,000 ft / 8 km diameter'],
                    'correct_answer': '1 000 ft / 8 km',
                    'explanation': 'La branche fournie emploie 1 000 ft au-dessus du plus haut obstacle dans un '
                                   'rayon de 8 km. Les NM changent l’unité ; 2 000 ft appartient à la branche '
                                   'montagne/relief élevé ; un diamètre de 8 km réduirait le rayon de moitié. Ce '
                                   'sont des valeurs de règle, distinctes des données fictives des exercices.',
                    'explanation_en': 'The stated branch uses 1,000 ft above the highest obstacle within an 8 km '
                                      'radius. NM changes the unit; 2,000 ft belongs to high/mountainous '
                                      'terrain; an 8 km diameter would halve the radius. These are rule values, '
                                      'distinct from fictional exercise inputs.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Région montagneuse, sans minimum établi ni exception ; inventaire complet, '
                                'position certaine. Dans le rayon prescrit, le plus haut obstacle est un mât de '
                                '640 ft au-dessus d’une base à 6 710 ft AMSL. Quel plancher résulte de cette '
                                'seule règle ?',
                    'question_en': 'Mountainous area, no established minimum or exception; complete inventory '
                                   'and certain position. Within the prescribed radius, the highest obstacle is '
                                   'a mast 640 ft above a base at 6,710 ft AMSL. What floor follows from this '
                                   'rule alone?',
                    'options': ['8 350 ft AMSL', '8 710 ft AMSL', '2 640 ft AMSL', '9 350 ft AMSL'],
                    'options_en': ['8,350 ft AMSL', '8,710 ft AMSL', '2,640 ft AMSL', '9,350 ft AMSL'],
                    'correct_answer': '9 350 ft AMSL',
                    'explanation': 'Sommet : 6 710 + 640 = 7 350 ft AMSL ; plancher : 7 350 + 2 000 = 9 350 ft '
                                   'AMSL. 8 350 utilise la marge non montagneuse ; 8 710 = 6 710 + 2 000 omet le '
                                   'mât ; 2 640 = 640 + 2 000 omet l’altitude de sa base. Vérification : 9 350 − '
                                   '7 350 = 2 000 ft de marge. Le résultat ne constitue pas une clairance de '
                                   'croisière.',
                    'explanation_en': 'Top elevation: 6,710 + 640 = 7,350 ft AMSL; floor: 7,350 + 2,000 = 9,350 '
                                      'ft AMSL. 8,350 uses the non-mountainous margin; 8,710 = 6,710 + 2,000 '
                                      'omits the mast; 2,640 = 640 + 2,000 omits base elevation. Check: 9,350 − '
                                      '7,350 = 2,000 ft obstacle clearance. The result is not a cruising '
                                      'clearance.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Obstacle à 8,4 km de la position affichée ; l’incertitude admise peut déplacer '
                                'la position de 0,7 km vers cet obstacle. Quelle conclusion sur son exclusion '
                                'est fondée ?',
                    'question_en': 'Obstacle 8.4 km from displayed position; admitted uncertainty can shift '
                                   'position 0.7 km towards it. Which conclusion about exclusion is justified?',
                    'options': ['Le rayon devient 8 NM pour tenir compte de l’incertitude',
                                'L’exclusion sur la distance nominale seule n’est pas établie',
                                'L’obstacle est exclu puisque 8,4 dépasse le rayon nominal',
                                'L’incertitude augmente forcément la distance à 9,1 km'],
                    'options_en': ['The radius becomes 8 NM to account for uncertainty',
                                   'Nominal distance alone does not establish exclusion',
                                   'The obstacle is excluded because 8.4 exceeds nominal radius',
                                   'Uncertainty necessarily increases distance to 9.1 km'],
                    'correct_answer': 'L’exclusion sur la distance nominale seule n’est pas établie',
                    'explanation': 'Une position admissible peut rapprocher l’obstacle à 8,4−0,7 = 7,7 km. '
                                   'L’exclure sur l’affichage seul ignore cette possibilité ; 9,1 ne retient que '
                                   'le sens favorable ; remplacer km par NM invente une règle. Traiter la '
                                   'précision réalisable, sans déduire ici une méthode universelle de majoration '
                                   'du rayon.',
                    'explanation_en': 'An admitted position can bring the obstacle to 8.4−0.7 = 7.7 km. '
                                      'Excluding it from display alone ignores that possibility; 9.1 uses only '
                                      'the favourable direction; changing km to NM invents a rule. Account for '
                                      'achievable accuracy without deriving a universal radius-increase method '
                                      'here.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Annexe : hors relief élevé ou montagne, aucun minimum établi ni exception. '
                                'Inventaire complet et incertitude de position négligée pour cet exercice. Quel '
                                'plancher ponctuel AMSL résulte de SERA.5015(b) ?',
                    'question_en': 'Annex: outside high/mountainous terrain, no established minimum or '
                                   'exception. Complete inventory and position uncertainty neglected for this '
                                   'exercise. Which pointwise AMSL floor follows from SERA.5015(b)?',
                    'options': ['5 680 ft', '5 150 ft', '4 150 ft', '3 670 ft'],
                    'options_en': ['5,680 ft', '5,150 ft', '4,150 ft', '3,670 ft'],
                    'correct_answer': '4 150 ft',
                    'explanation': 'A et B sont dans 8 km ; B est le plus haut : 3 150 + 1 000 = 4 150 ft AMSL. '
                                   '3 670 = 2 670 + 1 000 retient A ; 5 680 = 4 680 + 1 000 retient C hors du '
                                   'rayon à ce point ; 5 150 = 3 150 + 2 000 applique la marge montagne. '
                                   'Vérification : 4 150 − 3 150 = 1 000 ft. L’exclusion ponctuelle de C ne le '
                                   'rend pas sans effet ailleurs sur la route.',
                    'explanation_en': 'A and B are within 8 km; B is highest: 3,150 + 1,000 = 4,150 ft AMSL. '
                                      '3,670 = 2,670 + 1,000 selects A; 5,680 = 4,680 + 1,000 selects C outside '
                                      'the radius at this point; 5,150 = 3,150 + 2,000 uses the mountainous '
                                      'margin. Check: 4,150 − 3,150 = 1,000 ft. Excluding C at this point does '
                                      'not remove its significance elsewhere along the route.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Même annexe, mais un minimum IFR de secteur établi par l’État de 6 300 ft AMSL '
                                'est désormais donné. Hors exception, que change cette information ?',
                    'question_en': 'Same annex, but a State-established sector IFR minimum of 6,300 ft AMSL is '
                                   'now supplied. Absent exceptions, what does this change?',
                    'options': ['Le plancher subsidiaire reste prioritaire car les obstacles sont connus',
                                'Ajouter la marge subsidiaire au minimum établi devient nécessaire',
                                'Le minimum établi vaut aussi clairance de voler à cette altitude',
                                'Le minimum établi devient la référence de cette vérification'],
                    'options_en': ['The fallback floor stays primary because obstacles are known',
                                   'Adding the fallback margin to the established minimum becomes necessary',
                                   'The established minimum also clears flight at that altitude',
                                   'The established minimum becomes the reference for this check'],
                    'correct_answer': 'Le minimum établi devient la référence de cette vérification',
                    'explanation': 'La nouvelle donnée change la branche applicable : retenir le minimum établi '
                                   'de 6 300 ft AMSL pour cette vérification. L’inventaire ne permet pas de le '
                                   'remplacer par le plancher subsidiaire ; ajouter la marge subsidiaire '
                                   'compterait une protection supplémentaire non demandée par cette branche ; un '
                                   'minimum publié n’est pas une autorisation ATC. La suite exige encore les '
                                   'autres vérifications de niveau et de clairance.',
                    'explanation_en': 'The new input changes the applicable branch: use the established minimum '
                                      'of 6,300 ft AMSL for this check. The inventory does not permit replacing '
                                      'it with the fallback floor; adding the fallback margin would impose extra '
                                      'protection not required by this branch; a published minimum is not ATC '
                                      'permission. Other level and clearance checks still follow.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Préparation d’un segment contrôlé : niveau envisagé 5 500 ft, minimum '
                                'applicable 6 100 ft, demande de 6 500 ft encore sans réponse. Quel état du '
                                'dossier est correct ?',
                    'question_en': 'Planning a controlled segment: proposed level 5,500 ft, applicable minimum '
                                   '6,100 ft, request for 6,500 ft still unanswered. Which dossier status is '
                                   'correct?',
                    'options': ['Incompatibilité à résoudre avant exécution du segment',
                                'Projet validé dès envoi de la demande de niveau supérieur',
                                'Projet validé parce que 6 500 dépasse le minimum',
                                'Projet validé par arrondi du minimum au niveau envisagé'],
                    'options_en': ['Conflict to resolve before executing the segment',
                                   'Plan validated when the higher-level request is sent',
                                   'Plan validated because 6,500 exceeds the minimum',
                                   'Plan validated by rounding the minimum to the proposed level'],
                    'correct_answer': 'Incompatibilité à résoudre avant exécution du segment',
                    'explanation': '5 500 est sous le minimum ; 6 500 pourrait satisfaire ce seul seuil mais '
                                   'reste une demande. Envoyer une demande ne l’autorise pas ; le calcul de '
                                   'marge ne remplace pas la réponse ; arrondir vers le niveau envisagé masque '
                                   'l’incompatibilité. Le cas porte sur la préparation, pas une instruction de '
                                   'maintenir une altitude dangereuse.',
                    'explanation_en': '5,500 is below minimum; 6,500 could satisfy that threshold alone but '
                                      'remains a request. Sending a request does not clear it; margin '
                                      'calculation does not replace the response; rounding to the proposed level '
                                      'hides the conflict. This is planning, not an instruction to maintain an '
                                      'unsafe altitude.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Dossier « route/approche », avion entre T et R en espace contrôlé, hors '
                                'urgence. Toutes les valeurs sont des altitudes AMSL sous la même référence. '
                                'Quelle lecture sépare correctement minimum de route, altitude d’approche et '
                                'clairance reçue ?',
                    'question_en': 'Route/approach dossier, aircraft between T and R in controlled airspace, no '
                                   'emergency. All values are AMSL altitudes using the same reference. Which '
                                   'reading correctly separates route minimum, approach altitude and received '
                                   'clearance?',
                    'options': ['Descendre à 5 700 ft en route ; le minimum publié vaut autorisation',
                                'Descendre à 3 100 ft avant R ; la préparation de l’approche vaut accord',
                                'Maintenir 6 000 ft ; la suite d’approche exige conditions et clairance',
                                'Maintenir 6 000 ft jusqu’à R ; son passage autorise ensuite 3 100 ft'],
                    'options_en': ['Descend to 5,700 ft en route; the published minimum grants permission',
                                   'Descend to 3,100 ft before R; briefing the approach grants permission',
                                   'Maintain 6,000 ft; approach continuation needs conditions and clearance',
                                   'Maintain 6,000 ft to R; passing it then authorises 3,100 ft'],
                    'correct_answer': 'Maintenir 6 000 ft ; la suite d’approche exige conditions et clairance',
                    'explanation': 'La clairance reçue impose 6 000 ft ; le minimum de route de 5 700 ft '
                                   'n’autorise pas de lui-même une descente. Les 3 100 ft concernent le segment '
                                   'd’approche R–F, pas la route T–R : charger ou préparer la carte ne vaut pas '
                                   'clairance. Passer R ne crée pas non plus une autorisation de descente. '
                                   'Obtenir les instructions appropriées et vérifier les conditions du segment '
                                   'avant la transition. Le dossier ne fournit ni une trajectoire de descente '
                                   'validée ni une clairance d’approche implicite.',
                    'explanation_en': 'Received clearance requires 6,000 ft; the 5,700 ft route minimum does not '
                                      'itself authorise descent. The 3,100 ft value concerns approach segment '
                                      'R–F, not route T–R: loading or briefing the chart is not clearance. '
                                      'Passing R does not create descent permission either. Obtain appropriate '
                                      'instructions and verify segment conditions before transition. The dossier '
                                      'supplies neither a validated descent trajectory nor implied approach '
                                      'clearance.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'Plan IFR accepté, radio établie, aucune clairance pour pénétrer l’espace '
                                'contrôlé. Quelle démarche vise directement l’autorisation manquante ?',
                    'question_en': 'IFR plan accepted, radio contact established, no clearance to enter '
                                   'controlled airspace. Which action directly seeks the missing permission?',
                    'options': ['Actualiser l’heure estimée au point d’entrée',
                                'Demander la clairance appropriée avant l’entrée',
                                'Confirmer la fréquence active et l’indicatif',
                                'Confirmer que le plan accepté contient cette route'],
                    'options_en': ['Update estimated time at the entry point',
                                   'Request appropriate clearance before entry',
                                   'Confirm active frequency and callsign',
                                   'Confirm that the accepted plan contains this route'],
                    'correct_answer': 'Demander la clairance appropriée avant l’entrée',
                    'explanation': 'La demande de clairance traite l’autorisation manquante ; il faut l’obtenir '
                                   'avant l’entrée. Estimée, contact et contenu du plan sont des informations '
                                   'utiles mais ne constituent pas cette autorisation. Ne pas confondre '
                                   'préparation des données et accord reçu.',
                    'explanation_en': 'Requesting clearance addresses missing permission; it must be obtained '
                                      'before entry. Estimate, contact and plan contents are useful information '
                                      'but do not constitute that permission. Distinguish preparing information '
                                      'from receiving authorisation.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'Les conditions de poursuite VFR sont établies et le commandant décide le '
                                'changement. Quel élément caractérise l’initiative d’annulation IFR prévue par '
                                'SERA.5015(c) ?',
                    'question_en': 'Conditions for VFR continuation are established and the pilot-in-command '
                                   'decides to change. Which element characterises IFR cancellation initiative '
                                   'under SERA.5015(c)?',
                    'options': ['Message explicite du commandant avec modifications du plan',
                                'Annonce de sol en vue sans préciser le régime voulu',
                                'Accusé de réception ATS pris comme initiative du pilote',
                                'Message de clôture du plan pris comme changement de régime'],
                    'options_en': ['Explicit pilot-in-command message with flight-plan changes',
                                   'Ground-in-sight report without stating intended rules',
                                   'ATS acknowledgement treated as pilot initiative',
                                   'Flight-plan closure message treated as a change of rules'],
                    'correct_answer': 'Message explicite du commandant avec modifications du plan',
                    'explanation': 'Le commandant exprime spécifiquement l’annulation IFR et les modifications '
                                   'éventuelles du plan. Sol en vue décrit une observation ; l’accusé ATS répond '
                                   'au changement, ne l’initie pas ; la clôture du plan est une formalité '
                                   'distincte, pas le message de changement de régime. Employer l’expression '
                                   'prévue et les procédures applicables.',
                    'explanation_en': 'The pilot-in-command specifically states IFR cancellation and any '
                                      'flight-plan changes. Ground in sight describes an observation; ATS '
                                      'acknowledgement responds to, rather than initiates, the change; '
                                      'flight-plan closure is a separate formality, not the flight-rules change '
                                      'message. Use the prescribed expression and applicable procedures.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'Vol IFR dans une trouée ; retour en IMC prévu sur le segment suivant. Quel '
                                'élément empêche de fonder l’annulation sur cette seule observation ?',
                    'question_en': 'IFR flight in a clear patch; IMC expected again on the next segment. What '
                                   'prevents basing cancellation on this observation alone?',
                    'options': ['Absence de preuve que l’avion se trouve hors espace contrôlé',
                                'Absence de prévision de VMC ininterrompues pour la suite raisonnable',
                                'Absence d’un délai réglementaire fixe à chronométrer dans la trouée',
                                'Absence d’une invitation du contrôle à changer de régime'],
                    'options_en': ['No proof that the aircraft is outside controlled airspace',
                                   'No expectation of uninterrupted VMC for a reasonable continuation',
                                   'No fixed regulatory interval timed in the clear patch',
                                   'No ATC invitation to change flight rules'],
                    'correct_answer': 'Absence de prévision de VMC ininterrompues pour la suite raisonnable',
                    'explanation': 'Le retour IMC prévu contredit la continuité attendue. Inventer un délai fixe '
                                   'ne répond pas à la règle ; l’ATS ne doit pas inviter à l’annulation ; être '
                                   'hors espace contrôlé n’est pas la condition météorologique recherchée. '
                                   'L’observation locale ne décrit pas la suite du vol.',
                    'explanation_en': 'Expected IMC contradicts the required expectation of continuity. '
                                      'Inventing a fixed interval does not address the rule; ATS should not '
                                      'invite cancellation; being outside controlled airspace is not the '
                                      'meteorological condition at issue. Local observation does not describe '
                                      'the remainder.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'Après annulation IFR, un trajet VFR projeté traverse un espace dont la '
                                'clairance VFR est requise et non encore obtenue. Quelle conclusion garde '
                                'séparées les deux décisions ?',
                    'question_en': 'After IFR cancellation, the planned VFR route crosses airspace requiring a '
                                   'VFR clearance that has not yet been obtained. Which conclusion keeps the two '
                                   'decisions separate?',
                    'options': ['Utiliser l’annulation IFR comme autorisation VFR de pénétration',
                                'Déduire l’accord du maintien du contact avec le même contrôleur',
                                'Considérer le plan modifié comme autorisation d’accès',
                                'Obtenir l’autorisation applicable ou revoir le trajet avant l’entrée'],
                    'options_en': ['Use IFR cancellation as VFR entry permission',
                                   'Infer permission from continued contact with the same controller',
                                   'Treat the amended plan as access permission',
                                   'Obtain applicable clearance or revise the route before entry'],
                    'correct_answer': 'Obtenir l’autorisation applicable ou revoir le trajet avant l’entrée',
                    'explanation': 'Le changement de régime ne remplit pas l’exigence d’accès donnée. Annulation '
                                   'et modification du plan ne sont pas la clairance manquante ; conserver le '
                                   'contact avec un contrôleur n’établit pas à lui seul cette autorisation. Les '
                                   'conditions VFR et les autres contraintes restent à vérifier.',
                    'explanation_en': 'Changing flight rules does not satisfy the stated entry requirement. '
                                      'Cancellation and plan amendment are not the missing clearance; continued '
                                      'contact with a controller does not by itself establish permission. VFR '
                                      'conditions and other constraints still require checking.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'}]}
    save(data)
    path = ROOT / 'content/fr/ir/air_law/IR_010_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for index, annex in ((7, 'obstacles'), (8, 'obstacles'), (10, 'route')):
        for field in ('question', 'question_en'):
            lang = 'en/' if field.endswith('_en') else ''
            result['questions'][index][field] += f'\n\n![IR_010_001](/illustrations/{lang}ir-010-001-{annex}.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
