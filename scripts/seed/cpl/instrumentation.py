"""Bilingual teaching content, revised after individual pedagogical review."""
from shared.authoring import save


def build():
    data = {'metadata': {'module_id': 'CPL_022_001',
                  'program': 'CPL',
                  'subject': 'instrumentation',
                  'chapter_title': 'Circuit pitot-statique : interpréter une panne',
                  'chapter_title_en': 'Pitot-static system: interpret a failure',
                  'reference_checked_on': '2026-09-29',
                  'learning_objective': 'Comparer la pression reçue à la pression correcte, dire dans quel sens '
                                        'un instrument se trompe après une montée puis une descente, et repérer '
                                        'les afficheurs qui partagent une même prise.',
                  'learning_objective_en': 'Compare the pressure received with the correct pressure, state which '
                                           'way an instrument is wrong after a climb then a descent, and '
                                           'identify displays that share the same port.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Pressions totale et statique',
                                    'Différence entre IAS, TAS et GS',
                                    'Soustraction et lecture d’un schéma fonctionnel'],
                  'exam_subject': '022',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022',
                  'official_subject_format': {'questions': 40,
                                              'minutes': 60,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — flight instruments, référence technique',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'CPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['CPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/cpl-022-001.svg',
                                   'title': 'Statique bouchée : au-dessus trop peu, au-dessous trop',
                                   'title_en': 'Blocked static: too low above, too high below',
                                   'subtitle': 'Comparer l’avion à l’altitude du blocage, pas au sens de son '
                                               'mouvement.',
                                   'subtitle_en': 'Compare the aircraft with the blockage altitude, not with '
                                                  'its direction of travel.',
                                   'alt': 'Statique bouchée à 6 000 ft et vitesse indiquée correcte de 120 kt '
                                          ': à 6 300 ft l’anémomètre indique 94 kt, à 5 700 ft il indique 142 '
                                          'kt ; l’altimètre reste figé et le variomètre à zéro.',
                                   'alt_en': 'Static blocked at 6,000 ft and a correct indicated airspeed of '
                                             '120 kt: at 6,300 ft the ASI reads 94 kt, at 5,700 ft it reads '
                                             '142 kt; the altimeter is frozen and the VSI at zero.'}},
     'concepts': [{'concept_id': 'CPL_022_001_C01',
                   'title': 'Identifier les pressions',
                   'title_en': 'Identify the pressures',
                   'content': 'L’anémomètre compare la pression totale Pt, captée par le pitot, et la pression '
                              'statique Ps, captée par la prise statique. À basse vitesse, où l’air se traite '
                              'comme incompressible, la différence Pt − Ps est la pression dynamique. '
                              'L’altimètre utilise Ps seule ; le variomètre mesure la rapidité avec laquelle '
                              'elle change, grâce à une fuite calibrée. Un défaut de prise statique peut donc '
                              'affecter les trois indications. Le schéma montre le piège principal : statique '
                              'bouchée, l’anémomètre indique trop peu au-dessus de l’altitude du blocage, et '
                              'trop au-dessous.\n'
                              '\n'
                              '### Construire le raisonnement\n'
                              '\n'
                              'Avant de mémoriser une flèche « monte » ou « descend », écrire les deux pressions '
                              'reçues par l’instrument. Distinguer la pression extérieure actuelle de celle qui '
                              'arrive effectivement par la conduite. Dans ces calculs, une pression piégée ne '
                              'change plus (ni fuite, ni effet de la température) et le calage altimétrique '
                              'reste le même, sauf indication contraire.\n'
                              '\n'
                              '**Exemple résolu :** Pt = 920 hPa et Ps = 890 hPa donnent 30 hPa de différence. '
                              'Si seule Ps reçue diminue à 885 hPa, la différence devient 35 hPa. L’anémomètre '
                              'indique davantage, mais ce changement ne démontre aucune accélération. On a '
                              'modifié sa référence. Les hPa expriment une pression, pas une vitesse : ne pas '
                              'transformer une différence de 5 hPa en 5 kt.\n'
                              '\n'
                              'L’altimètre associe une pression à une indication selon son calage. Tourner le '
                              'bouton de calage peut donc changer cette indication même si la pression reçue '
                              'reste piégée. Cette action ne rétablit pas la mesure de la pression extérieure.',
                   'content_en': 'The airspeed indicator compares total pressure Pt, sensed by the pitot tube, '
                                 'with static pressure Ps, sensed by the static port. At low speed, where air is '
                                 'treated as incompressible, the difference Pt − Ps is dynamic pressure. The '
                                 'altimeter uses Ps alone; the vertical speed indicator (VSI) measures how fast '
                                 'it changes, through a calibrated leak. A static-source fault may therefore '
                                 'affect all three indications. The diagram shows the main trap: with the static '
                                 'port blocked, the ASI reads too low above the blockage altitude, and too high '
                                 'below it.\n'
                                 '\n'
                                 '### Build the reasoning\n'
                                 '\n'
                                 'Before memorising an “up” or “down” arrow, write down both pressures received '
                                 'by the instrument. Separate current external pressure from pressure actually '
                                 'delivered through the line. In these calculations, a trapped pressure no '
                                 'longer changes (no leak, no temperature effect) and the altimeter setting '
                                 'stays the same unless stated otherwise.\n'
                                 '\n'
                                 '**Worked example:** Pt = 920 hPa and Ps = 890 hPa give a 30 hPa difference. If '
                                 'only received Ps falls to 885 hPa, the difference becomes 35 hPa. The airspeed '
                                 'indication increases, but this establishes no acceleration: its reference '
                                 'changed. hPa measures pressure, not speed; a 5 hPa difference is not 5 kt.\n'
                                 '\n'
                                 'An altimeter relates pressure to an indication according to its setting. '
                                 'Turning the setting knob may therefore change the indication even with trapped '
                                 'pressure. That action does not restore measurement of external pressure.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_022_001_C02',
                   'title': 'Analyser une obstruction pitot',
                   'title_en': 'Analyse a pitot blockage',
                   'content': 'Si l’entrée du pitot est bouchée mais que son drainage reste libre, la pression '
                              'du tube s’échappe et l’indication de vitesse tombe vers zéro. Si l’entrée et le '
                              'drainage sont bouchés, la pression totale reste piégée. Avec une prise statique '
                              'libre, Ps baisse en montée : l’anémomètre indique alors de plus en plus ; en '
                              'descente, de moins en moins. Il se comporte comme un altimètre, sans que la '
                              'vitesse réelle ait changé. Les alertes disponibles dépendent de l’avion.\n'
                              '\n'
                              '### Deux pannes, deux effets différents\n'
                              '\n'
                              'Le drainage est décisif. Entrée bouchée et drainage libre : la pression du tube '
                              'rejoint la pression extérieure et la différence Pt − Ps devient presque nulle. '
                              'Entrée et drainage bouchés : Pt reste piégée, mais Ps peut encore changer. Devant '
                              'une question sur un « pitot bouché », cherchez donc d’abord l’état du drainage.\n'
                              '\n'
                              '**Exemple résolu :** Pt piégée à 900 hPa, Ps initiale 870 hPa : différence 30 '
                              'hPa. En montant, Ps tombe à 855 hPa : différence 45 hPa. Lors d’une descente à Ps '
                              '= 880 hPa, elle vaut 20 hPa. La même pression totale piégée produit donc '
                              'plusieurs indications.\n'
                              '\n'
                              '**Contre-exemple à retenir :** si Pt ET Ps sont toutes deux piégées, leur '
                              'différence reste constante. L’IAS peut paraître stable alors que la vitesse '
                              'réelle varie. Une indication immobile peut être une panne, pas une preuve de vol '
                              'stabilisé.',
                   'content_en': 'If the pitot inlet is blocked but its drain remains open, the pressure in the '
                                 'tube escapes and the airspeed indication falls towards zero. If both the inlet '
                                 'and the drain are blocked, total pressure stays trapped. With an open static '
                                 'port, Ps falls in a climb: the airspeed indication then keeps increasing; in a '
                                 'descent it keeps decreasing. The instrument behaves like an altimeter although '
                                 'actual speed has not changed. The alerts available depend on the aircraft.\n'
                                 '\n'
                                 '### Two blockages, two different effects\n'
                                 '\n'
                                 'The drain is decisive. Blocked inlet with an open drain: tube pressure joins '
                                 'outside pressure and the difference Pt − Ps becomes almost zero. Blocked inlet '
                                 'and drain: Pt stays trapped, but Ps can still change. When a question mentions '
                                 'a “blocked pitot”, therefore look for the state of the drain first.\n'
                                 '\n'
                                 '**Worked example:** Pt trapped at 900 hPa, initial Ps 870 hPa: difference 30 '
                                 'hPa. During a climb, Ps falls to 855 hPa: difference 45 hPa. During descent to '
                                 'Ps = 880 hPa, it is 20 hPa. The same trapped total pressure therefore produces '
                                 'several indications.\n'
                                 '\n'
                                 '**Counterexample to remember:** if BOTH Pt and Ps are trapped, their '
                                 'difference remains constant. IAS may appear stable while actual speed changes. '
                                 'A stationary indication can be a fault, not evidence of steady flight.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_022_001_C03',
                   'title': 'Analyser une obstruction statique',
                   'title_en': 'Analyse a static blockage',
                   'content': 'Lorsque la prise statique est bouchée, l’altimètre reste à l’altitude du blocage '
                              'et le variomètre revient à zéro en quelques secondes. Si le pitot est libre, '
                              'l’anémomètre sous-indique quand l’avion est au-dessus de cette altitude et '
                              'surindique quand il est au-dessous. La prise statique de secours donne souvent la '
                              'pression de la cabine : dans un avion non pressurisé, elle est en général un peu '
                              'plus basse que la pression extérieure. L’altimètre et l’anémomètre indiquent '
                              'alors un peu trop, et le variomètre montre une brève montée. Le manuel de vol '
                              'donne les corrections.\n'
                              '\n'
                              '### Comparer deux indications au même instant\n'
                              '\n'
                              'Avec pitot libre, noter Pt actuelle, Ps extérieure et Ps piégée. La bonne '
                              'différence serait Pt − Ps extérieure ; l’instrument défectueux reçoit Pt − Ps '
                              'piégée. Comparer ces deux résultats, sans supposer que montée signifie toujours '
                              'hausse de l’indication ou descente toujours surindication.\n'
                              '\n'
                              '**Exemple résolu :** statique piégée à 840 hPa. Après une montée puis une '
                              'descente partielle, Ps extérieure vaut encore 820 hPa ; Pt vaut 860 hPa. '
                              'Différence correcte 40 hPa, différence reçue 20 hPa : l’instrument sous-indique '
                              'encore. L’avion descend, mais il reste au-dessus de l’altitude d’obstruction. La '
                              'position par rapport à cette altitude explique le signe de l’erreur.\n'
                              '\n'
                              '### Lire les indices ensemble\n'
                              '\n'
                              'Un altimètre figé et un variomètre à zéro, sans que le calage ait changé, font '
                              'penser à une prise statique bouchée ; ils ne prouvent pas que l’avion est en '
                              'palier. Après avoir ouvert la prise de secours, laissez les aiguilles se '
                              'stabiliser, puis appliquez les corrections du manuel.\n'
                              '\n'
                              '**Auto-évaluation :** si une source de secours délivre 3 hPa de moins que la '
                              'statique correcte, avec Pt inchangée, la différence mesurée augmente-t-elle ou '
                              'diminue-t-elle ? Elle augmente de 3 hPa ; le signe se retrouve directement dans '
                              'la soustraction.',
                   'content_en': 'When the static port is blocked, the altimeter stays at the blockage altitude '
                                 'and the VSI returns to zero within a few seconds. If the pitot is open, the '
                                 'airspeed indicator underreads when the aircraft is above that altitude and '
                                 'overreads when it is below. The alternate static source often supplies cabin '
                                 'pressure: in an unpressurised aircraft this is usually slightly lower than '
                                 'outside pressure. The altimeter and airspeed indicator then read slightly '
                                 'high, and the VSI shows a brief climb. The flight manual gives the '
                                 'corrections.\n'
                                 '\n'
                                 '### Compare two indications at the same instant\n'
                                 '\n'
                                 'With an open pitot, write current Pt, external Ps and trapped Ps. The correct '
                                 'difference would be Pt minus external Ps; the faulty instrument receives Pt '
                                 'minus trapped Ps. Compare these results without assuming that climb always '
                                 'means a rising indication or descent always means overreading.\n'
                                 '\n'
                                 '**Worked example:** static pressure trapped at 840 hPa. After climbing then '
                                 'partially descending, external Ps is still 820 hPa; Pt is 860 hPa. Correct '
                                 'difference 40 hPa, received difference 20 hPa: the instrument still '
                                 'underreads. The aircraft is descending but remains above the blockage '
                                 'altitude. Its position relative to that altitude explains the sign of the '
                                 'error.\n'
                                 '\n'
                                 '### Read the cues together\n'
                                 '\n'
                                 'A frozen altimeter and a VSI at zero, with the setting unchanged, suggest a '
                                 'blocked static port; they do not prove level flight. After opening the '
                                 'alternate source, let the pointers settle, then apply the manual’s '
                                 'corrections.\n'
                                 '\n'
                                 '**Self-check:** if an alternate source supplies 3 hPa less than correct static '
                                 'pressure with unchanged Pt, does the measured difference rise or fall? It '
                                 'rises by 3 hPa; the sign follows directly from subtraction.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_022_001_C04',
                   'title': 'Recouper avant d’agir',
                   'title_en': 'Cross-check before acting',
                   'content': 'Deux affichages utilisant le même capteur ne sont pas deux mesures indépendantes. '
                              'Recouper assiette, puissance, trajectoire et sources vraiment indépendantes, puis '
                              'appliquer la procédure de vitesse non fiable de l’avion. La vitesse sol GNSS ne '
                              'remplace pas la vitesse air, notamment avec du vent. Le chauffage pitot limite '
                              'certains risques de givrage mais ne corrige ni toutes les obstructions ni toutes '
                              'les pannes. Ne cherchez pas à suivre une indication douteuse par des corrections '
                              'brusques.\n'
                              '\n'
                              '### Vérifier l’indépendance en remontant la chaîne\n'
                              '\n'
                              'Deux calculateurs différents peuvent recevoir la même prise statique. Leur accord '
                              'n’écarte donc pas une panne de cette prise. Dessiner la chaîne prise → conduite → '
                              'capteur/calculateur → écran. Des alimentations électriques séparées ne rendent '
                              'pas deux afficheurs indépendants s’ils reçoivent la même pression : cherchez ce '
                              'qu’ils ont en commun.\n'
                              '\n'
                              '**Cas guidé :** deux affichages s’accordent, un troisième diverge. Si les deux '
                              'premiers partagent leur source, la majorité ne dit pas lequel est juste. Comparez '
                              'avec l’assiette, la puissance et la trajectoire, puis avec une source vraiment '
                              'indépendante, selon la procédure de l’avion. Cette source peut elle aussi être en '
                              'panne : elle sert de contrôle, pas de preuve.\n'
                              '\n'
                              'Le GNSS fournit une vitesse par rapport au sol. L’écart avec l’IAS contient '
                              'notamment les différences entre IAS et TAS ainsi que le vent. Une GS de 110 kt et '
                              'une IAS de 90 kt ne prouvent donc pas une erreur instrumentale de 20 kt. Le '
                              'recoupement cherche une cohérence d’ensemble, sans substituer arbitrairement une '
                              'grandeur à une autre.\n'
                              '\n'
                              '**À expliquer sans le cours :** quelle pression arrive à l’instrument, laquelle '
                              'devrait y arriver et quels instruments partagent la prise en panne ? En vol, '
                              'pilotez d’abord l’avion, appliquez la procédure, et cherchez la cause ensuite.\n'
                              '\n'
                              '### Appliquer la méthode à une autre installation\n'
                              'Deux afficheurs peuvent partager la pression totale sans partager la statique, ou '
                              'l’inverse. Exemple : D reçoit Pt1 et Ps1, E reçoit Pt2 et Ps1, F reçoit Pt2 et '
                              'Ps2. Dessinez séparément les liaisons Pt et Ps : D et E partagent Ps1, E et F '
                              'partagent Pt2. Une panne de Ps1 fausse donc D et E, pas F.\n'
                              '\n'
                              '**Méthode de diagnostic :** listez les afficheurs qu’une seule panne peut '
                              'fausser, puis comparez cette liste avec ce que vous voyez. En palier et à vitesse '
                              'constante, une prise bouchée peut passer inaperçue, car les pressions ne changent '
                              'pas : l’erreur apparaît quand l’avion change d’altitude ou de vitesse. Sur votre '
                              'avion, partez de son schéma et de sa procédure.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 022 comporte 40 questions en 60 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Two displays using the same sensor are not two independent measurements. '
                                 'Cross-check attitude, power, flight path and genuinely independent sources, '
                                 'then follow the aircraft’s unreliable-airspeed procedure. GNSS groundspeed '
                                 'does not replace airspeed, particularly in wind. Pitot heat reduces some icing '
                                 'risks but does not correct every blockage or failure. Do not chase a doubtful '
                                 'indication with abrupt control inputs.\n'
                                 '\n'
                                 '### Trace the chain to establish independence\n'
                                 '\n'
                                 'Two different computers may receive the same static source. Their agreement '
                                 'therefore does not rule out a fault in that port. Draw the chain: port → line '
                                 '→ sensor/computer → display. Separate power supplies do not make two displays '
                                 'independent if they receive the same pressure: look for what they have in '
                                 'common.\n'
                                 '\n'
                                 '**Worked case:** two displays agree and a third differs. If the first two '
                                 'share a source, the majority does not tell you which one is right. Compare '
                                 'with attitude, power and flight path, then with a genuinely independent '
                                 'source, following the aircraft’s procedure. That source may also have failed: '
                                 'it is a check, not proof.\n'
                                 '\n'
                                 'GNSS supplies speed relative to the ground. Its difference from IAS includes '
                                 'IAS-to-TAS differences and wind. GS 110 kt and IAS 90 kt therefore do not '
                                 'establish a 20 kt instrument error. Cross-checking seeks overall consistency '
                                 'without arbitrarily substituting one quantity for another.\n'
                                 '\n'
                                 '**Recall without the lesson:** which pressure reaches the instrument, which '
                                 'one should reach it, and which instruments share the failed port? In flight, '
                                 'fly the aircraft first, apply the procedure, and look for the cause '
                                 'afterwards.\n'
                                 '\n'
                                 '### Apply the method to another installation\n'
                                 'Two displays may share total pressure without sharing static pressure, or the '
                                 'reverse. Example: D receives Pt1 and Ps1, E receives Pt2 and Ps1, F receives '
                                 'Pt2 and Ps2. Trace the Pt and Ps lines separately: D and E share Ps1; E and F '
                                 'share Pt2. A Ps1 fault therefore affects D and E, not F.\n'
                                 '\n'
                                 '**Diagnostic method:** list the displays that a single fault can affect, then '
                                 'compare that list with what you see. In level flight at constant speed, a '
                                 'blocked port may go unnoticed because the pressures do not change: the error '
                                 'appears when the aircraft changes altitude or speed. On your aircraft, start '
                                 'from its own diagram and procedure.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 022 has 40 questions in 60 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 022',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_022_001_C01',
                    'concept_title': 'Identifier les pressions',
                    'level': 3,
                    'question': 'L’avion n’a qu’une prise statique, et elle se bouche. Quels instruments peuvent '
                                'alors donner une indication fausse ?',
                    'question_en': 'The aircraft has a single static port, and it becomes blocked. Which '
                                   'instruments can then give a false indication?',
                    'options': ['Anémomètre, altimètre et variomètre',
                                'Altimètre et variomètre',
                                'Anémomètre et variomètre',
                                'Anémomètre et altimètre'],
                    'options_en': ['Airspeed indicator, altimeter and VSI',
                                   'Altimeter and VSI',
                                   'Airspeed indicator and VSI',
                                   'Airspeed indicator and altimeter'],
                    'correct_answer': 'Anémomètre, altimètre et variomètre',
                    'explanation': 'Les trois instruments utilisent la pression statique : l’anémomètre la '
                                   'soustrait à la pression totale, l’altimètre la convertit en altitude, le '
                                   'variomètre mesure la vitesse à laquelle elle change. Un pitot libre ne '
                                   'suffit donc pas : sans bonne pression statique, l’anémomètre se trompe aussi.',
                    'explanation_en': 'All three instruments use static pressure: the airspeed indicator '
                                      'subtracts it from total pressure, the altimeter converts it to altitude '
                                      'and the VSI measures how fast it changes. An open pitot is therefore not '
                                      'enough: without correct static pressure, the airspeed indicator is wrong '
                                      'too.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C01',
                    'concept_title': 'Identifier les pressions',
                    'level': 3,
                    'question': 'La pression totale Pt est de 850 hPa et la pression statique Ps de 830 hPa. '
                                'Quelle différence de pression l’anémomètre mesure-t-il ?',
                    'question_en': 'Total pressure Pt is 850 hPa and static pressure Ps is 830 hPa. What '
                                   'pressure difference does the airspeed indicator measure?',
                    'options': ['1 680 hPa', '830 hPa', '−20 hPa', '20 hPa'],
                    'options_en': ['1,680 hPa', '830 hPa', '−20 hPa', '20 hPa'],
                    'correct_answer': '20 hPa',
                    'explanation': 'Soustraire Ps de Pt : 850 − 830 = 20 hPa. Additionner donne 1 680 ; inverser '
                                   'l’ordre donne −20 ; 830 est la référence statique seule. La réponse est une '
                                   'pression et ne fournit pas directement une vitesse en kt.',
                    'explanation_en': 'Subtract Ps from Pt: 850 − 830 = 20 hPa. Adding gives 1,680; reversing '
                                      'the order gives −20; 830 is static pressure alone. The result is pressure '
                                      'and does not directly give a speed in kt.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C01',
                    'concept_title': 'Identifier les pressions',
                    'level': 3,
                    'question': 'La prise statique est bouchée. Vous tournez le bouton de calage de l’altimètre '
                                'et l’aiguille bouge. Que pouvez-vous en conclure ?',
                    'question_en': 'The static port is blocked. You turn the altimeter setting knob and the '
                                   'pointer moves. What can you conclude?',
                    'options': ['L’avion a changé d’altitude depuis que la prise est bouchée',
                                'Le nouveau calage corrige l’erreur due à la température',
                                'Rien de nouveau : l’aiguille suit le calage, prise bouchée ou non',
                                'La prise s’est débouchée et l’altimètre fonctionne de nouveau'],
                    'options_en': ['The aircraft has changed altitude since the port blocked',
                                   'The new setting corrects the temperature error',
                                   'Nothing new: the pointer follows the setting either way',
                                   'The port has cleared and the altimeter is working again'],
                    'correct_answer': 'Rien de nouveau : l’aiguille suit le calage, prise bouchée ou non',
                    'explanation': 'L’indication dépend de la pression reçue et du calage. En tournant le '
                                   'bouton, vous déplacez l’aiguille alors que la pression piégée n’a pas '
                                   'changé. Ce mouvement ne prouve donc ni que la prise est débouchée, ni que '
                                   'l’avion a changé d’altitude, et il ne corrige pas l’erreur de température.',
                    'explanation_en': 'The indication depends on the pressure received and on the setting. '
                                      'Turning the knob moves the pointer although the trapped pressure has not '
                                      'changed. This movement therefore proves neither that the port has cleared '
                                      'nor that the aircraft has changed altitude, and it does not correct '
                                      'temperature error.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C02',
                    'concept_title': 'Analyser une obstruction pitot',
                    'level': 3,
                    'question': 'En vol, le givre bouche l’entrée du pitot, mais laisse drainage et statique '
                                'libres. Que devient l’indication de vitesse ?',
                    'question_en': 'In flight, ice blocks the pitot inlet but leaves the drain and the static '
                                   'port open. What happens to the airspeed indication?',
                    'options': ['Valeur correcte, car la prise statique est libre',
                                'Vers zéro, car la pression du tube s’échappe par le drainage',
                                'Valeur figée, car la pression reste piégée malgré le drainage',
                                'Hausse en montée, car la pression reste piégée dans le tube'],
                    'options_en': ['It remains correct, because the static port is open',
                                   'It falls towards zero, because the pressure escapes through the drain',
                                   'It freezes, because the pressure stays trapped despite the drain',
                                   'It rises in a climb, because the pressure stays trapped in the tube'],
                    'correct_answer': 'Vers zéro, car la pression du tube s’échappe par le drainage',
                    'explanation': 'Par le drainage resté libre, la pression du tube s’équilibre avec la '
                                   'pression extérieure : il n’y a presque plus de différence avec la statique, '
                                   'et l’indication tombe vers zéro. Elle ne se fige en palier, ou n’augmente en '
                                   'montée, que si le drainage est bouché lui aussi. Une pression statique juste '
                                   'ne remplace pas la pression totale perdue.',
                    'explanation_en': 'Through the open drain, tube pressure equalises with outside pressure: '
                                      'there is almost no difference left from static pressure, and the '
                                      'indication falls towards zero. It freezes in level flight, or rises in a '
                                      'climb, only if the drain is blocked as well. Correct static pressure does '
                                      'not replace the lost total pressure.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-pitot-reasoning.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C02',
                    'concept_title': 'Analyser une obstruction pitot',
                    'level': 3,
                    'question': 'L’entrée et le drainage du pitot sont bouchés : 800 hPa y restent piégés. En '
                                'montée, la pression statique passe de 780 à 760 hPa. Comment évolue la '
                                'différence mesurée par l’anémomètre ?',
                    'question_en': 'The pitot inlet and drain are blocked, trapping 800 hPa. In the climb, '
                                   'static pressure falls from 780 to 760 hPa. How does the difference measured '
                                   'by the airspeed indicator change?',
                    'options': ['De 20 à 40 hPa', 'De 20 à 0 hPa', 'Elle reste à 20 hPa', 'De 780 à 760 hPa'],
                    'options_en': ['From 20 to 40 hPa',
                                   'From 20 to 0 hPa',
                                   'It remains at 20 hPa',
                                   'From 780 to 760 hPa'],
                    'correct_answer': 'De 20 à 40 hPa',
                    'explanation': 'Au départ, 800 − 780 = 20 ; ensuite, 800 − 760 = 40 hPa. L’IAS tend à '
                                   'augmenter car Ps diminue, malgré Pt constante. Les valeurs 780 et 760 sont '
                                   'des pressions statiques, pas les différences mesurées.',
                    'explanation_en': 'Initially 800 − 780 = 20; then 800 − 760 = 40 hPa. IAS tends to increase '
                                      'as Ps falls despite constant Pt. The values 780 and 760 are static '
                                      'pressures, not measured differences.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-pitot-reasoning.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C02',
                    'concept_title': 'Analyser une obstruction pitot',
                    'level': 3,
                    'question': 'L’entrée et le drainage du pitot sont bouchés : 800 hPa y restent piégés. En '
                                'descente, la pression statique passe de 760 à 790 hPa. Que vaut la différence à '
                                'la fin, et que fait l’indication de vitesse ?',
                    'question_en': 'The pitot inlet and drain are blocked, trapping 800 hPa. In the descent, '
                                   'static pressure rises from 760 to 790 hPa. What is the final difference, and '
                                   'what does the airspeed indication do?',
                    'options': ['10 hPa ; indication en hausse',
                                '40 hPa ; indication constante',
                                '30 hPa ; indication en baisse',
                                '10 hPa ; indication en baisse'],
                    'options_en': ['10 hPa; indication increases',
                                   '40 hPa; indication remains constant',
                                   '30 hPa; indication decreases',
                                   '10 hPa; indication decreases'],
                    'correct_answer': '10 hPa ; indication en baisse',
                    'explanation': 'La différence passe de 800 − 760 = 40 à 800 − 790 = 10 hPa. Les 30 hPa '
                                   'représentent sa diminution, pas sa valeur finale. Cette variation '
                                   'instrumentale ne prouve pas un ralentissement réel.',
                    'explanation_en': 'The difference changes from 800 − 760 = 40 to 800 − 790 = 10 hPa. The 30 '
                                      'hPa is its decrease, not its final value. This instrument change does not '
                                      'establish actual deceleration.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-pitot-reasoning.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C02',
                    'concept_title': 'Analyser une obstruction pitot',
                    'level': 3,
                    'question': 'L’entrée et le drainage du pitot sont bouchés, ainsi que la prise statique : '
                                '800 hPa d’un côté et 780 hPa de l’autre restent piégés. L’avion accélère. Que '
                                'devient la différence mesurée par l’anémomètre ?',
                    'question_en': 'The pitot inlet and drain and the static port are all blocked, trapping 800 '
                                   'hPa on one side and 780 hPa on the other. The aircraft accelerates. What '
                                   'happens to the difference measured by the airspeed indicator?',
                    'options': ['Elle tombe à 0 hPa',
                                'Elle diminue quand la vitesse augmente',
                                'Elle reste à 20 hPa',
                                'Elle augmente avec la vitesse'],
                    'options_en': ['It falls to 0 hPa',
                                   'It decreases as speed increases',
                                   'It remains at 20 hPa',
                                   'It increases with speed'],
                    'correct_answer': 'Elle reste à 20 hPa',
                    'explanation': 'Les deux pressions reçues ne changent plus : 800 − 780 = 20 hPa, quelle que '
                                   'soit la vitesse de l’avion. L’indication resterait figée même pendant '
                                   'l’accélération : une vitesse indiquée parfaitement stable ne prouve pas un '
                                   'vol stabilisé.',
                    'explanation_en': 'Neither received pressure changes any more: 800 − 780 = 20 hPa, whatever '
                                      'the aircraft’s speed. The indication would stay frozen even during the '
                                      'acceleration: a perfectly steady airspeed indication does not prove '
                                      'steady flight.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-pitot-reasoning.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C03',
                    'concept_title': 'Analyser une obstruction statique',
                    'level': 3,
                    'question': 'La prise statique se bouche au moment où l’altimètre indique 5 000 ft. L’avion '
                                'continue de monter et vous ne touchez pas au calage. Qu’indique l’altimètre ?',
                    'question_en': 'The static port blocks as the altimeter shows 5,000 ft. The aircraft keeps '
                                   'climbing and you leave the setting unchanged. What does the altimeter show?',
                    'options': ['0 ft, après un court délai',
                                'Environ 5 000 ft',
                                'L’altitude réelle',
                                'Plus que l’altitude réelle'],
                    'options_en': ['0 ft, after a short delay',
                                   'Approximately 5,000 ft',
                                   'The actual altitude',
                                   'More than the actual altitude'],
                    'correct_answer': 'Environ 5 000 ft',
                    'explanation': 'L’altimètre reçoit toujours la pression piégée au moment du blocage : avec '
                                   'le même calage, il reste vers 5 000 ft pendant que l’avion monte. Il indique '
                                   'donc moins que l’altitude réelle. C’est le variomètre, et non l’altimètre, '
                                   'qui revient à zéro.',
                    'explanation_en': 'The altimeter still receives the pressure trapped when the port blocked: '
                                      'with the same setting, it stays near 5,000 ft while the aircraft climbs. '
                                      'It therefore reads less than the actual altitude. It is the VSI, not the '
                                      'altimeter, that returns to zero.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C03',
                    'concept_title': 'Analyser une obstruction statique',
                    'level': 3,
                    'question': 'L’avion monte à 500 ft/min quand la prise statique se bouche complètement, et '
                                'il continue de monter à ce taux. Une fois l’aiguille stabilisée, qu’indique le '
                                'variomètre ?',
                    'question_en': 'The aircraft is climbing at 500 ft/min when the static port blocks '
                                   'completely, and it keeps climbing at that rate. Once the pointer has '
                                   'settled, what does the VSI show?',
                    'options': ['Zéro',
                                'Une montée à 500 ft/min',
                                'Une montée à moins de 500 ft/min',
                                'Une descente'],
                    'options_en': ['Zero',
                                   'A 500 ft/min climb',
                                   'A climb at less than 500 ft/min',
                                   'A descent'],
                    'correct_answer': 'Zéro',
                    'explanation': 'La pression piégée ne change plus. Une fois les pressions internes '
                                   'équilibrées, le variomètre revient à zéro et y reste, alors que l’avion '
                                   'monte toujours à 500 ft/min. Un variomètre à zéro ne prouve donc pas que '
                                   'l’avion est en palier.',
                    'explanation_en': 'The trapped pressure no longer changes. Once the internal pressures have '
                                      'equalised, the VSI returns to zero and stays there, although the aircraft '
                                      'is still climbing at 500 ft/min. A VSI at zero therefore does not prove '
                                      'level flight.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C03',
                    'concept_title': 'Analyser une obstruction statique',
                    'level': 3,
                    'question': 'Le pitot est libre et reçoit 850 hPa. La pression statique extérieure est de '
                                '810 hPa, mais 840 hPa restent piégés dans la prise statique bouchée. Que reçoit '
                                'l’anémomètre, et dans quel sens se trompe-t-il ?',
                    'question_en': 'The pitot is open and receives 850 hPa. Outside static pressure is 810 hPa, '
                                   'but 840 hPa is trapped in the blocked static port. What does the airspeed '
                                   'indicator receive, and which way is it wrong?',
                    'options': ['40 hPa reçus contre 10 hPa corrects : surindication',
                                '30 hPa reçus contre 40 hPa corrects : sous-indication',
                                '10 hPa reçus contre 40 hPa corrects : surindication',
                                '10 hPa reçus contre 40 hPa corrects : sous-indication'],
                    'options_en': ['40 hPa received versus 10 hPa correct: overreading',
                                   '30 hPa received versus 40 hPa correct: underreading',
                                   '10 hPa received versus 40 hPa correct: overreading',
                                   '10 hPa received versus 40 hPa correct: underreading'],
                    'correct_answer': '10 hPa reçus contre 40 hPa corrects : sous-indication',
                    'explanation': 'L’instrument reçoit 850 − 840 = 10 hPa ; une statique correcte donnerait 850 '
                                   '− 810 = 40 hPa. Soustraire une Ps trop forte diminue la différence. Les 30 '
                                   'hPa sont l’écart entre les deux résultats, pas la pression reçue.',
                    'explanation_en': 'The instrument receives 850 − 840 = 10 hPa; correct static pressure would '
                                      'give 850 − 810 = 40 hPa. Subtracting excessive Ps reduces the difference. '
                                      'The 30 hPa is the error between results, not the received difference.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-pitot-reasoning.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C03',
                    'concept_title': 'Analyser une obstruction statique',
                    'level': 3,
                    'question': 'La prise statique se bouche à 4 000 ft ; le pitot reste libre. L’avion descend '
                                'à 2 000 ft, puis remonte à 3 000 ft, en atmosphère standard. À 3 000 ft, quelle '
                                'est l’erreur de l’anémomètre ?',
                    'question_en': 'The static port blocks at 4,000 ft; the pitot stays open. The aircraft '
                                   'descends to 2,000 ft, then climbs back to 3,000 ft, in the standard '
                                   'atmosphere. At 3,000 ft, what is the airspeed indicator’s error?',
                    'options': ['Aucune, car l’avion remonte',
                                'Indication figée, car la prise statique est bouchée',
                                'Surindication, car l’avion reste sous l’altitude de blocage',
                                'Sous-indication, car l’avion vient de remonter de 1 000 ft'],
                    'options_en': ['None, because the aircraft is climbing again',
                                   'Frozen indication, because the static port is blocked',
                                   'Overreading, because the aircraft remains below the blockage altitude',
                                   'Underreading, because the aircraft has just climbed 1,000 ft'],
                    'correct_answer': 'Surindication, car l’avion reste sous l’altitude de blocage',
                    'explanation': 'À 3 000 ft, la pression extérieure est plus forte que celle restée piégée à '
                                   '4 000 ft : l’anémomètre soustrait trop peu et indique trop. Que l’avion '
                                   'monte ou descende n’y change rien : tant qu’il est sous l’altitude de '
                                   'blocage, l’anémomètre surindique.',
                    'explanation_en': 'At 3,000 ft, outside pressure is higher than the pressure trapped at '
                                      '4,000 ft: the airspeed indicator subtracts too little and reads too high. '
                                      'Climbing or descending makes no difference: as long as the aircraft is '
                                      'below the blockage altitude, the airspeed indicator overreads.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-pitot-reasoning.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C03',
                    'concept_title': 'Analyser une obstruction statique',
                    'level': 3,
                    'question': 'Le pitot reçoit 900 hPa et la pression statique extérieure est de 870 hPa. Vous '
                                'ouvrez la prise statique de secours, qui fournit 865 hPa. Quelle différence de '
                                'pression l’anémomètre mesure-t-il alors ?',
                    'question_en': 'The pitot receives 900 hPa and outside static pressure is 870 hPa. You open '
                                   'the alternate static source, which supplies 865 hPa. What pressure '
                                   'difference does the airspeed indicator then measure?',
                    'options': ['5 hPa', '35 hPa', '25 hPa', '30 hPa'],
                    'options_en': ['5 hPa', '35 hPa', '25 hPa', '30 hPa'],
                    'correct_answer': '35 hPa',
                    'explanation': '900 − 865 = 35 hPa, au lieu de 30 avec la bonne pression statique : '
                                   'l’anémomètre indique un peu trop. 5 hPa est l’erreur, pas la nouvelle '
                                   'différence ; 25 hPa vient d’une erreur de sens. C’est l’effet habituel d’une '
                                   'prise de secours ouverte dans une cabine non pressurisée ; le manuel de vol '
                                   'donne les corrections.',
                    'explanation_en': '900 − 865 = 35 hPa, instead of 30 with correct static pressure: the '
                                      'airspeed indicator reads slightly high. 5 hPa is the error, not the new '
                                      'difference; 25 hPa comes from a sign error. This is the usual effect of '
                                      'an alternate source open to an unpressurised cabin; the flight manual '
                                      'gives the corrections.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-pitot-reasoning.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C04',
                    'concept_title': 'Recouper avant d’agir',
                    'level': 3,
                    'question': 'Les afficheurs de vitesse A et B ont chacun leur calculateur, mais la même '
                                'prise statique ; C a ses propres prises. A et B indiquent 90 kt, C indique 120 '
                                'kt. Que faites-vous ?',
                    'question_en': 'Airspeed displays A and B each have their own computer but share one static '
                                   'port; C has its own ports. A and B show 90 kt, C shows 120 kt. What do you '
                                   'do?',
                    'options': ['Vous comparez à l’assiette et à la puissance : A et B peuvent être faux',
                                'Vous gardez 90 kt : deux calculateurs différents donnent la même valeur',
                                'Vous gardez 120 kt : l’afficheur C ne partage ses prises avec aucun autre',
                                'Vous prenez la moyenne des trois indications, soit 100 kt'],
                    'options_en': ['Compare with attitude and power: A and B may both be wrong',
                                   'Keep 90 kt: two different computers give the same value',
                                   'Keep 120 kt: display C shares its ports with no other display',
                                   'Take the average of the three readings, 100 kt'],
                    'correct_answer': 'Vous comparez à l’assiette et à la puissance : A et B peuvent être faux',
                    'explanation': 'A et B reçoivent la même pression statique : si leur prise est bouchée, ils '
                                   'affichent la même erreur, et leur accord ne fait pas une majorité. C est '
                                   'indépendant, mais il peut lui aussi être en panne. Une moyenne mélange une '
                                   'valeur juste et des valeurs fausses. L’assiette et la puissance ne dépendent '
                                   'pas des prises de pression : elles disent quelle vitesse est plausible, puis '
                                   'on applique la procédure de vitesse non fiable.',
                    'explanation_en': 'A and B receive the same static pressure: if their port is blocked, they '
                                      'show the same error, and their agreement is not a majority. C is '
                                      'independent, but it may also have failed. An average mixes correct and '
                                      'false values. Attitude and power do not depend on the pressure ports: '
                                      'they show which speed is plausible, then the unreliable-airspeed '
                                      'procedure is applied.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/cpl-sensor-independence.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C04',
                    'concept_title': 'Recouper avant d’agir',
                    'level': 3,
                    'question': 'Le GPS indique une vitesse sol de 145 kt et l’anémomètre 120 kt. Avant de '
                                'déclarer l’anémomètre en panne, que devez-vous prendre en compte ?',
                    'question_en': 'The GPS shows a groundspeed of 145 kt and the airspeed indicator 120 kt. '
                                   'Before declaring the airspeed indicator faulty, what must you take into '
                                   'account?',
                    'options': ['Le vent seulement : sans vent, l’IAS est égale à la vitesse sol',
                                'Rien : le GPS est plus précis, c’est donc l’anémomètre qui se trompe',
                                'Le calage de l’altimètre : il modifie aussi la vitesse indiquée',
                                'La TAS et le vent : l’IAS ne se compare pas à la vitesse sol'],
                    'options_en': ['Wind only: in still air, IAS equals groundspeed',
                                   'Nothing: GPS is more accurate, so the airspeed indicator is wrong',
                                   'The altimeter setting: it also changes the airspeed indication',
                                   'TAS and wind: IAS cannot be compared directly with groundspeed'],
                    'correct_answer': 'La TAS et le vent : l’IAS ne se compare pas à la vitesse sol',
                    'explanation': 'L’anémomètre donne l’IAS, le GPS une vitesse par rapport au sol. Par '
                                   'exemple, vers 5 000 ft, 120 kt d’IAS font déjà environ 130 kt de TAS ; avec '
                                   '15 kt de vent arrière, la vitesse sol est de 145 kt sans aucune panne. Le '
                                   'vent seul n’explique donc pas tout, un GPS précis ne mesure pas pour autant '
                                   'une vitesse air, et le calage altimétrique n’agit pas sur l’anémomètre.',
                    'explanation_en': 'The airspeed indicator gives IAS, GPS a speed relative to the ground. For '
                                      'example, near 5,000 ft, 120 kt IAS is already about 130 kt TAS; with a 15 '
                                      'kt tailwind, groundspeed is 145 kt with no fault at all. Wind alone '
                                      'therefore does not explain everything, an accurate GPS still does not '
                                      'measure airspeed, and the altimeter setting has no effect on the airspeed '
                                      'indicator.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'},
                   {'concept_id': 'CPL_022_001_C04',
                    'concept_title': 'Recouper avant d’agir',
                    'level': 3,
                    'question': 'Sur ce schéma, l’afficheur X reçoit Pt1 et Ps1, Y reçoit Pt1 et Ps2, Z reçoit '
                                'Pt2 et Ps2. La prise Ps2 se bouche, et elle seule. En montée, quels afficheurs '
                                'ont la même erreur ?',
                    'question_en': 'On this diagram, display X receives Pt1 and Ps1, Y receives Pt1 and Ps2, Z '
                                   'receives Pt2 and Ps2. Port Ps2 blocks, and only that one. In the climb, '
                                   'which displays have the same error?',
                    'options': ['Les afficheurs X et Z',
                                'Les trois afficheurs',
                                'Les afficheurs Y et Z',
                                'Les afficheurs X et Y'],
                    'options_en': ['Displays X and Z',
                                   'All three displays',
                                   'Displays Y and Z',
                                   'Displays X and Y'],
                    'correct_answer': 'Les afficheurs Y et Z',
                    'explanation': 'Ps2 alimente Y et Z : ils reçoivent la même pression piégée et ont donc la '
                                   'même erreur, même si leurs pitots sont différents. X reçoit Ps1, qui '
                                   'fonctionne. X et Y n’ont en commun que Pt1, qui n’est pas en panne.',
                    'explanation_en': 'Ps2 feeds Y and Z: they receive the same trapped pressure and therefore '
                                      'have the same error, even though their pitots differ. X receives Ps1, '
                                      'which is working. X and Y only share Pt1, which has not failed.',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/cpl-022-001-network.svg',
                    'explanation_illustration': '/illustrations/cpl-022-001-network.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:022'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 022'}]}
    save(data)
