"""IR 040: retained physiology with contextual reasoning exercises."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'IR_040_001',
                  'program': 'IR',
                  'subject': 'human_performance',
                  'chapter_title': 'Perception, désorientation et capacités en IMC',
                  'chapter_title_en': 'Perception, disorientation and capability in IMC',
                  'reference_checked_on': '2026-09-27',
                  'learning_objective': 'L’élève sait relier une illusion à sa cause, distinguer un symptôme '
                                        'd’un diagnostic et garder la surveillance des instruments quand une '
                                        'tâche l’interrompt en IMC.',
                  'learning_objective_en': 'The learner can link an illusion to its cause, tell a symptom from a '
                                           'diagnosis and keep monitoring the instruments when a task interrupts '
                                           'them in IMC.',
                  'estimated_duration_minutes': 45,
                  'difficulty': 'advanced',
                  'prerequisites': ['Assiette, inclinaison et trajectoire / Pitch, bank and flight path',
                                    'Circuit de surveillance et sources instrumentales / Instrument scan and '
                                    'sensor sources'],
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
                              {'title': 'FAA AIM — medical facts for pilots',
                               'url': 'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'IR(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['IR', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/ir-040-001.svg',
                                   'title': 'Accélérer donne l’impression de cabrer',
                                   'title_en': 'Speeding up feels like pitching up',
                                   'subtitle': 'L’illusion somatogravique : seul l’horizon artificiel montre '
                                               'la vraie assiette.',
                                   'subtitle_en': 'The somatogravic illusion: only the attitude indicator '
                                                  'shows the true attitude.',
                                   'alt': 'À gauche, un avion en palier accélère : la résultante de la '
                                          'pesanteur et de l’inertie penche vers l’arrière. À droite, le '
                                          'pilote la prend pour la verticale et se croit cabré de 14° ; '
                                          'l’horizon artificiel reste à plat.',
                                   'alt_en': 'Left, a level aeroplane accelerates: the resultant of gravity '
                                             'and inertia tilts backwards. Right, the pilot takes it for the '
                                             'vertical and feels 14° nose up; the attitude indicator stays '
                                             'level.'}},
     'concepts': [{'concept_id': 'IR_040_001_C01',
                   'title': 'Recouper les références',
                   'title_en': 'Cross-check references',
                   'content': '![IR_040_001](/illustrations/ir-040-001.svg)\n'
                              '\n'
                              'Sans horizon extérieur fiable, les sensations corporelles ne suffisent pas à '
                              'connaître l’attitude. Les canaux semi-circulaires répondent aux accélérations '
                              'angulaires ; une rotation prolongée peut ne plus être ressentie. Les organes '
                              'otolithiques répondent à l’accélération résultante, sans distinguer parfaitement '
                              'gravité et accélération linéaire. Maintenir un circuit de surveillance des '
                              'instruments fiables, recouper leurs indications et appliquer la procédure de '
                              'panne si elles divergent.\n'
                              '\n'
                              '### Observation, mécanisme, limite\n'
                              '« Je ressens une rotation » n’est pas « l’avion tourne » : la première phrase '
                              'décrit une sensation, la seconde demande un instrument fiable. Les canaux '
                              'renseignent sur un changement de rotation, pas sur une inclinaison absolue. Les '
                              'otolithes ne séparent pas à eux seuls gravité et accélération linéaire ; une '
                              'interprétation erronée peut donc sembler convaincante.\n'
                              '\n'
                              'Deux écrans peuvent recevoir le même capteur. Leur accord est alors deux '
                              'affichages d’une même mesure, pas deux confirmations indépendantes. Avant de '
                              'départager une divergence, identifier capteurs, alimentations, drapeaux et '
                              'indications disponibles selon l’installation. Ni une majorité d’écrans ni une '
                              'sensation rassurante ne suffit à désigner l’instrument juste.',
                   'content_en': '![IR_040_001](/illustrations/en/ir-040-001.svg)\n'
                                 '\n'
                                 'Without a reliable external horizon, bodily sensations cannot reliably '
                                 'establish attitude. Semicircular canals respond to angular acceleration; '
                                 'prolonged rotation may cease to be sensed. Otolith organs respond to resultant '
                                 'acceleration without perfectly distinguishing gravity from linear '
                                 'acceleration. Maintain a scan of reliable instruments, cross-check indications '
                                 'and follow failure procedures if they disagree.\n'
                                 '\n'
                                 '### Observation, mechanism, limit\n'
                                 '“I feel rotation” is not “the aircraft is turning”: the first describes a '
                                 'sensation, the second needs a reliable instrument. The canals signal changing '
                                 'rotation, not absolute bank. Otoliths cannot by themselves separate gravity '
                                 'from linear acceleration, so a mistaken interpretation can feel convincing.\n'
                                 '\n'
                                 'Two screens may receive the same sensor. Their agreement then represents two '
                                 'displays of one measurement, not two independent confirmations. Before '
                                 'resolving disagreement, identify sensors, power supplies, flags and available '
                                 'indications for the installation. Neither a screen majority nor a reassuring '
                                 'sensation identifies the correct instrument.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['IR']},
                  {'concept_id': 'IR_040_001_C02',
                   'title': 'Reconnaître les illusions',
                   'title_en': 'Recognise illusions',
                   'content': 'Une accélération longitudinale peut être perçue comme une augmentation de '
                              'l’assiette : c’est l’illusion somatogravique. Pousser pour corriger cette '
                              'sensation sans vérifier les instruments peut abaisser dangereusement la '
                              'trajectoire. Après un virage prolongé, la remise à plat peut donner une '
                              'impression de virage opposé : à l’examen, cette illusion porte le nom anglais « '
                              'the leans ». Un mouvement brusque de tête pendant une rotation peut déclencher '
                              'une illusion de Coriolis. Ces mécanismes justifient l’entraînement instrumental '
                              'et des mouvements de tête mesurés.\n'
                              '\n'
                              '### Comparer des déclencheurs\n'
                              'Exemple : les ailes sont revenues à l’horizontale, mais le pilote se sent tourner '
                              'de l’autre côté et remet de l’inclinaison. Il recrée ainsi le virage qu’il '
                              'voulait arrêter. Avant d’agir sur les commandes, demandez-vous ce que l’avion '
                              'vient de faire, et gardez les yeux sur les instruments.\n'
                              '\n'
                              'L’autocinésie correspond à l’impression de mouvement d’un point lumineux fixe '
                              'observé isolément ; une largeur de piste inhabituelle peut fausser l’appréciation '
                              'de hauteur. Ces illusions visuelles n’ont pas le même déclencheur qu’un mouvement '
                              'de tête en rotation. La description d’un déclencheur rend un mécanisme plausible '
                              '; elle ne démontre pas l’absence simultanée de panne.',
                   'content_en': 'Longitudinal acceleration can be perceived as increasing pitch: the '
                                 'somatogravic illusion. Pushing to correct that sensation without checking '
                                 'instruments can dangerously lower the flight path. After a prolonged turn, '
                                 'levelling the wings may feel like turning in the opposite direction: in the '
                                 'exam this illusion is called “the leans”. An abrupt head movement during '
                                 'rotation may trigger a Coriolis illusion. These mechanisms support instrument '
                                 'training and restrained head movements.\n'
                                 '\n'
                                 '### Compare triggers\n'
                                 'Example: the wings are level again, but the pilot feels a turn the other way '
                                 'and reapplies bank. This recreates the very turn they wanted to stop. Before '
                                 'touching the controls, ask yourself what the aircraft has just done, and keep '
                                 'your eyes on the instruments.\n'
                                 '\n'
                                 'Autokinesis is the apparent movement of an isolated stationary light; '
                                 'unfamiliar runway width may distort perceived height. These visual illusions '
                                 'do not have the same trigger as head movement during rotation. A described '
                                 'trigger makes a mechanism plausible; it does not demonstrate absence of a '
                                 'simultaneous failure.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['IR']},
                  {'concept_id': 'IR_040_001_C03',
                   'title': 'Distinguer les mécanismes respiratoires',
                   'title_en': 'Distinguish respiratory mechanisms',
                   'content': 'L’hypoxie est un manque d’oxygène utilisable par les tissus ; elle peut altérer '
                              'le jugement avant que le pilote identifie le problème. En altitude, la baisse de '
                              'pression réduit la pression partielle d’oxygène sans diminuer fortement sa '
                              'proportion dans l’air. L’hyperventilation élimine trop de CO₂ ; certains '
                              'symptômes ressemblent à ceux de l’hypoxie. Ne pas conclure au stress seul : '
                              'assurer le pilotage, appliquer les procédures d’oxygène et de descente '
                              'pertinentes. Le CO, incolore et inodore, gêne le transport d’oxygène ; sa '
                              'présence peut provenir d’une fuite d’échappement.\n'
                              '\n'
                              '### Des symptômes ne sont pas un diagnostic\n'
                              'Manque d’oxygène disponible, perte excessive de CO₂ et perturbation du transport '
                              'd’oxygène sont des mécanismes différents. Leurs symptômes se ressemblent : ne '
                              'concluez jamais au stress par élimination. Ne rien sentir ne prouve pas qu’il n’y '
                              'a pas de CO. Dans le doute, gardez le contrôle de l’avion et traitez d’abord '
                              'l’hypoxie : oxygène si disponible, descente, sans attendre de connaître la cause '
                              'exacte.',
                   'content_en': 'Hypoxia is insufficient oxygen available to tissues; it can impair judgement '
                                 'before the pilot recognises the problem. At altitude, reduced pressure lowers '
                                 'oxygen partial pressure without greatly changing its proportion in air. '
                                 'Hyperventilation removes too much CO₂; some symptoms resemble hypoxia. Do not '
                                 'assume stress alone: maintain aircraft control and apply relevant oxygen and '
                                 'descent procedures. Colourless, odourless CO impairs oxygen transport and may '
                                 'enter through an exhaust leak.\n'
                                 '\n'
                                 '### Symptoms are not a diagnosis\n'
                                 'Insufficient available oxygen, excessive CO₂ loss and impaired oxygen '
                                 'transport are different mechanisms. Their symptoms are similar: never settle '
                                 'on stress by elimination. Smelling nothing does not prove there is no CO. If '
                                 'in doubt, keep control of the aircraft and deal first with hypoxia: oxygen if '
                                 'available, descent, without waiting to know the exact cause.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['IR']},
                  {'concept_id': 'IR_040_001_C04',
                   'title': 'Préserver l’attention',
                   'title_en': 'Preserve attention',
                   'content': 'La fixation sur une indication fait négliger d’autres paramètres ; un balayage '
                              'structuré limite ce risque. Une alarme doit être analysée avec la trajectoire et '
                              'des indications recoupées, sans ignorer ses procédures. Fatigue et charge de '
                              'travail réduisent les ressources disponibles. Préparer les changements avant les '
                              'phases chargées, différer ce qui peut attendre et demander de l’aide ou du temps. '
                              'En cas de symptômes compatibles avec une contamination, appliquer la procédure de '
                              'l’avion et atterrir dès que possible en sécurité ; ne pas attendre une preuve '
                              'olfactive.\n'
                              '\n'
                              '### Hiérarchiser et vérifier le résultat\n'
                              'Une tâche peut être utile sans être urgente. Exemple : en croisière, une saisie '
                              'sans urgence vous interrompt au milieu d’une check-list, et vous ne savez plus où '
                              'vous en étiez. Remettez la saisie à plus tard, reprenez la liste au point prévu '
                              'et vérifiez chaque état réel : se souvenir d’avoir voulu faire une action ne '
                              'prouve pas qu’elle est faite.\n'
                              '\n'
                              'Une sélection de mode n’est pas sa confirmation. Vérifier mode actif et '
                              'trajectoire obtenue, puis revenir aux autres paramètres. Si les tâches dépassent '
                              'les ressources disponibles, simplifier, différer ce qui peut l’être et demander '
                              'de l’aide ou du temps. Un pilote automatique fonctionnel peut aider selon ses '
                              'limites, mais ne remplace ni surveillance ni recoupement.\n'
                              '\n'
                              'Pour analyser un incident, repérez la tâche qui a pris toute l’attention et '
                              'l’instrument qui n’était plus surveillé. Deux faits qui se suivent ne sont pas '
                              'forcément cause et effet : dites ce qui est établi, ce qui aurait évité l’écart '
                              'et ce qu’il reste à vérifier.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 040 comporte 35 questions en 60 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Fixation on one indication neglects other parameters; a structured scan limits '
                                 'this risk. Analyse a warning with flight-path information and cross-checked '
                                 'indications, while following its procedures. Fatigue and workload reduce '
                                 'available resources. Prepare changes before busy phases, defer non-essential '
                                 'work and request help or time. For symptoms compatible with contamination, '
                                 'follow aircraft procedures and land as soon as safely possible; do not wait '
                                 'for an odour as proof.\n'
                                 '\n'
                                 '### Prioritise and verify the result\n'
                                 'A task can be useful without being urgent. Example: in cruise, a non-urgent '
                                 'entry interrupts you in the middle of a checklist, and you no longer know '
                                 'where you were. Postpone the entry, resume the list at the prescribed point '
                                 'and check each actual state: remembering that you meant to do something does '
                                 'not prove it is done.\n'
                                 '\n'
                                 'Selecting a mode does not confirm it. Check the active mode and resulting '
                                 'flight path, then return to other parameters. When tasks exceed available '
                                 'resources, simplify, defer what can wait and request help or time. A '
                                 'functioning autopilot can help within its limitations but does not replace '
                                 'monitoring or cross-checking.\n'
                                 '\n'
                                 'To analyse an incident, find the task that took all the attention and the '
                                 'instrument that was no longer monitored. Two facts that follow each other are '
                                 'not necessarily cause and effect: say what is established, what would have '
                                 'prevented the deviation and what remains to be checked.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 040 has 35 questions in 60 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_040_001_C01',
                    'concept_title': 'Recouper les références',
                    'level': 3,
                    'question': 'En IMC, vous avez l’impression de voler à plat, mais l’horizon artificiel, '
                                'confirmé par les autres instruments, montre une inclinaison. Que faites-vous de '
                                'cette impression ?',
                    'question_en': 'In IMC you feel that you are flying wings level, but the attitude indicator, '
                                   'confirmed by the other instruments, shows a bank. What do you do with this '
                                   'feeling?',
                    'options': ['En faire la moyenne avec l’indication de l’instrument',
                                'S’en servir pour confirmer le cap, si elle reste stable',
                                'La croire une fois l’oreille interne adaptée au mouvement',
                                'Ne pas s’y fier et piloter aux instruments'],
                    'options_en': ['Average it with the instrument indication',
                                   'Use it to confirm the heading, if it stays stable',
                                   'Trust it once the inner ear has adapted to the motion',
                                   'Disregard it and fly by the instruments'],
                    'correct_answer': 'Ne pas s’y fier et piloter aux instruments',
                    'explanation': 'Sans horizon visible, l’oreille interne ne mesure pas l’inclinaison : elle '
                                   's’habitue à un virage et finit par ne plus rien signaler. Une impression '
                                   'stable ne renseigne donc ni sur le cap ni sur l’assiette, et la mélanger à '
                                   'une bonne indication ne fait que la fausser. Quand les instruments se '
                                   'confirment entre eux, ce sont eux qu’on suit.',
                    'explanation_en': 'Without a visible horizon, the inner ear does not measure bank: it gets '
                                      'used to a turn and eventually signals nothing. A stable feeling therefore '
                                      'says nothing about heading or attitude, and mixing it with a good '
                                      'indication only corrupts it. When the instruments confirm one another, '
                                      'follow them.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C01',
                    'concept_title': 'Recouper les références',
                    'level': 3,
                    'question': 'Les canaux semi-circulaires répondent principalement aux…',
                    'question_en': 'Semicircular canals primarily respond to…',
                    'options': ['Vitesses angulaires maintenues',
                                'Accélérations angulaires',
                                'Accélérations linéaires',
                                'Inclinaisons par rapport à la verticale'],
                    'options_en': ['Sustained angular velocities',
                                   'Angular accelerations',
                                   'Linear accelerations',
                                   'Tilt relative to the vertical'],
                    'correct_answer': 'Accélérations angulaires',
                    'explanation': 'Les canaux répondent aux accélérations angulaires. Les accélérations '
                                   'linéaires et la résultante gravitaire concernent les otolithes ; '
                                   'l’inclinaison n’est pas mesurée absolument par les canaux ; en rotation '
                                   'maintenue, l’adaptation réduit la sensation. Distinguer variation de '
                                   'rotation et rotation constante.',
                    'explanation_en': 'The canals respond to angular acceleration. Linear acceleration and the '
                                      'gravity resultant concern otoliths; canals do not measure absolute tilt; '
                                      'adaptation reduces sensation during sustained rotation. Distinguish '
                                      'changing rotation from constant rotation.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C01',
                    'concept_title': 'Recouper les références',
                    'level': 3,
                    'question': 'Pourquoi une accélération longitudinale peut-elle être prise pour un changement '
                                'd’assiette ?',
                    'question_en': 'Why can longitudinal acceleration be mistaken for a pitch change?',
                    'options': ['Les otolithes répondent à la résultante gravité-accélération',
                                'Les canaux confondent vitesse sol et vitesse de rotation',
                                'Les otolithes séparent gravité et accélération longitudinale',
                                'La rétine mesure directement l’accélération longitudinale'],
                    'options_en': ['Otoliths respond to combined gravity and acceleration',
                                   'The canals confuse groundspeed and rotation rate',
                                   'Otoliths separate gravity from longitudinal acceleration',
                                   'The retina directly measures longitudinal acceleration'],
                    'correct_answer': 'Les otolithes répondent à la résultante gravité-accélération',
                    'explanation': 'La résultante peut être interprétée comme une inclinaison du corps. Séparer '
                                   'gravité et accélération décrit précisément ce que les otolithes seuls ne '
                                   'peuvent pas faire. Les canaux renseignent sur l’accélération angulaire, pas '
                                   'la GS ; la rétine reçoit une scène visuelle, pas une mesure directe de '
                                   'l’accélération.',
                    'explanation_en': 'The resultant may be interpreted as body tilt. Separating gravity from '
                                      'acceleration is exactly what otoliths alone cannot do. Canals signal '
                                      'angular acceleration, not GS; the retina receives a visual scene, not a '
                                      'direct acceleration measurement.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C02',
                    'concept_title': 'Reconnaître les illusions',
                    'level': 3,
                    'question': 'Au décollage de nuit sans horizon visible, quelle impression une forte '
                                'accélération vers l’avant peut-elle créer ?',
                    'question_en': 'During a night take-off without a visible horizon, what impression can '
                                   'strong forward acceleration create?',
                    'options': ['Une rotation en roulis',
                                'Une diminution du taux de virage',
                                'Une assiette plus cabrée',
                                'Une assiette plus piquée'],
                    'options_en': ['A rolling rotation',
                                   'A decrease in turn rate',
                                   'A more nose-up attitude',
                                   'A more nose-down attitude'],
                    'correct_answer': 'Une assiette plus cabrée',
                    'explanation': 'Une accélération vers l’avant peut être interprétée comme une inclinaison '
                                   'vers l’arrière, donc un cabré. Le piqué inverse le sens de cet effet ; '
                                   'roulis et variation de virage relèvent d’un autre axe ou type de mouvement. '
                                   'La sensation ne prouve pas un changement réel d’assiette.',
                    'explanation_en': 'Forward acceleration may be interpreted as backward tilt, hence pitch-up. '
                                      'Pitch-down reverses that effect; roll and changing turn rate refer to a '
                                      'different axis or motion. The sensation does not prove an actual pitch '
                                      'change.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C02',
                    'concept_title': 'Reconnaître les illusions',
                    'level': 3,
                    'question': 'En remise de gaz en IMC, l’avion accélère et vous ressentez un cabré excessif. '
                                'Les instruments concordent et montrent l’assiette prévue. Que risquez-vous si '
                                'vous poussez sur le manche à cause de cette sensation ?',
                    'question_en': 'During a go-around in IMC, the aircraft accelerates and you feel an '
                                   'excessive nose-up attitude. The instruments agree and show the intended '
                                   'attitude. What do you risk if you push on the control column because of this '
                                   'sensation?',
                    'options': ['De mettre l’avion en virage sans vous en rendre compte',
                                'De descendre vers le sol alors que l’assiette était correcte',
                                'De décrocher, parce que l’incidence augmente',
                                'Rien : l’assiette est correcte dès que la sensation cesse'],
                    'options_en': ['Entering a turn without noticing it',
                                   'Descending towards the ground although the attitude was correct',
                                   'Stalling, because the angle of attack increases',
                                   'Nothing: the attitude is correct as soon as the sensation stops'],
                    'correct_answer': 'De descendre vers le sol alors que l’assiette était correcte',
                    'explanation': 'C’est l’illusion somatogravique : l’accélération vers l’avant donne '
                                   'l’impression de cabrer. En poussant, vous abaissez le nez d’un avion qui '
                                   'était à la bonne assiette, près du sol et sans le voir ; en piqué, il '
                                   'accélère encore et l’illusion s’entretient. Pousser diminue l’incidence et '
                                   'ne met pas en virage ; la fin de la sensation ne prouve pas que l’assiette '
                                   'est bonne.',
                    'explanation_en': 'This is the somatogravic illusion: forward acceleration feels like '
                                      'pitching up. By pushing, you lower the nose of an aircraft that was at '
                                      'the right attitude, close to the ground and without seeing it; in the '
                                      'dive it accelerates further and the illusion feeds itself. Pushing '
                                      'reduces the angle of attack and does not start a turn; the end of the '
                                      'sensation does not prove that the attitude is right.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C02',
                    'concept_title': 'Reconnaître les illusions',
                    'level': 3,
                    'question': 'En IMC, après un long virage à gauche, vous remettez les ailes à l’horizontale '
                                'aux instruments. Quelle fausse sensation pouvez-vous avoir ?',
                    'question_en': 'In IMC, after a long left turn, you level the wings on instruments. Which '
                                   'false sensation may you have?',
                    'options': ['Une accélération vers l’avant',
                                'Un cabré dû à l’accélération longitudinale',
                                'Un mouvement apparent d’un point lumineux',
                                'Une rotation vers la droite'],
                    'options_en': ['A forward acceleration',
                                   'Pitch-up from longitudinal acceleration',
                                   'Apparent movement of a light point',
                                   'A rightward rotation'],
                    'correct_answer': 'Une rotation vers la droite',
                    'explanation': 'La sortie du virage stimule un système adapté à la rotation précédente : une '
                                   'rotation opposée peut être ressentie. L’accélération vers l’avant et le '
                                   'cabré ressenti supposent une accélération linéaire, absente ici ; le point '
                                   'lumineux relève d’une illusion visuelle. Ne pas recréer le virage pour '
                                   'supprimer cette impression.',
                    'explanation_en': 'Rollout stimulates a system adapted to the previous rotation: an opposite '
                                      'turn may be felt. Forward acceleration and the pitch-up feeling require '
                                      'linear acceleration, absent here; a light point concerns a visual '
                                      'illusion. Do not recreate the turn to remove this sensation.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C02',
                    'concept_title': 'Reconnaître les illusions',
                    'level': 3,
                    'question': 'En virage prolongé en IMC, vous baissez brusquement la tête vers une carte et '
                                'tout semble basculer. De quelle illusion s’agit-il le plus probablement ?',
                    'question_en': 'During a prolonged turn in IMC, you abruptly look down at a chart and '
                                   'everything seems to tumble. Which illusion is this most likely to be?',
                    'options': ['Illusion de largeur de piste',
                                'Illusion somatogravique',
                                'Illusion de Coriolis',
                                'Autocinésie'],
                    'options_en': ['Runway-width illusion',
                                   'Somatogravic illusion',
                                   'Coriolis illusion',
                                   'Autokinesis'],
                    'correct_answer': 'Illusion de Coriolis',
                    'explanation': 'Le mouvement de tête pendant la rotation stimule plusieurs axes '
                                   'vestibulaires : mécanisme de Coriolis. La largeur de piste et l’autocinésie '
                                   'sont des illusions visuelles ; la première concerne une perspective, la '
                                   'seconde un point lumineux isolé. L’illusion somatogravique relève d’une '
                                   'accélération linéaire. Le scénario rend un mécanisme évocateur sans exclure '
                                   'une panne simultanée.',
                    'explanation_en': 'Head movement during rotation stimulates multiple vestibular axes: the '
                                      'Coriolis mechanism. Runway width and autokinesis are visual illusions: '
                                      'the former concerns perspective, the latter an isolated light. '
                                      'Somatogravic illusion concerns linear acceleration. The scenario suggests '
                                      'a mechanism without excluding a simultaneous failure.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C03',
                    'concept_title': 'Distinguer les mécanismes respiratoires',
                    'level': 3,
                    'question': 'En altitude, la cause de l’hypoxie hypoxique est surtout…',
                    'question_en': 'At altitude, hypoxic hypoxia is primarily caused by…',
                    'options': ['La baisse de pression partielle d’oxygène',
                                'La baisse de proportion d’oxygène dans l’air',
                                'La fixation du CO sur l’hémoglobine',
                                'La baisse du CO₂ par ventilation excessive'],
                    'options_en': ['Reduced oxygen partial pressure',
                                   'Reduced oxygen fraction in air',
                                   'CO binding to haemoglobin',
                                   'CO₂ loss through excessive ventilation'],
                    'correct_answer': 'La baisse de pression partielle d’oxygène',
                    'explanation': 'En altitude, la fraction d’oxygène reste voisine tandis que la pression '
                                   'baisse : sa pression partielle baisse. La fraction confond composition et '
                                   'pression ; le CO décrit une altération du transport, l’hyperventilation une '
                                   'perte de CO₂. Ces autres mécanismes n’expliquent pas l’hypoxie hypoxique '
                                   'liée à l’altitude.',
                    'explanation_en': 'At altitude oxygen fraction remains similar while pressure falls, '
                                      'reducing partial pressure. The fraction option confuses composition with '
                                      'pressure; CO describes impaired transport, hyperventilation describes CO₂ '
                                      'loss. Those other mechanisms do not explain altitude-related hypoxic '
                                      'hypoxia.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C03',
                    'concept_title': 'Distinguer les mécanismes respiratoires',
                    'level': 3,
                    'question': 'Une ventilation excessive par rapport aux besoins métaboliques provoque '
                                'notamment…',
                    'question_en': 'Ventilation excessive relative to metabolic needs particularly causes…',
                    'options': ['Une accumulation de CO₂',
                                'Une fixation du CO sur l’hémoglobine',
                                'Une baisse de la fraction d’oxygène ambiant',
                                'Une élimination excessive de CO₂'],
                    'options_en': ['CO₂ accumulation',
                                   'CO binding to haemoglobin',
                                   'Reduced ambient oxygen fraction',
                                   'Excessive CO₂ loss'],
                    'correct_answer': 'Une élimination excessive de CO₂',
                    'explanation': 'Ventiler au-delà des besoins élimine trop de CO₂ ; l’accumulation inverse le '
                                   'mécanisme. La fixation du CO concerne une contamination différente ; la '
                                   'composition de l’air ambiant ne découle pas du rythme respiratoire. Des '
                                   'symptômes proches ne rendent pas les causes interchangeables.',
                    'explanation_en': 'Ventilation exceeding demand removes too much CO₂; accumulation reverses '
                                      'the mechanism. CO binding concerns a different contamination; ambient air '
                                      'composition does not follow from breathing rate. Similar symptoms do not '
                                      'make causes interchangeable.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C03',
                    'concept_title': 'Distinguer les mécanismes respiratoires',
                    'level': 3,
                    'question': 'En montée dans un avion non pressurisé, un pilote inquiet respire vite et fait '
                                'des erreurs inhabituelles. Son oxygénation n’a pas été vérifiée. Que faut-il en '
                                'conclure ?',
                    'question_en': 'During a climb in an unpressurised aircraft, an anxious pilot breathes '
                                   'rapidly and makes unusual errors. Oxygenation has not been checked. What '
                                   'should be concluded?',
                    'options': ['C’est une hypoxie : l’avion monte, l’hyperventilation est exclue',
                                'Hypoxie et hyperventilation sont possibles : vérifier l’oxygène aussitôt',
                                'C’est le stress : l’oxygène peut attendre la fin de la montée',
                                'La respiration rapide montre que l’oxygénation est suffisante'],
                    'options_en': ['It is hypoxia: the aircraft is climbing, hyperventilation is excluded',
                                   'Hypoxia and hyperventilation are both possible: check oxygen at once',
                                   'It is stress: oxygen can wait until the end of the climb',
                                   'The rapid breathing shows that oxygenation is sufficient'],
                    'correct_answer': 'Hypoxie et hyperventilation sont possibles : vérifier l’oxygène aussitôt',
                    'explanation': 'Anxiété, erreurs et respiration rapide se voient dans l’hypoxie comme dans '
                                   'l’hyperventilation, et les deux peuvent exister ensemble. Dans le doute, '
                                   'gardez le contrôle de l’avion et traitez d’abord l’hypoxie, la plus '
                                   'dangereuse : oxygène si disponible, descente. Conclure au stress fait perdre '
                                   'du temps ; respirer vite ne prouve pas que l’oxygène arrive aux tissus.',
                    'explanation_en': 'Anxiety, errors and rapid breathing occur in hypoxia as well as in '
                                      'hyperventilation, and both can exist together. If in doubt, keep control '
                                      'of the aircraft and deal first with hypoxia, the more dangerous: oxygen '
                                      'if available, descent. Blaming stress wastes time; breathing fast does '
                                      'not prove that oxygen reaches the tissues.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C03',
                    'concept_title': 'Distinguer les mécanismes respiratoires',
                    'level': 3,
                    'question': 'Pourquoi une contamination au CO peut-elle entraîner une hypoxie même à basse '
                                'altitude ?',
                    'question_en': 'Why can CO contamination cause hypoxia even at low altitude?',
                    'options': ['Le CO gêne le transport d’oxygène par l’hémoglobine',
                                'Le CO diminue la pression partielle ambiante par dépressurisation',
                                'Le CO augmente l’élimination de CO₂ par ventilation',
                                'Le CO réduit la fraction d’oxygène comme une montée'],
                    'options_en': ['CO impairs oxygen transport by haemoglobin',
                                   'CO lowers ambient partial pressure by depressurisation',
                                   'CO increases CO₂ removal through ventilation',
                                   'CO lowers oxygen fraction like a climb'],
                    'correct_answer': 'Le CO gêne le transport d’oxygène par l’hémoglobine',
                    'explanation': 'Le mécanisme porte sur le transport vers les tissus malgré une pression '
                                   'ambiante normale. La dépressurisation concerne une autre cause ; la '
                                   'ventilation et le CO₂ décrivent l’hyperventilation ; une montée réduit la '
                                   'pression partielle sans réduire ainsi la fraction d’oxygène.',
                    'explanation_en': 'The mechanism concerns transport to tissues despite normal ambient '
                                      'pressure. Depressurisation concerns another cause; ventilation and CO₂ '
                                      'describe hyperventilation; a climb lowers partial pressure without thus '
                                      'reducing oxygen fraction.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C04',
                    'concept_title': 'Préserver l’attention',
                    'level': 3,
                    'question': 'Après la mise en route du chauffage cabine, deux occupants ont mal à la tête, '
                                'mais personne ne sent d’odeur. Que vous apprend cette absence d’odeur ?',
                    'question_en': 'After the cabin heater is switched on, two occupants develop headaches, but '
                                   'nobody notices any smell. What does this absence of smell tell you?',
                    'options': ['Que seul l’occupant le plus sensible est en danger',
                                'Que la ventilation a déjà évacué le gaz',
                                'Rien : le CO est inodore et reste possible',
                                'Que le stress est plus probable que les gaz d’échappement'],
                    'options_en': ['That only the more sensitive occupant is at risk',
                                   'That ventilation has already cleared the gas',
                                   'Nothing: CO is odourless and remains possible',
                                   'That stress is more likely than exhaust gas'],
                    'correct_answer': 'Rien : le CO est inodore et reste possible',
                    'explanation': 'Le monoxyde de carbone (CO) est inodore : ne rien sentir ne l’exclut pas. '
                                   'Deux personnes touchées en même temps après la mise en route du chauffage '
                                   'doivent y faire penser, bien plus qu’au stress. N’attendez pas une odeur '
                                   'pour agir : appliquez la procédure du manuel de vol (en général chauffage '
                                   'coupé, air frais, oxygène si disponible) et posez-vous dès que possible.',
                    'explanation_en': 'Carbon monoxide (CO) is odourless: smelling nothing does not exclude it. '
                                      'Two people affected at the same time after the heater is switched on '
                                      'point to it much more than to stress. Do not wait for a smell before '
                                      'acting: apply the flight manual procedure (generally heater off, fresh '
                                      'air, oxygen if available) and land as soon as possible.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C04',
                    'concept_title': 'Préserver l’attention',
                    'level': 3,
                    'question': 'L’annexe donne la chronologie d’un vol en IMC. Quelle est l’explication la plus '
                                'probable de la découverte tardive de l’écart de niveau ?',
                    'question_en': 'The annex gives the timeline of a flight in IMC. What is the most likely '
                                   'explanation for the late discovery of the level deviation?',
                    'options': ['Confusion de niveau après réception d’une nouvelle clairance',
                                'Attention captée par la saisie, surveillance interrompue',
                                'Erreur de référence altimétrique après un nouveau calage',
                                'Illusion sensorielle due à une accélération'],
                    'options_en': ['Level confusion after receiving a new clearance',
                                   'Attention captured by entry, monitoring interrupted',
                                   'Altimeter reference error after a new pressure setting',
                                   'Sensory illusion caused by an acceleration'],
                    'correct_answer': 'Attention captée par la saisie, surveillance interrompue',
                    'explanation': 'Regard sur le clavier pendant deux minutes, aucun contrôle des instruments, '
                                   'écart vu au retour au balayage : l’attention est restée fixée sur la saisie. '
                                   'La chronologie ne mentionne ni nouvelle clairance, ni nouveau calage, ni '
                                   'accélération. Elle n’exclut pas pour autant une panne : la cause de l’écart '
                                   'lui-même reste à vérifier.',
                    'explanation_en': 'Eyes on the keypad for two minutes, no instrument check, deviation seen '
                                      'on returning to the scan: attention stayed fixed on the entry. The '
                                      'timeline mentions no new clearance, no new pressure setting and no '
                                      'acceleration. It does not exclude a failure, however: the cause of the '
                                      'deviation itself still has to be checked.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C04',
                    'concept_title': 'Préserver l’attention',
                    'level': 3,
                    'question': 'L’annexe donne la chronologie d’un vol en IMC. Le vol est en monopilote, sans '
                                'pilote automatique, et ce changement de fréquence pouvait attendre. Que '
                                'fallait-il faire ?',
                    'question_en': 'The annex gives the timeline of a flight in IMC. The flight is single-pilot, '
                                   'without autopilot, and this frequency change could wait. What should have '
                                   'been done?',
                    'options': ['Finir la saisie, puis vérifier les instruments',
                                'Saisir plus vite, pour quitter moins longtemps les instruments',
                                'Répéter le dernier niveau reçu tout en continuant la saisie',
                                'Interrompre la saisie, revenir aux instruments et demander un délai'],
                    'options_en': ['Finish the entry, then check the instruments',
                                   'Enter it faster, to be away from the instruments for less time',
                                   'Repeat the last assigned level while continuing the entry',
                                   'Stop the entry, go back to the instruments and ask for more time'],
                    'correct_answer': 'Interrompre la saisie, revenir aux instruments et demander un délai',
                    'explanation': 'Le changement de fréquence pouvait attendre : l’interrompre rétablit tout de '
                                   'suite la surveillance. Le finir d’abord, ou le faire plus vite, laisse '
                                   'l’avion sans surveillance ; répéter le niveau ne dit pas à quel niveau vous '
                                   'êtes. Demander un délai au contrôle est normal quand on pilote seul.',
                    'explanation_en': 'The frequency change could wait: stopping it restores monitoring at once. '
                                      'Finishing it first, or doing it faster, leaves the aircraft unmonitored; '
                                      'repeating the level does not tell you what level you are at. Asking ATC '
                                      'for more time is normal when flying single-pilot.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'IR_040_001_C04',
                    'concept_title': 'Préserver l’attention',
                    'level': 3,
                    'question': 'En annexe, les afficheurs A et B montrent 12° d’inclinaison et C montre 0°. Que '
                                'pouvez-vous en conclure avant toute autre vérification ?',
                    'question_en': 'In the annex, displays A and B show 12° of bank and C shows 0°. What can you '
                                   'conclude before any other check?',
                    'options': ['S est en panne, car C a sa propre source',
                                'L’inclinaison réelle est la moyenne des trois, soit 8°',
                                'Rien de sûr : A et B ont la même source',
                                'T est en panne, car deux afficheurs sur trois concordent'],
                    'options_en': ['S has failed, because C has its own source',
                                   'The actual bank is the average of the three, that is 8°',
                                   'Nothing certain: A and B share the same source',
                                   'T has failed, because two displays out of three agree'],
                    'correct_answer': 'Rien de sûr : A et B ont la même source',
                    'explanation': 'A et B affichent tous les deux la source S : leur accord ne vaut que pour '
                                   'une seule mesure, face à celle de T. Rien ne dit encore laquelle est juste : '
                                   'une source indépendante peut aussi se tromper, et la moyenne mélange une '
                                   'bonne et une mauvaise indication. Recoupez avec l’indicateur de virage, le '
                                   'cap et les drapeaux de panne, puis appliquez la procédure de l’avion.',
                    'explanation_en': 'A and B both display source S: their agreement counts as a single '
                                      'measurement, against that of T. Nothing yet says which is right: an '
                                      'independent source can also be wrong, and averaging mixes a good and a '
                                      'bad indication. Cross-check with the turn indicator, the heading and the '
                                      'failure flags, then apply the aircraft procedure.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'}]}
    save(data)
    path = ROOT / 'content/fr/ir/human_performance/IR_040_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for index, suffix in ((12, 'timeline'), (13, 'timeline'), (14, 'sources')):
        for field in ('question', 'question_en'):
            lang = 'en/' if field.endswith('_en') else ''
            result['questions'][index][field] += f'\n\n![IR_040_001](/illustrations/{lang}ir-040-001-{suffix}.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
