"""CPL 081: retained load/stall progression and combined mass-bank cases."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'CPL_081_001',
                  'program': 'CPL',
                  'subject': 'principles_of_flight',
                  'chapter_title': 'Virage, facteur de charge et décrochage',
                  'chapter_title_en': 'Turning, load factor and stall',
                  'reference_checked_on': '2026-09-26',
                  'learning_objective': 'Calculer le facteur de charge d’un virage en palier, prévoir la vitesse '
                                        'de décrochage selon la masse et l’inclinaison, et connaître les limites '
                                        'de ces calculs.',
                  'learning_objective_en': 'Calculate the load factor in a level turn, predict the stall speed '
                                           'from mass and bank, and know the limits of these calculations.',
                  'estimated_duration_minutes': 35,
                  'difficulty': 'advanced',
                  'prerequisites': ['Portance, poids, incidence et configuration / Lift, weight, angle of attack '
                                    'and configuration',
                                    'Rapports, racines carrées et cosinus fourni / Ratios, square roots and '
                                    'supplied cosine'],
                  'exam_subject': '081',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081',
                  'official_subject_format': {'questions': 37,
                                              'minutes': 75,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — aérodynamique',
                               'url': 'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'CPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['CPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/cpl-081-001.svg',
                                   'title': 'L’inclinaison et la masse font monter Vs',
                                   'title_en': 'Bank and mass both raise Vs',
                                   'subtitle': 'Virage en palier : la vitesse de décrochage suit la racine de '
                                               'la charge.',
                                   'subtitle_en': 'Level turn: the stalling speed follows the square root of '
                                                  'the load.',
                                   'alt': 'Vitesses de décrochage en virage en palier : 58, 61,8 et 71 kt à 1 '
                                          '100 kg pour 0, 28 et 48° d’inclinaison ; 60,8, 64,8 et 74,5 kt à 1 '
                                          '210 kg.',
                                   'alt_en': 'Stalling speeds in a level turn: 58, 61.8 and 71 kt at 1,100 kg '
                                             'for 0, 28 and 48° of bank; 60.8, 64.8 and 74.5 kt at 1,210 kg.'}},
     'concepts': [{'concept_id': 'CPL_081_001_C01',
                   'title': 'Équilibrer un virage en palier',
                   'title_en': 'Balance a level turn',
                   'content': '![CPL_081_001](/illustrations/cpl-081-001.svg)\n'
                              '\n'
                              'En virage, la portance s’incline avec l’avion. En palier, sa composante verticale '
                              'doit toujours équilibrer le poids ; sa composante horizontale fait tourner '
                              'l’avion. La portance totale dépasse donc le poids : leur rapport est le facteur '
                              'de charge, n = L/W. En virage coordonné et stabilisé en palier, n = 1/cos φ. '
                              'Exemple : à 30° d’inclinaison, cos φ = 0,866 et n ≈ 1,15. Ensuite, n augmente de '
                              'plus en plus vite ; calculez vous-même les valeurs à 45° et à 60°, à connaître '
                              'par cœur. Ni la masse ni la vitesse n’entrent dans la formule. En revanche, elle '
                              'suppose le palier : en ressource ou en dérapage, l’inclinaison seule ne donne pas '
                              'n.',
                   'content_en': '![CPL_081_001](/illustrations/en/cpl-081-001.svg)\n'
                                 '\n'
                                 'In a turn, lift tilts with the aircraft. In level flight, its vertical '
                                 'component must still balance the weight; its horizontal component turns the '
                                 'aircraft. Total lift therefore exceeds the weight: their ratio is the load '
                                 'factor, n = L/W. In a steady coordinated level turn, n = 1/cos φ. Example: at '
                                 '30° of bank, cos φ = 0.866 and n ≈ 1.15. Beyond that, n increases faster and '
                                 'faster; calculate the values at 45° and 60° yourself, and learn them by heart. '
                                 'Neither mass nor speed enters the formula. However, it assumes level flight: '
                                 'in a pull-up or a skid, bank alone does not give n.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_081_001_C02',
                   'title': 'Relier charge et décrochage',
                   'title_en': 'Relate load to stall',
                   'content': 'L’aile décroche quand elle atteint l’incidence critique, quelle que soit la '
                              'vitesse. Plus elle doit porter, plus elle atteint cette incidence tôt. À masse et '
                              'configuration égales, Vs,n = Vs,1 × √n, où Vs,1 est la vitesse de décrochage à 1 '
                              'g, en palier et ailes horizontales. Si Vs,1 = 60 kt, elle devient 73,5 kt à n = '
                              '1,5. Retenez la racine : 50 % de charge en plus n’augmentent Vs que de 22 %. En '
                              'virage serré ou en ressource, l’avion peut donc décrocher bien au-dessus de sa Vs '
                              'à 1 g : c’est le décrochage sous facteur de charge.',
                   'content_en': 'The wing stalls when it reaches the critical angle of attack, whatever the '
                                 'speed. The more it has to carry, the sooner it reaches this angle. At equal '
                                 'mass and configuration, Vs,n = Vs,1 × √n, where Vs,1 is the stall speed at 1 '
                                 'g, in level flight with wings level. If Vs,1 = 60 kt, it becomes 73.5 kt at n '
                                 '= 1.5. Remember the root: 50% more load increases Vs by only 22%. In a steep '
                                 'turn or a pull-up, the aircraft can therefore stall well above its 1 g Vs: '
                                 'this is an accelerated stall.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_081_001_C03',
                   'title': 'Masse et limites',
                   'title_en': 'Mass and limits',
                   'content': 'À configuration égale, Vs varie comme la racine carrée de la masse : 10 % de '
                              'masse en plus augmentent Vs d’environ 5 % (√1,10 ≈ 1,05). Le diagramme V-n '
                              '(vitesse, facteur de charge) montre le domaine de vol et ses limites. À basse '
                              'vitesse, l’aile décroche avant de trop charger la structure : la limite est '
                              'aérodynamique. Au-dessus de la vitesse de manœuvre VA, tirer à fond sur le manche '
                              'peut dépasser le facteur de charge limite : la limite est structurale. La vitesse '
                              'maximale ferme le diagramme. VA baisse quand l’avion s’allège. Elle suppose un '
                              'seul braquage complet, sur un seul axe : elle ne protège ni contre des inversions '
                              'rapides des commandes, ni contre toutes les rafales.\n'
                              '\n'
                              '### Masse et inclinaison ensemble\n'
                              'Au décrochage, la portance varie comme le carré de la vitesse, et l’aile doit '
                              'porter n fois le poids. Si la masse et le facteur de charge changent tous les '
                              'deux, on a donc : Vs nouvelle = Vs référence × √[(M/Mref) × n]. En virage '
                              'coordonné et stabilisé en palier, n = 1/cos φ. La configuration et la densité de '
                              'l’air doivent rester les mêmes.\n'
                              '\n'
                              '**Exemple guidé :** Vs = 58 kt à 1 100 kg et 1 g. À 1 210 kg, en virage en palier '
                              'avec cos φ = 0,88 (environ 28°), le rapport des masses vaut 1,10 et le facteur de '
                              'charge 1/0,88 = 1,136. Leur produit est 1,25 : Vs = 58 × √1,25 = 64,8 kt. Deux '
                              'erreurs classiques : oublier la racine (58 × 1,25 = 72,5 kt), et corriger deux '
                              'fois la masse alors que la Vs de départ l’était déjà.\n'
                              '\n'
                              'Pour savoir si Vs monte ou descend, comparez le produit (M/Mref) × n à 1. Un '
                              'avion plus léger peut décrocher plus vite en virage : 10 % de masse en moins '
                              '(0,90) et environ 26° d’inclinaison (n = 1/0,90) se compensent exactement ; plus '
                              'incliné, l’avion décroche à une vitesse plus élevée qu’au départ. N’arrondissez '
                              'qu’à la fin du calcul.\n'
                              '\n'
                              'Cette vitesse ne dit rien de la structure, ni de la puissance nécessaire pour '
                              'tenir le palier. Et si l’avion n’est plus en palier ou s’il dérape, l’inclinaison '
                              'seule ne suffit plus pour la calculer.',
                   'content_en': 'In the same configuration, Vs varies with the square root of mass: 10% more '
                                 'mass increases Vs by about 5% (√1.10 ≈ 1.05). The V-n diagram (speed, load '
                                 'factor) shows the flight envelope and its limits. At low speed, the wing '
                                 'stalls before overloading the structure: the limit is aerodynamic. Above '
                                 'manoeuvring speed VA, pulling fully back on the stick can exceed the limit '
                                 'load factor: the limit is structural. Maximum speed closes the diagram. VA '
                                 'decreases as the aircraft gets lighter. It assumes a single full deflection, '
                                 'about a single axis: it protects neither against rapid control reversals nor '
                                 'against every gust.\n'
                                 '\n'
                                 '### Mass and bank together\n'
                                 'At the stall, lift varies with the square of speed, and the wing must carry n '
                                 'times the weight. If mass and load factor both change, then: new Vs = '
                                 'reference Vs × √[(M/Mref) × n]. In a steady coordinated level turn, n = 1/cos '
                                 'φ. Configuration and air density must stay the same.\n'
                                 '\n'
                                 '**Worked example:** Vs = 58 kt at 1,100 kg and 1 g. At 1,210 kg, in a level '
                                 'turn with cos φ = 0.88 (about 28°), the mass ratio is 1.10 and the load factor '
                                 '1/0.88 = 1.136. Their product is 1.25: Vs = 58 × √1.25 = 64.8 kt. Two classic '
                                 'errors: omitting the root (58 × 1.25 = 72.5 kt), and correcting for mass twice '
                                 'when the starting Vs already was.\n'
                                 '\n'
                                 'To know whether Vs goes up or down, compare the product (M/Mref) × n with 1. A '
                                 'lighter aircraft may stall at a higher speed in a turn: 10% less mass (0.90) '
                                 'and about 26° of bank (n = 1/0.90) offset each other exactly; with more bank, '
                                 'the aircraft stalls at a higher speed than at the start. Round only at the end '
                                 'of the calculation.\n'
                                 '\n'
                                 'This speed says nothing about the structure, or about the power needed to hold '
                                 'level flight. And if the aircraft is no longer level or is skidding, bank '
                                 'alone is no longer enough to calculate it.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_081_001_C04',
                   'title': 'Gérer la marge en virage',
                   'title_en': 'Manage turning margins',
                   'content': 'Plus vous inclinez en palier, plus il faut de portance, et plus la traînée '
                              'induite augmente. Sans puissance en plus, la vitesse baisse pendant que Vs monte '
                              ': la marge fond des deux côtés. Le piège classique est le dernier virage trop '
                              'serré. Le pilote pousse le palonnier vers l’intérieur pour tourner plus vite ; '
                              'l’avion dérape, l’aile basse décroche la première et la vrille commence, trop bas '
                              'pour en sortir. Si vous dépassez l’axe, remettez les gaz au lieu de serrer. En '
                              'cas de décrochage, réduisez d’abord l’incidence ; les ailes à plat et la '
                              'puissance viennent ensuite, dans l’ordre de votre manuel.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 081 comporte 37 questions en 75 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'The more you bank in level flight, the more lift is needed, and the more '
                                 'induced drag increases. Without more power, speed falls while Vs rises: the '
                                 'margin shrinks from both sides. The classic trap is a turn to final that is '
                                 'too tight. The pilot pushes the rudder towards the inside to turn faster; the '
                                 'aircraft skids, the lower wing stalls first and the spin begins, too low to '
                                 'recover. If you overshoot the centreline, go around instead of tightening. If '
                                 'you stall, reduce the angle of attack first; levelling the wings and adding '
                                 'power come next, in the order given in your manual.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 081 has 37 questions in 75 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'Vous virez en palier à 60° d’inclinaison, en virage coordonné et stabilisé (cos '
                                '60° = 0,5). Quel est le facteur de charge ?\n'
                                '\n'
                                '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'question_en': 'You are in a steady coordinated level turn at 60° of bank (cos 60° = 0.5). '
                                   'What is the load factor?\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'options': ['2', '0,5', '1', '4'],
                    'options_en': ['2', '0.5', '1', '4'],
                    'correct_answer': '2',
                    'explanation': 'En palier, n = 1/cos φ = 1/0,5 = 2 : l’aile porte deux fois le poids. 0,5 '
                                   'est le cosinus lui-même, 1 la valeur en ligne droite et 4 le carré du '
                                   'résultat.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'In level flight, n = 1/cos φ = 1/0.5 = 2: the wing carries twice the '
                                      'weight. 0.5 is the cosine itself, 1 the value in straight flight and 4 '
                                      'the square of the result.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'En virage stabilisé en palier, qu’est-ce qui équilibre le poids de l’avion ?',
                    'question_en': 'In a steady level turn, what balances the weight of the aircraft?',
                    'options': ['La composante horizontale de la portance',
                                'La portance totale',
                                'La force centrifuge',
                                'La composante verticale de la portance'],
                    'options_en': ['The horizontal component of lift',
                                   'Total lift',
                                   'Centrifugal force',
                                   'The vertical component of lift'],
                    'correct_answer': 'La composante verticale de la portance',
                    'explanation': 'En virage, la portance s’incline avec l’avion. Sa composante verticale (L '
                                   'cos φ) équilibre le poids ; sa composante horizontale (L sin φ) fait tourner '
                                   'l’avion. La portance totale est donc plus grande que le poids. La force '
                                   'centrifuge est horizontale : elle ne peut pas porter l’avion.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'In a turn, lift tilts with the aircraft. Its vertical component (L cos φ) '
                                      'balances the weight; its horizontal component (L sin φ) turns the '
                                      'aircraft. Total lift is therefore greater than the weight. Centrifugal '
                                      'force is horizontal: it cannot support the aircraft.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'Vous virez en palier à 45° d’inclinaison, en virage coordonné et stabilisé (cos '
                                '45° ≈ 0,707). Quel est le facteur de charge ?',
                    'question_en': 'You are in a steady coordinated level turn at 45° of bank (cos 45° ≈ 0.707). '
                                   'What is the load factor?',
                    'options': ['2,000', '1,000', '1,414', '0,707'],
                    'options_en': ['2.000', '1.000', '1.414', '0.707'],
                    'correct_answer': '1,414',
                    'explanation': 'En palier, n = 1/cos φ = 1/0,707 ≈ 1,414 : l’aile porte 41 % de plus qu’en '
                                   'ligne droite. 0,707 est le cosinus lui-même, 1,000 la valeur en ligne droite '
                                   'et 2,000 le carré du résultat.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'In level flight, n = 1/cos φ = 1/0.707 ≈ 1.414: the wing carries 41% more '
                                      'than in straight flight. 0.707 is the cosine itself, 1.000 the value in '
                                      'straight flight and 2.000 the square of the result.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'Vous calculez le facteur de charge d’un virage avec n = 1/cos φ. Que faut-il '
                                'pour que cette formule soit juste ?',
                    'question_en': 'You calculate the load factor in a turn with n = 1/cos φ. What is needed for '
                                   'this formula to be correct?',
                    'options': ['Que la vitesse reste supérieure à VA',
                                'Que le virage soit coordonné et en palier',
                                'Que l’avion soit à sa masse de référence',
                                'Que le virage soit fait au taux standard'],
                    'options_en': ['The speed must stay above VA',
                                   'The turn must be coordinated and level',
                                   'The aircraft must be at its reference mass',
                                   'The turn must be flown at rate one'],
                    'correct_answer': 'Que le virage soit coordonné et en palier',
                    'explanation': 'En palier et sans dérapage, la composante verticale de la portance équilibre '
                                   'le poids : L cos φ = W, donc n = L/W = 1/cos φ. Ni la vitesse, ni la masse, '
                                   'ni le taux de virage n’apparaissent. En ressource, la trajectoire se courbe '
                                   'vers le haut ; en dérapage, d’autres forces s’ajoutent : l’inclinaison ne '
                                   'suffit plus pour connaître n.',
                    'explanation_en': 'In level flight without skidding, the vertical component of lift balances '
                                      'the weight: L cos φ = W, so n = L/W = 1/cos φ. Neither speed, mass nor '
                                      'rate of turn appears. In a pull-up, the flight path curves upwards; in a '
                                      'skid, other forces are added: bank is no longer enough to know n.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'À 1 g, votre avion décroche à 50 kt. À la même masse et dans la même '
                                'configuration, à quelle vitesse décroche-t-il sous un facteur de charge de 2 ?',
                    'question_en': 'At 1 g, your aircraft stalls at 50 kt. At the same mass and in the same '
                                   'configuration, at what speed does it stall at a load factor of 2?',
                    'options': ['70,7 kt', '100 kt', '25 kt', '50 kt'],
                    'options_en': ['70.7 kt', '100 kt', '25 kt', '50 kt'],
                    'correct_answer': '70,7 kt',
                    'explanation': 'La vitesse de décrochage varie comme la racine du facteur de charge : 50 × '
                                   '√2 = 70,7 kt. 100 multiplie par 2 sans prendre la racine, 25 divise au lieu '
                                   'de multiplier et 50 oublie la charge.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'Stall speed varies with the square root of the load factor: 50 × √2 = '
                                      '70.7 kt. 100 multiplies by 2 without taking the root, 25 divides instead '
                                      'of multiplying and 50 ignores the load.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'À 1 g, votre avion décroche à 50 kt. À la même masse et dans la même '
                                'configuration, à quelle vitesse décroche-t-il à n = 1,414 ?',
                    'question_en': 'At 1 g, your aircraft stalls at 50 kt. At the same mass and in the same '
                                   'configuration, at what speed does it stall at n = 1.414?',
                    'options': ['70,7 kt', '35,4 kt', '100 kt', '59,5 kt'],
                    'options_en': ['70.7 kt', '35.4 kt', '100 kt', '59.5 kt'],
                    'correct_answer': '59,5 kt',
                    'explanation': 'Vs varie comme la racine de n : 50 × √1,414 ≈ 59,5 kt. 70,7 multiplie par '
                                   '1,414 sans prendre la racine, 35,4 divise par 1,414 et 100 élève 1,414 au '
                                   'carré.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'Vs varies with the square root of n: 50 × √1.414 ≈ 59.5 kt. 70.7 '
                                      'multiplies by 1.414 without taking the root, 35.4 divides by 1.414 and '
                                      '100 squares 1.414.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'Qu’est-ce qui provoque le décrochage d’une aile ?',
                    'question_en': 'What makes a wing stall?',
                    'options': ['Une vitesse inférieure à la Vs du manuel',
                                'Un facteur de charge supérieur au maximum autorisé',
                                'Une incidence supérieure à l’incidence critique',
                                'Une portance devenue inférieure au poids de l’avion'],
                    'options_en': ['A speed below the Vs in the manual',
                                   'A load factor above the permitted maximum',
                                   'An angle of attack above the critical angle',
                                   'Lift that has become smaller than the weight'],
                    'correct_answer': 'Une incidence supérieure à l’incidence critique',
                    'explanation': 'L’aile décroche quand son incidence dépasse l’incidence critique, à '
                                   'n’importe quelle vitesse et dans n’importe quelle assiette. La Vs du manuel '
                                   'ne vaut que pour une masse, une configuration et 1 g : en virage ou en '
                                   'ressource, l’avion décroche plus vite. Dépasser le facteur de charge limite '
                                   'abîme la structure ; une portance inférieure au poids courbe la trajectoire '
                                   'vers le bas, sans décrochage.',
                    'explanation_en': 'The wing stalls when its angle of attack exceeds the critical angle, at '
                                      'any speed and in any attitude. The Vs in the manual only applies to one '
                                      'mass, one configuration and 1 g: in a turn or a pull-up, the aircraft '
                                      'stalls at a higher speed. Exceeding the limit load factor damages the '
                                      'structure; lift smaller than the weight curves the flight path downwards, '
                                      'without a stall.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'En sortie de piqué, vous tirez sur le manche et le facteur de charge n '
                                'augmente. Que devient la vitesse de décrochage ?',
                    'question_en': 'Pulling out of a dive, you pull on the stick and the load factor n '
                                   'increases. What happens to the stall speed?',
                    'options': ['Elle augmente en proportion de n',
                                'Elle augmente comme la racine carrée de n',
                                'Elle ne change pas, car la masse est la même',
                                'Elle diminue, car la portance augmente'],
                    'options_en': ['It increases in proportion to n',
                                   'It increases with the square root of n',
                                   'It does not change, because the mass is the same',
                                   'It decreases, because lift increases'],
                    'correct_answer': 'Elle augmente comme la racine carrée de n',
                    'explanation': 'L’aile doit porter n fois le poids, et sa portance au décrochage varie comme '
                                   'le carré de la vitesse : Vs augmente donc comme √n. L’avion peut décrocher '
                                   'bien au-dessus de sa Vs à 1 g, même nez bas. La proportion directe exagère '
                                   'l’effet ; la masse n’a pas changé, mais l’aile porte davantage ; et plus de '
                                   'portance demandée, c’est plus d’incidence, donc un décrochage plus tôt.',
                    'explanation_en': 'The wing must carry n times the weight, and its lift at the stall varies '
                                      'with the square of speed: Vs therefore increases with √n. The aircraft '
                                      'can stall well above its 1 g Vs, even nose down. Direct proportion '
                                      'exaggerates the effect; the mass has not changed, but the wing carries '
                                      'more; and more lift required means more angle of attack, hence an earlier '
                                      'stall.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'À 1 000 kg et 1 g, votre avion décroche à 50 kt. Dans la même configuration et '
                                'toujours à 1 g, à quelle vitesse décroche-t-il à 1 210 kg ?',
                    'question_en': 'At 1,000 kg and 1 g, your aircraft stalls at 50 kt. In the same '
                                   'configuration and still at 1 g, at what speed does it stall at 1,210 kg?',
                    'options': ['55 kt', '60,5 kt', '45,5 kt', '50 kt'],
                    'options_en': ['55 kt', '60.5 kt', '45.5 kt', '50 kt'],
                    'correct_answer': '55 kt',
                    'explanation': 'Vs varie comme la racine carrée de la masse : 50 × √(1 210/1 000) = 50 × 1,1 '
                                   '= 55 kt. 60,5 applique le rapport des masses sans la racine, 45,5 divise au '
                                   'lieu de multiplier et 50 oublie la masse.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'Vs varies with the square root of mass: 50 × √(1,210/1,000) = 50 × 1.1 = '
                                      '55 kt. 60.5 applies the mass ratio without the root, 45.5 divides instead '
                                      'of multiplying and 50 ignores the mass.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'Vous volez sous la vitesse de manœuvre VA de votre masse. Pouvez-vous inverser '
                                'rapidement le palonnier, d’une butée à l’autre ?',
                    'question_en': 'You are flying below the manoeuvring speed VA for your mass. Can you rapidly '
                                   'reverse the rudder, from one stop to the other?',
                    'options': ['Oui : sous VA, l’aile décroche avant la rupture',
                                'Oui, si les ailes restent à l’horizontale',
                                'Non : l’avion décrocherait aussitôt',
                                'Non : la structure peut céder, même sous VA'],
                    'options_en': ['Yes: below VA, the wing stalls before it breaks',
                                   'Yes, provided the wings stay level',
                                   'No: the aircraft would stall at once',
                                   'No: the structure may fail, even below VA'],
                    'correct_answer': 'Non : la structure peut céder, même sous VA',
                    'explanation': 'VA suppose un seul braquage complet, sur un seul axe. Des inversions rapides '
                                   'font déraper l’avion d’un côté puis de l’autre et ajoutent les efforts : la '
                                   'dérive peut se rompre à toute vitesse, même sous VA. Que l’aile décroche '
                                   'avant de casser protège l’aile quand on tire sur le manche, pas la dérive. '
                                   'Des ailes horizontales n’y changent rien, et le danger n’est pas le '
                                   'décrochage.',
                    'explanation_en': 'VA assumes a single full deflection, about a single axis. Rapid reversals '
                                      'make the aircraft sideslip one way then the other and add up the loads: '
                                      'the fin may fail at any speed, even below VA. The wing stalling before it '
                                      'breaks protects the wing when you pull on the stick, not the fin. Wings '
                                      'level make no difference, and the danger is not the stall.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'Le tableau compare votre avion en référence, puis plus lourd et en virage en '
                                'palier, coordonné et stabilisé. À quelle vitesse décroche-t-il dans ce virage, '
                                'à 0,1 kt près ?',
                    'question_en': 'The table compares your aircraft in the reference condition, then heavier '
                                   'and in a steady coordinated level turn. At what speed does it stall in this '
                                   'turn, to the nearest 0.1 kt?',
                    'options': ['59,2 kt', '60,4 kt', '66,1 kt', '81,0 kt'],
                    'options_en': ['59.2 kt', '60.4 kt', '66.1 kt', '81.0 kt'],
                    'correct_answer': '66,1 kt',
                    'explanation': 'Rapport des masses : 1 380/1 150 = 1,20. Facteur de charge : 1/0,80 = 1,25. '
                                   'Vs = 54 × √(1,20 × 1,25) = 54 × √1,50 = 66,1 kt. 59,2 ne corrige que la '
                                   'masse, 60,4 que l’inclinaison et 81,0 oublie la racine (54 × 1,50).',
                    'explanation_en': 'Mass ratio: 1,380/1,150 = 1.20. Load factor: 1/0.80 = 1.25. Vs = 54 × '
                                      '√(1.20 × 1.25) = 54 × √1.50 = 66.1 kt. 59.2 corrects only the mass, 60.4 '
                                      'only the bank and 81.0 omits the root (54 × 1.50).',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C04',
                    'concept_title': 'Gérer la marge en virage',
                    'level': 3,
                    'question': 'À 1 600 kg et 1 g, votre avion décroche à 62 kt. À 1 296 kg et dans la même '
                                'configuration, à quelle vitesse décroche-t-il en virage en palier, coordonné et '
                                'stabilisé, à 41,4° d’inclinaison (cos φ = 0,75) ?',
                    'question_en': 'At 1,600 kg and 1 g, your aircraft stalls at 62 kt. At 1,296 kg and in the '
                                   'same configuration, at what speed does it stall in a steady coordinated '
                                   'level turn at 41.4° of bank (cos φ = 0.75)?',
                    'options': ['55,8 kt',
                                '64,4 kt',
                                '71,6 kt',
                                '67,0 kt'],
                    'options_en': ['55.8 kt',
                                   '64.4 kt',
                                   '71.6 kt',
                                   '67.0 kt'],
                    'correct_answer': '64,4 kt',
                    'explanation': 'Rapport des masses : 1 296/1 600 = 0,81. Facteur de charge : 1/0,75 = 1,333. '
                                   'Vs = 62 × √(0,81 × 1,333) = 62 × √1,08 = 64,4 kt : le virage fait plus que '
                                   'compenser l’allègement. 55,8 oublie le virage, 71,6 oublie l’allègement et '
                                   '67,0 oublie la racine (62 × 1,08).',
                    'explanation_en': 'Mass ratio: 1,296/1,600 = 0.81. Load factor: 1/0.75 = 1.333. Vs = 62 × '
                                      '√(0.81 × 1.333) = 62 × √1.08 = 64.4 kt: the turn more than offsets the '
                                      'lower mass. 55.8 ignores the turn, 71.6 ignores the lower mass and 67.0 '
                                      'omits the root (62 × 1.08).',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C04',
                    'concept_title': 'Gérer la marge en virage',
                    'level': 3,
                    'question': 'Lent, tout près du décrochage, vous enfoncez franchement le palonnier d’un '
                                'côté. Que risquez-vous surtout ?',
                    'question_en': 'Slow and very close to the stall, you push the rudder firmly to one side. '
                                   'What is the main risk?',
                    'options': ['Un départ en vrille',
                                'Une spirale engagée',
                                'Une oscillation phugoïde',
                                'Un roulis hollandais'],
                    'options_en': ['Entry into a spin',
                                   'A spiral dive',
                                   'A phugoid oscillation',
                                   'Dutch roll'],
                    'correct_answer': 'Un départ en vrille',
                    'explanation': 'Le lacet ralentit une aile et accélère l’autre. L’aile ralentie atteint '
                                   'l’incidence critique la première, s’enfonce et entretient la rotation : '
                                   'c’est la vrille. En spirale engagée, les ailes ne sont pas décrochées et la '
                                   'vitesse augmente. La phugoïde est une lente oscillation de vitesse et '
                                   'd’altitude ; le roulis hollandais, une oscillation en lacet et en roulis, '
                                   'sans décrochage.',
                    'explanation_en': 'Yaw slows one wing and speeds up the other. The slower wing reaches the '
                                      'critical angle first, drops and keeps the rotation going: this is a spin. '
                                      'In a spiral dive, the wings are not stalled and speed increases. The '
                                      'phugoid is a slow oscillation of speed and altitude; Dutch roll is an '
                                      'oscillation in yaw and roll, without a stall.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C04',
                    'concept_title': 'Gérer la marge en virage',
                    'level': 3,
                    'question': 'Votre avion décroche. Quelle est la première action pour en sortir ?',
                    'question_en': 'Your aircraft stalls. What is the first action to recover?',
                    'options': ['Mettre pleine puissance en gardant l’assiette',
                                'Redresser les ailes avec les ailerons',
                                'Garder le cap avec le palonnier',
                                'Pousser sur le manche pour réduire l’incidence'],
                    'options_en': ['Apply full power while holding the pitch attitude',
                                   'Level the wings with the ailerons',
                                   'Hold the heading with the rudder',
                                   'Push the stick forward to reduce the angle of attack'],
                    'correct_answer': 'Pousser sur le manche pour réduire l’incidence',
                    'explanation': 'Tant que l’incidence reste au-dessus de l’incidence critique, l’aile est '
                                   'décrochée, quelle que soit la puissance : on la réduit d’abord. Ensuite '
                                   'seulement, on remet les ailes à plat, on ajuste la puissance et on revient à '
                                   'la trajectoire. Braquer les ailerons peut aggraver le décrochage de l’aile '
                                   'basse, et un coup de palonnier peut lancer une vrille. Suivez l’ordre du '
                                   'manuel de votre avion.',
                    'explanation_en': 'As long as the angle of attack stays above the critical angle, the wing '
                                      'is stalled, whatever the power: reduce it first. Only then level the '
                                      'wings, adjust the power and return to the flight path. Using the ailerons '
                                      'may worsen the stall of the lower wing, and a kick of rudder may start a '
                                      'spin. Follow the order in your aircraft manual.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'Le domaine de vol d’un avion se lit sur un diagramme vitesse et facteur de '
                                'charge (V-n). Qu’est-ce qui le borne ?',
                    'question_en': 'An aircraft’s flight envelope can be read on a speed and load factor (V-n) '
                                   'diagram. What bounds it?',
                    'options': ['La puissance disponible et le plafond pratique',
                                'La masse maximale et les limites de centrage',
                                'Le décrochage, la structure et la vitesse maximale',
                                'La vitesse de manœuvre VA, à toutes les masses'],
                    'options_en': ['Available engine power and the service ceiling',
                                   'Maximum take-off mass and the CG limits',
                                   'The stall, the structure and maximum speed',
                                   'Manoeuvring speed VA, at every mass'],
                    'correct_answer': 'Le décrochage, la structure et la vitesse maximale',
                    'explanation': 'À basse vitesse, l’aile décroche avant de trop charger la structure : la '
                                   'limite est aérodynamique. Au-dessus de VA, on peut dépasser le facteur de '
                                   'charge limite : la limite est structurale. La vitesse maximale ferme le '
                                   'diagramme. Puissance et plafond relèvent des performances, masse et centrage '
                                   'du devis de masse. VA n’est qu’un point du diagramme, et elle baisse quand '
                                   'l’avion s’allège.',
                    'explanation_en': 'At low speed, the wing stalls before overloading the structure: the limit '
                                      'is aerodynamic. Above VA, the limit load factor can be exceeded: the '
                                      'limit is structural. Maximum speed closes the diagram. Power and ceiling '
                                      'belong to performance, mass and CG to the mass and balance sheet. VA is '
                                      'only one point on the diagram, and it decreases as the aircraft gets '
                                      'lighter.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'}]}
    save(data)
    path = ROOT / 'content/fr/cpl/principles_of_flight/CPL_081_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for field in ('question', 'question_en'):
        lang = 'en/' if field.endswith('_en') else ''
        result['questions'][10][field] += f'\n\n![CPL_081_001](/illustrations/{lang}cpl-081-001-mass-bank.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
