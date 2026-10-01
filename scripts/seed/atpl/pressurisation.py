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
                  'learning_objective': 'L’élève peut reconstruire pression cabine, différentiel et tendances '
                                        'sur plusieurs états, vérifier simultanément les contraintes fournies et '
                                        'expliquer les limites d’une conclusion fondée sur un seul indicateur.',
                  'learning_objective_en': 'The learner can reconstruct cabin pressure, differential and trends '
                                           'across successive states, check supplied constraints together and '
                                           'explain the limits of a conclusion based on one indication.',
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
                                   'alt': 'Pressurisation : pression, altitude cabine et surveillance'}},
     'concepts': [{'concept_id': 'ATPL_021_002_C01',
                   'title': 'Trois indications différentes',
                   'title_en': 'Three different indications',
                   'content': 'L’altitude cabine est l’altitude de l’atmosphère standard correspondant à la '
                              'pression dans la cabine. Ce n’est ni l’altitude réelle de l’avion ni une mesure '
                              'de sa hauteur au-dessus du terrain. La pression différentielle est Δp = p cabine '
                              '− p extérieure, dans la même unité. Le variomètre cabine indique la vitesse de '
                              'variation de l’altitude cabine. Exemple fictif : 75 kPa à l’intérieur et 30 kPa à '
                              'l’extérieur donnent 45 kPa de différentiel.\n'
                              '\n'
                              '### Comparer chaque état puis chaque variation\n'
                              'Calculer Δp sur une même ligne, avec deux pressions absolues exprimées dans la '
                              'même unité. Δp positif : pression intérieure supérieure, charge résultante vers '
                              'l’extérieur ; Δp négatif : pression extérieure supérieure, charge vers '
                              'l’intérieur. Ne pas confondre un différentiel qui diminue avec un différentiel '
                              'négatif.\n'
                              '\n'
                              '**Exemple guidé distinct :** cabine/extérieure passent de 85/46 kPa à 82/43 kPa. '
                              'Les deux différentiels valent 39 kPa. Pourtant, la pression cabine a baissé : son '
                              'altitude augmente. Contrôle par les variations : changement de Δp = changement de '
                              'pression cabine − changement de pression extérieure = (−3) − (−3) = 0. Une valeur '
                              'constante de Δp ne prouve donc pas une cabine constante.\n'
                              '\n'
                              'Le taux cabine est (altitude finale − altitude initiale)/durée. Exemple : 6 400 à '
                              '7 000 ft en 2 min donnent +300 ft/min. Ce signe positif décrit une altitude '
                              'cabine croissante, donc une pression cabine décroissante, pas nécessairement une '
                              'montée de l’avion. L’échelle pression/altitude est non linéaire : ne pas '
                              'convertir un nombre de kPa en pieds par un facteur constant inventé.',
                   'content_en': 'Cabin altitude is the standard-atmosphere altitude corresponding to cabin '
                                 'pressure. It is neither the aircraft’s true altitude nor its height above '
                                 'terrain. Differential pressure is Δp = cabin pressure − outside pressure, '
                                 'using the same unit. Cabin vertical speed indicates the rate of change of '
                                 'cabin altitude. Fictional example: 75 kPa inside and 30 kPa outside give a 45 '
                                 'kPa differential.\n'
                                 '\n'
                                 '### Compare each state, then each change\n'
                                 'Calculate Δp within one row, using two absolute pressures in the same unit. '
                                 'Positive Δp means higher internal pressure and outward net loading; negative '
                                 'Δp means higher external pressure and inward loading. Decreasing differential '
                                 'is not the same as negative differential.\n'
                                 '\n'
                                 '**Separate guided example:** cabin/outside pressures change from 85/46 kPa to '
                                 '82/43 kPa. Both differentials are 39 kPa. Yet cabin pressure has fallen, so '
                                 'cabin altitude rises. Cross-check through changes: change in Δp = '
                                 'cabin-pressure change − outside-pressure change = (−3) − (−3) = 0. Constant Δp '
                                 'therefore does not prove a constant cabin state.\n'
                                 '\n'
                                 'Cabin rate is (final altitude − initial altitude)/duration. Example: 6,400 to '
                                 '7,000 ft in 2 min gives +300 ft/min. Positive means increasing cabin altitude '
                                 'and decreasing cabin pressure, not necessarily aircraft climb. The '
                                 'pressure/altitude scale is nonlinear: do not invent a constant kPa-to-feet '
                                 'conversion.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_002_C02',
                   'title': 'Réguler le débit de sortie',
                   'title_en': 'Regulate outflow',
                   'content': 'Sur un système classique alimenté en air, le contrôleur agit sur la vanne de '
                              'décharge (outflow valve) pour régler la pression cabine. À alimentation et '
                              'conditions extérieures comparables, ouvrir davantage la sortie tend à réduire la '
                              'pression cabine et à augmenter son altitude ; fermer la sortie produit la '
                              'tendance inverse. Ce raisonnement suppose un débit entrant disponible et ne '
                              'remplace pas le schéma propre à l’avion. Ventilation, température et '
                              'pressurisation sont liées mais ne mesurent pas la même fonction.\n'
                              '\n'
                              '### Expliciter le modèle de régulation\n'
                              'Sur un court intervalle, si volume et température cabine sont approximativement '
                              'constants, la pression suit la masse d’air contenue. Variation de masse par '
                              'seconde = débit entrant − débit sortant total, fuites comprises. La sortie '
                              'contrôlée n’est donc qu’un terme du bilan. Fermer la vanne ne produit pas d’air : '
                              'avec alimentation perdue et fuite restante, la pression peut continuer à baisser. '
                              'La position commandée ne prouve pas la position réelle. Pour conclure à une vanne '
                              'défaillante, il faut des indices supplémentaires, notamment alimentation, '
                              'position réelle et étanchéité.',
                   'content_en': 'In a conventional air-supplied system, the controller operates the outflow '
                                 'valve to regulate cabin pressure. With comparable supply and external '
                                 'conditions, opening the outlet further tends to reduce cabin pressure and '
                                 'increase cabin altitude; closing it produces the opposite tendency. This '
                                 'reasoning assumes available inflow and does not replace the aircraft-specific '
                                 'schematic. Ventilation, temperature and pressurisation are related but are not '
                                 'the same function.\n'
                                 '\n'
                                 '### State the regulation model\n'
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
                              'différentiel positif excessif ; une protection de pression négative évite un '
                              'différentiel extérieur supérieur à l’intérieur au-delà des limites prévues. Les '
                              'valeurs limites sont propres au type.\n'
                              '\n'
                              '### Croiser les contraintes\n'
                              'Si le dossier fournit Δp maximal = L, il faut p cabine ≤ p extérieure + L. Une '
                              'pression cabine minimale Pmin impose en parallèle p cabine ≥ Pmin. L’intervalle '
                              'possible est donc [Pmin ; p extérieure + L] : si sa borne supérieure est '
                              'inférieure à Pmin, aucun réglage cabine ne satisfait les deux à cet état '
                              'extérieur.\n'
                              '\n'
                              '**Exemple fictif :** Pmin = 66 kPa, L = 61 kPa, extérieur = 22 kPa : cabine '
                              'admissible selon ces deux seuls critères entre 66 et 83 kPa. Refaire ce contrôle '
                              'pour chaque état ; vérifier séparément le taux de variation et les autres '
                              'limites. Ce domaine pédagogique n’est pas une enveloppe d’un avion réel. La '
                              'soupape différentielle protège une contrainte structurale ; son intervention ne '
                              'garantit pas une altitude cabine acceptable.',
                   'content_en': 'As the aircraft climbs, constant cabin pressure and decreasing outside '
                                 'pressure increase Δp. Once the differential limit is reached, the system '
                                 'cannot indefinitely maintain the same cabin altitude: cabin altitude increases '
                                 'if the aircraft continues climbing. A positive-pressure relief valve limits '
                                 'excessive positive differential; negative-pressure protection prevents outside '
                                 'pressure exceeding inside pressure beyond the intended limits. Limit values '
                                 'are type-specific.\n'
                                 '\n'
                                 '### Combine constraints\n'
                                 'If the dossier gives maximum Δp = L, cabin pressure must be ≤ outside pressure '
                                 '+ L. A minimum cabin pressure Pmin simultaneously requires cabin pressure ≥ '
                                 'Pmin. The feasible interval is [Pmin; outside pressure + L]: if its upper '
                                 'bound falls below Pmin, no cabin setting meets both at that outside state.\n'
                                 '\n'
                                 '**Fictional example:** Pmin = 66 kPa, L = 61 kPa, outside = 22 kPa: cabin '
                                 'pressure satisfies these two criteria between 66 and 83 kPa. Repeat for each '
                                 'state; check rate of change and other limits separately. This training domain '
                                 'is not a real-aircraft envelope. Differential relief protects a structural '
                                 'constraint; its operation does not guarantee acceptable cabin altitude.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_002_C04',
                   'title': 'Surveiller et réagir',
                   'title_en': 'Monitor and respond',
                   'content': 'Une perte de pressurisation peut accroître rapidement l’altitude cabine et '
                              'provoquer une hypoxie. La réponse suit les procédures de l’avion : utilisation '
                              'rapide de l’oxygène si requise, maîtrise de la trajectoire et descente d’urgence '
                              'lorsque nécessaire, en tenant compte du relief et des contraintes pertinentes. Il '
                              'n’existe pas de seuil universel inventé pour ce chapitre. Une pression cabine '
                              'proche de la pression extérieure ne prouve pas que l’air est respirable à haute '
                              'altitude. Avant ouverture des portes, vérifier la dépressurisation selon la '
                              'procédure.\n'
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
                              'force nette = Δp × surface, avec 1 kPa = 1 000 Pa et 1 Pa = 1 N/m². Exemple '
                              'indépendant : 0,9 kPa sur 1,1 m² donnent 990 N vers l’extérieur. Cette force '
                              'théorique ne décrit ni les verrous ni l’effort d’ouverture d’une porte réelle ; '
                              'l’autorisation d’ouverture suit la procédure du type.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 021 comporte 80 questions en 120 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Loss of pressurisation can rapidly increase cabin altitude and cause hypoxia. '
                                 'Follow aircraft procedures: prompt oxygen use when required, flight-path '
                                 'control and emergency descent when necessary, considering terrain and relevant '
                                 'constraints. This chapter invents no universal threshold. Cabin pressure close '
                                 'to outside pressure does not establish breathable conditions at high altitude. '
                                 'Before opening doors, verify depressurisation according to procedure.\n'
                                 '\n'
                                 '### Separate monitoring, cause and permission\n'
                                 'Rising cabin altitude and falling Δp in level flight are consistent with lost '
                                 'cabin pressure. They do not alone distinguish leakage, inadequate supply or '
                                 'incorrect regulation. Type-specific protective actions must not wait for '
                                 'complete cause identification. An indication returning within its band does '
                                 'not automatically resolve an alert or authorise door opening.\n'
                                 '\n'
                                 'To understand residual ground pressure, a flat-panel model gives net force = '
                                 'Δp × area, with 1 kPa = 1,000 Pa and 1 Pa = 1 N/m². Separate example: 0.9 kPa '
                                 'over 1.1 m² gives 990 N outward. This theoretical force describes neither '
                                 'locks nor actual door-opening effort; opening permission follows the aircraft '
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
                    'question': 'Cabine 81 kPa, extérieur 37 kPa. Quel différentiel et quel sens de charge '
                                'résultante ?',
                    'question_en': 'Cabin 81 kPa, outside 37 kPa. What differential and direction of net '
                                   'loading?',
                    'options': ['+44 kPa, vers l’extérieur',
                                '−44 kPa, vers l’intérieur',
                                '118 kPa, vers l’extérieur',
                                '2,19 kPa, vers l’extérieur'],
                    'options_en': ['+44 kPa, outward',
                                   '−44 kPa, inward',
                                   '118 kPa, outward',
                                   '2.19 kPa, outward'],
                    'correct_answer': '+44 kPa, vers l’extérieur',
                    'explanation': '81 − 37 = +44 kPa ; la pression interne est supérieure. −44 inverse les '
                                   'termes ; 118 additionne deux pressions absolues ; 2,19 divise les pressions '
                                   'et attribue à tort une unité à un rapport. Aucun seuil structural n’est '
                                   'fourni.',
                    'explanation_en': '81 − 37 = +44 kPa; internal pressure is higher. −44 reverses the terms; '
                                      '118 adds absolute pressures; 2.19 divides pressures and wrongly gives '
                                      'units to a ratio. No structural limit is supplied.',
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
                    'question': 'Une indication « altitude cabine 7 600 ft » est affichée. Quelle grandeur '
                                'décrit-elle directement ?',
                    'question_en': 'A “cabin altitude 7,600 ft” indication is displayed. Which quantity does it '
                                   'directly describe?',
                    'options': ['La différence géométrique entre avion et occupants',
                                'L’altitude vraie de l’avion calculée avec le QNH',
                                'La différence entre altitude avion et altitude terrain',
                                'La pression cabine exprimée sur une échelle d’atmosphère standard'],
                    'options_en': ['Geometric height difference between aircraft and occupants',
                                   'Aircraft true altitude calculated using QNH',
                                   'The difference between aircraft altitude and terrain elevation',
                                   'Cabin pressure expressed on a standard-atmosphere scale'],
                    'correct_answer': 'La pression cabine exprimée sur une échelle d’atmosphère standard',
                    'explanation': 'C’est une altitude-pression équivalente. Une différence géométrique ne '
                                   'décrit pas la pression ; le QNH et le terrain appartiennent à d’autres '
                                   'références. Les trois alternatives confondent altitude cabine et position de '
                                   'l’avion. Ni Δp ni hauteur au-dessus du terrain ne peuvent être déduits de ce '
                                   'seul affichage.',
                    'explanation_en': 'It is an equivalent pressure altitude. A geometric separation does not '
                                      'describe pressure; QNH and terrain belong to different references. All '
                                      'three alternatives confuse cabin altitude with aircraft position. Neither '
                                      'Δp nor terrain clearance follows from this indication alone.',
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
                    'question': 'Cabine/extérieure : 77/41 kPa puis 73/34 kPa. Comment évoluent altitude cabine '
                                'et Δp ?',
                    'question_en': 'Cabin/outside: 77/41 kPa, then 73/34 kPa. How do cabin altitude and Δp '
                                   'change?',
                    'options': ['Altitude cabine augmente ; Δp diminue de 3 kPa',
                                'Altitude cabine constante ; Δp augmente de 7 kPa',
                                'Altitude cabine augmente ; Δp augmente de 3 kPa',
                                'Altitude cabine diminue ; Δp augmente de 3 kPa'],
                    'options_en': ['Cabin altitude rises; Δp decreases by 3 kPa',
                                   'Cabin altitude unchanged; Δp increases by 7 kPa',
                                   'Cabin altitude rises; Δp increases by 3 kPa',
                                   'Cabin altitude falls; Δp increases by 3 kPa'],
                    'correct_answer': 'Altitude cabine augmente ; Δp augmente de 3 kPa',
                    'explanation': 'Δp initial = 77 − 41 = 36 ; final = 73 − 34 = 39 : +3 kPa. La pression '
                                   'cabine diminue, donc son altitude augmente. La deuxième option inverse '
                                   'pression/altitude ; la troisième inverse le changement de Δp ; la dernière '
                                   'ignore la baisse cabine et ne suit que l’extérieur. Une hausse du '
                                   'différentiel peut coexister avec une cabine qui monte.',
                    'explanation_en': 'Initial Δp = 77 − 41 = 36; final = 73 − 34 = 39: +3 kPa. Cabin pressure '
                                      'falls, so cabin altitude rises. The second option reverses '
                                      'pressure/altitude; the third reverses differential change; the last '
                                      'ignores cabin-pressure decrease and tracks outside pressure alone. '
                                      'Increasing differential can coexist with rising cabin altitude.',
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
                    'question': 'L’altitude cabine passe de 7 200 à 8 100 ft en 90 s, régulièrement. Quelle '
                                'indication moyenne et quel sens de pression cabine ?',
                    'question_en': 'Cabin altitude rises steadily from 7,200 to 8,100 ft in 90 s. What average '
                                   'indication and cabin-pressure trend?',
                    'options': ['+900 ft/min ; pression en baisse',
                                '+600 ft/min ; pression en baisse',
                                '+10 ft/min ; pression en baisse',
                                '−600 ft/min ; pression en hausse'],
                    'options_en': ['+900 ft/min; pressure falling',
                                   '+600 ft/min; pressure falling',
                                   '+10 ft/min; pressure falling',
                                   '−600 ft/min; pressure rising'],
                    'correct_answer': '+600 ft/min ; pression en baisse',
                    'explanation': 'Gain 900 ft, durée 90/60 = 1,5 min : 900/1,5 = +600 ft/min. 10 est en ft/s '
                                   'et non ft/min ; −600 inverse la variation ; 900 traite 90 s comme une '
                                   'minute. La baisse de pression cabine ne chiffre pas à elle seule la '
                                   'variation de Δp, faute de pression extérieure.',
                    'explanation_en': 'Gain 900 ft over 90/60 = 1.5 min: 900/1.5 = +600 ft/min. 10 is ft/s '
                                      'rather than ft/min; −600 reverses the change; 900 treats 90 s as one '
                                      'minute. Falling cabin pressure alone does not quantify Δp change without '
                                      'outside pressure.',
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
                    'question': 'Modèle à volume et température cabine constants : entrée 2,4 kg/s, sortie '
                                'totale 2,7 kg/s. Quelle tendance initiale ?',
                    'question_en': 'Constant cabin volume and temperature model: inflow 2.4 kg/s, total outflow '
                                   '2.7 kg/s. What initial trend?',
                    'options': ['Masse et pression diminuent ; altitude cabine augmente',
                                'Masse et pression augmentent ; altitude cabine diminue',
                                'Pression constante puisque l’alimentation est présente',
                                'Altitude cabine constante puisque le volume est fixe'],
                    'options_en': ['Mass and pressure decrease; cabin altitude increases',
                                   'Mass and pressure increase; cabin altitude decreases',
                                   'Pressure unchanged because supply is present',
                                   'Cabin altitude unchanged because volume is fixed'],
                    'correct_answer': 'Masse et pression diminuent ; altitude cabine augmente',
                    'explanation': 'Bilan = 2,4 − 2,7 = −0,3 kg/s : la masse diminue et, sous les hypothèses '
                                   'données, la pression aussi. La première erreur inverse le bilan ; présence '
                                   'd’alimentation ne signifie pas équilibre ; volume fixe ne signifie pas '
                                   'pression fixe. Sans volume ni température chiffrés, le taux de pression '
                                   'n’est pas calculable.',
                    'explanation_en': 'Balance = 2.4 − 2.7 = −0.3 kg/s: mass falls and, under the stated '
                                      'assumptions, so does pressure. The first error reverses the balance; '
                                      'supply does not mean equilibrium; fixed volume does not mean fixed '
                                      'pressure. Without numerical volume and temperature, pressure rate cannot '
                                      'be calculated.',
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
                    'question': 'Alimentation perdue, fuite persistante. L’outflow valve se ferme réellement, '
                                'mais la pression cabine continue à baisser. Quel mécanisme explique cette '
                                'possibilité ?',
                    'question_en': 'Supply lost, persistent leakage. The outflow valve actually closes, but '
                                   'cabin pressure keeps falling. Which mechanism explains this possibility?',
                    'options': ['La fermeture produit un débit entrant égal aux fuites',
                                'La fermeture impose une altitude cabine constante',
                                'La baisse de pression démontre que la vanne reste ouverte',
                                'La fermeture réduit une sortie sans remplacer l’air perdu'],
                    'options_en': ['Closure generates an inflow equal to leakage',
                                   'Closure imposes constant cabin altitude',
                                   'Falling pressure proves the valve remains open',
                                   'Closure reduces one outlet without replacing lost air'],
                    'correct_answer': 'La fermeture réduit une sortie sans remplacer l’air perdu',
                    'explanation': 'Avec fuite et sans apport, le bilan reste déficitaire même si la sortie '
                                   'contrôlée est fermée. Créer un apport ou imposer une altitude constante '
                                   'attribue à la vanne un rôle de source ; conclure vanne ouverte contredit '
                                   'l’état fourni et néglige la fuite. La tendance ne suffit donc pas à '
                                   'diagnostiquer une panne de vanne.',
                    'explanation_en': 'With leakage and no supply, mass balance remains negative despite closed '
                                      'controlled outflow. Creating inflow or imposing constant altitude assigns '
                                      'the valve a source role; concluding it is open contradicts the stated '
                                      'condition and ignores leakage. The trend alone cannot diagnose valve '
                                      'failure.',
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
                    'question': 'Ventilation audible et température confortable, mais alerte d’altitude cabine. '
                                'Quelle comparaison est pertinente pour interpréter l’état ?',
                    'question_en': 'Audible ventilation and comfortable temperature, but a cabin-altitude alert. '
                                   'Which comparison is relevant to interpreting the state?',
                    'options': ['Altitude avion seule à l’altitude sélectionnée au pilote automatique',
                                'Position commandée de la vanne seule au mode affiché',
                                'Pression/altitude cabine, taux cabine et différentiel aux limites du type',
                                'Température cabine et débit de ventilation au confort attendu'],
                    'options_en': ['Aircraft altitude alone against autopilot-selected altitude',
                                   'Commanded valve position alone against displayed mode',
                                   'Cabin pressure/altitude, cabin rate and differential against type limits',
                                   'Cabin temperature and ventilation flow against expected comfort'],
                    'correct_answer': 'Pression/altitude cabine, taux cabine et différentiel aux limites du type',
                    'explanation': 'Les indications de pression et de tendance évaluent la fonction concernée. '
                                   'Confort et ventilation ne prouvent pas la pression ; altitude avion n’est '
                                   'pas altitude cabine ; commande de vanne n’établit pas son effet ni sa '
                                   'position réelle. L’alerte demande les actions du type, sans attendre une '
                                   'sensation d’inconfort.',
                    'explanation_en': 'Pressure and trend indications assess the relevant function. Comfort and '
                                      'ventilation do not establish pressure; aircraft altitude is not cabin '
                                      'altitude; valve command establishes neither effect nor actual position. '
                                      'The alert calls for type-specific actions without waiting for discomfort.',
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
                    'question': 'Annexe des quatre états : contraintes fictives p cabine ≥ 73 kPa et Δp ≤ 48 '
                                'kPa, limites incluses. Quelle synthèse respecte les deux contrôles ?',
                    'question_en': 'Four-state annex: fictional constraints cabin pressure ≥ 73 kPa and Δp ≤ 48 '
                                   'kPa, boundaries included. Which summary respects both checks?',
                    'options': ['A/C/D passent ; B échoue car l’avion monte',
                                'A/B/C passent ; D échoue sur la pression cabine',
                                'A/B/D passent ; C échoue parce qu’il atteint 48',
                                'A/B/C/D passent puisque le différentiel reste admissible'],
                    'options_en': ['A/C/D pass; B fails because the aircraft climbs',
                                   'A/B/C pass; D fails cabin pressure',
                                   'A/B/D pass; C fails because it reaches 48',
                                   'A/B/C/D pass because differential stays admissible'],
                    'correct_answer': 'A/B/C passent ; D échoue sur la pression cabine',
                    'explanation': 'Δp A/B/C/D = 79−39 / 79−33 / 76−28 / 72−28 = 40/46/48/44 kPa. C est sur une '
                                   'limite incluse ; D a 72 < 73 malgré Δp admissible. Exclure C traite une '
                                   'limite incluse comme interdite ; tout accepter oublie la pression minimale ; '
                                   'rejeter B confond phase avion et dépassement. Ces seuls contrôles ne '
                                   'valident pas tout le vol.',
                    'explanation_en': 'Δp A/B/C/D = 79−39 / 79−33 / 76−28 / 72−28 = 40/46/48/44 kPa. C is on an '
                                      'included boundary; D has 72 < 73 despite acceptable Δp. Excluding C '
                                      'treats an included boundary as forbidden; accepting all omits minimum '
                                      'pressure; rejecting B confuses aircraft phase with exceedance. These '
                                      'checks alone do not validate the whole flight.',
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
                    'question': 'Nouveau point prévu : extérieur 26 kPa ; cabine minimale 73 kPa ; Δp maximal 48 '
                                'kPa. Quel intervalle cabine satisfait ces deux contraintes inclusives ?',
                    'question_en': 'New planned point: outside 26 kPa; minimum cabin pressure 73 kPa; maximum Δp '
                                   '48 kPa. Which cabin interval meets both inclusive constraints?',
                    'options': ['73 à 74 kPa', '26 à 48 kPa', '73 à 99 kPa', '74 à 121 kPa'],
                    'options_en': ['73 to 74 kPa', '26 to 48 kPa', '73 to 99 kPa', '74 to 121 kPa'],
                    'correct_answer': '73 à 74 kPa',
                    'explanation': 'Borne supérieure = 26 + 48 = 74 ; borne inférieure = 73. 26–48 prend les '
                                   'données extérieure/différentielle pour des pressions cabine ; 99 additionne '
                                   '26 à 73 au lieu de la limite Δp ; 74–121 déplace les bornes au lieu de '
                                   'croiser les contraintes. L’intervalle est étroit ; le taux de transition '
                                   'reste à vérifier.',
                    'explanation_en': 'Upper bound = 26 + 48 = 74; lower bound = 73. 26–48 treats '
                                      'outside/differential inputs as cabin pressures; 99 adds 26 to 73 instead '
                                      'of the Δp limit; 74–121 shifts bounds instead of intersecting '
                                      'constraints. The interval is narrow; transition rate still needs '
                                      'checking.',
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
                    'question': 'Dans un modèle de soupape de surpression positive, Δp tend à dépasser son '
                                'plafond et la soupape laisse sortir de l’air. Quelle conséquence explique sa '
                                'fonction et sa limite ?',
                    'question_en': 'In a positive-pressure relief model, Δp tends to exceed its ceiling and the '
                                   'valve releases air. Which consequence explains its function and limitation?',
                    'options': ['Réduire la charge différentielle garantit une altitude cabine basse',
                                'Faire sortir de l’air augmente directement la pression cabine',
                                'La soupape impose une pression extérieure plus élevée',
                                'Réduire la charge différentielle peut augmenter l’altitude cabine'],
                    'options_en': ['Reducing differential loading guarantees low cabin altitude',
                                   'Releasing air directly increases cabin pressure',
                                   'The valve imposes higher outside pressure',
                                   'Reducing differential loading may raise cabin altitude'],
                    'correct_answer': 'Réduire la charge différentielle peut augmenter l’altitude cabine',
                    'explanation': 'Une perte de masse d’air tend à abaisser la pression cabine, donc Δp et à '
                                   'élever l’altitude cabine. Protection structurale ne garantit pas protection '
                                   'physiologique ; la troisième proposition inverse le bilan ; la dernière '
                                   'attribue à la soupape une action sur l’atmosphère extérieure. Le débit '
                                   'entrant et la régulation influencent la réponse réelle.',
                    'explanation_en': 'Losing air mass tends to lower cabin pressure and Δp and raise cabin '
                                      'altitude. Structural protection does not guarantee physiological '
                                      'protection; the third option reverses the balance; the last gives the '
                                      'valve control over outside atmosphere. Inflow and regulation affect '
                                      'actual response.',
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
                    'question': 'Cabine 62 kPa, extérieur 67 kPa ; différentiel minimal fictif −3 kPa. Quelle '
                                'conclusion de signe et de limite ?',
                    'question_en': 'Cabin 62 kPa, outside 67 kPa; fictional minimum differential −3 kPa. Which '
                                   'sign and limit conclusion?',
                    'options': ['Δp = −5 kPa ; acceptable car inférieur à −3',
                                'Δp = −2 kPa ; différentiel dans la plage',
                                'Δp = −5 kPa ; limite négative dépassée de 2 kPa',
                                'Δp = +5 kPa ; seule la limite positive compte'],
                    'options_en': ['Δp = −5 kPa; acceptable because below −3',
                                   'Δp = −2 kPa; differential within the band',
                                   'Δp = −5 kPa; negative limit exceeded by 2 kPa',
                                   'Δp = +5 kPa; only positive limit matters'],
                    'correct_answer': 'Δp = −5 kPa ; limite négative dépassée de 2 kPa',
                    'explanation': '62 − 67 = −5, inférieur au minimum −3 : dépassement de 2 kPa vers le '
                                   'négatif, charge nette vers l’intérieur. +5 inverse la référence ; « '
                                   'inférieur donc acceptable » applique une borne maximale à une borne minimale '
                                   '; −2 confond écart à la limite et différentiel. Une protection négative vise '
                                   'à réduire cette différence, sans fournir ici une procédure de porte.',
                    'explanation_en': '62 − 67 = −5, below the minimum −3: a 2 kPa exceedance in the negative '
                                      'direction, with inward net loading. +5 reverses the reference; “lower '
                                      'therefore acceptable” treats a minimum as a maximum; −2 confuses distance '
                                      'from limit with differential. Negative-pressure protection aims to reduce '
                                      'this difference, without supplying a door procedure here.',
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
                    'question': 'Entre C et D de l’annexe, avion en palier et pression extérieure constante. '
                                'Quelle tendance et quelle limite de diagnostic ?',
                    'question_en': 'Between C and D in the annex, the aircraft is level and outside pressure '
                                   'constant. Which trend and diagnostic limit?',
                    'options': ['Altitude avion doit monter ; fuite cabine exclue',
                                'Altitude cabine augmente ; cause de la baisse de pression non identifiée',
                                'Altitude cabine diminue ; vanne ouverte prouvée',
                                'Altitude cabine constante ; Δp suffit à décrire les occupants'],
                    'options_en': ['Aircraft must climb; cabin leakage excluded',
                                   'Cabin altitude rises; cause of pressure loss not identified',
                                   'Cabin altitude falls; open valve proven',
                                   'Cabin altitude unchanged; Δp fully describes occupants'],
                    'correct_answer': 'Altitude cabine augmente ; cause de la baisse de pression non identifiée',
                    'explanation': 'Cabine 76→72 kPa : altitude cabine en hausse ; Δp 48→44 kPa. La première '
                                   'alternative inverse pression/altitude et invente une cause ; la suivante '
                                   'ignore la pression cabine ; la dernière contredit le palier fourni. Fuite, '
                                   'alimentation et régulation restent à examiner selon la procédure ; le '
                                   'différentiel moins élevé ne signifie pas amélioration de la cabine.',
                    'explanation_en': 'Cabin 76→72 kPa means rising cabin altitude; Δp falls 48→44 kPa. The '
                                      'first alternative reverses pressure/altitude and invents a cause; the '
                                      'next ignores cabin pressure; the last contradicts stated level flight. '
                                      'Leakage, supply and regulation still need procedural assessment; lower '
                                      'differential does not mean a better cabin state.',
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
                    'question': 'Alarme cabine confirmée et altitude cabine en hausse. La procédure d’exercice '
                                'impose d’abord protection oxygène de l’équipage et maîtrise de la trajectoire, '
                                'puis la suite de la checklist. Quelle stratégie respecte cette priorité ?',
                    'question_en': 'Confirmed cabin warning and rising cabin altitude. The exercise procedure '
                                   'requires crew oxygen protection and flight-path control first, then the '
                                   'remaining checklist. Which strategy follows that priority?',
                    'options': ['Exécuter les actions initiales puis examiner la cause avec la checklist',
                                'Identifier d’abord la pièce défaillante pour choisir la protection',
                                'Attendre un inconfort avant d’appliquer les actions initiales',
                                'Traiter seulement Δp tant que sa limite structurale est respectée'],
                    'options_en': ['Perform initial actions, then assess the cause with the checklist',
                                   'First identify the failed component to choose protection',
                                   'Wait for discomfort before performing initial actions',
                                   'Address only Δp while its structural limit is respected'],
                    'correct_answer': 'Exécuter les actions initiales puis examiner la cause avec la checklist',
                    'explanation': 'Le critère et la priorité sont fournis : protéger puis poursuivre la '
                                   'procédure. Chercher la cause d’abord retarde la barrière ; attendre un '
                                   'ressenti remplace l’alarme confirmée par un indice moins fiable ; Δp '
                                   'structurel ne renseigne pas seul sur l’altitude cabine. Le dossier '
                                   'n’autorise pas à improviser une altitude de descente ni un réglage '
                                   'd’oxygène.',
                    'explanation_en': 'The criterion and priority are supplied: protect, then continue the '
                                      'procedure. Cause-first delays the barrier; waiting for symptoms replaces '
                                      'a confirmed warning with less reliable evidence; structural Δp alone does '
                                      'not establish cabin altitude. The dossier does not authorise inventing a '
                                      'descent altitude or oxygen setting.',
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
                    'question': 'Projet de montée : pression extérieure prévue 23 kPa. Le dossier impose p '
                                'cabine ≥ 73 kPa et Δp ≤ 48 kPa. Quelle conclusion avant de retenir cet état ?',
                    'question_en': 'Planned climb: predicted outside pressure 23 kPa. The dossier requires cabin '
                                   'pressure ≥ 73 kPa and Δp ≤ 48 kPa. What conclusion is required before '
                                   'accepting that state?',
                    'options': ['Cabine 73 satisfait les deux puisque sa pression minimale est respectée',
                                'Cabine 71 satisfait les deux puisque Δp vaut 48',
                                'Cabine 72, moyenne des bornes, satisfait les deux',
                                'Aucun réglage ne satisfait les deux : plafond cabine 71 < 73'],
                    'options_en': ['Cabin 73 meets both because minimum pressure is respected',
                                   'Cabin 71 meets both because Δp is 48',
                                   'Cabin 72, the mean of the bounds, meets both',
                                   'No setting meets both: cabin ceiling 71 < 73'],
                    'correct_answer': 'Aucun réglage ne satisfait les deux : plafond cabine 71 < 73',
                    'explanation': 'Le différentiel impose p cabine ≤ 23 + 48 = 71, incompatible avec ≥73. À 73, '
                                   'Δp = 50, trop élevé ; à 71, pression cabine insuffisante ; à 72, les deux '
                                   'critères échouent (72<73 et 49>48). Il faut revoir le profil et les '
                                   'contraintes opérationnelles, pas faire une moyenne de limites incompatibles.',
                    'explanation_en': 'Differential requires cabin pressure ≤ 23 + 48 = 71, incompatible with '
                                      '≥73. At 73, Δp = 50 is too high; at 71, cabin pressure is insufficient; '
                                      'at 72, both fail (72<73 and 49>48). Revise the profile and operational '
                                      'constraints rather than averaging incompatible limits.',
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
                    'question': 'Au sol, Δp = +0,8 kPa sur un panneau plan de 1,6 m². Le dossier interdit '
                                'l’ouverture avant confirmation de dépressurisation selon la procédure. Quel '
                                'effort théorique et quelle conclusion ?',
                    'question_en': 'On the ground, Δp = +0.8 kPa over a flat 1.6 m² panel. The dossier prohibits '
                                   'opening before procedural confirmation of depressurisation. What theoretical '
                                   'force and conclusion?',
                    'options': ['1 280 N vers l’intérieur ; ouverture autorisée par le signe',
                                '0 N au sol ; ouverture autorisée après atterrissage',
                                '1 280 N vers l’extérieur ; dépressurisation à confirmer',
                                '1,28 N vers l’extérieur ; pression résiduelle négligeable'],
                    'options_en': ['1,280 N inward; sign permits opening',
                                   '0 N on the ground; landing permits opening',
                                   '1,280 N outward; depressurisation requires confirmation',
                                   '1.28 N outward; residual pressure negligible'],
                    'correct_answer': '1 280 N vers l’extérieur ; dépressurisation à confirmer',
                    'explanation': '0,8 kPa = 800 Pa ; 800 × 1,6 = 1 280 N vers l’extérieur. 1,28 oublie le '
                                   'facteur 1 000 ; vers l’intérieur inverse le signe ; zéro suppose que '
                                   'l’atterrissage annule la pression résiduelle. Le calcul ne donne pas '
                                   'l’effort aux verrous d’une vraie porte et n’autorise pas son ouverture : '
                                   'suivre le contrôle fourni.',
                    'explanation_en': '0.8 kPa = 800 Pa; 800 × 1.6 = 1,280 N outward. 1.28 omits the factor '
                                      '1,000; inward reverses sign; zero assumes landing removes residual '
                                      'pressure. This calculation does not give actual door-lock forces or '
                                      'permit opening: follow the supplied check.',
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
