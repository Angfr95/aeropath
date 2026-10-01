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
                  'learning_objective': "L'élève peut relier une illusion à son mécanisme, distinguer "
                                        'observation et diagnostic, puis hiérarchiser surveillance, recoupement '
                                        'et tâches dans un dossier IMC.',
                  'learning_objective_en': 'The learner can connect an illusion with its mechanism, distinguish '
                                           'observation from diagnosis, and prioritise monitoring, '
                                           'cross-checking and tasks in an IMC case.',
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
                                   'alt': 'Perception, désorientation et capacités en IMC'}},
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
                              'Séparer « je ressens une rotation » de « l’avion tourne » : la première '
                              'proposition est une sensation, la seconde exige une référence fiable. Les canaux '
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
                                 'Separate “I feel rotation” from “the aircraft is turning”: the first is a '
                                 'sensation, the second requires a reliable reference. The canals signal '
                                 'changing rotation, not absolute bank. Otoliths cannot by themselves separate '
                                 'gravity from linear acceleration, so a mistaken interpretation can feel '
                                 'convincing.\n'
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
                              'impression de virage opposé. Un mouvement brusque de tête pendant une rotation '
                              'peut déclencher une illusion de Coriolis. Ces mécanismes justifient '
                              'l’entraînement instrumental et des mouvements de tête mesurés.\n'
                              '\n'
                              '### Comparer des déclencheurs\n'
                              'En entraînement simulé, un pilote suit une impression de rotation après retour '
                              'aux ailes horizontales et remet de l’inclinaison : la commande recrée le '
                              'mouvement qu’il voulait supprimer. Relier la sensation à la séquence avant de '
                              'commander, puis conserver la référence instrumentale recoupée. Cet exemple '
                              'explique une erreur, pas une procédure de récupération universelle.\n'
                              '\n'
                              'L’autocinésie correspond à l’impression de mouvement d’un point lumineux fixe '
                              'observé isolément ; une largeur de piste inhabituelle peut fausser l’appréciation '
                              'de hauteur. Ces illusions visuelles n’ont pas le même déclencheur qu’un mouvement '
                              'de tête en rotation. La description d’un déclencheur rend un mécanisme plausible '
                              '; elle ne démontre pas l’absence simultanée de panne.',
                   'content_en': 'Longitudinal acceleration can be perceived as increasing pitch: the '
                                 'somatogravic illusion. Pushing to correct that sensation without checking '
                                 'instruments can dangerously lower the flight path. After a prolonged turn, '
                                 'levelling the wings may feel like turning in the opposite direction. An abrupt '
                                 'head movement during rotation may trigger a Coriolis illusion. These '
                                 'mechanisms support instrument training and restrained head movements.\n'
                                 '\n'
                                 '### Compare triggers\n'
                                 'In simulated training, a pilot follows a turning sensation after returning to '
                                 'wings level and reapplies bank: the input recreates the motion the pilot '
                                 'intended to remove. Relate sensation to the sequence before making an input, '
                                 'retaining cross-checked instrument references. This example explains an error, '
                                 'not a universal recovery procedure.\n'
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
                              'd’oxygène sont des mécanismes différents. Leur ressemblance clinique interdit de '
                              'conclure au stress par simple élimination intuitive. L’absence d’odeur ne teste '
                              'pas la présence de CO. Protéger d’abord la conduite du vol et appliquer les '
                              'procédures pertinentes sans attendre de connaître la cause exacte ; les données '
                              'médicales d’un QCM ne remplacent pas une évaluation médicale.',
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
                                 'transport are different mechanisms. Similar symptoms prevent concluding stress '
                                 'by intuitive elimination. Absence of odour does not test for CO. First protect '
                                 'flight control and follow relevant procedures without waiting to identify the '
                                 'exact cause; medical information in a question does not replace medical '
                                 'assessment.',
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
                              'Une tâche peut être utile sans être urgente. Exemple guidé : en croisière '
                              'stabilisée, une saisie administrative interrompt une vérification ; l’item '
                              'restant devient incertain. Différer la saisie, reprendre au point prévu par la '
                              'procédure et vérifier l’état réel évite de transformer le souvenir d’une '
                              'intention en confirmation.\n'
                              '\n'
                              'Une sélection de mode n’est pas sa confirmation. Vérifier mode actif et '
                              'trajectoire obtenue, puis revenir aux autres paramètres. Si les tâches dépassent '
                              'les ressources disponibles, simplifier, différer ce qui peut l’être et demander '
                              'de l’aide ou du temps. Un pilote automatique fonctionnel peut aider selon ses '
                              'limites, mais ne remplace ni surveillance ni recoupement.\n'
                              '\n'
                              'Dans une chronologie, repérer la tâche qui monopolise l’attention et le paramètre '
                              'qui cesse d’être surveillé. Une succession temporelle rend une hypothèse '
                              'cohérente, sans prouver une causalité exclusive. Restituer les faits, la barrière '
                              'possible et ce qui manque pour conclure.\n'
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
                                 'A task can be useful without being urgent. Worked example: in stable cruise, '
                                 'an administrative entry interrupts a check, leaving an item uncertain. '
                                 'Deferring the entry, resuming at the point required by procedure and verifying '
                                 'actual state avoids turning memory of an intention into confirmation.\n'
                                 '\n'
                                 'Selecting a mode does not confirm it. Check the active mode and resulting '
                                 'flight path, then return to other parameters. When tasks exceed available '
                                 'resources, simplify, defer what can wait and request help or time. A '
                                 'functioning autopilot can help within its limitations but does not replace '
                                 'monitoring or cross-checking.\n'
                                 '\n'
                                 'In a timeline, identify the task monopolising attention and the parameter no '
                                 'longer monitored. Temporal sequence makes a hypothesis consistent without '
                                 'proving exclusive causation. State the facts, a possible barrier and what '
                                 'remains unknown.\n'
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
                    'question': 'En IMC stabilisé, une sensation de vol à plat contredit une référence '
                                'd’attitude recoupée comme fiable. Quel poids attribuer à cette sensation ?',
                    'question_en': 'In stable IMC, a wings-level sensation conflicts with an attitude reference '
                                   'cross-checked as reliable. How should that sensation be weighted?',
                    'options': ['Une mesure de roulis à moyenner avec l’écran',
                                'Une confirmation du cap si elle reste stable',
                                'Une mesure d’inclinaison après adaptation',
                                'Un signal subjectif à confronter aux références'],
                    'options_en': ['A roll measurement to average with the display',
                                   'A heading confirmation if it remains stable',
                                   'A bank measurement after adaptation',
                                   'A subjective signal to compare with references'],
                    'correct_answer': 'Un signal subjectif à confronter aux références',
                    'explanation': 'La sensation n’est pas une mesure absolue d’attitude. La moyenner avec '
                                   'l’écran mélange des informations de nature différente ; la stabilité '
                                   'ressentie ne mesure pas le cap ; l’adaptation peut justement masquer une '
                                   'rotation. L’hypothèse de référence fiable est fournie, pas déduite de '
                                   'l’écran seul.',
                    'explanation_en': 'Sensation is not an absolute attitude measurement. Averaging it with a '
                                      'display mixes different types of information; a stable sensation does not '
                                      'measure heading; adaptation may mask rotation. Reference reliability is '
                                      'supplied as an assumption, not inferred from the screen alone.',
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
                    'question': 'Au décollage de nuit sans horizon, une forte accélération longitudinale peut '
                                'créer l’impression…',
                    'question_en': 'During a night take-off without a visible horizon, strong forward '
                                   'acceleration can create the impression of…',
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
                    'question': 'En accélération IMC, le pilote ressent un cabré excessif alors que les '
                                'instruments fiables montrent l’assiette prévue. Quel danger présente une '
                                'poussée fondée sur la seule sensation ?',
                    'question_en': 'During acceleration in IMC, the pilot feels excessive pitch-up while '
                                   'reliable instruments show the intended attitude. What risk comes from '
                                   'pushing based solely on sensation?',
                    'options': ['Corriger une inclinaison latérale par l’action longitudinale',
                                'Abaisser la trajectoire alors que l’assiette était correcte',
                                'Augmenter l’incidence pour compenser un cabré réel',
                                'Rétablir l’assiette en annulant l’accélération ressentie'],
                    'options_en': ['Correcting lateral bank with longitudinal input',
                                   'Lowering the flight path when attitude was correct',
                                   'Increasing angle of attack to offset actual pitch-up',
                                   'Restoring attitude by cancelling the felt acceleration'],
                    'correct_answer': 'Abaisser la trajectoire alors que l’assiette était correcte',
                    'explanation': 'Pousser sur une illusion peut abaisser une trajectoire initialement '
                                   'correcte. Augmenter l’incidence décrit un autre effet que celui attendu de '
                                   'la poussée ; annuler la sensation ne garantit pas l’assiette ; une action '
                                   'longitudinale ne corrige pas une inclinaison latérale. Les instruments sont '
                                   'fiables par hypothèse.',
                    'explanation_en': 'Pushing in response to an illusion can lower an initially correct flight '
                                      'path. Increasing angle of attack describes a different effect from the '
                                      'expected push response; cancelling sensation does not establish correct '
                                      'attitude; longitudinal input does not correct lateral bank. Instruments '
                                      'are reliable by assumption.',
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
                    'question': 'Après un virage prolongé à gauche, le pilote remet les ailes horizontales selon '
                                'des instruments recoupés. Quelle sensation transitoire est compatible avec '
                                'l’adaptation vestibulaire ?',
                    'question_en': 'After a prolonged left turn, the pilot levels the wings using cross-checked '
                                   'instruments. Which transient sensation is consistent with vestibular '
                                   'adaptation?',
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
                                   'rotation opposée peut être ressentie. Accélération vers l’avant et cabré '
                                   'somatogravique supposent une accélération linéaire non fournie ; le point '
                                   'lumineux relève d’une illusion visuelle. Ne pas recréer le virage pour '
                                   'supprimer cette impression.',
                    'explanation_en': 'Rollout stimulates a system adapted to the previous rotation: an opposite '
                                      'turn may be felt. Forward acceleration and somatogravic pitch-up require '
                                      'linear acceleration not supplied; a light point concerns a visual '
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
                    'question': 'En virage IMC prolongé, le pilote baisse brusquement la tête vers une carte et '
                                'perçoit un basculement complexe. Mécanisme le plus évocateur ?',
                    'question_en': 'During a prolonged IMC turn, the pilot abruptly looks down at a chart and '
                                   'senses complex tumbling. Most suggestive mechanism?',
                    'options': ['Illusion de largeur de piste',
                                'Illusion somatogravique par seule accélération rectiligne',
                                'Illusion de Coriolis',
                                'Autocinésie d’un point lumineux fixe'],
                    'options_en': ['Runway-width illusion',
                                   'Somatogravic illusion from straight-line acceleration alone',
                                   'Coriolis illusion',
                                   'Autokinesis of a stationary light'],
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
                    'question': 'En montée non pressurisée, un pilote inquiet respire vite et commet des erreurs '
                                'inhabituelles. Oxygénation non vérifiée. Quelle conclusion respecte les données '
                                '?',
                    'question_en': 'During an unpressurised climb, an anxious pilot breathes rapidly and makes '
                                   'unusual errors. Oxygenation has not been checked. Which conclusion respects '
                                   'the data?',
                    'options': ['La montée identifie l’hypoxie et écarte l’hyperventilation',
                                'Plusieurs mécanismes restent possibles ; protéger le vol et vérifier',
                                'Le stress explique les erreurs ; vérifier après la montée',
                                'La respiration rapide démontre une oxygénation suffisante'],
                    'options_en': ['The climb identifies hypoxia and excludes hyperventilation',
                                   'Several mechanisms remain possible; protect flight and check',
                                   'Stress explains the errors; check after completing the climb',
                                   'Rapid breathing demonstrates sufficient oxygenation'],
                    'correct_answer': 'Plusieurs mécanismes restent possibles ; protéger le vol et vérifier',
                    'explanation': 'Anxiété, erreurs et respiration rapide ne distinguent pas les mécanismes. '
                                   'Attribuer au stress ferme trop tôt le diagnostic ; respirer vite ne prouve '
                                   'pas l’apport d’oxygène ; l’altitude n’exclut pas une hyperventilation '
                                   'simultanée. Maintenir le pilotage, appliquer les procédures pertinentes et '
                                   'rechercher les informations sans attendre un diagnostic certain.',
                    'explanation_en': 'Anxiety, errors and rapid breathing do not distinguish mechanisms. '
                                      'Attributing them to stress closes the diagnosis prematurely; rapid '
                                      'breathing does not prove oxygen delivery; altitude does not exclude '
                                      'simultaneous hyperventilation. Maintain flight control, apply relevant '
                                      'procedures and seek information without waiting for diagnostic certainty.',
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
                    'question': 'Deux occupants ressentent des céphalées après utilisation du chauffage, sans '
                                'odeur remarquée. Que vaut ce dernier indice pour évaluer une contamination au '
                                'CO ?',
                    'question_en': 'Two occupants develop headaches after heater use, with no odour noticed. '
                                   'What value does this last observation have when assessing CO contamination?',
                    'options': ['Il limite le risque au seul occupant le plus sensible',
                                'Il prouve que la ventilation a éliminé le contaminant',
                                'Il ne permet pas d’écarter le CO, qui est inodore',
                                'Il privilégie le stress, faute d’odeur d’échappement'],
                    'options_en': ['It limits risk to the more sensitive occupant',
                                   'It proves ventilation has removed the contaminant',
                                   'It cannot exclude CO, which is odourless',
                                   'It favours stress because exhaust odour is absent'],
                    'correct_answer': 'Il ne permet pas d’écarter le CO, qui est inodore',
                    'explanation': 'Le CO est inodore : l’absence d’odeur n’est pas un test négatif. Attribuer '
                                   'au stress ignore l’exposition commune ; une sensibilité différente n’exclut '
                                   'personne ; l’absence d’odeur ne mesure pas l’efficacité de la ventilation. '
                                   'Symptômes et chronologie ne prouvent pas la cause, mais justifient les '
                                   'procédures pertinentes sans attendre une preuve olfactive.',
                    'explanation_en': 'CO is odourless: absence of odour is not a negative test. Attributing '
                                      'symptoms to stress ignores shared exposure; different sensitivity '
                                      'excludes nobody; absence of odour does not measure ventilation '
                                      'effectiveness. Symptoms and timing do not prove cause but warrant '
                                      'relevant procedures without waiting for smell as proof.',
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
                    'question': 'Annexe, chronologie : quelle hypothèse explique le mieux l’écart non détecté, '
                                'sans prétendre identifier une panne ?',
                    'question_en': 'Annex timeline: which hypothesis best explains the undetected deviation '
                                   'without claiming to identify a failure?',
                    'options': ['Confusion de niveau après réception d’une nouvelle clairance',
                                'Attention captée par la saisie, surveillance interrompue',
                                'Erreur de référence altimétrique après un nouveau calage',
                                'Interprétation vestibulaire d’une accélération longitudinale'],
                    'options_en': ['Level confusion after receiving a new clearance',
                                   'Attention captured by entry, monitoring interrupted',
                                   'Altimeter reference error after a new pressure setting',
                                   'Vestibular interpretation of longitudinal acceleration'],
                    'correct_answer': 'Attention captée par la saisie, surveillance interrompue',
                    'explanation': 'La chronologie associe saisie prolongée, absence de recoupement noté et '
                                   'écart découvert tard : une fixation attentionnelle est l’hypothèse la mieux '
                                   'étayée. Aucun nouveau calage n’est documenté pour étayer une erreur de '
                                   'référence ; aucune accélération longitudinale n’est décrite pour étayer une '
                                   'illusion somatogravique ; aucune nouvelle clairance ne soutient une '
                                   'confusion de niveau. Ces absences d’information n’excluent pas une panne ni '
                                   'une autre cause. Il manque notamment des indications instrumentales '
                                   'recoupées pour établir la cause technique de l’écart.',
                    'explanation_en': 'The timeline combines prolonged entry, no recorded cross-check and late '
                                      'detection: attentional fixation is the best-supported hypothesis. No new '
                                      'pressure setting is documented to support a reference error; no '
                                      'longitudinal acceleration is described to support a somatogravic '
                                      'illusion; no new clearance supports level confusion. These information '
                                      'gaps do not exclude a failure or another cause. In particular, '
                                      'cross-checked instrument indications are missing to establish the '
                                      'technical cause of the deviation.',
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
                    'question': 'Même chronologie, pilote seul, changement radio différable et pilote '
                                'automatique indisponible. Quelle barrière traite directement la perte de '
                                'surveillance ?',
                    'question_en': 'Same timeline, single pilot, radio change can be deferred and autopilot '
                                   'unavailable. Which barrier directly addresses lost monitoring?',
                    'options': ['Achever la saisie puis comparer les paramètres mémorisés',
                                'Accélérer la saisie pour réduire la période sans balayage',
                                'Répéter le dernier niveau reçu tout en poursuivant la saisie',
                                'Interrompre la saisie, reprendre la trajectoire et demander du temps'],
                    'options_en': ['Finish entry then compare remembered parameters',
                                   'Enter faster to shorten the period without scanning',
                                   'Repeat the last assigned level while continuing entry',
                                   'Interrupt entry, resume flight-path monitoring and request time'],
                    'correct_answer': 'Interrompre la saisie, reprendre la trajectoire et demander du temps',
                    'explanation': 'La tâche est différable : rétablir la surveillance traite le mécanisme '
                                   'observé. Achever d’abord prolonge l’exposition ; saisir plus vite conserve '
                                   'l’absence de surveillance ; réciter une instruction ne mesure pas l’état '
                                   'réel. L’indisponibilité du pilote automatique exclut d’en faire la barrière '
                                   'de ce cas.',
                    'explanation_en': 'The task can wait: restoring monitoring addresses the observed mechanism. '
                                      'Finishing first prolongs exposure; faster entry still omits monitoring; '
                                      'reciting an instruction does not measure actual state. Autopilot '
                                      'unavailability prevents using it as the barrier in this case.',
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
                    'question': 'Annexe, capteurs : les afficheurs A et B concordent, C diverge ; validité des '
                                'sources non établie. Quelle conclusion est justifiée avant les vérifications '
                                'prévues par l’installation ?',
                    'question_en': 'Annex sensors: displays A and B agree, C disagrees; source validity is not '
                                   'established. Which conclusion is justified before installation-specific '
                                   'checks?',
                    'options': ['L’indépendance de C établit une panne de la source S',
                                'La moyenne A/B/C établit l’inclinaison réelle',
                                'L’accord A/B ne départage pas à lui seul les sources',
                                'La majorité A/B établit une panne de la source T'],
                    'options_en': ['C independence establishes failure of source S',
                                   'The A/B/C average establishes actual bank',
                                   'A/B agreement alone does not resolve source validity',
                                   'The A/B majority establishes failure of source T'],
                    'correct_answer': 'L’accord A/B ne départage pas à lui seul les sources',
                    'explanation': 'A et B reçoivent S : compter deux écrans comme deux sources est une fausse '
                                   'majorité. C reçoit T mais indépendance ne signifie pas exactitude. La '
                                   'moyenne mélange des indications incompatibles sans modèle d’erreur. '
                                   'Rechercher validité et recoupements prévus, conserver la conduite du vol ; '
                                   'l’annexe ne désigne pas le capteur juste.',
                    'explanation_en': 'A and B receive S: counting two screens as two sources creates a false '
                                      'majority. C receives T, but independence does not establish accuracy. '
                                      'Averaging mixes incompatible indications without an error model. Seek '
                                      'prescribed validity checks and cross-checks while maintaining flight '
                                      'control; the annex does not identify the correct sensor.',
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
