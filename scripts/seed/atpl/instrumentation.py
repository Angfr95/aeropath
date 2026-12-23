"""Bilingual teaching content; independent cases and explained mechanisms."""
import json
from shared.authoring import save
from shared.content import ROOT


def build():
    data = {'metadata': {'module_id': 'ATPL_022_001',
                  'program': 'ATPL',
                  'subject': 'instrumentation',
                  'chapter_title': 'Vitesses air, Mach et données aérodynamiques',
                  'chapter_title_en': 'Airspeeds, Mach and air data',
                  'reference_checked_on': '2026-10-01',
                  'learning_objective': 'Passer de l’IAS à la CAS, à l’EAS puis à la TAS, calculer un Mach, '
                                        'vérifier VMO et MMO, et réagir quand les vitesses affichées ne '
                                        'concordent plus.',
                  'learning_objective_en': 'Go from IAS to CAS, EAS and then TAS, calculate a Mach number, check '
                                           'VMO and MMO, and react when the displayed speeds no longer agree.',
                  'estimated_duration_minutes': 35,
                  'difficulty': 'advanced',
                  'prerequisites': ['Racines carrées, rapports et conversions de durée ; températures absolues ; '
                                    'pressions totale et statique.'],
                  'exam_subject': '022',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022',
                  'official_subject_format': {'questions': 60,
                                              'minutes': 90,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — instruments',
                               'url': 'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'},
                              {'title': 'NASA Glenn — vitesse du son',
                               'url': 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/speed-of-sound-interactive/'},
                              {'title': 'NASA Glenn — relations isentropiques',
                               'url': 'https://www.grc.nasa.gov/www/k-12/airplane/isentrop.html'},
                              {'title': 'FAA — définitions des vitesses air',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/prh_change1_changes.pdf'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'ATPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['ATPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/atpl-022-001.svg',
                                   'title': 'De l’IAS à la GS, une correction à la fois',
                                   'title_en': 'From IAS to GS, one correction at a time',
                                   'subtitle': 'L’exemple du cours, avec 25 kt de vent de face à la fin.',
                                   'subtitle_en': 'The worked example, with a 25 kt headwind at the end.',
                                   'alt': 'Cinq vitesses : IAS 178 kt, plus 5 pour l’instrument et la position '
                                          'donne CAS 183 ; moins 1 pour la compressibilité donne EAS 182 ; '
                                          'divisée par 0,85 pour la densité donne TAS 214 ; moins 25 de vent '
                                          'de face donne GS 189.',
                                   'alt_en': 'Five speeds: IAS 178 kt, plus 5 for instrument and position '
                                             'gives CAS 183; minus 1 for compressibility gives EAS 182; '
                                             'divided by 0.85 for density gives TAS 214; minus 25 of headwind '
                                             'gives GS 189.'}},
     'concepts': [{'concept_id': 'ATPL_022_001_C01',
                   'title': 'Séparer les vitesses',
                   'title_en': 'Separate the airspeeds',
                   'content': 'IAS est la vitesse indiquée. CAS corrige les erreurs instrumentales et de '
                              'position ; EAS corrige ensuite les effets de compressibilité ; TAS est la vitesse '
                              'réelle par rapport à la masse d’air. Le vent transforme le vecteur vitesse air en '
                              'vecteur vitesse sol. À basse vitesse et basse altitude, CAS et EAS sont presque '
                              'égales ; en croisière rapide, l’écart atteint plusieurs nœuds et il faut le '
                              'corriger. Une valeur de vitesse n’a de sens qu’avec son type et son unité.\n'
                              '\n'
                              '### Appliquer chaque correction à la bonne grandeur\n'
                              'Une table de calibration fournit le signe de la correction IAS→CAS ; ne pas le '
                              'choisir de mémoire. La correction CAS→EAS dépend de la compressibilité et des '
                              'conditions : ce n’est pas une correction de vent. Les corrections données dans '
                              'les questions sont arrondies et ne valent que pour le point de vol indiqué.\n'
                              '\n'
                              '**Exemple guidé :** IAS 178 kt ; correction instrument/position +5 kt ; '
                              'correction de compressibilité −1 kt ; σ = 0,7225. CAS = 183, EAS = 182, puis TAS '
                              '= 182/0,85 = 214,12 kt. Contrôle inverse : 214,12 × 0,85 ≈ 182 ; ajouter 1 '
                              'redonne CAS 183, puis retrancher 5 redonne IAS 178. Appliquer la densité '
                              'directement à l’IAS sauterait deux étapes. Le vent n’intervient qu’après la TAS, '
                              'pour trouver la vitesse sol.',
                   'content_en': 'IAS is indicated airspeed. CAS corrects instrument and position errors; EAS '
                                 'then corrects compressibility effects; TAS is true speed relative to the air '
                                 'mass. Wind converts the air-velocity vector into the ground-velocity vector. '
                                 'At low speed and low altitude, CAS and EAS are almost equal; in fast cruise, '
                                 'the difference reaches several knots and must be corrected. A speed value '
                                 'requires both its type and unit.\n'
                                 '\n'
                                 '### Apply each correction to the right quantity\n'
                                 'A calibration table supplies the sign of the IAS→CAS correction; do not guess '
                                 'it from memory. The CAS→EAS correction depends on compressibility and '
                                 'conditions, not wind. The corrections given in the questions are rounded and '
                                 'apply only at the stated flight point.\n'
                                 '\n'
                                 '**Guided example:** IAS 178 kt; instrument/position correction +5 kt; '
                                 'compressibility correction −1 kt; σ = 0.7225. CAS = 183, EAS = 182, then TAS = '
                                 '182/0.85 = 214.12 kt. Inverse check: 214.12 × 0.85 ≈ 182; add 1 to recover CAS '
                                 '183, then subtract 5 to recover IAS 178. Applying density directly to IAS '
                                 'skips two steps. Wind comes in only after TAS, to find groundspeed.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_022_001_C02',
                   'title': 'Densité et vitesse vraie',
                   'title_en': 'Density and true airspeed',
                   'content': 'Avec σ = densité locale / densité standard au niveau de la mer, TAS = EAS/√σ. '
                              'Exemple : EAS 200 kt et σ = 0,64 donnent TAS = 250 kt. À EAS constante, une '
                              'densité plus faible correspond à une TAS plus élevée. Cette relation ne donne pas '
                              'la vitesse sol : il faut en plus connaître le vent.\n'
                              '\n'
                              '### Pourquoi la racine carrée ?\n'
                              'La pression dynamique vaut q = ½ρTAS² ; l’EAS est définie par q = ½ρ0EAS². '
                              'L’égalité donne EAS = TAS√σ. Cette définition ne suppose pas CAS = EAS : corriger '
                              'la compressibilité en amont lorsque nécessaire. À EAS constante, TAS2/TAS1 = '
                              '√(σ1/σ2). À TAS constante, une densité moindre réduit l’EAS.\n'
                              '\n'
                              'Sur une branche rectiligne avec vent strictement aligné, sans changement de '
                              'conditions, GS = TAS − vent de face ou TAS + vent arrière, puis temps = '
                              'distance/GS. En présence de travers, un triangle des vitesses est nécessaire ; ne '
                              'pas soustraire toute la vitesse du vent. Une vitesse GPS est une vitesse sol, pas '
                              'une mesure indépendante de pression dynamique.',
                   'content_en': 'With σ = local density / standard sea-level density, TAS = EAS/√σ. Example: '
                                 'EAS 200 kt and σ = 0.64 give TAS = 250 kt. At constant EAS, lower density '
                                 'corresponds to higher TAS. This relation does not give groundspeed: the wind '
                                 'must also be known.\n'
                                 '\n'
                                 '### Why the square root?\n'
                                 'Dynamic pressure is q = ½ρTAS²; EAS is defined by q = ½ρ0EAS². Equating them '
                                 'gives EAS = TAS√σ. This definition does not assume CAS = EAS: apply '
                                 'compressibility correction first when needed. At constant EAS, TAS2/TAS1 = '
                                 '√(σ1/σ2). At constant TAS, lower density reduces EAS.\n'
                                 '\n'
                                 'On a straight leg with strictly aligned wind and unchanged conditions, GS = '
                                 'TAS − headwind or TAS + tailwind, then time = distance/GS. Crosswind requires '
                                 'a velocity triangle; do not subtract the whole wind speed. GPS measures '
                                 'groundspeed, not independent dynamic pressure.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_022_001_C03',
                   'title': 'Mach et température',
                   'title_en': 'Mach and temperature',
                   'content': 'Mach = TAS / vitesse locale du son. La vitesse du son dans l’air dépend de la '
                              'température absolue : a ∝ √T. Exemple : si a = 600 kt et TAS = 450 kt, Mach = '
                              '0,75. À Mach constant, une baisse de T réduit la TAS. Utiliser des kelvins : 15 '
                              '°C ≈ 288 K, −45 °C ≈ 228 K. La température de l’air au repos est la température '
                              'statique (SAT). En vol rapide, la sonde mesure la température totale (TAT), plus '
                              'élevée à cause de l’échauffement dynamique (ram rise).\n'
                              '\n'
                              '### Combiner température, Mach et réchauffement\n'
                              'Pour l’air, a = √(γRT), soit en nœuds a ≈ 38,967√T avec T en kelvins ; certains '
                              'manuels arrondissent à 38,95 ou 39. Convertir T = °C + 273,15 avant la racine ; '
                              'le coefficient intègre les unités. Si une vitesse du son de référence est '
                              'fournie, a2 = a1√(T2/T1), puis TAS = Ma. À Mach constant, TAS suit √T ; à TAS '
                              'constante, Mach varie comme 1/√T.\n'
                              '\n'
                              'Pour une sonde idéale, TAT = SAT × (1 + 0,2M²), en kelvins. Exemple : SAT = 260 K '
                              'et M = 0,5 donnent TAT = 273 K ; à l’inverse, SAT = 273/1,05 = 260 K. Une sonde '
                              'réelle ne capte pas tout l’échauffement : on applique son facteur de '
                              'récupération. Prendre la TAT à la place de la SAT surestime la vitesse du son et '
                              'sous-estime le Mach à TAS donnée. La TAT peut augmenter parce que le Mach '
                              'augmente, sans que l’air soit plus chaud.',
                   'content_en': 'Mach = TAS / local speed of sound. Sound speed in air depends on absolute '
                                 'temperature: a ∝ √T. Example: a = 600 kt and TAS = 450 kt give Mach = 0.75. At '
                                 'constant Mach, lower T reduces TAS. Use kelvins: 15 °C ≈ 288 K, −45 °C ≈ 228 '
                                 'K. The temperature of the undisturbed air is the static air temperature (SAT). '
                                 'In fast flight, the probe measures the total air temperature (TAT), which is '
                                 'higher because of the ram rise.\n'
                                 '\n'
                                 '### Combine temperature, Mach and ram rise\n'
                                 'For air, a = √(γRT), i.e. in knots a ≈ 38.967√T with T in kelvins; some '
                                 'manuals round this to 38.95 or 39. Convert T = °C + 273.15 before taking the '
                                 'root; the coefficient includes units. With a reference sound speed, a2 = '
                                 'a1√(T2/T1), then TAS = Ma. At constant Mach, TAS follows √T; at constant TAS, '
                                 'Mach varies as 1/√T.\n'
                                 '\n'
                                 'For an ideal probe, TAT = SAT × (1 + 0.2M²), in kelvins. Example: SAT = 260 K '
                                 'and M = 0.5 give TAT = 273 K; conversely, SAT = 273/1.05 = 260 K. A real probe '
                                 'does not capture all of the heating: its recovery factor is applied. Using the '
                                 'TAT instead of the SAT overestimates the speed of sound and underestimates the '
                                 'Mach number at a given TAS. The TAT may increase because the Mach number '
                                 'increases, without the air being warmer.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_022_001_C04',
                   'title': 'Détecter les incohérences',
                   'title_en': 'Detect inconsistencies',
                   'content': 'Les données aérodynamiques dépendent des pressions totale et statique et des '
                              'capteurs associés. Une obstruction peut affecter plusieurs instruments ; '
                              'plusieurs affichages partageant la même source ne constituent pas des '
                              'vérifications indépendantes. Comparer les sources réellement indépendantes et '
                              'appliquer les procédures de vitesse non fiable propres à l’avion. VMO et MMO sont '
                              'des limites distinctes : respecter celle qui devient contraignante, sans supposer '
                              'qu’une IAS acceptable garantit un Mach acceptable.\n'
                              '\n'
                              '### Ramener les plafonds à une même référence\n'
                              'Vérifiez séparément IAS ≤ VMO et M ≤ MMO. Pour comparer leurs effets, convertir '
                              'le plafond Mach en TAS = MMO×a, puis EAS = TAS√σ, puis remonter les corrections '
                              'locales vers CAS et IAS. Prendre le plafond IAS le plus restrictif ; ne comparez '
                              'pas directement un nombre de Mach à des nœuds.\n'
                              '\n'
                              'Un capteur commun peut alimenter plusieurs afficheurs et faire apparaître un '
                              'accord trompeur. Tracer les sources totale/statique, pas seulement compter les '
                              'écrans. Une source indépendante en désaccord mérite comparaison, mais n’est pas '
                              'automatiquement déclarée juste. La procédure de vitesse non fiable donne une '
                              'assiette et une poussée à tenir pour chaque phase de vol. La vitesse sol du GPS '
                              'aide à contrôler, mais ni elle ni une moyenne ne remplacent l’IAS.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 022 comporte 60 questions en 90 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Air data depend on total and static pressure and associated sensors. A '
                                 'blockage can affect several instruments; displays sharing one source are not '
                                 'independent cross-checks. Compare genuinely independent sources and follow '
                                 'aircraft-specific unreliable-airspeed procedures. VMO and MMO are separate '
                                 'limits: respect whichever is limiting, without assuming acceptable IAS '
                                 'guarantees acceptable Mach.\n'
                                 '\n'
                                 '### Express limits on a common reference\n'
                                 'Check IAS ≤ VMO and M ≤ MMO separately. To compare their effects, convert the '
                                 'Mach ceiling to TAS = MMO×a, then EAS = TAS√σ, then reverse local corrections '
                                 'through CAS to IAS. Use the more restrictive IAS ceiling; do not compare a '
                                 'Mach number directly with knots.\n'
                                 '\n'
                                 'A shared sensor may feed several displays and create misleading agreement. '
                                 'Trace total/static sources rather than counting screens. A disagreeing '
                                 'independent source deserves comparison but is not automatically correct. The '
                                 'unreliable airspeed procedure gives a pitch attitude and a thrust to hold for '
                                 'each phase of flight. GPS groundspeed helps as a check, but neither it nor an '
                                 'average replaces the IAS.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 022 has 60 questions in 90 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_022_001_C02',
                    'concept_title': 'Densité et vitesse vraie',
                    'level': 3,
                    'question': 'À partir des données de l’annexe, quelles sont la CAS, l’EAS et la TAS ?',
                    'question_en': 'From the data in the annex, what are the CAS, the EAS and the TAS?',
                    'options': ['259,5 / 252,0 / 360,0 kt',
                                '247,5 / 240,0 / 342,9 kt',
                                '259,5 / 259,5 / 370,7 kt',
                                '259,5 / 252,0 / 514,3 kt'],
                    'options_en': ['259.5 / 252.0 / 360.0 kt',
                                   '247.5 / 240.0 / 342.9 kt',
                                   '259.5 / 259.5 / 370.7 kt',
                                   '259.5 / 252.0 / 514.3 kt'],
                    'correct_answer': '259,5 / 252,0 / 360,0 kt',
                    'explanation': 'CAS = 253,5 + 6 = 259,5 kt ; EAS = 259,5 − 7,5 = 252 kt ; TAS = 252/√0,49 = '
                                   '252/0,7 = 360 kt. Trouver 247,5, c’est retrancher la première correction au '
                                   'lieu de l’ajouter ; 370,7, c’est oublier la correction de compressibilité ; '
                                   '514,3, c’est diviser par 0,49 sans prendre la racine.',
                    'explanation_en': 'CAS = 253.5 + 6 = 259.5 kt; EAS = 259.5 − 7.5 = 252 kt; TAS = 252/√0.49 = '
                                      '252/0.7 = 360 kt. Finding 247.5 means subtracting the first correction '
                                      'instead of adding it; 370.7 means forgetting the compressibility '
                                      'correction; 514.3 means dividing by 0.49 without taking the root.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C01',
                    'concept_title': 'Séparer les vitesses',
                    'level': 3,
                    'question': 'Vous corrigez l’IAS des erreurs d’instrument et de position. Quelle vitesse '
                                'obtenez-vous ?',
                    'question_en': 'You correct the IAS for instrument and position errors. Which speed do you '
                                   'obtain?',
                    'options': ['L’équivalent de vitesse (EAS)',
                                'La vitesse propre (TAS)',
                                'La vitesse sol (GS)',
                                'La vitesse conventionnelle (CAS)'],
                    'options_en': ['Equivalent airspeed (EAS)',
                                   'True airspeed (TAS)',
                                   'Groundspeed (GS)',
                                   'Calibrated airspeed (CAS)'],
                    'correct_answer': 'La vitesse conventionnelle (CAS)',
                    'explanation': 'La CAS est l’IAS corrigée des erreurs de l’instrument et de l’emplacement '
                                   'des prises. Restent trois étapes : la correction de compressibilité donne '
                                   'l’EAS, celle de densité donne la TAS, et le vent donne la vitesse sol. En '
                                   'croisière rapide, on ne peut pas confondre CAS et EAS : l’écart atteint '
                                   'plusieurs nœuds.',
                    'explanation_en': 'The CAS is the IAS corrected for the errors of the instrument and of the '
                                      'location of the probes. Three steps remain: the compressibility '
                                      'correction gives the EAS, the density correction gives the TAS, and the '
                                      'wind gives the groundspeed. In fast cruise, CAS and EAS cannot be taken '
                                      'as equal: the difference reaches several knots.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C01',
                    'concept_title': 'Séparer les vitesses',
                    'level': 3,
                    'question': 'En croisière rapide, vous connaissez la CAS et la densité relative σ. Que vous '
                                'faut-il encore pour calculer la TAS ?',
                    'question_en': 'In fast cruise, you know the CAS and the relative density σ. What else do '
                                   'you need to calculate the TAS?',
                    'options': ['La correction d’instrument et de position',
                                'La vitesse sol donnée par le GPS',
                                'La correction de compressibilité',
                                'La composante de vent sur la route'],
                    'options_en': ['The instrument and position correction',
                                   'The groundspeed given by the GPS',
                                   'The compressibility correction',
                                   'The wind component along the track'],
                    'correct_answer': 'La correction de compressibilité',
                    'explanation': 'La formule TAS = EAS/√σ part de l’EAS, pas de la CAS. Il faut donc d’abord '
                                   'corriger la compressibilité, négligeable à basse vitesse mais pas en '
                                   'croisière rapide. Les erreurs d’instrument et de position sont déjà '
                                   'corrigées dans la CAS. Le vent et la vitesse sol ne servent qu’après, pour '
                                   'passer de la TAS à la vitesse sol.',
                    'explanation_en': 'The formula TAS = EAS/√σ starts from the EAS, not from the CAS. The '
                                      'compressibility correction must therefore come first: it is negligible at '
                                      'low speed but not in fast cruise. Instrument and position errors are '
                                      'already corrected in the CAS. Wind and groundspeed come in only later, to '
                                      'go from TAS to groundspeed.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C01',
                    'concept_title': 'Séparer les vitesses',
                    'level': 3,
                    'question': 'En palier, vous gardez le même cap et la même TAS ; la température est '
                                'constante, mais le vent tourne. Qu’est-ce qui peut changer ?',
                    'question_en': 'In level flight, you keep the same heading and the same TAS; the temperature '
                                   'is constant, but the wind shifts. What may change?',
                    'options': ['Le nombre de Mach et la vitesse sol',
                                'La vitesse sol et la route suivie',
                                'La vitesse sol et l’IAS',
                                'L’IAS et le nombre de Mach'],
                    'options_en': ['The Mach number and the groundspeed',
                                   'The groundspeed and the track',
                                   'The groundspeed and the IAS',
                                   'The IAS and the Mach number'],
                    'correct_answer': 'La vitesse sol et la route suivie',
                    'explanation': 'La vitesse sol est la somme de la vitesse de l’avion dans l’air et du vent : '
                                   'quand le vent tourne, la vitesse sol et la route changent alors que la TAS '
                                   'reste la même. L’IAS dépend de la TAS et de la densité de l’air ; le Mach '
                                   'dépend de la TAS et de la température. Le vent n’agit sur aucun des deux.',
                    'explanation_en': 'Groundspeed is the sum of the aircraft’s velocity through the air and the '
                                      'wind: when the wind shifts, groundspeed and track change while the TAS '
                                      'stays the same. The IAS depends on the TAS and the air density; the Mach '
                                      'number depends on the TAS and the temperature. The wind affects neither '
                                      'of them.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C02',
                    'concept_title': 'Densité et vitesse vraie',
                    'level': 3,
                    'question': 'Vous montez à EAS constante, 238 kt, dans une couche d’air à température '
                                'constante où la vitesse du son est de 620 kt. La densité relative σ passe de '
                                '0,49 à 0,36. Quels sont la TAS et le Mach à la fin de cette montée ?',
                    'question_en': 'You climb at a constant EAS of 238 kt through a layer of air at constant '
                                   'temperature, where the speed of sound is 620 kt. The relative density σ goes '
                                   'from 0.49 to 0.36. What are the TAS and the Mach number at the end of this '
                                   'climb?',
                    'options': ['396,7 kt / 0,640', '340,0 kt / 0,548', '142,8 kt / 0,230', '661,1 kt / 1,066'],
                    'options_en': ['396.7 kt / 0.640',
                                   '340.0 kt / 0.548',
                                   '142.8 kt / 0.230',
                                   '661.1 kt / 1.066'],
                    'correct_answer': '396,7 kt / 0,640',
                    'explanation': 'TAS = 238/√0,36 = 238/0,6 = 396,7 kt ; Mach = 396,7/620 = 0,640. Trouver '
                                   '340,0 kt, c’est garder la densité du départ (√0,49 = 0,7) ; 142,8, c’est '
                                   'multiplier par √σ au lieu de diviser ; 661,1, c’est diviser par σ sans '
                                   'prendre la racine. À EAS constante, la TAS et le Mach augmentent donc '
                                   'pendant la montée.',
                    'explanation_en': 'TAS = 238/√0.36 = 238/0.6 = 396.7 kt; Mach = 396.7/620 = 0.640. Finding '
                                      '340.0 kt means keeping the initial density (√0.49 = 0.7); 142.8 means '
                                      'multiplying by √σ instead of dividing; 661.1 means dividing by σ without '
                                      'taking the root. At constant EAS, TAS and Mach therefore increase during '
                                      'the climb.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C02',
                    'concept_title': 'Densité et vitesse vraie',
                    'level': 3,
                    'question': 'Sur une branche de 198 NM, votre IAS est de 272 kt. Corrections : −3 kt pour '
                                'obtenir la CAS, puis −5 kt pour l’EAS. La densité relative σ est de 0,5625 et '
                                'le vent de face de 22 kt. Combien de temps dure la branche ?',
                    'question_en': 'On a 198 NM leg, your IAS is 272 kt. Corrections: −3 kt to obtain the CAS, '
                                   'then −5 kt for the EAS. The relative density σ is 0.5625 and the headwind 22 '
                                   'kt. How long does the leg take?',
                    'options': ['33,8 min', '34,9 min', '31,8 min', '36,0 min'],
                    'options_en': ['33.8 min', '34.9 min', '31.8 min', '36.0 min'],
                    'correct_answer': '36,0 min',
                    'explanation': 'CAS = 272 − 3 = 269 kt ; EAS = 269 − 5 = 264 kt ; TAS = 264/√0,5625 = '
                                   '264/0,75 = 352 kt ; vitesse sol = 352 − 22 = 330 kt ; temps = 198/330 × 60 = '
                                   '36,0 min. Oublier les deux corrections donne 34,9 min ; oublier le vent, '
                                   '33,8 min ; ajouter le vent au lieu de le retrancher, 31,8 min.',
                    'explanation_en': 'CAS = 272 − 3 = 269 kt; EAS = 269 − 5 = 264 kt; TAS = 264/√0.5625 = '
                                      '264/0.75 = 352 kt; groundspeed = 352 − 22 = 330 kt; time = 198/330 × 60 = '
                                      '36.0 min. Forgetting both corrections gives 34.9 min; forgetting the '
                                      'wind, 33.8 min; adding the wind instead of subtracting it, 31.8 min.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C03',
                    'concept_title': 'Mach et température',
                    'level': 3,
                    'question': 'Calculez le Mach à partir des données de l’annexe. Où se situe l’avion par '
                                'rapport à VMO et à MMO ?',
                    'question_en': 'Calculate the Mach number from the data in the annex. Where is the aircraft '
                                   'in relation to VMO and MMO?',
                    'options': ['Mach 0,625 : au-dessus de VMO et de MMO',
                                'Mach 0,893 : au-dessus de VMO et de MMO',
                                'Mach 0,625 : sous VMO, mais au-dessus de MMO',
                                'Mach 0,438 : sous VMO et sous MMO'],
                    'options_en': ['Mach 0.625: above both VMO and MMO',
                                   'Mach 0.893: above both VMO and MMO',
                                   'Mach 0.625: below VMO but above MMO',
                                   'Mach 0.438: below both VMO and MMO'],
                    'correct_answer': 'Mach 0,625 : sous VMO, mais au-dessus de MMO',
                    'explanation': 'EAS = 253,5 + 6 − 7,5 = 252 kt ; TAS = 252/0,7 = 360 kt ; Mach = 360/576 = '
                                   '0,625, au-dessus de MMO 0,62. L’IAS, 253,5 kt, reste sous VMO 265 kt : c’est '
                                   'elle qu’on compare à VMO, et non la TAS de 360 kt. Trouver 0,893, c’est '
                                   'diviser par σ sans prendre la racine ; 0,438, c’est diviser l’EAS par la '
                                   'vitesse du son au lieu de la TAS.',
                    'explanation_en': 'EAS = 253.5 + 6 − 7.5 = 252 kt; TAS = 252/0.7 = 360 kt; Mach = 360/576 = '
                                      '0.625, above MMO 0.62. The IAS, 253.5 kt, stays below VMO 265 kt: it is '
                                      'the IAS that is compared with VMO, not the 360 kt TAS. Finding 0.893 '
                                      'means dividing by σ without taking the root; 0.438 means dividing the '
                                      'EAS, instead of the TAS, by the speed of sound.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C03',
                    'concept_title': 'Mach et température',
                    'level': 3,
                    'question': 'Vous gardez Mach 0,72 pendant que la température statique (SAT) passe de 256 K '
                                'à 225 K. Au départ, la vitesse du son est de 624 kt. Quelle est la TAS à la fin '
                                '?',
                    'question_en': 'You hold Mach 0.72 while the static air temperature (SAT) goes from 256 K to '
                                   '225 K. At the start, the speed of sound is 624 kt. What is the TAS at the '
                                   'end?',
                    'options': ['479,2 kt', '421,2 kt', '449,3 kt', '394,9 kt'],
                    'options_en': ['479.2 kt', '421.2 kt', '449.3 kt', '394.9 kt'],
                    'correct_answer': '421,2 kt',
                    'explanation': 'La vitesse du son varie comme la racine de la température : 624 × √(225/256) '
                                   '= 624 × 15/16 = 585 kt. TAS = 0,72 × 585 = 421,2 kt. Garder 624 kt donne '
                                   '449,3 ; appliquer le rapport des températures sans la racine donne 394,9 ; '
                                   'inverser le rapport donne 479,2. À Mach constant, la TAS baisse donc quand '
                                   'l’air devient plus froid.',
                    'explanation_en': 'The speed of sound varies as the square root of temperature: 624 × '
                                      '√(225/256) = 624 × 15/16 = 585 kt. TAS = 0.72 × 585 = 421.2 kt. Keeping '
                                      '624 kt gives 449.3; applying the temperature ratio without the root gives '
                                      '394.9; inverting the ratio gives 479.2. At constant Mach, the TAS '
                                      'therefore decreases when the air gets colder.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C03',
                    'concept_title': 'Mach et température',
                    'level': 3,
                    'question': 'À TAS constante, vous entrez dans de l’air plus froid. Que fait le nombre de '
                                'Mach ?',
                    'question_en': 'At constant TAS, you enter colder air. What does the Mach number do?',
                    'options': ['Il augmente, car la vitesse du son diminue',
                                'Il diminue, car la vitesse du son augmente',
                                'Il ne change pas, car la TAS est constante',
                                'Il diminue, car l’air froid est plus dense'],
                    'options_en': ['It increases, because the speed of sound decreases',
                                   'It decreases, because the speed of sound increases',
                                   'It does not change, because the TAS is constant',
                                   'It decreases, because cold air is denser'],
                    'correct_answer': 'Il augmente, car la vitesse du son diminue',
                    'explanation': 'Mach = TAS/vitesse du son. La vitesse du son varie comme la racine de la '
                                   'température : elle diminue dans l’air froid. À TAS constante, le Mach '
                                   'augmente donc, et l’avion se rapproche de MMO. La densité n’intervient pas '
                                   'dans ce calcul. Le Mach ne resterait le même que si la TAS diminuait autant '
                                   'que la vitesse du son.',
                    'explanation_en': 'Mach = TAS/speed of sound. The speed of sound varies as the square root '
                                      'of temperature: it decreases in cold air. At constant TAS, the Mach '
                                      'number therefore increases, and the aircraft gets closer to MMO. Density '
                                      'plays no part in this calculation. The Mach number would stay the same '
                                      'only if the TAS decreased as much as the speed of sound.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C03',
                    'concept_title': 'Mach et température',
                    'level': 3,
                    'question': 'On donne T = °C + 273,15 et vitesse du son = 38,967√T, en nœuds. Quelle est '
                                'votre TAS à Mach 0,66 si la SAT est de −37 °C ?',
                    'question_en': 'Given T = °C + 273.15 and speed of sound = 38.967√T, in knots, what is your '
                                   'TAS at Mach 0.66 if the SAT is −37 °C?',
                    'options': ['156 kt', '453 kt', '599 kt', '395 kt'],
                    'options_en': ['156 kt', '453 kt', '599 kt', '395 kt'],
                    'correct_answer': '395 kt',
                    'explanation': 'T = −37 + 273,15 = 236,15 K ; vitesse du son = 38,967 × √236,15 = 598,8 kt ; '
                                   'TAS = 0,66 × 598,8 = 395 kt. Trouver 156 kt, c’est prendre 37 comme '
                                   'température absolue ; 453 kt, c’est ajouter 37 à 273,15 au lieu de le '
                                   'retrancher ; 599 kt est la vitesse du son, avant de multiplier par le Mach.',
                    'explanation_en': 'T = −37 + 273.15 = 236.15 K; speed of sound = 38.967 × √236.15 = 598.8 '
                                      'kt; TAS = 0.66 × 598.8 = 395 kt. Finding 156 kt means using 37 as the '
                                      'absolute temperature; 453 kt means adding 37 to 273.15 instead of '
                                      'subtracting it; 599 kt is the speed of sound, before multiplying by the '
                                      'Mach number.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C03',
                    'concept_title': 'Mach et température',
                    'level': 3,
                    'question': 'À Mach 0,80, la sonde mesure une température totale (TAT) de 282 K, avec TAT = '
                                'SAT × (1 + 0,2M²). Quelle est la SAT, et que donnerait un calcul du Mach, à '
                                'partir de la TAS, avec la TAT au lieu de la SAT ?',
                    'question_en': 'At Mach 0.80, the probe measures a total air temperature (TAT) of 282 K, '
                                   'with TAT = SAT × (1 + 0.2M²). What is the SAT, and what would a calculation '
                                   'of the Mach number from the TAS give with the TAT instead of the SAT?',
                    'options': ['318,1 K ; Mach calculé trop faible',
                                '318,1 K ; Mach calculé trop élevé',
                                '250 K ; Mach calculé trop faible',
                                '250 K ; Mach calculé trop élevé'],
                    'options_en': ['318.1 K; calculated Mach too low',
                                   '318.1 K; calculated Mach too high',
                                   '250 K; calculated Mach too low',
                                   '250 K; calculated Mach too high'],
                    'correct_answer': '250 K ; Mach calculé trop faible',
                    'explanation': 'SAT = 282/(1 + 0,2 × 0,80²) = 282/1,128 = 250 K. La TAT dépasse la SAT à '
                                   'cause de l’échauffement dynamique : l’utiliser donne une vitesse du son trop '
                                   'grande, donc un Mach trop faible pour la même TAS. Trouver 318,1 K, c’est '
                                   'multiplier par 1,128 au lieu de diviser : la SAT ne peut pas dépasser la TAT.',
                    'explanation_en': 'SAT = 282/(1 + 0.2 × 0.80²) = 282/1.128 = 250 K. The TAT exceeds the SAT '
                                      'because of the ram rise: using it gives too high a speed of sound, hence '
                                      'too low a Mach number for the same TAS. Finding 318.1 K means multiplying '
                                      'by 1.128 instead of dividing: the SAT cannot exceed the TAT.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C03',
                    'concept_title': 'Mach et température',
                    'level': 3,
                    'question': 'En palier, vous accélérez de Mach 0,70 à Mach 0,80. La SAT ne change pas, mais '
                                'la TAT augmente. Pourquoi ?',
                    'question_en': 'In level flight, you accelerate from Mach 0.70 to Mach 0.80. The SAT does '
                                   'not change, but the TAT increases. Why?',
                    'options': ['Le réchauffage électrique de la sonde augmente avec la vitesse',
                                'L’échauffement dynamique (ram rise) augmente avec la vitesse',
                                'L’avion entre dans une masse d’air plus chaude',
                                'Les moteurs réchauffent l’air qui arrive sur la sonde'],
                    'options_en': ['The electrical heating of the probe increases with speed',
                                   'The ram rise in front of the probe increases with speed',
                                   'The aircraft enters a warmer air mass',
                                   'The engines warm the air reaching the probe'],
                    'correct_answer': 'L’échauffement dynamique (ram rise) augmente avec la vitesse',
                    'explanation': 'L’air freiné devant la sonde s’échauffe, d’autant plus que le Mach est élevé '
                                   ': TAT = SAT × (1 + 0,2M²). Avec une SAT de 250 K, la TAT passe de 274,5 K à '
                                   'Mach 0,70 à 282 K à Mach 0,80. Une masse d’air plus chaude ferait aussi '
                                   'monter la SAT. Le réchauffage électrique sert à éviter le givre et '
                                   'n’augmente pas avec la vitesse. Les sondes sont à l’avant du fuselage, loin '
                                   'de l’air chaud des moteurs.',
                    'explanation_en': 'The air slowed down in front of the probe heats up, all the more so as '
                                      'the Mach number is high: TAT = SAT × (1 + 0.2M²). With a SAT of 250 K, '
                                      'the TAT goes from 274.5 K at Mach 0.70 to 282 K at Mach 0.80. A warmer '
                                      'air mass would also raise the SAT. Electrical heating is there to prevent '
                                      'icing and does not increase with speed. The probes are at the front of '
                                      'the fuselage, far from the hot air of the engines.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C04',
                    'concept_title': 'Détecter les incohérences',
                    'level': 3,
                    'question': 'Les anémomètres A et B sont reliés au même tube de Pitot et à la même prise '
                                'statique ; C a ses propres prises. A et B indiquent la même vitesse, C une '
                                'autre. Que peut-on en déduire ?',
                    'question_en': 'Airspeed indicators A and B are connected to the same pitot tube and the '
                                   'same static port; C has its own. A and B show the same speed, C a different '
                                   'one. What can be deduced?',
                    'options': ['L’erreur vient de la chaîne de mesure de A et B, ou de celle de C',
                                'L’erreur vient de C, car deux anémomètres sur trois s’accordent',
                                'L’erreur s’annule en prenant la moyenne des trois',
                                'L’erreur vient de A et B, car C a ses propres prises'],
                    'options_en': ['The error comes from the measuring chain of A and B, or from that of C',
                                   'The error comes from C, because two indicators out of three agree',
                                   'The error cancels out when the three are averaged',
                                   'The error comes from A and B, because C has its own probes'],
                    'correct_answer': 'L’erreur vient de la chaîne de mesure de A et B, ou de celle de C',
                    'explanation': 'A et B montrent deux fois la même mesure : si leur tube de Pitot est bouché, '
                                   'ils se trompent ensemble. Leur accord ne compte donc pas plus que '
                                   'l’indication de C. Mais C peut aussi être en panne : avoir ses propres '
                                   'prises ne le rend pas juste. Une moyenne mélange une valeur juste et une '
                                   'valeur fausse. On applique la procédure de vitesse non fiable, qui s’appuie '
                                   'sur l’assiette et la poussée.',
                    'explanation_en': 'A and B show the same measurement twice: if their pitot tube is blocked, '
                                      'they are wrong together. Their agreement therefore counts for no more '
                                      'than the reading of C. But C may also be faulty: having its own probes '
                                      'does not make it right. An average mixes a right value and a wrong one. '
                                      'The unreliable airspeed procedure applies, based on pitch attitude and '
                                      'thrust.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C04',
                    'concept_title': 'Détecter les incohérences',
                    'level': 3,
                    'question': 'À votre niveau de vol, CAS = IAS + 4 kt, EAS = CAS − 10 kt, σ = 0,4225 et la '
                                'vitesse du son est de 590 kt. Limites : VMO = 285 kt (IAS) et MMO = 0,72. '
                                'Quelle est la plus grande IAS qui respecte les deux ?',
                    'question_en': 'At your flight level, CAS = IAS + 4 kt, EAS = CAS − 10 kt, σ = 0.4225 and '
                                   'the speed of sound is 590 kt. Limits: VMO = 285 kt (IAS) and MMO = 0.72. '
                                   'What is the highest IAS that meets both?',
                    'options': ['285,0 kt', '286,1 kt', '272,1 kt', '282,1 kt'],
                    'options_en': ['285.0 kt', '286.1 kt', '272.1 kt', '282.1 kt'],
                    'correct_answer': '282,1 kt',
                    'explanation': 'MMO correspond à TAS = 0,72 × 590 = 424,8 kt, puis EAS = 424,8 × √0,4225 = '
                                   '424,8 × 0,65 = 276,1 kt, CAS = 286,1 kt et IAS = 282,1 kt. C’est moins que '
                                   'VMO : à ce niveau, MMO limite avant VMO. Répondre 285, c’est oublier MMO ; '
                                   '286,1, c’est s’arrêter à la CAS ; 272,1, c’est retrancher 4 kt sans avoir '
                                   'rajouté les 10 kt de compressibilité.',
                    'explanation_en': 'MMO corresponds to TAS = 0.72 × 590 = 424.8 kt, then EAS = 424.8 × '
                                      '√0.4225 = 424.8 × 0.65 = 276.1 kt, CAS = 286.1 kt and IAS = 282.1 kt. '
                                      'This is less than VMO: at this level, MMO is limiting before VMO. '
                                      'Answering 285 means forgetting MMO; 286.1 means stopping at the CAS; '
                                      '272.1 means subtracting 4 kt without having added back the 10 kt of '
                                      'compressibility.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'ATPL_022_001_C04',
                    'concept_title': 'Détecter les incohérences',
                    'level': 3,
                    'question': 'En croisière, vos anémomètres se mettent à indiquer des vitesses différentes ; '
                                'la vitesse sol du GPS, elle, est stable. Que faites-vous d’abord ?',
                    'question_en': 'In the cruise, your airspeed indicators start showing different speeds; the '
                                   'GPS groundspeed is steady. What do you do first?',
                    'options': ['Tenir la vitesse donnée par deux anémomètres sur trois',
                                'Tenir la moyenne des vitesses affichées',
                                'Tenir l’assiette et la poussée prévues pour cette phase de vol',
                                'Tenir la vitesse sol du GPS à la place de l’IAS'],
                    'options_en': ['Hold the speed shown by two indicators out of three',
                                   'Hold the average of the speeds displayed',
                                   'Hold the pitch and thrust laid down for this flight phase',
                                   'Hold the GPS groundspeed instead of the IAS'],
                    'correct_answer': 'Tenir l’assiette et la poussée prévues pour cette phase de vol',
                    'explanation': 'Quand l’IAS n’est plus fiable, l’assiette et la poussée suffisent à tenir '
                                   'l’avion : la procédure du type donne ces valeurs pour chaque phase de vol. '
                                   'On compare ensuite les sources. Deux anémomètres d’accord peuvent partager '
                                   'la même prise bouchée. La vitesse sol contient le vent : elle aide à '
                                   'contrôler, mais ne remplace pas l’IAS pour les limites. Une moyenne conserve '
                                   'l’erreur.',
                    'explanation_en': 'When the IAS is no longer reliable, pitch attitude and thrust are enough '
                                      'to control the aircraft: the procedure for the type gives these values '
                                      'for each phase of flight. The sources are then compared. Two indicators '
                                      'that agree may share the same blocked probe. Groundspeed includes the '
                                      'wind: it helps as a check, but does not replace the IAS for the limits. '
                                      'An average keeps the error.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'}]}
    save(data)
    path = ROOT / 'content/fr/atpl/instrumentation/ATPL_022_001_application.json'
    saved = json.loads(path.read_text(encoding='utf-8'))
    annexes = {1: 'atpl-022-001-air-data', 7: 'atpl-022-001-air-data'}
    for number, stem in annexes.items():
        for field, folder, label in [('question','','Dossier'),('question_en','en/','Dossier')]:
            saved['questions'][number-1][field] += f'\n\n![{label}](/illustrations/{folder}{stem}.svg)'
    path.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
