"""CPL 040: transferable TEM decisions and competing interventions."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'CPL_040_001',
                  'program': 'CPL',
                  'subject': 'human_performance',
                  'chapter_title': 'Menaces, erreurs et décisions',
                  'chapter_title_en': 'Threats, errors and decisions',
                  'reference_checked_on': '2026-09-26',
                  'learning_objective': 'Distinguer menace, erreur et état indésirable, choisir la bonne '
                                        'contre-mesure au bon moment et décider malgré les biais, la fatigue et '
                                        'la charge de travail.',
                  'learning_objective_en': 'Tell threat, error and undesired aircraft state apart, choose the '
                                           'right countermeasure at the right time and make decisions despite '
                                           'bias, fatigue and workload.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Trajectoire, configuration et critères de stabilisation du briefing / '
                                    'Flight path, configuration and briefed stabilisation criteria',
                                    'Rôle du briefing, des checklists et de la surveillance / Role of briefing, '
                                    'checklists and monitoring'],
                  'exam_subject': '040',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040',
                  'official_subject_format': {'questions': 35,
                                              'minutes': 60,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA Risk Management Handbook',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'},
                              {'title': 'FAA AIM 8-1-1 — fatigue et stress : mécanismes, sans import de règles '
                                        'américaines',
                               'url': 'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'CPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['CPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/cpl-040-001.svg',
                                   'title': 'Trois occasions de casser la chaîne',
                                   'title_en': 'Three chances to break the chain',
                                   'subtitle': 'Une menace n’est pas une erreur, et une erreur n’est pas encore '
                                               'un danger.',
                                   'subtitle_en': 'A threat is not an error, and an error is not yet a danger.',
                                   'alt': 'Chaîne menace, erreur, état indésirable ; sous chaque maillon, la '
                                          'barrière qui l’arrête : anticiper, détecter, récupérer.',
                                   'alt_en': 'Chain of threat, error and undesired state; below each link, the '
                                             'defence that stops it: anticipate, detect, recover.'}},
     'concepts': [{'concept_id': 'CPL_040_001_C01',
                   'title': 'Distinguer menace et erreur',
                   'title_en': 'Distinguish threat from error',
                   'content': '![CPL_040_001](/illustrations/cpl-040-001.svg)\n'
                              '\n'
                              'Une menace est une circonstance extérieure à l’action de l’équipage qui augmente '
                              'la complexité : météo dégradée, terrain mal connu ou clairance tardive. Une '
                              'erreur est une action ou omission de l’équipage qui s’écarte de l’intention ou du '
                              'résultat attendu : mauvais calage, oubli ou confusion de piste. Un état '
                              'indésirable de l’avion peut en résulter, par exemple une approche non stabilisée. '
                              'Le TEM (gestion des menaces et des erreurs) consiste à anticiper les menaces, à '
                              'détecter et corriger les erreurs, puis à retrouver de la marge si l’avion est '
                              'déjà dans un état indésirable. Les moyens employés s’appellent des '
                              'contre-mesures, ou barrières : briefing, checklist, surveillance mutuelle, remise '
                              'de gaz.\n'
                              '\n'
                              '### D’où vient le fait ?\n'
                              'Pour classer un fait, demandez-vous d’où il vient. Il s’impose à l’équipage '
                              '(météo, piste, contrôle, panne) : c’est une menace. L’équipage l’a fait ou oublié '
                              ': c’est une erreur. Il décrit l’avion après une menace ou une erreur mal gérée '
                              '(vitesse, trajectoire, configuration) : c’est un état indésirable. Deux pièges : '
                              'une panne touche l’avion, et un contrôleur peut se tromper, mais l’équipage n’en '
                              'est pas la cause ; ce sont donc des menaces. Une menace ne conduit pas toujours à '
                              'une erreur : une interruption bien gérée ne laisse aucune trace.\n'
                              '\n'
                              '**Exemple au sol :** votre devis de masse est fini quand on ajoute un passager. '
                              'Ce changement de dernière minute est la menace. Partir avec l’ancien devis serait '
                              'l’erreur. Décoller avec un centrage hors limites serait l’état indésirable. La '
                              'contre-mesure : reprendre la liste à jour, la comparer aux personnes et aux '
                              'bagages réellement à bord, et refaire le calcul. Vérifier l’addition de l’ancien '
                              'devis ne servirait à rien : elle est juste, mais les données ne le sont plus.\n'
                              '\n'
                              'Une chronologie aide à comprendre un enchaînement ; elle ne prouve pas une cause '
                              'unique. Séparez ce qui a été observé, ce que vous supposez et ce qui manque.',
                   'content_en': '![CPL_040_001](/illustrations/en/cpl-040-001.svg)\n'
                                 '\n'
                                 'A threat is a circumstance outside crew action that increases complexity: '
                                 'deteriorating weather, an unfamiliar aerodrome or a late clearance. An error '
                                 'is a crew action or omission that deviates from intention or the expected '
                                 'outcome: an incorrect setting, omission or runway confusion. An undesired '
                                 'aircraft state, such as an unstable approach, may result. TEM (threat and '
                                 'error management) means anticipating threats, detecting and correcting errors, '
                                 'then regaining margin if the aircraft is already in an undesired state. The '
                                 'means used are called countermeasures, or defences: briefing, checklist, '
                                 'cross-monitoring, go-around.\n'
                                 '\n'
                                 '### Where does the fact come from?\n'
                                 'To classify a fact, ask yourself where it comes from. It is imposed on the '
                                 'crew (weather, runway, ATC, a failure): it is a threat. The crew did it or '
                                 'forgot it: it is an error. It describes the aircraft after a poorly managed '
                                 'threat or error (speed, flight path, configuration): it is an undesired state. '
                                 'Two traps: a failure affects the aircraft, and a controller can make a '
                                 'mistake, but the crew did not cause either; both are therefore threats. A '
                                 'threat does not always lead to an error: an interruption that is well managed '
                                 'leaves no trace.\n'
                                 '\n'
                                 '**Example on the ground:** your mass and balance sheet is finished when a '
                                 'passenger is added. This last-minute change is the threat. Departing with the '
                                 'old sheet would be the error. Taking off with the CG out of limits would be '
                                 'the undesired state. The countermeasure: take the updated list, compare it '
                                 'with the people and baggage actually on board, and redo the calculation. '
                                 'Checking the addition on the old sheet would be useless: it is correct, but '
                                 'the data no longer are.\n'
                                 '\n'
                                 'A timeline helps to understand a sequence of events; it does not prove a '
                                 'single cause. Separate what was observed, what you assume and what is missing.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_040_001_C02',
                   'title': 'Installer des barrières',
                   'title_en': 'Build defences',
                   'content': 'Le briefing prévoit une réponse à chaque menace : vos limites, le terrain de '
                              'dégagement, qui fait quoi, et ce qui vous fera renoncer. Exemple : vous fixez le '
                              'point où l’approche doit être stabilisée (vitesse, trajectoire, configuration, '
                              'checklist terminée) ; si elle ne l’est pas, vous remettez les gaz sans en '
                              'rediscuter. La checklist vérifie que les actions sont faites : la réciter de '
                              'mémoire, sans regarder, laisse passer des erreurs. Et une vérification vaut '
                              'surtout si elle part d’une autre source : refaire le même calcul avec les mêmes '
                              'données fausses donne le même résultat faux.\n'
                              '\n'
                              '### Choisir une barrière qui agit au bon moment\n'
                              'Il y a un moment pour chaque barrière. Avant la menace, on se prépare. Quand un '
                              'écart apparaît, on le détecte et on le corrige. Quand l’avion est déjà dans un '
                              'état indésirable, on ne cherche plus l’erreur : on reprend de la marge. Une bonne '
                              'idée appliquée trop tard ne protège plus.\n'
                              '\n'
                              'Une checklist interrompue se reprend là où votre manuel le demande : au début, ou '
                              'au dernier item dont vous êtes certain. Dites cet item à voix haute, puis '
                              'regardez l’état réel des suivants (levier, voyant, affichage) : se souvenir '
                              'd’avoir lu un item ne prouve pas qu’il a été fait.\n'
                              '\n'
                              'Avant d’agir, demandez-vous ce que l’action règle et ce qu’elle laisse en '
                              'suspens. Demander du temps au contrôle aide à finir une checklist, mais ne '
                              'stabilise pas l’avion. Une remise de gaz vous rend de la marge ; il reste à '
                              'revoir la météo, le carburant et la suite du vol.',
                   'content_en': 'The briefing plans a response to each threat: your limits, the alternate '
                                 'aerodrome, who does what, and what will make you discontinue. Example: you set '
                                 'the point where the approach must be stabilised (speed, flight path, '
                                 'configuration, checklist complete); if it is not, you go around without '
                                 'further discussion. The checklist verifies that actions are done: reciting it '
                                 'from memory, without looking, lets errors through. And a check is worth most '
                                 'when it starts from another source: redoing the same calculation with the same '
                                 'wrong data gives the same wrong result.\n'
                                 '\n'
                                 '### Select a defence that acts at the right time\n'
                                 'There is a moment for each defence. Before the threat, you prepare. When a '
                                 'deviation appears, you detect it and correct it. When the aircraft is already '
                                 'in an undesired state, you no longer look for the error: you regain margin. A '
                                 'good idea applied too late no longer protects.\n'
                                 '\n'
                                 'An interrupted checklist is resumed where your manual requires: from the '
                                 'beginning, or from the last item you are certain of. Say this item aloud, then '
                                 'look at the actual state of the following ones (lever, light, display): '
                                 'remembering that you read an item does not prove that it was done.\n'
                                 '\n'
                                 'Before acting, ask yourself what the action settles and what it leaves open. '
                                 'Asking ATC for time helps you finish a checklist, but does not stabilise the '
                                 'aircraft. A go-around gives you margin again; you still have to review the '
                                 'weather, the fuel and the rest of the flight.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_040_001_C03',
                   'title': 'Reconnaître les biais',
                   'title_en': 'Recognise biases',
                   'content': 'Le biais de confirmation pousse à retenir les indices favorables à l’hypothèse '
                              'initiale et à minimiser les contradictions. Le biais de poursuite du plan conduit '
                              'à continuer malgré des conditions qui justifieraient une modification. Avoir déjà '
                              'beaucoup investi dans un vol ne rend pas la poursuite plus sûre. Deux parades : '
                              'fixer vos limites avant le vol, et chercher volontairement ce qui contredit votre '
                              'projet. Le pilote automatique se surveille aussi : vérifiez le mode actif et ce '
                              'que fait vraiment l’avion.\n'
                              '\n'
                              '### Mettre sa décision à l’épreuve\n'
                              'Tant que vous avez le temps, cherchez ce qui pourrait vous donner tort : le '
                              'bulletin le plus récent, la tendance, les terrains voisins. Deux bulletins '
                              'd’heures différentes ne se moyennent pas : fiez-vous au plus récent valable pour '
                              'votre lieu et votre heure. Mais une fois atteinte la limite fixée au briefing, on '
                              'agit ; chercher encore des informations ne fait que retarder la décision.\n'
                              '\n'
                              'Un vol qui finit bien ne prouve pas que la décision était bonne : la chance a pu '
                              'suffire. Juger une décision à son seul résultat s’appelle le **biais de '
                              'résultat**. Au débriefing, demandez-vous ce que vous saviez au moment de choisir, '
                              'et quelles autres solutions vous aviez. À l’inverse, un mauvais résultat ne '
                              'prouve pas que tout le raisonnement était faux.\n'
                              '\n'
                              'Avec un pilote automatique, distinguez quatre choses : le bouton pressé, le mode '
                              'armé (il attend une condition), le mode actif (c’est lui qui pilote) et ce que '
                              'fait l’avion. Après chaque sélection, lisez l’affichage des modes, puis vérifiez '
                              'l’effet. Presser encore le même bouton ne vérifie rien.',
                   'content_en': 'Confirmation bias favours evidence supporting the initial hypothesis and '
                                 'discounts contradictions. Plan continuation bias encourages continuing despite '
                                 'conditions that warrant a change. Having already invested a lot in a flight '
                                 'does not make continuing safer. Two remedies: set your limits before the '
                                 'flight, and deliberately look for what contradicts your plan. The autopilot '
                                 'must be monitored too: check the active mode and what the aircraft is really '
                                 'doing.\n'
                                 '\n'
                                 '### Put your decision to the test\n'
                                 'While you have time, look for what could prove you wrong: the most recent '
                                 'report, the trend, neighbouring aerodromes. Two reports from different times '
                                 'cannot be averaged: rely on the most recent one valid for your place and time. '
                                 'But once the limit set at the briefing is reached, act; looking for more '
                                 'information only delays the decision.\n'
                                 '\n'
                                 'A flight that ends well does not prove that the decision was good: luck may '
                                 'have been enough. Judging a decision by its result alone is called **outcome '
                                 'bias**. At the debriefing, ask yourself what you knew when you chose, and what '
                                 'other solutions you had. Conversely, a poor outcome does not prove that all '
                                 'the reasoning was wrong.\n'
                                 '\n'
                                 'With an autopilot, distinguish four things: the button pressed, the armed mode '
                                 '(waiting for a condition), the active mode (the one flying) and what the '
                                 'aircraft does. After each selection, read the mode display, then check the '
                                 'effect. Pressing the same button again checks nothing.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_040_001_C04',
                   'title': 'Gérer les ressources disponibles',
                   'title_en': 'Manage available resources',
                   'content': 'La fatigue peut altérer vigilance, mémoire de travail et jugement, même si le '
                              'pilote se sent motivé. La caféine ne remplace pas un repos approprié. Quand la '
                              'charge monte, gardez l’ordre : piloter, naviguer, communiquer. Reportez ce qui '
                              'peut attendre et demandez de l’aide ou du temps au contrôle. Une communication '
                              'assertive dit le problème et propose une action, clairement et sans agressivité. '
                              'Vérifiez votre aptitude avant le départ, et réévaluez les risques pendant le '
                              'vol.\n'
                              '\n'
                              '### Fatigue : décider avant de partir\n'
                              'Peu de sommeil, des erreurs répétées, du mal à se concentrer : arrêtez-vous et '
                              'réévaluez. Se sentir motivé, ou mieux après un café, ne prouve pas que l’on est '
                              'apte : la caféine masque la fatigue pendant un temps, seul le sommeil la répare. '
                              'Le pilote automatique réduit le travail, pas la somnolence.\n'
                              '\n'
                              'Avant le départ, vous pouvez reporter le vol, vous faire remplacer ou changer de '
                              'projet. Tant que vous doutez de votre aptitude, l’horaire n’est pas une raison de '
                              'partir. Si la fatigue apparaît en vol, allégez votre travail, prévenez l’autre '
                              'pilote ou le contrôle, et posez-vous plus tôt si nécessaire ; vous chercherez la '
                              'cause au sol.\n'
                              '\n'
                              'Pour intervenir, dites le fait, puis l’action : « On est 200 ft sous l’altitude '
                              'minimale, remonte. » Vérifiez que l’autre pilote a compris et réagit ; sinon, '
                              'répétez, puis prenez les commandes selon votre procédure. La hauteur à laquelle '
                              'une approche doit être stabilisée dépend de l’exploitant et de l’approche : c’est '
                              'votre manuel qui la fixe.',
                   'content_en': 'Fatigue can impair vigilance, working memory and judgement even when the pilot '
                                 'feels motivated. Caffeine does not replace appropriate rest. When workload '
                                 'rises, keep the order: aviate, navigate, communicate. Postpone what can wait '
                                 'and ask ATC for help or time. Assertive communication states the problem and '
                                 'proposes an action, clearly and without aggression. Check your fitness before '
                                 'departure, and reassess risks during the flight.\n'
                                 '\n'
                                 '### Fatigue: decide before you leave\n'
                                 'Little sleep, repeated errors, trouble concentrating: stop and reassess. '
                                 'Feeling motivated, or better after a coffee, does not prove that you are fit: '
                                 'caffeine masks fatigue for a while, only sleep repairs it. The autopilot '
                                 'reduces the work, not the drowsiness.\n'
                                 '\n'
                                 'Before departure, you can postpone the flight, have someone replace you or '
                                 'change the plan. As long as you doubt your fitness, the schedule is not a '
                                 'reason to leave. If fatigue appears in flight, reduce your workload, tell the '
                                 'other pilot or ATC, and land earlier if necessary; you will look for the cause '
                                 'on the ground.\n'
                                 '\n'
                                 'To intervene, state the fact, then the action: “We are 200 ft below the '
                                 'minimum altitude, climb.” Check that the other pilot has understood and '
                                 'reacts; if not, repeat, then take control according to your procedure. The '
                                 'height at which an approach must be stabilised depends on the operator and the '
                                 'approach: your manual sets it.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_040_001_C01',
                    'concept_title': 'Distinguer menace et erreur',
                    'level': 3,
                    'question': 'Avant le départ, vous apprenez que la piste d’arrivée est contaminée. Dans le '
                                'modèle TEM, de quoi s’agit-il ?',
                    'question_en': 'Before departure, you learn that the destination runway is contaminated. In '
                                   'the TEM model, what is this?',
                    'options': ['Une menace',
                                'Une erreur',
                                'Un état indésirable de l’avion',
                                'Une contre-mesure'],
                    'options_en': ['A threat', 'An error', 'An undesired aircraft state', 'A countermeasure'],
                    'correct_answer': 'Une menace',
                    'explanation': 'La contamination vient de l’extérieur et complique le vol : c’est une '
                                   'menace, à prendre en compte dès la préparation. Une erreur serait une action '
                                   'ou un oubli de l’équipage. Un état indésirable décrirait l’avion : vitesse, '
                                   'trajectoire, configuration. Une contre-mesure est ce que vous faites pour '
                                   'vous protéger, par exemple recalculer la distance d’atterrissage.',
                    'explanation_en': 'The contamination comes from outside and makes the flight more complex: '
                                      'it is a threat, to be considered from the planning stage. An error would '
                                      'be a crew action or omission. An undesired state would describe the '
                                      'aircraft: speed, flight path, configuration. A countermeasure is what you '
                                      'do to protect yourself, for example recalculating the landing distance.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C01',
                    'concept_title': 'Distinguer menace et erreur',
                    'level': 3,
                    'question': 'Chronologie d’une arrivée : quel fait est une erreur de l’équipage ?',
                    'question_en': 'Timeline of an arrival: which fact is a crew error?',
                    'options': ['Le changement de piste, à 16:18',
                                'La vitesse hors plage, à 16:21',
                                'L’appel du contrôle pendant la checklist, à 16:19',
                                'La reprise à l’item suivant, à 16:20'],
                    'options_en': ['The runway change, at 16:18',
                                   'The speed outside the band, at 16:21',
                                   'The ATC call during the checklist, at 16:19',
                                   'Resuming at the next item, at 16:20'],
                    'correct_answer': 'La reprise à l’item suivant, à 16:20',
                    'explanation': 'À 16:20, l’équipage passe à l’item suivant sans vérifier celui qui a été '
                                   'interrompu : c’est un oubli, donc une erreur. Le changement de piste et '
                                   'l’appel du contrôle viennent de l’extérieur : ce sont des menaces. La '
                                   'vitesse hors plage décrit l’avion : c’est un état indésirable. Rien ne '
                                   'prouve que l’oubli explique à lui seul cet état.',
                    'explanation_en': 'At 16:20, the crew moves to the next item without checking the one that '
                                      'was interrupted: this is an omission, hence an error. The runway change '
                                      'and the ATC call come from outside: they are threats. The speed outside '
                                      'the band describes the aircraft: it is an undesired state. Nothing proves '
                                      'that the omission alone explains this state.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C01',
                    'concept_title': 'Distinguer menace et erreur',
                    'level': 3,
                    'question': 'Chronologie d’une arrivée : quelle heure marque un état indésirable de l’avion '
                                '?',
                    'question_en': 'Timeline of an arrival: which time marks an undesired aircraft state?',
                    'options': ['16:20', '16:19', '16:21', '16:18'],
                    'options_en': ['16:20', '16:19', '16:21', '16:18'],
                    'correct_answer': '16:21',
                    'explanation': 'Un état indésirable décrit l’avion lui-même : position, vitesse, trajectoire '
                                   'ou configuration. À 16:21, l’avion passe le point briefé hors plage de '
                                   'vitesse et pas encore configuré. Le changement de piste (16:18) et l’appel '
                                   'du contrôle (16:19) sont des menaces ; la reprise à l’item suivant (16:20) '
                                   'est une erreur. On traite d’abord l’état de l’avion, sans attendre d’en '
                                   'connaître la cause.',
                    'explanation_en': 'An undesired state describes the aircraft itself: position, speed, flight '
                                      'path or configuration. At 16:21, the aircraft passes the briefed point '
                                      'outside the speed band and not yet configured. The runway change (16:18) '
                                      'and the ATC call (16:19) are threats; resuming at the next item (16:20) '
                                      'is an error. Deal with the aircraft state first, without waiting to know '
                                      'its cause.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'Le vent tourne, et la piste en service à destination va peut-être changer. '
                                'Comment éviter d’être débordé si le contrôle vous l’annonce au dernier moment ?',
                    'question_en': 'The wind is shifting, and the landing runway may change. How do you avoid '
                                   'being overloaded if ATC tells you at the last moment?',
                    'options': ['Briefer la piste prévue, avant la descente',
                                'Briefer les deux pistes, avant la descente',
                                'Briefer la nouvelle piste, dès l’annonce',
                                'Briefer les deux pistes, dès l’annonce'],
                    'options_en': ['Brief the planned runway, before the descent',
                                   'Brief both runways, before the descent',
                                   'Brief the new runway, once it is announced',
                                   'Brief both runways, once it is announced'],
                    'correct_answer': 'Briefer les deux pistes, avant la descente',
                    'explanation': 'Un changement tardif arrive quand la charge est déjà forte. Préparé en '
                                   'croisière (cartes, trajectoire, remise de gaz, point limite pour accepter le '
                                   'changement), il ne demande plus qu’une vérification. Briefer seulement la '
                                   'piste prévue ne prépare pas l’autre. Attendre l’annonce, pour une piste ou '
                                   'pour deux, reporte tout le travail au pire moment.',
                    'explanation_en': 'A late change comes when workload is already high. Prepared in cruise '
                                      '(charts, flight path, go-around, latest point for accepting the change), '
                                      'it only needs a check. Briefing just the planned runway does not prepare '
                                      'the other one. Waiting for the announcement, for one runway or for two, '
                                      'moves all the work to the worst moment.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'Votre collègue et vous avez réglé une fréquence relevée sur la même note. '
                                'Quelle vérification peut révéler une erreur dans cette note ?',
                    'question_en': 'You and your colleague have tuned a frequency taken from the same note. '
                                   'Which check can reveal an error in that note?',
                    'options': ['Comparer la fréquence à celle de la carte en vigueur',
                                'Comparer votre lecture de la note à celle du collègue',
                                'Comparer la note à la fréquence active de votre poste',
                                'Comparer les fréquences affichées sur les deux radios'],
                    'options_en': ['Compare the frequency with that on the current chart',
                                   'Compare your reading of the note with your colleague’s',
                                   'Compare the note with the active frequency on your set',
                                   'Compare the frequencies displayed on the two radio sets'],
                    'correct_answer': 'Comparer la fréquence à celle de la carte en vigueur',
                    'explanation': 'Si la note est fausse, la relire à deux redonne la même valeur fausse, et '
                                   'les deux radios affichent ce que disait la note : ces comparaisons montrent '
                                   'une erreur de lecture ou de réglage, pas une erreur dans la note. Il faut '
                                   'une source indépendante d’elle : la carte en vigueur, dont vous vérifiez '
                                   'aussi la date.',
                    'explanation_en': 'If the note is wrong, two people reading it get the same wrong value '
                                      'again, and both radios display what the note said: these comparisons show '
                                      'a reading or tuning error, not an error in the note. You need a source '
                                      'independent of it: the current chart, whose date you also check.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'Chronologie d’une arrivée : à 16:19, le contrôle interrompt votre checklist. '
                                'L’avion est stable, vous avez le temps et votre manuel laisse le choix du point '
                                'de reprise. Où reprenez-vous ?',
                    'question_en': 'Timeline of an arrival: at 16:19, ATC interrupts your checklist. The '
                                   'aircraft is stable, you have time and your manual leaves you to choose where '
                                   'to resume. Where do you resume?',
                    'options': ['À l’item qui suit celui que l’appel a interrompu',
                                'À l’item qui suit le dernier que vous pensez avoir lu',
                                'Au début de la checklist suivante, avant la finale',
                                'Au dernier item dont l’exécution est certaine'],
                    'options_en': ['At the item after the one interrupted by the call',
                                   'At the item after the last one you think you read',
                                   'At the start of the next checklist, before final',
                                   'At the last item that was certainly carried out'],
                    'correct_answer': 'Au dernier item dont l’exécution est certaine',
                    'explanation': 'L’item interrompu a pu être lu sans être fait. On repart du dernier item sûr '
                                   'et on regarde l’état réel : levier, voyant, affichage. Passer à l’item '
                                   'suivant, comme l’équipage à 16:20, laisse le doute. Se souvenir d’avoir lu '
                                   'un item ne prouve pas qu’il a été fait. Passer à la checklist suivante '
                                   'abandonne tous les items restants. Si votre manuel demande de reprendre au '
                                   'début, suivez-le.',
                    'explanation_en': 'The interrupted item may have been read without being done. Restart from '
                                      'the last certain item and look at the actual state: lever, light, '
                                      'display. Moving to the next item, as the crew did at 16:20, leaves the '
                                      'doubt. Remembering that you read an item does not prove that it was done. '
                                      'Moving to the next checklist abandons all the remaining items. If your '
                                      'manual requires starting again from the beginning, follow it.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'Chronologie d’une arrivée : à 16:21, vous passez le point où l’approche doit '
                                'être stabilisée. L’item oublié de la checklist reste à trouver. Dans quel ordre '
                                'agissez-vous ?',
                    'question_en': 'Timeline of an arrival: at 16:21 you pass the point where the approach must '
                                   'be stabilised. The missed checklist item still has to be found. In which '
                                   'order do you act?',
                    'options': ['Chercher l’item oublié, puis remettre les gaz',
                                'Corriger la vitesse, puis chercher l’item oublié',
                                'Remettre les gaz, puis chercher l’item oublié',
                                'Chercher l’item oublié, puis corriger la vitesse'],
                    'options_en': ['Find the missed item, then go around',
                                   'Correct the speed, then find the missed item',
                                   'Go around, then find the missed item',
                                   'Find the missed item, then correct the speed'],
                    'correct_answer': 'Remettre les gaz, puis chercher l’item oublié',
                    'explanation': 'La vitesse est hors plage et la configuration incomplète : l’avion est dans '
                                   'un état indésirable. À ce stade, on reprend d’abord de la marge par la '
                                   'remise de gaz prévue au briefing ; on cherche l’erreur ensuite. Chercher '
                                   'l’item d’abord, c’est continuer à descendre pendant ce temps. Corriger la '
                                   'vitesse sous le point prévu, c’est rediscuter près du sol une limite fixée '
                                   'au calme. Revoyez ensuite le carburant et la météo.',
                    'explanation_en': 'The speed is outside the band and the configuration incomplete: the '
                                      'aircraft is in an undesired state. At this stage, first regain margin '
                                      'with the go-around planned at the briefing; look for the error '
                                      'afterwards. Looking for the item first means continuing to descend in the '
                                      'meantime. Correcting the speed below the planned point means reopening, '
                                      'close to the ground, a limit that was set calmly. Then review fuel and '
                                      'weather.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Pressé d’arriver, un pilote garde le bulletin de 14 h, favorable, et juge « '
                                'trop pessimiste » celui de 17 h, défavorable. Quel mécanisme est en jeu ?',
                    'question_en': 'In a hurry to arrive, a pilot keeps the 14:00 report, which is favourable, '
                                   'and calls the 17:00 one, which is unfavourable, “too pessimistic”. Which '
                                   'mechanism is at work?',
                    'options': ['Une baisse de vigilance',
                                'Le biais de confirmation',
                                'Une surcharge de la mémoire de travail',
                                'La pensée de groupe'],
                    'options_en': ['Reduced vigilance',
                                   'Confirmation bias',
                                   'Working memory overload',
                                   'Groupthink'],
                    'correct_answer': 'Le biais de confirmation',
                    'explanation': 'Il garde ce qui va dans le sens de son projet et cherche une raison '
                                   'd’écarter le reste : c’est le biais de confirmation. Il n’est ni somnolent, '
                                   'ni noyé sous les informations, ni influencé par un groupe. Le remède : '
                                   'chercher d’abord ce qui contredit votre projet, et comparer le bulletin le '
                                   'plus récent aux limites que vous aviez fixées avant le vol.',
                    'explanation_en': 'The pilot keeps what supports the plan and looks for a reason to dismiss '
                                      'the rest: this is confirmation bias. There is no drowsiness, no flood of '
                                      'information and no group influence. The remedy: first look for what '
                                      'contradicts your plan, and compare the most recent report with the limits '
                                      'you had set before the flight.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Vous avez poursuivi une approche non stabilisée. Au débriefing, votre collègue '
                                'conclut : « On s’est posés sans dommage, donc continuer était la bonne '
                                'décision. » Quel biais montre cette phrase ?',
                    'question_en': 'You continued an unstabilised approach. At the debriefing, your colleague '
                                   'concludes: “We landed without damage, so continuing was the right decision.” '
                                   'Which bias does this sentence show?',
                    'options': ['Le biais de résultat',
                                'Le biais de confirmation',
                                'Le biais de poursuite du plan',
                                'Le biais d’ancrage'],
                    'options_en': ['Outcome bias',
                                   'Confirmation bias',
                                   'Plan continuation bias',
                                   'Anchoring bias'],
                    'correct_answer': 'Le biais de résultat',
                    'explanation': 'Juger une décision à sa fin heureuse, c’est le biais de résultat : la chance '
                                   'a pu suffire. On la juge avec ce que l’on savait alors : approche non '
                                   'stabilisée, remise de gaz possible. Le biais de poursuite du plan a pu jouer '
                                   'pendant l’approche, mais la phrase est dite après. Le biais de confirmation '
                                   'trie les indices favorables à une hypothèse ; l’ancrage garde trop de poids '
                                   'à la première information reçue.',
                    'explanation_en': 'Judging a decision by its happy ending is outcome bias: luck may have '
                                      'been enough. Judge it with what was known at the time: approach not '
                                      'stabilised, go-around possible. Plan continuation bias may have acted '
                                      'during the approach, but the sentence is spoken afterwards. Confirmation '
                                      'bias selects evidence that supports a hypothesis; anchoring gives too '
                                      'much weight to the first information received.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Chronologie d’une arrivée : le pilote automatique a-t-il contribué à la '
                                'situation de 16:21 ? Quelle information permettrait de le savoir ?',
                    'question_en': 'Timeline of an arrival: did the autopilot contribute to the situation at '
                                   '16:21? Which information would tell you?',
                    'options': ['Les modes actifs, au seul instant de 16:21',
                                'Les boutons pressés, de 16:18 à 16:21',
                                'Les boutons pressés, au seul instant de 16:21',
                                'Les modes actifs, de 16:18 à 16:21'],
                    'options_en': ['The active modes, at the single moment of 16:21',
                                   'The buttons pressed, from 16:18 to 16:21',
                                   'The buttons pressed, at the single moment of 16:21',
                                   'The active modes, from 16:18 to 16:21'],
                    'correct_answer': 'Les modes actifs, de 16:18 à 16:21',
                    'explanation': 'Il faut voir, minute par minute, quel mode pilotait pendant que l’écart se '
                                   'formait. Le mode de 16:21 seul montre l’état final, pas ce qui y a conduit. '
                                   'Un bouton pressé ne prouve pas que le mode s’est engagé. La chronologie '
                                   'précise que ces données n’ont pas été enregistrées en continu : ici, la '
                                   'question reste ouverte.',
                    'explanation_en': 'You need to see, minute by minute, which mode was flying while the '
                                      'deviation was building up. The mode at 16:21 alone shows the final state, '
                                      'not what led to it. A pressed button does not prove that the mode '
                                      'engaged. The timeline states that these data were not recorded '
                                      'continuously: here, the question remains open.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Vous avez sélectionné une descente au pilote automatique. L’affichage des modes '
                                'montre ALT HOLD (maintien d’altitude) actif et la descente armée. Que se '
                                'passe-t-il ?',
                    'question_en': 'You have selected a descent on the autopilot. The mode display shows ALT '
                                   'HOLD (altitude hold) active and the descent armed. What is happening?',
                    'options': ['La descente pilote ; ALT HOLD attend une condition',
                                'La descente pilote ; ALT HOLD est annulé',
                                'ALT HOLD pilote ; la descente attend une condition',
                                'ALT HOLD pilote ; la descente est annulée'],
                    'options_en': ['The descent is flying; ALT HOLD waits for a condition',
                                   'The descent is flying; ALT HOLD is cancelled',
                                   'ALT HOLD is flying; the descent waits for a condition',
                                   'ALT HOLD is flying; the descent is cancelled'],
                    'correct_answer': 'ALT HOLD pilote ; la descente attend une condition',
                    'explanation': 'Le mode actif est celui qui pilote : ALT HOLD garde le palier. Un mode armé '
                                   'attend une condition, par exemple un point de descente ou une altitude '
                                   'sélectionnée plus basse : il n’est ni engagé, ni annulé. Croire que la '
                                   'descente pilote parce qu’on l’a sélectionnée confond le bouton pressé et le '
                                   'mode actif. Vérifiez la condition attendue, puis l’effet ; sinon, pilotez à '
                                   'la main.',
                    'explanation_en': 'The active mode is the one flying: ALT HOLD keeps the aircraft level. An '
                                      'armed mode waits for a condition, for example a descent point or a lower '
                                      'selected altitude: it is neither engaged nor cancelled. Believing that '
                                      'the descent is flying because it was selected confuses the button pressed '
                                      'with the active mode. Check the condition it is waiting for, then the '
                                      'effect; otherwise, fly manually.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Vous avez dormi quatre heures et vous prenez un café avant le vol. Que '
                                'pouvez-vous en attendre ?',
                    'question_en': 'You slept four hours and you drink a coffee before the flight. What can you '
                                   'expect from it?',
                    'options': ['Fatigue masquée pour la journée ; manque de sommeil réduit',
                                'Fatigue masquée un temps ; manque de sommeil inchangé',
                                'Fatigue masquée un temps ; manque de sommeil réduit',
                                'Fatigue masquée pour la journée ; manque de sommeil inchangé'],
                    'options_en': ['Fatigue masked for the day; lack of sleep reduced',
                                   'Fatigue masked for a while; lack of sleep unchanged',
                                   'Fatigue masked for a while; lack of sleep reduced',
                                   'Fatigue masked for the day; lack of sleep unchanged'],
                    'correct_answer': 'Fatigue masquée un temps ; manque de sommeil inchangé',
                    'explanation': 'La caféine masque la fatigue pendant quelques heures au plus, puis celle-ci '
                                   'revient ; elle ne tient pas toute la journée. Elle ne réduit pas non plus le '
                                   'manque de sommeil : seul le sommeil le répare. Avant le départ, la mesure '
                                   'qui traite la cause est de reporter le vol ou de vous faire remplacer.',
                    'explanation_en': 'Caffeine masks fatigue for a few hours at most, then it returns; the '
                                      'effect does not last all day. Nor does it reduce the lack of sleep: only '
                                      'sleep repairs that. Before departure, the measure that deals with the '
                                      'cause is to postpone the flight or have someone replace you.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Vous avez peu dormi. Après un café, vous vous sentez mieux, mais vous sautez '
                                'encore des items de la checklist, au sol. Que concluez-vous de ces deux '
                                'constats ?',
                    'question_en': 'You have slept little. After a coffee you feel better, but you still skip '
                                   'checklist items on the ground. What do you conclude from these two facts?',
                    'options': ['Sensation trompeuse ; vigilance toujours réduite',
                                'Sensation fiable ; vigilance toujours réduite',
                                'Sensation trompeuse ; vigilance revenue',
                                'Sensation fiable ; vigilance revenue'],
                    'options_en': ['Feeling misleading; vigilance still reduced',
                                   'Feeling reliable; vigilance still reduced',
                                   'Feeling misleading; vigilance restored',
                                   'Feeling reliable; vigilance restored'],
                    'correct_answer': 'Sensation trompeuse ; vigilance toujours réduite',
                    'explanation': 'Fatigué, on juge mal son propre état : la caféine améliore la sensation sans '
                                   'rendre le sommeil perdu. Les items sautés, eux, se constatent : la vigilance '
                                   'reste réduite, et le vol se reporte. Tenir la sensation pour fiable, c’est '
                                   'croire l’indice le plus facile à fausser ; croire la vigilance revenue, '
                                   'c’est ignorer les erreurs observées.',
                    'explanation_en': 'When tired, you judge your own state poorly: caffeine improves the '
                                      'feeling without giving back the lost sleep. The skipped items, however, '
                                      'are facts: vigilance is still reduced, and the flight is postponed. '
                                      'Treating the feeling as reliable means trusting the clue that is easiest '
                                      'to distort; believing that vigilance is restored means ignoring the '
                                      'errors observed.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Seul à bord en croisière, vous n’avez pas compris un message du contrôle, et '
                                'votre exploitant vous appelle sur l’autre radio. Dans quel ordre agissez-vous ?',
                    'question_en': 'Alone on board in cruise, you did not understand an ATC message, and your '
                                   'operator is calling you on the other radio. In which order do you act?',
                    'options': ['Répondre à l’exploitant, piloter, puis rappeler le contrôle',
                                'Rappeler le contrôle, piloter, puis répondre à l’exploitant',
                                'Piloter, répondre à l’exploitant, puis rappeler le contrôle',
                                'Piloter, rappeler le contrôle, puis répondre à l’exploitant'],
                    'options_en': ['Answer the operator, fly the aircraft, then call ATC',
                                   'Call ATC, fly the aircraft, then answer the operator',
                                   'Fly the aircraft, answer the operator, then call ATC',
                                   'Fly the aircraft, call ATC, then answer the operator'],
                    'correct_answer': 'Piloter, rappeler le contrôle, puis répondre à l’exploitant',
                    'explanation': 'D’abord l’avion : altitude, cap, vitesse. Ensuite le contrôle, car le '
                                   'message mal compris est peut-être une clairance : demandez de répéter. '
                                   'L’exploitant peut attendre. Mener deux conversations à la fois, seul à bord, '
                                   'laisse l’avion sans surveillance.',
                    'explanation_en': 'The aircraft first: altitude, heading, speed. Then ATC, because the '
                                      'message you did not understand may be a clearance: ask them to say again. '
                                      'The operator can wait. Holding two conversations at once, alone on board, '
                                      'leaves the aircraft unmonitored.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Chronologie d’une arrivée : à 16:21, votre collègue pilote et continue sans '
                                'réagir. Que lui dites-vous ?',
                    'question_en': 'Timeline of an arrival: at 16:21, your colleague is flying and continues '
                                   'without reacting. What do you say?',
                    'options': ['« Il faudrait peut-être remettre les gaz ? »',
                                '« Vitesse hors plage, qu’en penses-tu ? »',
                                '« Vitesse hors plage, remise de gaz. »',
                                '« Attention, cette approche ne va pas. »'],
                    'options_en': ['“Perhaps we should go around?”',
                                   '“Speed outside the band, what do you think?”',
                                   '“Speed outside the band, go around.”',
                                   '“Careful, this approach is not right.”'],
                    'correct_answer': '« Vitesse hors plage, remise de gaz. »',
                    'explanation': 'Une annonce assertive dit le fait, puis demande l’action prévue : « Vitesse '
                                   'hors plage, remise de gaz. » « Il faudrait peut-être… » suggère l’action '
                                   'sans dire pourquoi. « Qu’en penses-tu ? » donne le fait, mais laisse la '
                                   'décision en suspens près du sol. « Cette approche ne va pas » ne donne ni '
                                   'fait précis, ni action. Vérifiez que votre collègue réagit : sinon, répétez, '
                                   'puis prenez les commandes selon votre procédure.',
                    'explanation_en': 'An assertive call states the fact, then asks for the planned action: '
                                      '“Speed outside the band, go around.” “Perhaps we should…” suggests the '
                                      'action without saying why. “What do you think?” gives the fact but leaves '
                                      'the decision open close to the ground. “This approach is not right” gives '
                                      'neither a precise fact nor an action. Check that your colleague reacts: '
                                      'if not, repeat, then take control according to your procedure.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'}]}
    save(data)
    path = ROOT / 'content/fr/cpl/human_performance/CPL_040_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for index in (1, 2, 5, 6, 9, 14):
        for field in ('question', 'question_en'):
            lang = 'en/' if field.endswith('_en') else ''
            result['questions'][index][field] += f'\n\n![CPL_040_001](/illustrations/{lang}cpl-040-001-timeline.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
