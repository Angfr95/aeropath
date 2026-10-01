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
                  'learning_objective': 'L’élève peut justifier et appliquer la chaîne IAS/CAS/EAS/TAS, combiner '
                                        'densité et température pour obtenir Mach, puis vérifier les limites et '
                                        'l’indépendance des sources sans confondre vitesse air et sol.',
                  'learning_objective_en': 'The learner can justify and apply the IAS/CAS/EAS/TAS chain, combine '
                                           'density and temperature to obtain Mach, then check limits and source '
                                           'independence without confusing airspeed and groundspeed.',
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
                                   'alt': 'Vitesses air, Mach et données aérodynamiques'}},
     'concepts': [{'concept_id': 'ATPL_022_001_C01',
                   'title': 'Séparer les vitesses',
                   'title_en': 'Separate the airspeeds',
                   'content': 'IAS est la vitesse indiquée. CAS corrige les erreurs instrumentales et de '
                              'position ; EAS corrige ensuite les effets de compressibilité ; TAS est la vitesse '
                              'réelle par rapport à la masse d’air. Le vent transforme le vecteur vitesse air en '
                              'vecteur vitesse sol. Dans les exercices à faible Mach, on peut assimiler CAS et '
                              'EAS seulement lorsque l’énoncé le permet. Une valeur de vitesse n’a de sens '
                              'qu’avec son type et son unité.\n'
                              '\n'
                              '### Appliquer chaque correction à la bonne grandeur\n'
                              'Une table de calibration fournit le signe de la correction IAS→CAS ; ne pas le '
                              'choisir de mémoire. La correction CAS→EAS dépend de la compressibilité et des '
                              'conditions : ce n’est pas une correction de vent. Les corrections locales '
                              'fournies dans les exercices sont des données pédagogiques arrondies, valables '
                              'uniquement au point ou dans l’intervalle indiqué, sans extrapolation à un avion '
                              'réel.\n'
                              '\n'
                              '**Exemple guidé :** IAS 178 kt ; correction instrument/position +5 kt ; '
                              'correction de compressibilité −1 kt ; σ = 0,7225. CAS = 183, EAS = 182, puis TAS '
                              '= 182/0,85 = 214,12 kt. Contrôle inverse : 214,12 × 0,85 ≈ 182 ; ajouter 1 '
                              'redonne CAS 183, puis retrancher 5 redonne IAS 178. Appliquer la densité '
                              'directement à l’IAS sauterait deux étapes. Une correction négative fournie '
                              'n’autorise pas à soustraire aussi un vent avant de calculer TAS.',
                   'content_en': 'IAS is indicated airspeed. CAS corrects instrument and position errors; EAS '
                                 'then corrects compressibility effects; TAS is true speed relative to the air '
                                 'mass. Wind converts the air-velocity vector into the ground-velocity vector. '
                                 'In low-Mach exercises, CAS and EAS may be treated alike only when allowed by '
                                 'the problem. A speed value requires both its type and unit.\n'
                                 '\n'
                                 '### Apply each correction to the right quantity\n'
                                 'A calibration table supplies the sign of the IAS→CAS correction; do not guess '
                                 'it from memory. The CAS→EAS correction depends on compressibility and '
                                 'conditions, not wind. Local corrections supplied in exercises are rounded '
                                 'training data, valid only at the stated point or within the stated interval, '
                                 'with no extrapolation to a real aircraft.\n'
                                 '\n'
                                 '**Guided example:** IAS 178 kt; instrument/position correction +5 kt; '
                                 'compressibility correction −1 kt; σ = 0.7225. CAS = 183, EAS = 182, then TAS = '
                                 '182/0.85 = 214.12 kt. Inverse check: 214.12 × 0.85 ≈ 182; add 1 to recover CAS '
                                 '183, then subtract 5 to recover IAS 178. Applying density directly to IAS '
                                 'skips two steps. A supplied negative correction does not justify also '
                                 'subtracting wind before computing TAS.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_022_001_C02',
                   'title': 'Densité et vitesse vraie',
                   'title_en': 'Density and true airspeed',
                   'content': 'Avec σ = densité locale / densité standard au niveau de la mer, TAS = EAS/√σ. '
                              'Exemple : EAS 200 kt et σ = 0,64 donnent TAS = 250 kt. À EAS constante, une '
                              'densité plus faible correspond à une TAS plus élevée. Ne pas utiliser cette '
                              'relation pour déduire directement la vitesse sol sans vent. Les calculs supposent '
                              'des données corrigées et un écoulement approprié au modèle.\n'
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
                                 'corresponds to higher TAS. This does not directly determine groundspeed '
                                 'without wind information. Calculations assume corrected inputs and flow '
                                 'appropriate to the model.\n'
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
                              'température absolue : a ∝ √T. Pour l’exercice, si a = 600 kt et TAS = 450 kt, '
                              'Mach = 0,75. À Mach constant, une baisse de T réduit la TAS. Utiliser des kelvins '
                              ': 15 °C ≈ 288 K, −45 °C ≈ 228 K. La température totale mesurée en vol rapide '
                              'inclut un réchauffement dynamique ; elle n’est pas directement la température '
                              'statique de l’air.\n'
                              '\n'
                              '### Combiner température, Mach et réchauffement\n'
                              'Pour le modèle d’air parfait à γ constant fourni, a = √(γRT). En nœuds, les '
                              'exercices peuvent fournir a ≈ 38,967√T avec T en K. Convertir T = °C + 273,15 '
                              'avant la racine ; le coefficient intègre les unités. Si une vitesse du son de '
                              'référence est fournie, a2 = a1√(T2/T1), puis TAS = Ma. À Mach constant, TAS suit '
                              '√T ; à TAS constante, Mach varie comme 1/√T.\n'
                              '\n'
                              'Pour une sonde idéale de récupération totale, sans chauffage parasite, Tt/T = 1 + '
                              '0,2M² lorsque γ = 1,4. Exemple distinct : T = 260 K et M = 0,5 donnent Tt = 273 K '
                              '; retrouver T = 273/1,05 = 260 K. Cette relation suppose une mesure totale idéale '
                              '; une sonde réelle nécessite son facteur de récupération et ses corrections. '
                              'Employer Tt comme T surestime a et sous-estime Mach à TAS fixée. Une hausse de Tt '
                              'peut provenir d’une hausse de Mach sans réchauffement de l’atmosphère.',
                   'content_en': 'Mach = TAS / local speed of sound. Sound speed in air depends on absolute '
                                 'temperature: a ∝ √T. In the exercise, a = 600 kt and TAS = 450 kt give Mach = '
                                 '0.75. At constant Mach, lower T reduces TAS. Use kelvins: 15 °C ≈ 288 K, −45 '
                                 '°C ≈ 228 K. Total temperature measured in fast flight includes ram heating; it '
                                 'is not directly static air temperature.\n'
                                 '\n'
                                 '### Combine temperature, Mach and ram rise\n'
                                 'For the supplied constant-γ perfect-air model, a = √(γRT). Exercises may '
                                 'supply a ≈ 38.967√T in knots with T in K. Convert T = °C + 273.15 before '
                                 'taking the root; the coefficient includes units. With a reference sound speed, '
                                 'a2 = a1√(T2/T1), then TAS = Ma. At constant Mach, TAS follows √T; at constant '
                                 'TAS, Mach varies as 1/√T.\n'
                                 '\n'
                                 'For an ideal full-recovery probe without parasitic heating, Tt/T = 1 + 0.2M² '
                                 'when γ = 1.4. Separate example: T = 260 K and M = 0.5 give Tt = 273 K; recover '
                                 'T = 273/1.05 = 260 K. This assumes ideal total-temperature measurement; a real '
                                 'probe needs its recovery factor and corrections. Using Tt as T overestimates a '
                                 'and underestimates Mach at fixed TAS. Tt may rise because Mach increases '
                                 'without atmospheric warming.',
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
                              'Vérifier séparément IAS≤VMO et M≤MMO selon les conventions du dossier. Pour '
                              'comparer leurs effets, convertir le plafond Mach en TAS = MMO×a, puis EAS = '
                              'TAS√σ, puis remonter les corrections locales vers CAS et IAS. Prendre le plafond '
                              'IAS le plus restrictif ; ne pas comparer directement un nombre de Mach à des '
                              'nœuds. La validité des corrections sur l’intervalle recherché doit être donnée.\n'
                              '\n'
                              'Un capteur commun peut alimenter plusieurs afficheurs et faire apparaître un '
                              'accord trompeur. Tracer les sources totale/statique, pas seulement compter les '
                              'écrans. Une source indépendante en désaccord mérite comparaison, mais n’est pas '
                              'automatiquement déclarée juste. Les procédures de vitesse non fiable fixent les '
                              'actions ; une moyenne ou une substitution par GS ne restaure pas une IAS fiable.\n'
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
                                 'Check IAS≤VMO and M≤MMO separately under the dossier conventions. To compare '
                                 'their effects, convert the Mach ceiling to TAS = MMO×a, then EAS = TAS√σ, then '
                                 'reverse local corrections through CAS to IAS. Use the more restrictive IAS '
                                 'ceiling; do not compare a Mach number directly with knots. Correction validity '
                                 'across the required interval must be supplied.\n'
                                 '\n'
                                 'A shared sensor may feed several displays and create misleading agreement. '
                                 'Trace total/static sources rather than counting screens. A disagreeing '
                                 'independent source deserves comparison but is not automatically correct. '
                                 'Unreliable-airspeed procedures specify actions; averaging or substituting GS '
                                 'does not restore reliable IAS.\n'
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
                    'question': 'Dans l’annexe, appliquer les corrections signées puis la densité. Quel triplet '
                                'CAS/EAS/TAS obtient-on, à 0,1 kt près ?',
                    'question_en': 'Using the annex, apply signed corrections then density. Which CAS/EAS/TAS '
                                   'triplet results, to 0.1 kt?',
                    'options': ['259,5 / 252,0 / 360,0 kt',
                                '247,5 / 240,0 / 342,9 kt',
                                '259,5 / 259,5 / 370,7 kt',
                                '259,5 / 252,0 / 514,3 kt'],
                    'options_en': ['259.5 / 252.0 / 360.0 kt',
                                   '247.5 / 240.0 / 342.9 kt',
                                   '259.5 / 259.5 / 370.7 kt',
                                   '259.5 / 252.0 / 514.3 kt'],
                    'correct_answer': '259,5 / 252,0 / 360,0 kt',
                    'explanation': 'CAS = 253,5 + 6 = 259,5 ; EAS = 259,5 − 7,5 = 252 ; TAS = 252/√0,49 = 360. '
                                   '247,5 inverse la correction instrumentale ; 259,5 utilisé comme EAS omet la '
                                   'compressibilité ; 514,3 divise par σ sans racine. Ce triplet ne contient pas '
                                   'la vitesse sol.',
                    'explanation_en': 'CAS = 253.5 + 6 = 259.5; EAS = 259.5 − 7.5 = 252; TAS = 252/√0.49 = 360. '
                                      '247.5 reverses instrument correction; using 259.5 as EAS omits '
                                      'compressibility; 514.3 divides by σ without a root. This triplet does not '
                                      'contain groundspeed.',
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
                    'question': 'Quelle association correction/grandeur obtenue respecte la chaîne de vitesses ?',
                    'question_en': 'Which correction/result association respects the airspeed chain?',
                    'options': ['Densité appliquée à la CAS sans autre condition → EAS',
                                'Vent appliqué à l’IAS → TAS',
                                'Compressibilité appliquée à la TAS → GS',
                                'Erreurs instrumentales et de position de l’IAS → CAS'],
                    'options_en': ['Density applied to CAS without further conditions → EAS',
                                   'Wind applied to IAS → TAS',
                                   'Compressibility applied to TAS → GS',
                                   'IAS instrument and position errors → CAS'],
                    'correct_answer': 'Erreurs instrumentales et de position de l’IAS → CAS',
                    'explanation': 'CAS corrige la mesure instrumentale et l’installation. EAS corrige ensuite '
                                   'la compressibilité, pas la densité ; le vent relie TAS et GS, pas IAS et TAS '
                                   '; GS ne résulte pas d’une correction de compressibilité. Une hypothèse '
                                   'CAS≈EAS doit être explicitement justifiée.',
                    'explanation_en': 'CAS corrects instrument and installation effects. EAS then corrects '
                                      'compressibility rather than density; wind connects TAS and GS, not IAS '
                                      'and TAS; compressibility correction does not produce GS. Any CAS≈EAS '
                                      'assumption needs explicit justification.',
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
                    'question': 'Un calculateur reçoit CAS et σ, mais aucune correction de compressibilité. Le '
                                'dossier ne permet pas CAS≈EAS. Que manque-t-il pour appliquer TAS=EAS/√σ ?',
                    'question_en': 'A calculator receives CAS and σ but no compressibility correction. The '
                                   'dossier does not permit CAS≈EAS. What is missing before applying TAS=EAS/√σ?',
                    'options': ['Une nouvelle correction instrumentale déjà appliquée',
                                'La GS pour remplacer directement EAS',
                                'La relation CAS→EAS aux conditions considérées',
                                'La composante de vent à retrancher de CAS'],
                    'options_en': ['Another instrument correction already applied',
                                   'GS to substitute directly for EAS',
                                   'The CAS→EAS relation at the relevant conditions',
                                   'A wind component to subtract from CAS'],
                    'correct_answer': 'La relation CAS→EAS aux conditions considérées',
                    'explanation': 'Il manque l’étape qui fournit EAS. Le vent intervient ensuite pour GS ; '
                                   'réappliquer la correction instrumentale compte deux fois la même étape ; GS '
                                   'utilise une autre référence. Sans données supplémentaires, aucune TAS unique '
                                   'n’est établie par la formule proposée.',
                    'explanation_en': 'The step supplying EAS is missing. Wind later affects GS; repeating '
                                      'instrument correction counts the same step twice; GS uses another '
                                      'reference. Without additional data, the proposed formula does not '
                                      'establish a unique TAS.',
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
                    'question': 'Un avion conserve sa TAS et traverse deux masses d’air de vents différents. '
                                'Quelle conclusion distingue mesure air et déplacement sol ?',
                    'question_en': 'An aircraft keeps constant TAS and crosses two air masses with different '
                                   'winds. Which conclusion separates air-relative measurement and ground '
                                   'motion?',
                    'options': ['Le vent modifie la vitesse locale du son à température identique',
                                'GS et route sol peuvent changer sans variation de TAS',
                                'Une GS plus élevée impose une IAS plus élevée',
                                'Une GS constante prouve une TAS constante'],
                    'options_en': ['Wind changes local sound speed at unchanged temperature',
                                   'GS and ground track may change without changing TAS',
                                   'Higher GS requires higher IAS',
                                   'Constant GS proves constant TAS'],
                    'correct_answer': 'GS et route sol peuvent changer sans variation de TAS',
                    'explanation': 'Le vecteur sol est la somme du vecteur air et du vent. Les deux conclusions '
                                   'IAS/TAS à partir de GS omettent ce second vecteur ; le son dépend ici de la '
                                   'température statique, pas du vent par rapport au sol. Sans densité, la '
                                   'valeur d’IAS n’est pas déduite de TAS seule.',
                    'explanation_en': 'Ground velocity is the sum of air velocity and wind. Inferring IAS or TAS '
                                      'from GS omits that second vector; sound speed here depends on static '
                                      'temperature, not wind relative to the ground. Without density, IAS is not '
                                      'obtained from TAS alone.',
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
                    'question': 'EAS maintenue à 238 kt ; σ passe de 0,49 à 0,36 ; vitesse du son inchangée à '
                                '620 kt. Quelle paire TAS/Mach finale, arrondie ?',
                    'question_en': 'EAS held at 238 kt; σ changes from 0.49 to 0.36; sound speed stays 620 kt. '
                                   'Which rounded final TAS/Mach pair?',
                    'options': ['396,7 kt / 0,640', '340,0 kt / 0,548', '142,8 kt / 0,230', '661,1 kt / 1,066'],
                    'options_en': ['396.7 kt / 0.640',
                                   '340.0 kt / 0.548',
                                   '142.8 kt / 0.230',
                                   '661.1 kt / 1.066'],
                    'correct_answer': '396,7 kt / 0,640',
                    'explanation': 'TAS = 238/0,6 = 396,67 ; M = 396,67/620 = 0,6398. 340/0,548 conserve '
                                   'l’ancien σ ; 142,8 multiplie par √σ ; 661,1 divise par σ. Contrôle : '
                                   '396,67×0,6≈238. EAS constante ne signifie pas Mach constant quand la densité '
                                   'change.',
                    'explanation_en': 'TAS = 238/0.6 = 396.67; M = 396.67/620 = 0.6398. 340/0.548 retains old σ; '
                                      '142.8 multiplies by √σ; 661.1 divides by σ. Check: 396.67×0.6≈238. '
                                      'Constant EAS does not mean constant Mach when density changes.',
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
                    'question': 'Branche rectiligne : IAS 266 kt, corrections +3 puis −5 kt, σ=0,5625, vent '
                                'strictement de face 22 kt. Conditions constantes sur 198 NM, sans autre temps '
                                'ajouté. Durée ?',
                    'question_en': 'Straight leg: IAS 266 kt, corrections +3 then −5 kt, σ=0.5625, strictly '
                                   'aligned headwind 22 kt. Constant conditions over 198 NM, no additional time. '
                                   'Duration?',
                    'options': ['33,8 min', '49,1 min', '31,8 min', '36,0 min'],
                    'options_en': ['33.8 min', '49.1 min', '31.8 min', '36.0 min'],
                    'correct_answer': '36,0 min',
                    'explanation': 'CAS 269, EAS 264, TAS 264/0,75=352 ; GS 352−22=330 ; temps = 60×198/330=36 '
                                   'min. 33,8 utilise TAS comme GS ; 49,1 retranche le vent à EAS (242 kt) ; '
                                   '31,8 ajoute le vent (374 kt). Le modèle aligné est autorisé par l’énoncé ; '
                                   'il ne s’étend pas à un vent de travers.',
                    'explanation_en': 'CAS 269, EAS 264, TAS 264/0.75=352; GS 352−22=330; time = 60×198/330=36 '
                                      'min. 33.8 uses TAS as GS; 49.1 subtracts wind from EAS (242 kt); 31.8 '
                                      'adds wind (374 kt). The stem permits the aligned-wind model; it does not '
                                      'extend to crosswind.',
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
                    'question': 'Annexe : reconstruire TAS puis Mach et comparer VMO/MMO. Quelle conclusion '
                                'porte sur ces deux seules limites fictives ?',
                    'question_en': 'Annex: reconstruct TAS then Mach and compare VMO/MMO. Which conclusion '
                                   'addresses these two fictional limits only?',
                    'options': ['Mach 0,625 ; VMO dépassée par TAS 360',
                                'Mach 0,893 ; dépassement obtenu en divisant par σ',
                                'Mach 0,625 ; IAS admise, MMO dépassé',
                                'Mach 0,438 ; IAS et Mach admis'],
                    'options_en': ['Mach 0.625; VMO exceeded by TAS 360',
                                   'Mach 0.893; exceedance obtained by dividing by σ',
                                   'Mach 0.625; IAS acceptable, MMO exceeded',
                                   'Mach 0.438; IAS and Mach acceptable'],
                    'correct_answer': 'Mach 0,625 ; IAS admise, MMO dépassé',
                    'explanation': 'EAS 252/√0,49=360 ; M = 360/576=0,625 >0,62, tandis qu’IAS 253,5<265. 0,438 '
                                   'utilise EAS dans Mach ; comparer TAS 360 à VMO 265 mélange les types de '
                                   'vitesse ; 0,893 divise EAS par σ sans racine. Dépassement MMO réel dans le '
                                   'modèle, sans conclure sur toutes les autres limites.',
                    'explanation_en': 'EAS 252/√0.49=360; M = 360/576=0.625>0.62, while IAS 253.5<265. 0.438 '
                                      'uses EAS in Mach; comparing TAS 360 with VMO 265 mixes speed types; 0.893 '
                                      'results from dividing EAS by σ without a root. MMO is exceeded in the '
                                      'model, without assessing all other limits.',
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
                    'question': 'Mach maintenu à 0,72. La température statique passe de 256 à 225 K ; a '
                                'initiale=624 kt. Même modèle d’air parfait. Quelle TAS finale ?',
                    'question_en': 'Mach held at 0.72. Static temperature changes from 256 to 225 K; initial '
                                   'a=624 kt. Same perfect-air model. What final TAS?',
                    'options': ['479,2 kt', '421,2 kt', '449,3 kt', '394,9 kt'],
                    'options_en': ['479.2 kt', '421.2 kt', '449.3 kt', '394.9 kt'],
                    'correct_answer': '421,2 kt',
                    'explanation': 'a finale=624√(225/256)=624×15/16=585 ; TAS=0,72×585=421,2. 449,3 conserve a '
                                   'initiale ; 394,9 applique le rapport T sans racine ; 479,2 inverse le '
                                   'rapport. Le vent n’est pas fourni : cette TAS ne donne pas la durée d’une '
                                   'branche.',
                    'explanation_en': 'Final a=624√(225/256)=624×15/16=585; TAS=0.72×585=421.2. 449.3 retains '
                                      'initial a; 394.9 uses the T ratio without a root; 479.2 reverses the '
                                      'ratio. No wind is supplied, so this TAS does not establish leg time.',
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
                    'question': 'Cette fois la TAS reste constante, et la température statique diminue. Même '
                                'composition de l’air. Quel mécanisme gouverne Mach ?',
                    'question_en': 'This time TAS stays constant and static temperature falls. Same air '
                                   'composition. Which mechanism governs Mach?',
                    'options': ['a diminue, donc Mach augmente',
                                'a augmente, donc Mach diminue',
                                'a diminue, mais Mach reste fixe car TAS est fixe',
                                'Mach suit directement la densité sans utiliser a'],
                    'options_en': ['a decreases, so Mach increases',
                                   'a increases, so Mach decreases',
                                   'a decreases, but Mach stays fixed because TAS is fixed',
                                   'Mach follows density directly without using a'],
                    'correct_answer': 'a diminue, donc Mach augmente',
                    'explanation': 'a∝√T diminue ; M=TAS/a augmente à numérateur fixe. La première erreur '
                                   'inverse la relation thermique ; la deuxième oublie le dénominateur ; la '
                                   'troisième remplace la définition de Mach par une relation de densité. La '
                                   'variation exacte exige le rapport des températures.',
                    'explanation_en': 'a∝√T decreases; M=TAS/a rises with a fixed numerator. The first error '
                                      'reverses the temperature relationship; the second ignores the '
                                      'denominator; the third replaces the Mach definition with a density '
                                      'relation. Exact change needs the temperature ratio.',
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
                    'question': 'SAT −37 °C, Mach 0,66. Utiliser T=°C+273,15 et a=38,967√T en kt. Quelle TAS à 1 '
                                'kt près ?',
                    'question_en': 'SAT −37 °C, Mach 0.66. Use T=°C+273.15 and a=38.967√T in kt. TAS to the '
                                   'nearest knot?',
                    'options': ['156 kt', '453 kt', '599 kt', '395 kt'],
                    'options_en': ['156 kt', '453 kt', '599 kt', '395 kt'],
                    'correct_answer': '395 kt',
                    'explanation': 'T=236,15 K ; a≈598,81 kt ; TAS=0,66×598,81≈395,22 kt. 156 prend |−37| comme '
                                   'température absolue ; 453 ajoute 37 au lieu de le retrancher ; 599 s’arrête '
                                   'à la vitesse du son. Le coefficient fourni fixe le modèle et les unités ; '
                                   'aucun vent n’entre dans ce calcul.',
                    'explanation_en': 'T=236.15 K; a≈598.81 kt; TAS=0.66×598.81≈395.22 kt. 156 uses |−37| as '
                                      'absolute temperature; 453 adds 37 instead of subtracting it; 599 stops at '
                                      'sound speed. The supplied coefficient fixes model and units; wind does '
                                      'not enter this calculation.',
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
                    'question': 'Sonde idéale, récupération totale, γ=1,4 : Tt=282 K et Mach indépendant 0,80. '
                                'Utiliser Tt/T=1+0,2M². Quelle SAT et quel biais si Tt remplace SAT dans a à TAS '
                                'fixée ?',
                    'question_en': 'Ideal full-recovery probe, γ=1.4: Tt=282 K and independently known Mach '
                                   '0.80. Use Tt/T=1+0.2M². What SAT and bias if Tt replaces SAT in a at fixed '
                                   'TAS?',
                    'options': ['318,1 K ; Mach calculé trop faible',
                                '282 K ; Mach calculé inchangé',
                                '250 K ; Mach calculé trop faible',
                                '250 K ; Mach calculé trop élevé'],
                    'options_en': ['318.1 K; calculated Mach too low',
                                   '282 K; calculated Mach unchanged',
                                   '250 K; calculated Mach too low',
                                   '250 K; calculated Mach too high'],
                    'correct_answer': '250 K ; Mach calculé trop faible',
                    'explanation': 'Facteur=1+0,2×0,80²=1,128 ; SAT = 282/1,128=250 K. Utiliser 282 augmente a, '
                                   'donc diminue M à TAS fixée. Le choix « 250 K ; Mach calculé trop élevé » '
                                   'inverse ce biais ; 318,1 multiplie au lieu de diviser ; 282 omet le '
                                   'réchauffement. Une sonde réelle demande ses corrections de récupération.',
                    'explanation_en': 'Factor=1+0.2×0.80²=1.128; SAT = 282/1.128=250 K. Using 282 increases a, '
                                      'lowering M at fixed TAS. The “250 K; calculated Mach too high” choice '
                                      'reverses that bias; 318.1 multiplies rather than divides; 282 omits ram '
                                      'rise. A real probe requires recovery corrections.',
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
                    'question': 'À SAT constante, une sonde idéale indique une Tt plus élevée après '
                                'accélération. Quelle vérification évite une conclusion thermique erronée ?',
                    'question_en': 'At constant SAT, an ideal probe shows higher Tt after acceleration. Which '
                                   'check avoids an incorrect thermal conclusion?',
                    'options': ['Corriger Tt uniquement avec la vitesse sol',
                                'Relier l’augmentation de Tt au terme en Mach²',
                                'Attribuer toute hausse de Tt à l’air extérieur plus chaud',
                                'Remplacer SAT par Tt puisque la sonde fonctionne'],
                    'options_en': ['Correct Tt using groundspeed alone',
                                   'Relate the Tt increase to the Mach-squared term',
                                   'Attribute every Tt rise to warmer outside air',
                                   'Replace SAT with Tt because the probe works'],
                    'correct_answer': 'Relier l’augmentation de Tt au terme en Mach²',
                    'explanation': 'Tt=T(1+0,2M²) dans le modèle : une hausse de Mach suffit à augmenter Tt. Air '
                                   'extérieur plus chaud contredit SAT constante ; une sonde correcte peut '
                                   'mesurer Tt sans mesurer directement SAT ; GS contient le vent et ne remplace '
                                   'pas Mach. Le facteur de récupération serait à connaître hors modèle idéal.',
                    'explanation_en': 'Tt=T(1+0.2M²) in this model: higher Mach alone raises Tt. Warmer outside '
                                      'air contradicts constant SAT; a working probe can measure Tt without '
                                      'directly measuring SAT; GS contains wind and cannot replace Mach. '
                                      'Recovery factor would be needed outside the ideal model.',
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
                    'question': 'Afficheurs A/B alimentés par Pt1 et Ps1 ; C par Pt2 et Ps2. A/B concordent, C '
                                'diffère. Quel raisonnement respecte l’indépendance des mesures ?',
                    'question_en': 'Displays A/B use Pt1 and Ps1; C uses Pt2 and Ps2. A/B agree, C differs. '
                                   'Which reasoning respects measurement independence?',
                    'options': ['Comparer les deux chaînes ; A/B peuvent partager une erreur',
                                'Voter deux contre un pour déclarer C défaillant',
                                'Moyenner les trois affichages pour supprimer les erreurs',
                                'Déclarer C juste du seul fait qu’il est indépendant'],
                    'options_en': ['Compare the two chains; A/B may share an error',
                                   'Vote two against one to declare C faulty',
                                   'Average all three displays to remove errors',
                                   'Declare C correct solely because it is independent'],
                    'correct_answer': 'Comparer les deux chaînes ; A/B peuvent partager une erreur',
                    'explanation': 'A/B apportent deux présentations d’une même chaîne, pas deux sources '
                                   'indépendantes. Le vote compte deux fois une source ; la moyenne peut '
                                   'conserver le biais ; l’indépendance de C ne prouve pas son exactitude. '
                                   'Identifier les sources et appliquer la procédure sans conclure quel capteur '
                                   'est fautif sur ce seul dossier.',
                    'explanation_en': 'A/B present one chain twice, not two independent sources. Voting '
                                      'double-counts a source; averaging can retain bias; C being independent '
                                      'does not prove it accurate. Identify sources and follow the procedure '
                                      'without declaring a faulty sensor from this dossier alone.',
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
                    'question': 'Modèle local entre IAS 270 et 290 kt : CAS=IAS+4 ; EAS=CAS−10 ; σ=0,4225 ; '
                                'a=590 kt. Limites fictives VMO 285 kt IAS et MMO 0,72. Quel plafond IAS '
                                'respecte les deux, à 0,1 kt près sans arrondir vers le haut ?',
                    'question_en': 'Local model between IAS 270 and 290 kt: CAS=IAS+4; EAS=CAS−10; σ=0.4225; '
                                   'a=590 kt. Fictional limits VMO 285 kt IAS and MMO 0.72. Which IAS ceiling '
                                   'respects both, to 0.1 kt without rounding upward?',
                    'options': ['285,0 kt', '286,1 kt', '272,1 kt', '282,1 kt'],
                    'options_en': ['285.0 kt', '286.1 kt', '272.1 kt', '282.1 kt'],
                    'correct_answer': '282,1 kt',
                    'explanation': 'Plafond Mach : TAS = 0,72×590=424,8 ; EAS = 424,8×0,65=276,12 ; CAS = 286,12 '
                                   '; IAS = 282,12. Le plafond commun est min(285;282,12), soit 282,1 sans '
                                   'arrondir au-dessus. 285 omet MMO ; 286,1 omet la correction CAS→IAS ; 272,1 '
                                   'omet de rétablir les 10 kt de compressibilité. La valeur reste dans '
                                   'l’intervalle de validité fourni.',
                    'explanation_en': 'Mach ceiling: TAS = 0.72×590=424.8; EAS = 424.8×0.65=276.12; CAS = '
                                      '286.12; IAS = 282.12. Common ceiling=min(285;282.12), or 282.1 without '
                                      'upward rounding. 285 omits MMO; 286.1 omits CAS→IAS correction; 272.1 '
                                      'omits restoring the 10 kt compressibility correction. The value remains '
                                      'within the supplied validity interval.',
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
                    'question': 'Des vitesses air divergent alors que GS GPS reste stable. Quelle stratégie '
                                'préserve la conduite du vol et l’analyse des sources ?',
                    'question_en': 'Airspeed indications diverge while GPS GS remains steady. Which strategy '
                                   'preserves flight control and source assessment?',
                    'options': ['Choisir la majorité d’écrans sans examiner leurs prises de pression',
                                'Moyenner IAS et GS pour estimer une vitesse air corrigée',
                                'Appliquer la procédure de vitesse non fiable et comparer les sources '
                                'indépendantes',
                                'Remplacer IAS par GS stable pour conserver les mêmes limitations'],
                    'options_en': ['Choose the screen majority without tracing pressure inputs',
                                   'Average IAS and GS to estimate corrected airspeed',
                                   'Apply unreliable-airspeed procedure and compare independent sources',
                                   'Replace IAS with steady GS while retaining the same limits'],
                    'correct_answer': 'Appliquer la procédure de vitesse non fiable et comparer les sources '
                                      'indépendantes',
                    'explanation': 'La procédure du type fournit les actions et références adaptées. GS ne '
                                   'mesure pas la pression dynamique ; une majorité peut partager un défaut ; '
                                   'une moyenne de vitesses de références différentes n’effectue aucune '
                                   'correction physique. La stabilité GPS ne suffit pas à identifier la source '
                                   'air-data défaillante ni à valider IAS ou Mach.',
                    'explanation_en': 'The type procedure supplies suitable actions and references. GS does not '
                                      'measure dynamic pressure; a majority may share a fault; averaging speeds '
                                      'in different reference frames performs no physical correction. Stable GPS '
                                      'does not identify a failed air-data source or validate IAS or Mach.',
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
