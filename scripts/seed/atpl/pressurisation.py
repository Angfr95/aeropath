"""Bilingual teaching content; independent cases and explained mechanisms."""
import json
from shared.authoring import save
from shared.content import ROOT


def build():
    data = {'metadata': {'module_id': 'ATPL_021_002',
                  'program': 'ATPL',
                  'subject': 'aircraft_general',
                  'chapter_title': 'Pressurisation : pression, altitude cabine et surveillance',
                  'chapter_title_en': 'Pressurisation: pressure, cabin altitude and monitoring',
                  'reference_checked_on': '2026-10-01',
                  'learning_objective': 'L’élève sait calculer la pression cabine, le différentiel et leurs '
                                        'variations, vérifier les deux limites en même temps et ne pas conclure '
                                        'sur une seule indication.',
                  'learning_objective_en': 'The learner can calculate cabin pressure, the differential and their '
                                           'changes, check both limits at the same time and avoid concluding '
                                           'from a single indication.',
                  'estimated_duration_minutes': 35,
                  'difficulty': 'advanced',
                  'prerequisites': ['Pressions absolue et différentielle ; signes ; temps en minutes ; unités '
                                    'kPa, Pa et N.'],
                  'exam_subject': '021',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021',
                  'official_subject_format': {'questions': 80,
                                              'minutes': 120,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — aircraft systems',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'},
                              {'title': 'FAA — pressurisation, régulation et limites des indices',
                               'url': 'https://www.faa.gov/lessons_learned/transport_airplane/accidents/HCY522'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'ATPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['ATPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/atpl-021-002.svg',
                                   'title': 'Trois indications pour une seule cabine',
                                   'title_en': 'Three indications for one cabin',
                                   'subtitle': 'L’air entre par les moteurs ; la vanne de décharge règle ce '
                                               'qui sort.',
                                   'subtitle_en': 'Air comes in from the engines; the outflow valve sets what '
                                                  'leaves.',
                                   'alt': 'Fuselage : 75 kPa en cabine, soit 8 000 ft, et 30 kPa dehors, soit '
                                          '30 000 ft. Le différentiel vaut 45 kPa et pousse les parois vers '
                                          'l’extérieur. L’air entre par les moteurs et sort par la vanne de '
                                          'décharge. Le variomètre cabine indique +300 ft/min quand l’altitude '
                                          'cabine augmente.',
                                   'alt_en': 'Fuselage: 75 kPa in the cabin, i.e. 8,000 ft, and 30 kPa '
                                             'outside, i.e. 30,000 ft. The differential is 45 kPa and pushes '
                                             'the walls outwards. Air comes in from the engines and leaves '
                                             'through the outflow valve. The cabin VSI shows +300 ft/min when '
                                             'the cabin altitude increases.'}},
     'concepts': [{'concept_id': 'ATPL_021_002_C01',
                   'title': 'Trois indications différentes',
                   'title_en': 'Three different indications',
                   'content': 'L’altitude cabine est l’altitude de l’atmosphère standard correspondant à la '
                              'pression dans la cabine. Ce n’est ni l’altitude réelle de l’avion ni une mesure '
                              'de sa hauteur au-dessus du terrain. La pression différentielle est Δp = p cabine '
                              '− p extérieure, dans la même unité. Le variomètre cabine indique la vitesse de '
                              'variation de l’altitude cabine. Exemple : 75 kPa à l’intérieur et 30 kPa à '
                              'l’extérieur donnent 45 kPa de différentiel.\n'
                              '\n'
                              '### Comparer chaque état puis chaque variation\n'
                              'Calculer Δp sur une même ligne, avec deux pressions absolues exprimées dans la '
                              'même unité. Δp positif : pression intérieure supérieure, charge résultante vers '
                              'l’extérieur ; Δp négatif : pression extérieure supérieure, charge vers '
                              'l’intérieur. Ne pas confondre un différentiel qui diminue avec un différentiel '
                              'négatif.\n'
                              '\n'
                              '**Exemple guidé :** cabine/extérieure passent de 85/46 kPa à 82/43 kPa. Les deux '
                              'différentiels valent 39 kPa. Pourtant, la pression cabine a baissé : son altitude '
                              'augmente. Contrôle par les variations : changement de Δp = changement de pression '
                              'cabine − changement de pression extérieure = (−3) − (−3) = 0. Une valeur '
                              'constante de Δp ne prouve donc pas une cabine constante.\n'
                              '\n'
                              'Le taux cabine est (altitude finale − altitude initiale)/durée. Exemple : 6 400 à '
                              '7 000 ft en 2 min donnent +300 ft/min. Ce signe positif décrit une altitude '
                              'cabine croissante, donc une pression cabine décroissante, pas nécessairement une '
                              'montée de l’avion. L’échelle pression/altitude est non linéaire : aucun facteur '
                              'constant ne convertit des kPa en pieds.',
                   'content_en': 'Cabin altitude is the standard-atmosphere altitude corresponding to cabin '
                                 'pressure. It is neither the aircraft’s true altitude nor its height above '
                                 'terrain. Differential pressure is Δp = cabin pressure − outside pressure, '
                                 'using the same unit. Cabin vertical speed indicates the rate of change of '
                                 'cabin altitude. Example: 75 kPa inside and 30 kPa outside give a 45 kPa '
                                 'differential.\n'
                                 '\n'
                                 '### Compare each state, then each change\n'
                                 'Calculate Δp within one row, using two absolute pressures in the same unit. '
                                 'Positive Δp means higher internal pressure and outward net loading; negative '
                                 'Δp means higher external pressure and inward loading. Decreasing differential '
                                 'is not the same as negative differential.\n'
                                 '\n'
                                 '**Guided example:** cabin/outside pressures change from 85/46 kPa to 82/43 '
                                 'kPa. Both differentials are 39 kPa. Yet cabin pressure has fallen, so cabin '
                                 'altitude rises. Cross-check through changes: change in Δp = cabin-pressure '
                                 'change − outside-pressure change = (−3) − (−3) = 0. Constant Δp therefore does '
                                 'not prove a constant cabin state.\n'
                                 '\n'
                                 'Cabin rate is (final altitude − initial altitude)/duration. Example: 6,400 to '
                                 '7,000 ft in 2 min gives +300 ft/min. Positive means increasing cabin altitude '
                                 'and decreasing cabin pressure, not necessarily aircraft climb. The '
                                 'pressure/altitude scale is nonlinear: no constant factor converts kPa to feet.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_002_C02',
                   'title': 'Réguler le débit de sortie',
                   'title_en': 'Regulate outflow',
                   'content': 'Sur un système classique, les packs envoient dans la cabine de l’air prélevé sur '
                              'les moteurs ; le régulateur agit sur la vanne de décharge (outflow valve) pour '
                              'régler la pression cabine. À alimentation et conditions extérieures comparables, '
                              'ouvrir davantage la sortie tend à réduire la pression cabine et à augmenter son '
                              'altitude ; fermer la sortie produit la tendance inverse. Ce raisonnement suppose '
                              'un débit entrant disponible et ne remplace pas le schéma propre à l’avion. '
                              'Ventilation, température et pressurisation sont liées mais ne mesurent pas la '
                              'même fonction.\n'
                              '\n'
                              '### Le bilan d’air de la cabine\n'
                              'Sur un court intervalle, si volume et température cabine sont approximativement '
                              'constants, la pression suit la masse d’air contenue. Variation de masse par '
                              'seconde = débit entrant − débit sortant total, fuites comprises. La sortie '
                              'contrôlée n’est donc qu’un terme du bilan. Fermer la vanne ne produit pas d’air : '
                              'avec alimentation perdue et fuite restante, la pression peut continuer à baisser. '
                              'La position commandée ne prouve pas la position réelle. Pour conclure à une vanne '
                              'défaillante, il faut des indices supplémentaires, notamment alimentation, '
                              'position réelle et étanchéité.',
                   'content_en': 'In a conventional system, the packs send air bled from the engines into the '
                                 'cabin; the pressure controller operates the outflow valve to regulate cabin '
                                 'pressure. With comparable supply and external conditions, opening the outlet '
                                 'further tends to reduce cabin pressure and increase cabin altitude; closing it '
                                 'produces the opposite tendency. This reasoning assumes available inflow and '
                                 'does not replace the aircraft-specific schematic. Ventilation, temperature and '
                                 'pressurisation are related but are not the same function.\n'
                                 '\n'
                                 '### The cabin air balance\n'
                                 'Over a short interval with approximately constant cabin volume and '
                                 'temperature, pressure follows the contained air mass. Mass change per second = '
                                 'inflow − total outflow, including leakage. Controlled outflow is only one part '
                                 'of that balance. Closing a valve does not produce air: with lost supply and '
                                 'remaining leakage, pressure may keep falling. Commanded position does not '
                                 'establish actual position. Identifying valve failure needs further evidence, '
                                 'including supply, actual position and leakage.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_002_C03',
                   'title': 'Respecter les limites de structure',
                   'title_en': 'Respect structural limits',
                   'content': 'En montée de l’avion, une pression cabine constante et une pression extérieure '
                              'décroissante augmentent Δp. Une fois la limite différentielle atteinte, le '
                              'système ne peut pas conserver indéfiniment la même altitude cabine : celle-ci '
                              'augmente si l’avion continue sa montée. La soupape de surpression limite un '
                              'différentiel positif excessif ; une protection de pression négative empêche la '
                              'pression extérieure de dépasser trop la pression intérieure. Les valeurs limites '
                              'sont propres au type : sur un avion de transport à réaction, le différentiel '
                              'maximal est de l’ordre de 8 à 9 psi, soit 55 à 62 kPa.\n'
                              '\n'
                              '### Croiser les contraintes\n'
                              'Si le différentiel maximal vaut L, il faut p cabine ≤ p extérieure + L. Une '
                              'pression cabine minimale Pmin impose en parallèle p cabine ≥ Pmin. L’intervalle '
                              'possible est donc [Pmin ; p extérieure + L] : si sa borne supérieure est '
                              'inférieure à Pmin, aucun réglage cabine ne satisfait les deux à cet état '
                              'extérieur.\n'
                              '\n'
                              '**Exemple :** Pmin = 66 kPa, L = 61 kPa, extérieur = 22 kPa : la pression cabine '
                              'peut être réglée entre 66 et 83 kPa. Refaites ce contrôle à chaque altitude et '
                              'vérifiez à part la vitesse de variation. La soupape de surpression protège la '
                              'structure, pas les occupants : quand elle s’ouvre, la cabine perd de l’air et son '
                              'altitude augmente.',
                   'content_en': 'As the aircraft climbs, constant cabin pressure and decreasing outside '
                                 'pressure increase Δp. Once the differential limit is reached, the system '
                                 'cannot indefinitely maintain the same cabin altitude: cabin altitude increases '
                                 'if the aircraft continues climbing. A positive-pressure relief valve limits '
                                 'excessive positive differential; negative-pressure protection prevents outside '
                                 'pressure from exceeding inside pressure by too much. Limit values are '
                                 'type-specific: on a jet transport aeroplane, the maximum differential is '
                                 'around 8 to 9 psi, i.e. 55 to 62 kPa.\n'
                                 '\n'
                                 '### Combine constraints\n'
                                 'If the maximum differential is L, cabin pressure must be ≤ outside pressure + '
                                 'L. A minimum cabin pressure Pmin simultaneously requires cabin pressure ≥ '
                                 'Pmin. The feasible interval is [Pmin; outside pressure + L]: if its upper '
                                 'bound falls below Pmin, no cabin setting meets both at that outside state.\n'
                                 '\n'
                                 '**Example:** Pmin = 66 kPa, L = 61 kPa, outside = 22 kPa: cabin pressure can '
                                 'be set between 66 and 83 kPa. Repeat this check at each altitude and check the '
                                 'rate of change separately. The positive pressure relief valve protects the '
                                 'structure, not the occupants: when it opens, the cabin loses air and cabin '
                                 'altitude increases.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_002_C04',
                   'title': 'Surveiller et réagir',
                   'title_en': 'Monitor and respond',
                   'content': 'Une perte de pressurisation peut accroître rapidement l’altitude cabine et '
                              'provoquer une hypoxie. Les pilotes mettent d’abord leur masque à oxygène et '
                              'rétablissent la communication entre eux, puis déroulent la check-list ; si la '
                              'cabine ne peut plus être tenue, ils font une descente d’urgence en tenant compte '
                              'du relief. Sur un avion de transport, la certification (CS 25.841) limite '
                              'l’altitude cabine à 8 000 ft en exploitation normale et prévoit une alarme quand '
                              'elle dépasse 10 000 ft. Une pression cabine proche de la pression extérieure ne '
                              'prouve pas que l’air est respirable à haute altitude. Avant ouverture des portes, '
                              'vérifier la dépressurisation selon la procédure.\n'
                              '\n'
                              '### Différencier surveillance, cause et autorisation\n'
                              'Une hausse d’altitude cabine et une baisse de Δp en palier sont compatibles avec '
                              'une perte de pression cabine. Elles ne distinguent pas à elles seules fuite, '
                              'alimentation insuffisante ou mauvaise régulation. Les actions de protection '
                              'prévues par le type ne doivent pas attendre cette identification complète. Un '
                              'indicateur revenu dans sa plage ne résout pas automatiquement une alerte ni '
                              'n’autorise l’ouverture des portes.\n'
                              '\n'
                              'Pour comprendre une pression résiduelle au sol, le modèle d’un panneau plan donne '
                              'force nette = Δp × surface, avec 1 kPa = 1 000 Pa et 1 Pa = 1 N/m². Exemple : 0,9 '
                              'kPa sur 1,1 m² donnent 990 N vers l’extérieur. Cette force théorique ne décrit ni '
                              'les verrous ni l’effort d’ouverture d’une porte réelle ; l’autorisation '
                              'd’ouverture suit la procédure du type.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 021 comporte 80 questions en 120 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Loss of pressurisation can rapidly increase cabin altitude and cause hypoxia. '
                                 'The pilots first put on their oxygen masks and re-establish communication with '
                                 'each other, then run the checklist; if the cabin can no longer be held, they '
                                 'carry out an emergency descent, taking terrain into account. On a transport '
                                 'aeroplane, certification (CS 25.841) limits cabin altitude to 8,000 ft in '
                                 'normal operation and requires a warning when it exceeds 10,000 ft. Cabin '
                                 'pressure close to outside pressure does not establish breathable conditions at '
                                 'high altitude. Before opening doors, verify depressurisation according to '
                                 'procedure.\n'
                                 '\n'
                                 '### Separate monitoring, cause and permission\n'
                                 'Rising cabin altitude and falling Δp in level flight are consistent with lost '
                                 'cabin pressure. They do not alone distinguish leakage, inadequate supply or '
                                 'incorrect regulation. Type-specific protective actions must not wait for '
                                 'complete cause identification. An indication returning within its band does '
                                 'not automatically resolve an alert or authorise door opening.\n'
                                 '\n'
                                 'To understand residual ground pressure, a flat-panel model gives net force = '
                                 'Δp × area, with 1 kPa = 1,000 Pa and 1 Pa = 1 N/m². Example: 0.9 kPa over 1.1 '
                                 'm² gives 990 N outward. This theoretical force describes neither locks nor '
                                 'actual door-opening effort; opening permission follows the aircraft '
                                 'procedure.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 021 has 80 questions in 120 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_021_002_C01',
                    'concept_title': 'Trois indications différentes',
                    'level': 3,
                    'question': 'En croisière, la pression est de 81 kPa dans la cabine et de 37 kPa à '
                                'l’extérieur. Quel est le différentiel, et dans quel sens pousse-t-il sur le '
                                'fuselage ?',
                    'question_en': 'In the cruise, the pressure is 81 kPa in the cabin and 37 kPa outside. What '
                                   'is the differential, and in which direction does it push on the fuselage?',
                    'options': ['+44 kPa, vers l’extérieur',
                                '−44 kPa, vers l’intérieur',
                                '−44 kPa, vers l’extérieur',
                                '+44 kPa, vers l’intérieur'],
                    'options_en': ['+44 kPa, outward',
                                   '−44 kPa, inward',
                                   '−44 kPa, outward',
                                   '+44 kPa, inward'],
                    'correct_answer': '+44 kPa, vers l’extérieur',
                    'explanation': 'Δp = pression cabine − pression extérieure = 81 − 37 = +44 kPa. La pression '
                                   'est plus forte à l’intérieur : elle pousse le fuselage vers l’extérieur. '
                                   'Trouver −44, c’est soustraire dans l’autre sens. Un différentiel positif ne '
                                   'peut pas pousser vers l’intérieur : c’est le cas d’un différentiel négatif, '
                                   'quand la pression extérieure dépasse celle de la cabine.',
                    'explanation_en': 'Δp = cabin pressure − outside pressure = 81 − 37 = +44 kPa. The pressure '
                                      'is higher inside: it pushes the fuselage outward. Finding −44 means '
                                      'subtracting the other way round. A positive differential cannot push '
                                      'inward: that is the case of a negative differential, when outside '
                                      'pressure exceeds cabin pressure.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C01',
                    'concept_title': 'Trois indications différentes',
                    'level': 3,
                    'question': 'En croisière au FL 370, l’altitude cabine affichée est de 7 600 ft. Que '
                                'signifie cette valeur ?',
                    'question_en': 'In the cruise at FL 370, the cabin altitude display shows 7,600 ft. What '
                                   'does this value mean?',
                    'options': ['La cabine se trouve 7 600 ft plus bas que l’altitude-pression de l’avion',
                                'L’avion devra descendre à 7 600 ft en cas de dépressurisation',
                                'Le différentiel est celui d’un avion qui vole à 7 600 ft',
                                'La pression en cabine est celle de l’atmosphère standard à 7 600 ft'],
                    'options_en': ['The cabin is 7,600 ft lower than the aircraft’s pressure altitude',
                                   'The aircraft must descend to 7,600 ft if pressurisation is lost',
                                   'The differential is that of an aircraft flying at 7,600 ft',
                                   'The pressure in the cabin is that of the standard atmosphere at 7,600 ft'],
                    'correct_answer': 'La pression en cabine est celle de l’atmosphère standard à 7 600 ft',
                    'explanation': 'L’altitude cabine traduit une pression en altitude : dans la cabine, il '
                                   'règne la pression que l’atmosphère standard donne à 7 600 ft. Ce n’est pas '
                                   'une différence avec l’altitude de l’avion, ni une altitude de descente. Elle '
                                   'ne donne pas non plus le différentiel : pour cela, il faut aussi la pression '
                                   'extérieure, ici celle du FL 370.',
                    'explanation_en': 'Cabin altitude expresses a pressure as an altitude: the pressure in the '
                                      'cabin is that found at 7,600 ft in the standard atmosphere. It is not a '
                                      'difference from the aircraft’s altitude, nor a descent altitude. It does '
                                      'not give the differential either: for that, the outside pressure is also '
                                      'needed, here that of FL 370.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C01',
                    'concept_title': 'Trois indications différentes',
                    'level': 3,
                    'question': 'En montée, la pression cabine passe de 77 à 73 kPa et la pression extérieure de '
                                '41 à 34 kPa. Comment évoluent l’altitude cabine et le différentiel ?',
                    'question_en': 'In the climb, cabin pressure goes from 77 to 73 kPa and outside pressure '
                                   'from 41 to 34 kPa. How do cabin altitude and the differential change?',
                    'options': ['L’altitude cabine augmente et Δp diminue de 3 kPa',
                                'L’altitude cabine diminue et Δp diminue de 3 kPa',
                                'L’altitude cabine augmente et Δp augmente de 3 kPa',
                                'L’altitude cabine diminue et Δp augmente de 3 kPa'],
                    'options_en': ['Cabin altitude rises and Δp decreases by 3 kPa',
                                   'Cabin altitude falls and Δp decreases by 3 kPa',
                                   'Cabin altitude rises and Δp increases by 3 kPa',
                                   'Cabin altitude falls and Δp increases by 3 kPa'],
                    'correct_answer': 'L’altitude cabine augmente et Δp augmente de 3 kPa',
                    'explanation': 'Δp passe de 77 − 41 = 36 kPa à 73 − 34 = 39 kPa : il augmente de 3 kPa. La '
                                   'pression cabine baisse, donc l’altitude cabine augmente : les deux varient '
                                   'en sens inverse. Croire que Δp diminue, c’est ne regarder que la cabine, '
                                   'alors que la pression extérieure a baissé encore plus. L’altitude cabine '
                                   'peut donc augmenter en même temps que le différentiel.',
                    'explanation_en': 'Δp goes from 77 − 41 = 36 kPa to 73 − 34 = 39 kPa: it increases by 3 kPa. '
                                      'Cabin pressure falls, so cabin altitude rises: the two vary in opposite '
                                      'directions. Believing that Δp decreases means looking at the cabin alone, '
                                      'whereas outside pressure fell even more. Cabin altitude can therefore '
                                      'rise at the same time as the differential.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C01',
                    'concept_title': 'Trois indications différentes',
                    'level': 3,
                    'question': 'L’altitude cabine passe régulièrement de 7 200 ft à 8 100 ft en 90 s. '
                                'Qu’indique le variomètre cabine, et que fait la pression en cabine ?',
                    'question_en': 'Cabin altitude goes steadily from 7,200 ft to 8,100 ft in 90 s. What does '
                                   'the cabin vertical speed indicator show, and what does cabin pressure do?',
                    'options': ['+900 ft/min ; pression en baisse',
                                '+600 ft/min ; pression en baisse',
                                '+900 ft/min ; pression en hausse',
                                '+600 ft/min ; pression en hausse'],
                    'options_en': ['+900 ft/min; pressure falling',
                                   '+600 ft/min; pressure falling',
                                   '+900 ft/min; pressure rising',
                                   '+600 ft/min; pressure rising'],
                    'correct_answer': '+600 ft/min ; pression en baisse',
                    'explanation': 'L’altitude cabine gagne 900 ft en 90 s, soit 1,5 min : 900/1,5 = +600 '
                                   'ft/min. Trouver 900 ft/min, c’est compter 90 s comme une minute. Quand '
                                   'l’altitude cabine augmente, la pression en cabine baisse, comme dans '
                                   'l’atmosphère. Le différentiel, lui, dépend aussi de la pression extérieure.',
                    'explanation_en': 'Cabin altitude gains 900 ft in 90 s, i.e. 1.5 min: 900/1.5 = +600 ft/min. '
                                      'Finding 900 ft/min means counting 90 s as one minute. When cabin altitude '
                                      'increases, cabin pressure falls, as in the atmosphere. The differential '
                                      'also depends on outside pressure.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C02',
                    'concept_title': 'Réguler le débit de sortie',
                    'level': 3,
                    'question': 'La cabine reçoit 2,4 kg/s d’air et en perd 2,7 kg/s par l’outflow valve et les '
                                'fuites ; son volume et sa température ne changent pas. Que se passe-t-il ?',
                    'question_en': 'The cabin receives 2.4 kg/s of air and loses 2.7 kg/s through the outflow '
                                   'valve and leaks; its volume and temperature do not change. What happens?',
                    'options': ['La pression en cabine baisse et l’altitude cabine augmente',
                                'La pression en cabine monte et l’altitude cabine diminue',
                                'La pression en cabine est stable, car les packs fournissent de l’air',
                                'La pression en cabine est stable, car le volume ne change pas'],
                    'options_en': ['Cabin pressure falls and cabin altitude rises',
                                   'Cabin pressure rises and cabin altitude falls',
                                   'Cabin pressure is steady, because the packs supply air',
                                   'Cabin pressure is steady, because the volume does not change'],
                    'correct_answer': 'La pression en cabine baisse et l’altitude cabine augmente',
                    'explanation': 'Bilan : 2,4 − 2,7 = −0,3 kg/s. La cabine perd de l’air ; à volume et '
                                   'température constants, sa pression baisse, donc l’altitude cabine augmente. '
                                   'La pression ne monterait que si l’entrée dépassait la sortie. Elle ne serait '
                                   'stable qu’avec une entrée égale à la sortie : ni l’air des packs ni un '
                                   'volume fixe ne suffisent.',
                    'explanation_en': 'Balance: 2.4 − 2.7 = −0.3 kg/s. The cabin loses air; at constant volume '
                                      'and temperature, its pressure falls, so cabin altitude rises. Pressure '
                                      'would rise if inflow exceeded outflow. It would be steady if inflow '
                                      'equalled outflow: neither air from the packs nor a fixed volume is enough.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C02',
                    'concept_title': 'Réguler le débit de sortie',
                    'level': 3,
                    'question': 'Les deux packs sont en panne. L’outflow valve se ferme complètement, mais '
                                'l’altitude cabine continue d’augmenter. Pourquoi ?',
                    'question_en': 'Both packs have failed. The outflow valve closes fully, but cabin altitude '
                                   'keeps rising. Why?',
                    'options': ['Fermée, l’outflow valve laisse sortir autant d’air qu’ouverte',
                                'Le différentiel est trop faible pour retenir l’air dans la cabine',
                                'La soupape de surpression s’ouvre et vide la cabine',
                                'La cabine a des fuites et aucun air ne les compense plus'],
                    'options_en': ['When closed, the outflow valve lets out as much air as when open',
                                   'The differential is too low to keep the air in the cabin',
                                   'The positive pressure relief valve opens and empties the cabin',
                                   'The cabin has leaks and no air makes up for them any more'],
                    'correct_answer': 'La cabine a des fuites et aucun air ne les compense plus',
                    'explanation': 'Une cabine n’est jamais étanche : les packs compensent ses fuites en '
                                   'permanence. Sans eux, l’air continue de sortir, et fermer l’outflow valve ne '
                                   'fait que ralentir la perte : cette vanne règle une sortie, elle ne fournit '
                                   'pas d’air. La soupape de surpression ne s’ouvre que si le différentiel '
                                   'devient trop fort. Un faible différentiel ralentit les fuites, il ne les '
                                   'provoque pas.',
                    'explanation_en': 'A cabin is never airtight: the packs constantly make up for its leaks. '
                                      'Without them, air keeps escaping, and closing the outflow valve merely '
                                      'slows the loss: this valve controls an outlet, it does not supply air. '
                                      'The positive pressure relief valve opens only if the differential becomes '
                                      'too high. A low differential slows the leaks, it does not cause them.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C02',
                    'concept_title': 'Réguler le débit de sortie',
                    'level': 3,
                    'question': 'L’alarme d’altitude cabine retentit, mais la ventilation souffle et la '
                                'température est agréable. Une fois les masques mis, quelles indications '
                                'montrent l’état réel de la pressurisation ?',
                    'question_en': 'The cabin altitude warning sounds, but air is blowing and the temperature is '
                                   'comfortable. Once your masks are on, which indications show the true state '
                                   'of pressurisation?',
                    'options': ['L’altitude de l’avion et celle affichée au pilote automatique',
                                'La position commandée de l’outflow valve et le mode de régulation',
                                'L’altitude cabine, le variomètre cabine et le différentiel',
                                'Le débit des packs et la température de la cabine'],
                    'options_en': ['Aircraft altitude and the altitude selected on the autopilot',
                                   'The commanded outflow valve position and the control mode',
                                   'Cabin altitude, cabin vertical speed and differential pressure',
                                   'Pack flow and cabin temperature'],
                    'correct_answer': 'L’altitude cabine, le variomètre cabine et le différentiel',
                    'explanation': 'L’altitude cabine donne la pression que respirent les occupants, le '
                                   'variomètre cabine sa tendance et le différentiel la charge sur la structure '
                                   ': ces trois lectures décrivent la pressurisation. De l’air qui souffle à '
                                   'bonne température ne prouve pas que la cabine tient sa pression. L’altitude '
                                   'de l’avion n’est pas celle de la cabine, et une position commandée ne dit '
                                   'pas où se trouve vraiment la vanne.',
                    'explanation_en': 'Cabin altitude gives the pressure the occupants are breathing, cabin '
                                      'vertical speed its trend and the differential the load on the structure: '
                                      'these three readings describe pressurisation. Air blowing at a pleasant '
                                      'temperature does not prove that the cabin is holding its pressure. The '
                                      'aircraft’s altitude is not that of the cabin, and a commanded position '
                                      'does not say where the valve really is.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C03',
                    'concept_title': 'Respecter les limites de structure',
                    'level': 3,
                    'question': 'L’annexe donne quatre états de la cabine, numérotés de 1 à 4. La pression '
                                'cabine doit être d’au moins 73 kPa et le différentiel d’au plus 48 kPa, ces '
                                'valeurs étant admises. Quels états respectent les deux limites ?',
                    'question_en': 'The annex gives four cabin states, numbered 1 to 4. Cabin pressure must be '
                                   'at least 73 kPa and the differential at most 48 kPa, these values being '
                                   'allowed. Which states meet both limits?',
                    'options': ['Les états 1 et 2 ; le 3 dépasse le différentiel, le 4 manque de pression cabine',
                                'Les états 1, 2 et 3 ; le 4 manque de pression cabine',
                                'Les états 1, 2 et 4 ; le 3 dépasse le différentiel',
                                'Les quatre états ; le différentiel reste admissible'],
                    'options_en': ['States 1 and 2; state 3 exceeds the differential, state 4 lacks cabin '
                                   'pressure',
                                   'States 1, 2 and 3; state 4 lacks cabin pressure',
                                   'States 1, 2 and 4; state 3 exceeds the differential',
                                   'All four states; the differential stays within limits'],
                    'correct_answer': 'Les états 1, 2 et 3 ; le 4 manque de pression cabine',
                    'explanation': 'Différentiels : 79 − 39 = 40 kPa dans l’état 1, 79 − 33 = 46 dans l’état 2, '
                                   '76 − 28 = 48 dans l’état 3, 72 − 28 = 44 dans l’état 4. Aucun ne dépasse 48, '
                                   'et l’état 3, juste à la limite, est admis. La pression cabine suffit dans '
                                   'les états 1, 2 et 3 ; dans l’état 4, 72 kPa est sous les 73 exigés. Refuser '
                                   'l’état 3, c’est exclure une valeur admise ; accepter l’état 4, c’est ne '
                                   'contrôler que le différentiel.',
                    'explanation_en': 'Differentials: 79 − 39 = 40 kPa in state 1, 79 − 33 = 46 in state 2, 76 − '
                                      '28 = 48 in state 3, 72 − 28 = 44 in state 4. None exceeds 48, and state '
                                      '3, right at the limit, is allowed. Cabin pressure is sufficient in states '
                                      '1, 2 and 3; in state 4, 72 kPa is below the 73 required. Rejecting state '
                                      '3 means excluding an allowed value; accepting state 4 means checking the '
                                      'differential alone.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C03',
                    'concept_title': 'Respecter les limites de structure',
                    'level': 3,
                    'question': 'Au niveau prévu, la pression extérieure est de 26 kPa. La pression cabine doit '
                                'être d’au moins 73 kPa et le différentiel d’au plus 48 kPa. Quelles pressions '
                                'cabine conviennent ?',
                    'question_en': 'At the planned level, outside pressure is 26 kPa. Cabin pressure must be at '
                                   'least 73 kPa and the differential at most 48 kPa. Which cabin pressures are '
                                   'suitable?',
                    'options': ['73 à 74 kPa', '47 à 48 kPa', '73 à 99 kPa', '74 à 121 kPa'],
                    'options_en': ['73 to 74 kPa', '47 to 48 kPa', '73 to 99 kPa', '74 to 121 kPa'],
                    'correct_answer': '73 à 74 kPa',
                    'explanation': 'Le différentiel limite la pression cabine à 26 + 48 = 74 kPa ; le minimum '
                                   'exigé est de 73 kPa. Il reste donc 73 à 74 kPa. Répondre 47 à 48, c’est '
                                   'donner les différentiels correspondants et non les pressions cabine. 99 '
                                   'vient de 73 + 26 et 121 de 73 + 48 : c’est à la pression extérieure, et non '
                                   'au minimum cabine, que s’ajoute la limite de différentiel.',
                    'explanation_en': 'The differential limits cabin pressure to 26 + 48 = 74 kPa; the minimum '
                                      'required is 73 kPa. That leaves 73 to 74 kPa. Answering 47 to 48 gives '
                                      'the corresponding differentials, not the cabin pressures. 99 comes from '
                                      '73 + 26 and 121 from 73 + 48: the differential limit is added to outside '
                                      'pressure, not to the cabin minimum.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C03',
                    'concept_title': 'Respecter les limites de structure',
                    'level': 3,
                    'question': 'En croisière, le différentiel dépasse sa limite et la soupape de surpression '
                                's’ouvre. Que fait alors l’altitude cabine ?',
                    'question_en': 'In the cruise, the differential exceeds its limit and the positive pressure '
                                   'relief valve opens. What does cabin altitude then do?',
                    'options': ['Elle diminue, car le différentiel redevient normal',
                                'Elle diminue, car la soupape fait entrer de l’air',
                                'Elle ne change pas, car la soupape protège la structure',
                                'Elle augmente, car la cabine perd de l’air'],
                    'options_en': ['It falls, because the differential returns to normal',
                                   'It falls, because the valve lets air in',
                                   'It does not change, because the valve protects the structure',
                                   'It rises, because the cabin loses air'],
                    'correct_answer': 'Elle augmente, car la cabine perd de l’air',
                    'explanation': 'La soupape laisse sortir de l’air : la pression cabine baisse, donc le '
                                   'différentiel aussi, et l’altitude cabine augmente. Un différentiel qui '
                                   'diminue ne veut pas dire que la cabine descend : c’est l’inverse ici. La '
                                   'soupape protège bien la structure, mais au prix d’une cabine plus haute. Une '
                                   'soupape qui fait entrer de l’air existe : c’est celle de pression négative.',
                    'explanation_en': 'The valve lets air out: cabin pressure falls, so the differential does '
                                      'too, and cabin altitude rises. A decreasing differential does not mean '
                                      'that the cabin is descending: here it is the opposite. The valve does '
                                      'protect the structure, but at the cost of a higher cabin altitude. A '
                                      'valve that lets air in does exist: it is the negative pressure relief '
                                      'valve.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C03',
                    'concept_title': 'Respecter les limites de structure',
                    'level': 3,
                    'question': 'Après une descente rapide, la pression est de 62 kPa en cabine et de 67 kPa à '
                                'l’extérieur. Le différentiel ne doit pas descendre sous −3 kPa. Que '
                                'concluez-vous ?',
                    'question_en': 'After a rapid descent, the pressure is 62 kPa in the cabin and 67 kPa '
                                   'outside. The differential must not go below −3 kPa. What do you conclude?',
                    'options': ['Δp = −5 kPa ; limite négative respectée, car −5 est inférieur à −3',
                                'Δp = −2 kPa ; limite négative respectée, avec 1 kPa de marge',
                                'Δp = −5 kPa ; limite négative dépassée de 2 kPa',
                                'Δp = +5 kPa ; limite positive dépassée de 2 kPa'],
                    'options_en': ['Δp = −5 kPa; negative limit respected, because −5 is less than −3',
                                   'Δp = −2 kPa; negative limit respected, with a 1 kPa margin',
                                   'Δp = −5 kPa; negative limit exceeded by 2 kPa',
                                   'Δp = +5 kPa; positive limit exceeded by 2 kPa'],
                    'correct_answer': 'Δp = −5 kPa ; limite négative dépassée de 2 kPa',
                    'explanation': 'Δp = 62 − 67 = −5 kPa. La limite est un minimum de −3 kPa : −5 est en '
                                   'dessous, elle est donc dépassée de 2 kPa, et la pression extérieure pousse '
                                   'le fuselage vers l’intérieur. Trouver −2, c’est prendre l’écart à la limite '
                                   'pour le différentiel ; +5 vient d’une soustraction dans l’autre sens. La '
                                   'soupape de pression négative s’ouvre dans ce cas pour laisser entrer de '
                                   'l’air.',
                    'explanation_en': 'Δp = 62 − 67 = −5 kPa. The limit is a minimum of −3 kPa: −5 is below it, '
                                      'so it is exceeded by 2 kPa, and outside pressure pushes the fuselage '
                                      'inward. Finding −2 means taking the distance to the limit for the '
                                      'differential; +5 comes from subtracting the other way round. In this case '
                                      'the negative pressure relief valve opens to let air in.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C04',
                    'concept_title': 'Surveiller et réagir',
                    'level': 3,
                    'question': 'Dans l’annexe, l’avion est en palier entre les états 3 et 4. Qu’est-ce qui peut '
                                'expliquer l’évolution de la cabine ?',
                    'question_en': 'In the annex, the aircraft is in level flight between states 3 and 4. What '
                                   'can explain the change in the cabin?',
                    'options': ['L’outflow valve est restée bloquée en position fermée',
                                'La cabine fuit davantage, ou les packs fournissent moins d’air',
                                'L’outflow valve évacue moins d’air que les packs n’en fournissent',
                                'L’avion a rejoint une altitude où l’air extérieur est moins dense'],
                    'options_en': ['The outflow valve has stayed stuck closed',
                                   'The cabin is leaking more, or the packs are supplying less air',
                                   'The outflow valve lets out less air than the packs supply',
                                   'The aircraft has reached an altitude where the outside air is less dense'],
                    'correct_answer': 'La cabine fuit davantage, ou les packs fournissent moins d’air',
                    'explanation': 'De l’état 3 à l’état 4, la pression cabine passe de 76 à 72 kPa et la '
                                   'pression extérieure reste à 28 kPa : la cabine perd de l’air, son altitude '
                                   'augmente et le différentiel tombe de 48 à 44 kPa. Une fuite plus forte ou un '
                                   'débit des packs réduit l’expliquent ; ces relevés ne disent pas lequel des '
                                   'deux. Une vanne bloquée fermée, ou qui évacue trop peu, ferait au contraire '
                                   'monter la pression. Et l’avion n’a pas changé d’altitude, puisque la '
                                   'pression extérieure est constante.',
                    'explanation_en': 'From state 3 to state 4, cabin pressure goes from 76 to 72 kPa and '
                                      'outside pressure stays at 28 kPa: the cabin is losing air, cabin altitude '
                                      'rises and the differential falls from 48 to 44 kPa. A larger leak or a '
                                      'lower pack flow explains it; these readings do not say which of the two. '
                                      'A valve stuck closed, or letting out too little, would on the contrary '
                                      'raise the pressure. And the aircraft has not changed altitude, since '
                                      'outside pressure is constant.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C04',
                    'concept_title': 'Surveiller et réagir',
                    'level': 3,
                    'question': 'En croisière au FL 350, l’alarme d’altitude cabine retentit et l’altitude '
                                'cabine augmente. Que fait l’équipage en premier ?',
                    'question_en': 'In the cruise at FL 350, the cabin altitude warning sounds and cabin '
                                   'altitude is rising. What does the crew do first?',
                    'options': ['Mettre les masques à oxygène et rétablir la communication',
                                'Contrôler les packs et l’outflow valve pour trouver la panne',
                                'Commencer la descente d’urgence, puis mettre les masques',
                                'Fermer l’outflow valve en manuel, puis relire l’altitude cabine'],
                    'options_en': ['Put on the oxygen masks and re-establish communication',
                                   'Check the packs and the outflow valve to find the fault',
                                   'Start the emergency descent, then put on the masks',
                                   'Close the outflow valve manually, then read cabin altitude again'],
                    'correct_answer': 'Mettre les masques à oxygène et rétablir la communication',
                    'explanation': 'Les masques d’abord : à 35 000 ft, un pilote sans oxygène ne garde ses '
                                   'moyens que 30 à 90 s, et l’hypoxie ne se sent pas venir. Une fois protégé et '
                                   'en liaison avec l’autre pilote, l’équipage déroule la check-list : '
                                   'régulation, outflow valve, puis descente d’urgence si la cabine ne tient '
                                   'pas. Chercher la panne, agir sur la vanne ou descendre avant de respirer de '
                                   'l’oxygène, c’est risquer de perdre connaissance en route.',
                    'explanation_en': 'Masks first: at 35,000 ft, a pilot without oxygen stays effective for '
                                      'just 30 to 90 s, and hypoxia comes on unnoticed. Once protected and in '
                                      'contact with the other pilot, the crew runs the checklist: pressure '
                                      'control, outflow valve, then emergency descent if the cabin cannot be '
                                      'held. Looking for the fault, acting on the valve or descending before '
                                      'breathing oxygen means risking loss of consciousness on the way.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C04',
                    'concept_title': 'Surveiller et réagir',
                    'level': 3,
                    'question': 'Vous envisagez un niveau où la pression extérieure est de 23 kPa. La pression '
                                'cabine doit être d’au moins 73 kPa et le différentiel d’au plus 48 kPa. Ce '
                                'niveau convient-il ?',
                    'question_en': 'You are considering a level where outside pressure is 23 kPa. Cabin pressure '
                                   'must be at least 73 kPa and the differential at most 48 kPa. Is this level '
                                   'suitable?',
                    'options': ['Il convient, avec 73 kPa en cabine',
                                'Il convient, avec 71 kPa en cabine',
                                'Il est trop haut : il faudrait 96 kPa en cabine',
                                'Il est trop haut : il faudrait 50 kPa de différentiel'],
                    'options_en': ['It is suitable, with 73 kPa in the cabin',
                                   'It is suitable, with 71 kPa in the cabin',
                                   'It is too high: 96 kPa would be needed in the cabin',
                                   'It is too high: a 50 kPa differential would be needed'],
                    'correct_answer': 'Il est trop haut : il faudrait 50 kPa de différentiel',
                    'explanation': 'Avec 73 kPa en cabine, Δp = 73 − 23 = 50 kPa, au-dessus des 48 permis. Avec '
                                   '71 kPa, Δp revient à 48, mais la cabine passe sous son minimum de 73. Aucun '
                                   'réglage ne respecte les deux limites : il faut rester plus bas, là où la '
                                   'pression extérieure est d’au moins 73 − 48 = 25 kPa. Trouver 96 kPa, c’est '
                                   'additionner 73 et 23, ce qui ne correspond à aucune limite.',
                    'explanation_en': 'With 73 kPa in the cabin, Δp = 73 − 23 = 50 kPa, above the 48 allowed. '
                                      'With 71 kPa, Δp returns to 48, but the cabin drops below its minimum of '
                                      '73. No setting meets both limits: you must stay lower, where outside '
                                      'pressure is at least 73 − 48 = 25 kPa. Finding 96 kPa means adding 73 and '
                                      '23, which corresponds to no limit.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_002_C04',
                    'concept_title': 'Surveiller et réagir',
                    'level': 3,
                    'question': 'Au sol, il reste un différentiel de +0,8 kPa. Quelle force s’exerce sur une '
                                'porte de 1,6 m², et dans quel sens ?',
                    'question_en': 'On the ground, a differential of +0.8 kPa remains. What force acts on a 1.6 '
                                   'm² door, and in which direction?',
                    'options': ['1 280 N vers l’intérieur',
                                '1,28 N vers l’intérieur',
                                '1 280 N vers l’extérieur',
                                '1,28 N vers l’extérieur'],
                    'options_en': ['1,280 N inward',
                                   '1.28 N inward',
                                   '1,280 N outward',
                                   '1.28 N outward'],
                    'correct_answer': '1 280 N vers l’extérieur',
                    'explanation': '0,8 kPa = 800 Pa ; force = pression × surface = 800 × 1,6 = 1 280 N. Le '
                                   'différentiel est positif : la pression est plus forte en cabine et pousse la '
                                   'porte vers l’extérieur. C’est le poids d’environ 130 kg : voilà pourquoi on '
                                   'vérifie que la cabine est dépressurisée avant d’ouvrir. Trouver 1,28 N, '
                                   'c’est oublier de convertir les kPa en Pa.',
                    'explanation_en': '0.8 kPa = 800 Pa; force = pressure × area = 800 × 1.6 = 1,280 N. The '
                                      'differential is positive: the pressure is higher in the cabin and pushes '
                                      'the door outward. That is the weight of about 130 kg: this is why the '
                                      'cabin is checked to be depressurised before opening. Finding 1.28 N means '
                                      'forgetting to convert kPa to Pa.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'}]}
    save(data)
    path = ROOT / 'content/fr/atpl/aircraft_general/ATPL_021_002_application.json'
    saved = json.loads(path.read_text(encoding='utf-8'))
    annexes = {8: 'atpl-021-002-pressure-states', 12: 'atpl-021-002-pressure-states'}
    for number, stem in annexes.items():
        for field, folder, label in [('question','','Dossier'),('question_en','en/','Dossier')]:
            saved['questions'][number-1][field] += f'\n\n![{label}](/illustrations/{folder}{stem}.svg)'
    path.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
