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
                                   'subtitle': 'L’illusion somatogravique : seul l’horizon artificiel montre la '
                                               'vraie assiette.',
                                   'subtitle_en': 'The somatogravic illusion: only the attitude indicator shows '
                                                  'the true attitude.',
                                   'alt': 'À gauche, un avion en palier accélère : la résultante de la pesanteur '
                                          'et de l’inertie penche vers l’arrière. À droite, le pilote la prend '
                                          'pour la verticale et se croit cabré de 14° ; l’horizon artificiel '
                                          'reste à plat.',
                                   'alt_en': 'Left, a level aeroplane accelerates: the resultant of gravity and '
                                             'inertia tilts backwards. Right, the pilot takes it for the '
                                             'vertical and feels 14° nose up; the attitude indicator stays '
                                             'level.'}},
     'concepts': [{'concept_id': 'IR_040_001_C01',
                   'title': 'Recouper les références',
                   'title_en': 'Cross-check references',
                   'content': 'En IMC (conditions de vol aux instruments), sans horizon extérieur fiable, les '
                              'sensations corporelles ne suffisent pas à connaître l’attitude. Les canaux '
                              'semi-circulaires de l’oreille interne répondent aux accélérations angulaires, '
                              'c’est-à-dire aux changements de vitesse de rotation ; une rotation devenue '
                              'constante finit par ne plus être ressentie. Les organes otolithiques (ou '
                              'otolithes) répondent à l’accélération résultante, sans distinguer parfaitement '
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
                   'content_en': 'In IMC (instrument meteorological conditions), without a reliable external '
                                 'horizon, bodily sensations cannot reliably establish attitude. The '
                                 'semicircular canals of the inner ear respond to angular acceleration, that is, '
                                 'to changes in the rate of rotation; a rotation that has become constant '
                                 'eventually ceases to be sensed. The otolith organs (or otoliths) respond to '
                                 'resultant acceleration without perfectly distinguishing gravity from linear '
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
                              'l’assiette : c’est l’illusion somatogravique. La résultante de la pesanteur et de '
                              'l’inertie penche alors vers l’arrière, et le corps la prend pour la verticale ; '
                              'une décélération donne l’impression inverse. Pousser pour corriger cette '
                              'sensation abaisse la trajectoire : l’avion accélère encore, et l’illusion '
                              's’entretient. Après un virage prolongé, la remise à plat peut donner une '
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
                                 'somatogravic illusion. The resultant of gravity and inertia then leans '
                                 'backwards, and the body takes it for the vertical; deceleration gives the '
                                 'opposite impression. Pushing to correct that sensation lowers the flight path: '
                                 'the aircraft accelerates further, and the illusion feeds itself. After a '
                                 'prolonged turn, levelling the wings may feel like turning in the opposite '
                                 'direction: in the exam this illusion is called “the leans”. An abrupt head '
                                 'movement during rotation may trigger a Coriolis illusion. These mechanisms '
                                 'support instrument training and restrained head movements.\n'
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
                              'pression réduit la pression partielle d’oxygène, alors que sa proportion dans '
                              'l’air reste la même, environ 21 %. L’hyperventilation élimine trop de CO₂ (gaz '
                              'carbonique) ; certains symptômes ressemblent à ceux de l’hypoxie. Ne pas conclure '
                              'au stress seul : assurer le pilotage, appliquer les procédures d’oxygène et de '
                              'descente pertinentes. Le CO (monoxyde de carbone), incolore et inodore, prend la '
                              'place de l’oxygène sur l’hémoglobine, la molécule qui le transporte dans le sang '
                              '; il peut provenir d’une fuite d’échappement, souvent par le chauffage.\n'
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
                                 'oxygen partial pressure, whereas its proportion in air stays the same, about '
                                 '21%. Hyperventilation removes too much CO₂ (carbon dioxide); some symptoms '
                                 'resemble hypoxia. Do not assume stress alone: maintain aircraft control and '
                                 'apply relevant oxygen and descent procedures. Colourless, odourless CO (carbon '
                                 'monoxide) takes the place of oxygen on haemoglobin, the molecule that carries '
                                 'it in the blood; it may enter through an exhaust leak, often via the heater.\n'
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
                              'l’avion (en général chauffage coupé, air frais, oxygène si disponible) et '
                              'atterrir dès que possible en sécurité ; ne pas attendre une preuve olfactive.\n'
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
                              'et ce qu’il reste à vérifier.',
                   'content_en': 'Fixation on one indication neglects other parameters; a structured scan limits '
                                 'this risk. Analyse a warning with flight-path information and cross-checked '
                                 'indications, while following its procedures. Fatigue and workload reduce '
                                 'available resources. Prepare changes before busy phases, defer non-essential '
                                 'work and request help or time. For symptoms compatible with contamination, '
                                 'follow aircraft procedures (generally heater off, fresh air, oxygen if '
                                 'available) and land as soon as safely possible; do not wait for an odour as '
                                 'proof.\n'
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
                                 'prevented the deviation and what remains to be checked.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_040_001_C01',
                    'concept_title': 'Recouper les références',
                    'level': 3,
                    'question': 'En IMC, l’avion est en virage régulier depuis une minute. Les instruments '
                                'concordent et montrent l’inclinaison, mais vous avez l’impression de voler à '
                                'plat. D’où vient cette impression ?',
                    'question_en': 'In IMC, the aircraft has been in a steady turn for a minute. The instruments '
                                   'agree and show the bank, but you feel that you are flying wings level. Where '
                                   'does this feeling come from?',
                    'options': ['Les otolithes signalent la rotation avec un long retard',
                                'Les canaux semi-circulaires signalent l’inclinaison, pas la rotation',
                                'Les otolithes annulent la rotation signalée par les canaux',
                                'Les canaux semi-circulaires ne signalent plus une rotation constante'],
                    'options_en': ['The otoliths signal the rotation, but only after a very long delay',
                                   'The semicircular canals signal bank, not rotation',
                                   'The otoliths cancel the rotation signalled by the canals',
                                   'The semicircular canals no longer signal a constant rotation'],
                    'correct_answer': 'Les canaux semi-circulaires ne signalent plus une rotation constante',
                    'explanation': 'Les canaux semi-circulaires réagissent aux changements de vitesse de '
                                   'rotation. Quand le virage devient régulier, le signal s’éteint et l’avion '
                                   'semble droit, alors qu’il est incliné. Ils ne mesurent pas l’inclinaison. '
                                   'Les otolithes réagissent à la pesanteur et aux accélérations linéaires : ils '
                                   'ne signalent ni n’annulent une rotation. Quand les instruments se confirment '
                                   'entre eux, ce sont eux qu’on suit.',
                    'explanation_en': 'The semicircular canals react to changes in the rate of rotation. When '
                                      'the turn becomes steady, the signal fades and the aircraft seems level '
                                      'although it is banked. They do not measure bank. The otoliths react to '
                                      'gravity and linear acceleration: they neither signal nor cancel a '
                                      'rotation. When the instruments confirm one another, follow them.',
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
                    'question': 'À quoi les canaux semi-circulaires de l’oreille interne réagissent-ils ?',
                    'question_en': 'What do the semicircular canals of the inner ear respond to?',
                    'options': ['Aux vitesses angulaires',
                                'Aux accélérations angulaires',
                                'Aux accélérations linéaires',
                                'Aux vitesses linéaires'],
                    'options_en': ['Angular velocities',
                                   'Angular accelerations',
                                   'Linear accelerations',
                                   'Linear velocities'],
                    'correct_answer': 'Aux accélérations angulaires',
                    'explanation': 'Les canaux répondent aux accélérations angulaires, c’est-à-dire aux '
                                   'changements de vitesse de rotation. Une vitesse angulaire constante finit '
                                   'par ne plus être ressentie. Les accélérations linéaires et la pesanteur '
                                   'concernent les otolithes. Une vitesse linéaire constante n’est perçue par '
                                   'aucun organe de l’équilibre.',
                    'explanation_en': 'The canals respond to angular acceleration, that is, to changes in the '
                                      'rate of rotation. A constant angular velocity eventually ceases to be '
                                      'felt. Linear acceleration and gravity concern the otoliths. A constant '
                                      'linear velocity is not sensed by any balance organ.',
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
                    'question': 'L’avion accélère en palier et vous croyez cabrer. Quel est le mécanisme de '
                                'cette impression ?',
                    'question_en': 'The aircraft accelerates in level flight and you feel that it is pitching '
                                   'up. What is the mechanism of this impression?',
                    'options': ['Les otolithes ressentent ensemble pesanteur et accélération',
                                'Les canaux ressentent ensemble pesanteur et accélération',
                                'Les otolithes ressentent une rotation autour de l’axe de tangage',
                                'Les canaux ressentent une rotation autour de l’axe de tangage'],
                    'options_en': ['The otoliths sense gravity and acceleration together',
                                   'The canals sense gravity and acceleration together',
                                   'The otoliths sense a rotation about the pitch axis',
                                   'The canals sense a rotation about the pitch axis'],
                    'correct_answer': 'Les otolithes ressentent ensemble pesanteur et accélération',
                    'explanation': 'Les otolithes ne savent pas séparer la pesanteur d’une accélération linéaire '
                                   ': ils ressentent la résultante des deux, qui penche vers l’arrière, et le '
                                   'cerveau la prend pour la verticale. Les canaux, eux, ne réagissent qu’aux '
                                   'accélérations angulaires. Ils pourraient signaler un vrai mouvement de '
                                   'tangage, mais l’avion reste en palier : il n’y a ici aucune rotation à '
                                   'ressentir.',
                    'explanation_en': 'The otoliths cannot separate gravity from linear acceleration: they sense '
                                      'the resultant of the two, which leans backwards, and the brain takes it '
                                      'for the vertical. The canals react only to angular acceleration. They '
                                      'could signal a real pitching movement, but the aircraft stays level: here '
                                      'there is no rotation to sense.',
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
                                'accélération vers l’avant peut-elle créer, et pourquoi ?',
                    'question_en': 'During a night take-off without a visible horizon, what impression can '
                                   'strong forward acceleration create, and why?',
                    'options': ['Un piqué, car la résultante ressentie penche vers l’arrière',
                                'Un piqué, car la résultante ressentie penche vers l’avant',
                                'Un cabré, car la résultante ressentie penche vers l’arrière',
                                'Un cabré, car la résultante ressentie penche vers l’avant'],
                    'options_en': ['Pitching down, because the resultant felt leans backwards',
                                   'Pitching down, because the resultant felt leans forwards',
                                   'Pitching up, because the resultant felt leans backwards',
                                   'Pitching up, because the resultant felt leans forwards'],
                    'correct_answer': 'Un cabré, car la résultante ressentie penche vers l’arrière',
                    'explanation': 'L’inertie vous plaque contre le dossier : ajoutée à la pesanteur, elle donne '
                                   'une résultante qui penche vers l’arrière, comme sur un siège basculé. Vous '
                                   'croyez donc cabrer. Une résultante vers l’avant, donc une impression de '
                                   'piqué, est l’effet d’une décélération. Les réponses qui mélangent les deux '
                                   'oublient que le corps prend cette résultante pour la verticale.',
                    'explanation_en': 'Inertia presses you against the backrest: added to gravity, it gives a '
                                      'resultant that leans backwards, as in a tilted seat. You therefore feel '
                                      'that you are pitching up. A resultant leaning forwards, hence a '
                                      'pitch-down impression, is the effect of deceleration. The answers that '
                                      'mix the two forget that the body takes this resultant for the vertical.',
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
                                'Les instruments concordent et montrent l’assiette prévue, mais vous poussez sur '
                                'le manche. Que se passe-t-il ensuite ?',
                    'question_en': 'During a go-around in IMC, the aircraft accelerates and you feel an '
                                   'excessive nose-up attitude. The instruments agree and show the intended '
                                   'attitude, but you push on the control column. What happens next?',
                    'options': ['L’avion ralentit, et la sensation de cabré disparaît',
                                'L’avion accélère encore, et la sensation de cabré persiste',
                                'L’avion ralentit, et la sensation de cabré persiste',
                                'L’avion accélère encore, et la sensation de cabré disparaît'],
                    'options_en': ['The aircraft slows down, and the pitch-up feeling disappears',
                                   'The aircraft accelerates further, and the pitch-up feeling persists',
                                   'The aircraft slows down, and the pitch-up feeling persists',
                                   'The aircraft accelerates further, and the pitch-up feeling disappears'],
                    'correct_answer': 'L’avion accélère encore, et la sensation de cabré persiste',
                    'explanation': 'C’est l’illusion somatogravique : l’accélération vers l’avant donne '
                                   'l’impression de cabrer. En poussant, vous abaissez le nez d’un avion qui '
                                   'était à la bonne assiette : il accélère encore, l’illusion s’entretient et '
                                   'pousse à piquer davantage, vers un sol proche et invisible. Croire que la '
                                   'vitesse baisse confond pousser et tirer ; croire que la sensation cesse '
                                   'oublie qu’elle vient de l’accélération, pas de l’assiette.',
                    'explanation_en': 'This is the somatogravic illusion: forward acceleration feels like '
                                      'pitching up. By pushing, you lower the nose of an aircraft that was at '
                                      'the right attitude: it accelerates further, the illusion feeds itself and '
                                      'urges you to dive more, towards ground that is close and unseen. '
                                      'Believing that speed falls confuses pushing with pulling; believing that '
                                      'the feeling stops forgets that it comes from acceleration, not from '
                                      'attitude.',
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
                                'aux instruments. Quelle fausse sensation pouvez-vous avoir, et quelle erreur '
                                'vous pousse-t-elle à faire ?',
                    'question_en': 'In IMC, after a long left turn, you level the wings on instruments. Which '
                                   'false sensation may you have, and which error does it urge you to make?',
                    'options': ['Un virage à gauche, qui pousse à s’incliner à droite',
                                'Un virage à gauche, qui pousse à s’incliner à gauche',
                                'Un virage à droite, qui pousse à s’incliner à droite',
                                'Un virage à droite, qui pousse à s’incliner à gauche'],
                    'options_en': ['A turn to the left, urging you to bank right',
                                   'A turn to the left, urging you to bank left',
                                   'A turn to the right, urging you to bank right',
                                   'A turn to the right, urging you to bank left'],
                    'correct_answer': 'Un virage à droite, qui pousse à s’incliner à gauche',
                    'explanation': 'L’oreille interne s’est habituée au virage à gauche. L’arrêt de cette '
                                   'rotation est ressenti comme une rotation opposée, vers la droite. Pour la '
                                   'supprimer, on est tenté de s’incliner à gauche, ce qui recrée le virage que '
                                   'l’on vient d’arrêter. Ressentir encore un virage à gauche inverse le '
                                   'mécanisme ; s’incliner dans le sens ressenti n’est pas le réflexe, qui est '
                                   'de s’opposer à la sensation.',
                    'explanation_en': 'The inner ear has become used to the left turn. Stopping this rotation is '
                                      'felt as an opposite rotation, to the right. To cancel it, you are tempted '
                                      'to bank left, which recreates the turn you have just stopped. Still '
                                      'feeling a left turn reverses the mechanism; banking in the direction felt '
                                      'is not the reflex, which is to oppose the sensation.',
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
                    'question': 'Une ventilation excessive par rapport aux besoins du corps est une '
                                'hyperventilation. Quel déséquilibre provoque-t-elle directement ?',
                    'question_en': 'Breathing in excess of the body’s needs is hyperventilation. Which imbalance '
                                   'does it directly cause?',
                    'options': ['Un excès de CO₂ dans le sang',
                                'Un excès de CO dans le sang',
                                'Un manque d’oxygène dans l’air inspiré',
                                'Un manque de CO₂ dans le sang'],
                    'options_en': ['Too much CO₂ in the blood',
                                   'Too much CO in the blood',
                                   'Too little oxygen in the inhaled air',
                                   'Too little CO₂ in the blood'],
                    'correct_answer': 'Un manque de CO₂ dans le sang',
                    'explanation': 'Respirer au-delà des besoins élimine trop de CO₂ : son taux dans le sang '
                                   'baisse, d’où fourmillements et vertiges. Un excès de CO₂ est l’effet '
                                   'inverse, celui d’une respiration insuffisante. Le CO (monoxyde de carbone) '
                                   'vient d’une contamination par les gaz d’échappement. La composition de l’air '
                                   'inspiré ne dépend pas du rythme respiratoire. Des symptômes proches ne '
                                   'rendent pas ces causes interchangeables.',
                    'explanation_en': 'Breathing beyond the body’s needs removes too much CO₂: its level in the '
                                      'blood falls, hence tingling and dizziness. Too much CO₂ is the opposite '
                                      'effect, that of insufficient breathing. CO (carbon monoxide) comes from '
                                      'contamination by exhaust gas. The composition of inhaled air does not '
                                      'depend on breathing rate. Similar symptoms do not make these causes '
                                      'interchangeable.',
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
                    'question': 'En montée vers 12 000 ft dans un avion non pressurisé, un pilote inquiet '
                                'respire vite et fait des erreurs inhabituelles. Son oxygénation n’a pas été '
                                'vérifiée. Que faut-il faire d’abord, et pourquoi ?',
                    'question_en': 'During a climb to 12,000 ft in an unpressurised aircraft, an anxious pilot '
                                   'breathes rapidly and makes unusual errors. Oxygenation has not been checked. '
                                   'What should be done first, and why?',
                    'options': ['Faire ralentir la respiration, car elle révèle une hyperventilation',
                                'Donner de l’oxygène et descendre, car l’hypoxie se traite en priorité',
                                'Donner de l’oxygène et descendre, car l’hyperventilation est exclue',
                                'Faire ralentir la respiration, car l’hyperventilation se traite en priorité'],
                    'options_en': ['Slow the breathing down, because it reveals hyperventilation',
                                   'Give oxygen and descend, because hypoxia is dealt with first',
                                   'Give oxygen and descend, because hyperventilation is excluded',
                                   'Slow the breathing down, because hyperventilation is dealt with first'],
                    'correct_answer': 'Donner de l’oxygène et descendre, car l’hypoxie se traite en priorité',
                    'explanation': 'Anxiété, erreurs et respiration rapide se voient dans l’hypoxie comme dans '
                                   'l’hyperventilation, et les deux peuvent exister ensemble : aucune n’est '
                                   'exclue, ni démontrée. Dans le doute, gardez le contrôle de l’avion et '
                                   'traitez d’abord l’hypoxie, la plus dangereuse : oxygène si disponible, '
                                   'descente. Commencer par calmer la respiration laisse un cerveau peut-être '
                                   'privé d’oxygène continuer à monter.',
                    'explanation_en': 'Anxiety, errors and rapid breathing occur in hypoxia as well as in '
                                      'hyperventilation, and both can exist together: neither is excluded or '
                                      'proved. If in doubt, keep control of the aircraft and deal first with '
                                      'hypoxia, the more dangerous: oxygen if available, descent. Starting by '
                                      'calming the breathing lets a brain that may be short of oxygen keep '
                                      'climbing.',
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
                    'options': ['Le CO prend la place de l’oxygène sur l’hémoglobine du sang',
                                'Le CO prend la place de l’oxygène dans l’air de la cabine',
                                'Le CO accélère la respiration et chasse le CO₂ du sang',
                                'Le CO abaisse la pression partielle d’oxygène dans les poumons'],
                    'options_en': ['CO takes the place of oxygen on the haemoglobin in the blood',
                                   'CO takes the place of oxygen in the air circulating in the cabin',
                                   'CO speeds up breathing and drives CO₂ out of the blood',
                                   'CO lowers the partial pressure of oxygen in the lungs'],
                    'correct_answer': 'Le CO prend la place de l’oxygène sur l’hémoglobine du sang',
                    'explanation': 'Le CO se fixe sur l’hémoglobine bien plus facilement que l’oxygène : le sang '
                                   'en transporte moins, même si l’air en contient autant. Quelques traces '
                                   'suffisent, sans changer de façon sensible la composition de l’air de la '
                                   'cabine. Une pression partielle plus faible est le mécanisme de l’altitude ; '
                                   'la perte de CO₂ est celui de l’hyperventilation.',
                    'explanation_en': 'CO binds to haemoglobin far more readily than oxygen: the blood carries '
                                      'less oxygen, even though the air contains as much. Traces are enough, '
                                      'without noticeably changing the composition of the cabin air. A lower '
                                      'partial pressure is the altitude mechanism; loss of CO₂ is that of '
                                      'hyperventilation.',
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
                    'question': 'À 3 000 ft, après la mise en route du chauffage qui prend sa chaleur sur '
                                'l’échappement, deux occupants ont mal à la tête. Personne ne sent d’odeur. Que '
                                'suspectez-vous en premier, et quelle est la première mesure ?',
                    'question_en': 'At 3,000 ft, after switching on the heater, which takes its heat from the '
                                   'exhaust, two occupants develop headaches. Nobody notices any smell. What do '
                                   'you suspect first, and what is the first action?',
                    'options': ['Une hypoxie due à l’altitude : descendre sous 2 000 ft',
                                'Une hyperventilation : faire respirer plus lentement',
                                'Une intoxication au CO : couper le chauffage et aérer',
                                'Un début de mal de l’air : regarder au loin et aérer'],
                    'options_en': ['Hypoxia due to altitude: descend below 2,000 ft',
                                   'Hyperventilation: have them breathe more slowly',
                                   'Carbon monoxide poisoning: heater off and fresh air',
                                   'Early airsickness: look into the distance and fresh air'],
                    'correct_answer': 'Une intoxication au CO : couper le chauffage et aérer',
                    'explanation': 'Le monoxyde de carbone (CO) est inodore : ne rien sentir ne l’exclut pas. '
                                   'Deux personnes touchées en même temps, juste après la mise en route d’un '
                                   'chauffage lié à l’échappement, désignent une fuite de gaz. Appliquez la '
                                   'procédure du manuel de vol (en général chauffage coupé, air frais, oxygène '
                                   'si disponible) et posez-vous dès que possible. L’hypoxie d’altitude '
                                   'n’apparaît pas à 3 000 ft ; l’hyperventilation et le mal de l’air '
                                   'n’expliquent pas le lien avec le chauffage.',
                    'explanation_en': 'Carbon monoxide (CO) is odourless: smelling nothing does not exclude it. '
                                      'Two people affected at the same time, just after switching on a heater '
                                      'linked to the exhaust, point to a gas leak. Apply the flight manual '
                                      'procedure (generally heater off, fresh air, oxygen if available) and land '
                                      'as soon as possible. Altitude hypoxia does not appear at 3,000 ft; '
                                      'hyperventilation and airsickness do not explain the link with the heater.',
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
                    'question_en': 'The appendix gives the timeline of a flight in IMC. What is the most likely '
                                   'explanation for the late discovery of the level deviation?',
                    'options': ['Une confusion de niveau, après une nouvelle clairance',
                                'Une fixation de l’attention, pendant une saisie',
                                'Une erreur de calage, après un changement de QNH',
                                'Une illusion sensorielle, pendant une accélération'],
                    'options_en': ['Level confusion, after a new clearance',
                                   'Fixation of attention, during a data entry',
                                   'A setting error, after a change of QNH',
                                   'A sensory illusion, during an acceleration'],
                    'correct_answer': 'Une fixation de l’attention, pendant une saisie',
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
                                'pilote automatique, et ce changement de fréquence pouvait attendre. Quelle '
                                'conduite aurait évité l’écart de niveau ?',
                    'question_en': 'The appendix gives the timeline of a flight in IMC. The flight is '
                                   'single-pilot, without autopilot, and this frequency change could wait. Which '
                                   'course of action would have prevented the level deviation?',
                    'options': ['Finir la saisie sans pause, puis reprendre le balayage',
                                'Finir la saisie, en répétant à voix haute le niveau autorisé',
                                'Différer la saisie, en laissant le contrôle surveiller le niveau',
                                'Différer la saisie, en continuant le balayage des instruments'],
                    'options_en': ['Finish the entry without pausing, then resume the scan',
                                   'Finish the entry, while repeating the cleared level aloud',
                                   'Postpone the entry, leaving ATC to monitor the level',
                                   'Postpone the entry, while continuing the instrument scan'],
                    'correct_answer': 'Différer la saisie, en continuant le balayage des instruments',
                    'explanation': 'La tâche pouvait attendre : la différer libère l’attention, et le balayage '
                                   'détecte un écart dès qu’il commence. Finir la saisie, même d’un trait, '
                                   'laisse l’avion sans surveillance pendant deux minutes ; répéter le niveau '
                                   'autorisé rappelle la consigne, pas le niveau réel. Le contrôle peut voir '
                                   'l’écart, mais trop tard : tenir le niveau reste le travail du pilote.',
                    'explanation_en': 'The task could wait: postponing it frees attention, and the scan detects '
                                      'a deviation as soon as it starts. Finishing the entry, even in one go, '
                                      'leaves the aircraft unmonitored for two minutes; repeating the cleared '
                                      'level recalls the instruction, not the actual level. ATC may see the '
                                      'deviation, but too late: holding the level remains the pilot’s job.',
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
                    'question': 'En annexe, les afficheurs A et B montrent 12° d’inclinaison et C montre 0°. De '
                                'combien de mesures d’inclinaison disposez-vous, et laquelle retenir avant toute '
                                'autre vérification ?',
                    'question_en': 'In the appendix, displays A and B show 12° of bank and C shows 0°. How many '
                                   'bank measurements do you have, and which should be trusted before any other '
                                   'check?',
                    'options': ['Trois mesures : 12° l’emporte à deux contre une',
                                'Trois mesures : aucune ne l’emporte pour l’instant',
                                'Deux mesures : aucune ne l’emporte pour l’instant',
                                'Deux mesures : 12° l’emporte, car il est affiché deux fois'],
                    'options_en': ['Three measurements: 12° wins by two to one',
                                   'Three measurements: none prevails for now',
                                   'Two measurements: neither prevails for now',
                                   'Two measurements: 12° wins, because it is displayed twice'],
                    'correct_answer': 'Deux mesures : aucune ne l’emporte pour l’instant',
                    'explanation': 'A et B affichent tous les deux la source S : leur accord ne vaut que pour '
                                   'une seule mesure, face à celle de T. Il y a donc deux mesures, qui se '
                                   'contredisent, et rien ne dit encore laquelle est juste. Compter les écrans '
                                   'donne à S deux voix pour un seul capteur. Recoupez avec l’indicateur de '
                                   'virage, le cap et les drapeaux de panne, puis appliquez la procédure de '
                                   'l’avion.',
                    'explanation_en': 'A and B both display source S: their agreement counts as a single '
                                      'measurement, against that of T. There are therefore two measurements, '
                                      'which contradict each other, and nothing yet says which is right. '
                                      'Counting screens gives S two votes for a single sensor. Cross-check with '
                                      'the turn indicator, the heading and the failure flags, then apply the '
                                      'aircraft procedure.',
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
