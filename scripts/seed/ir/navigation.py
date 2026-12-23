"""IR 062: VOR geometry and independent DME cases."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'IR_062_001',
                  'program': 'IR',
                  'subject': 'navigation',
                  'chapter_title': 'VOR et distance oblique DME',
                  'chapter_title_en': 'VOR and DME slant range',
                  'reference_checked_on': '2026-09-26',
                  'learning_objective': "L'élève peut reconstruire radial et route sélectionnée, calculer une "
                                        'distance horizontale avec la bonne référence verticale et identifier '
                                        "les conclusions qu'un VOR/DME ne permet pas.",
                  'learning_objective_en': 'The learner can reconstruct radial and selected course, calculate '
                                           'horizontal distance using the correct vertical reference and '
                                           'identify conclusions that VOR/DME indications do not support.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Cap, route et référence magnétique / Heading, track and magnetic reference',
                                    'Carrés, racines carrées et unités communes / Squares, square roots and '
                                    'common units'],
                  'exam_subject': '062',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062',
                  'official_subject_format': {'questions': 44,
                                              'minutes': 60,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA AIM — principes techniques VOR/DME uniquement',
                               'url': 'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'IR(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['IR', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/ir-062-001.svg',
                                   'title': 'VOR : un radial ; DME : une oblique',
                                   'title_en': 'VOR: a radial; DME: a slant range',
                                   'subtitle': 'Le radial part de la station ; le DME mesure la ligne droite '
                                               'jusqu’à l’avion.',
                                   'subtitle_en': 'A radial starts at the station; DME measures the straight '
                                                  'line to the aircraft.',
                                   'alt': 'À gauche, un avion à l’est d’un VOR est sur le radial 090 et suit la '
                                          'route 270 au cap 280. À droite, un triangle : 3,1 NM au sol, 0,85 NM '
                                          'de hauteur, 3,2 NM lus au DME.',
                                   'alt_en': 'Left, an aircraft east of a VOR is on radial 090 and flies track '
                                             '270 on heading 280. Right, a triangle: 3.1 NM over the ground, '
                                             '0.85 NM of height, 3.2 NM read on the DME.'}},
     'concepts': [{'concept_id': 'IR_062_001_C01',
                   'title': 'Radial et route vers la station',
                   'title_en': 'Radial and course to the station',
                   'content': 'Un radial VOR (radiophare omnidirectionnel VHF) est une direction depuis la '
                              'station, généralement référencée au nord magnétique de la station. Un avion à '
                              'l’est sur le radial 090 peut suivre une route 270 vers la station : radial et '
                              'route suivie sont différents. Le cap dépend aussi du vent. Ici, tous les angles '
                              'utilisent la même référence magnétique, sans écart de déclinaison entre avion et '
                              'station. Identifier la station, vérifier sa disponibilité et la validité des '
                              'indications avant emploi. L’identifier, c’est écouter son indicatif morse et le '
                              'comparer à celui de la carte : ni la fréquence affichée, ni une distance '
                              'plausible ne le remplacent.\n'
                              '\n'
                              '### Dessiner avant de choisir un cap\n'
                              "Tracer d'abord station → avion : c'est le radial. Inverser cette direction donne "
                              'la route vers la station : ajouter 180° ou les retirer, pour rester entre 001 et '
                              '360. Le cap peut être différent pour corriger le vent ; il ne redéfinit pas le '
                              "radial sur lequel l'avion se trouve. Un même cap est compatible avec plusieurs "
                              'positions autour de la station.\n'
                              '\n'
                              '**Méthode guidée :** marquer la position, tracer la route souhaitée, puis '
                              'seulement envisager le cap de correction. Avec le vent inconnu, on peut '
                              'déterminer une route géométrique sans déterminer le cap nécessaire.',
                   'content_en': 'A VOR (VHF omnidirectional range) radial is a direction from the station, '
                                 'normally referenced to station magnetic north. An aircraft east of the station '
                                 'on radial 090 can track 270 towards it: radial and flown course differ. '
                                 'Heading also depends on wind. Here, all angles use the same magnetic '
                                 'reference, with no variation difference between aircraft and station. Identify '
                                 'the station and check availability and indication validity before use. '
                                 'Identifying it means listening to its Morse identifier and comparing it with '
                                 'the chart: neither the selected frequency nor a plausible distance replaces '
                                 'this.\n'
                                 '\n'
                                 '### Draw before choosing a heading\n'
                                 'First draw station → aircraft: that is the radial. Reverse that direction to '
                                 'obtain the inbound course: add or subtract 180°, to stay between 001 and 360. '
                                 'Heading may differ to correct for wind; it does not redefine the radial '
                                 'occupied. The same heading is compatible with several positions around the '
                                 'station.\n'
                                 '\n'
                                 '**Guided method:** mark position, draw the intended track, then consider a '
                                 'wind-correction heading. With wind unknown, a geometric course can be '
                                 'determined without determining the required heading.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_001_C02',
                   'title': 'Interpréter TO/FROM',
                   'title_en': 'Interpret TO/FROM',
                   'content': 'Sur le radial 090 et exactement sur l’axe, OBS 090 (l’OBS est le bouton qui '
                              'sélectionne la route) donne FROM ; OBS 270 donne TO, avec un signal valide et '
                              'hors zone d’ambiguïté : près de la verticale de la station, ou par son travers (à '
                              '90° de la route sélectionnée), l’indication n’est pas fiable. TO/FROM se rapporte '
                              'à la route sélectionnée et à la position, pas au cap instantané. Une aiguille '
                              'centrée ne prouve donc pas que l’avion se dirige vers la station. Vérifier '
                              'ensemble route sélectionnée, drapeau TO/FROM, position et suivi de route. Ne pas '
                              'déduire une autorisation de procédure de la seule présence d’un signal.\n'
                              '\n'
                              '### Ce que TO/FROM compare\n'
                              "Sur l'axe sélectionné et hors ambiguïté, TO signifie que suivre la direction "
                              'sélectionnée conduirait vers la station ; FROM correspond à la direction qui en '
                              'éloigne. La question porte sur cette géométrie, pas sur ce que fait réellement '
                              "l'avion. Changer seulement le cap ne change pas immédiatement la position ni "
                              "l'OBS ; inverser l'OBS peut en revanche inverser TO/FROM à position fixe.\n"
                              '\n'
                              "Une aiguille centrée situe l'avion sur la ligne sélectionnée ; elle ne prouve ni "
                              "le sens de déplacement ni l'identité de la station.",
                   'content_en': 'On radial 090 and exactly on the course line, OBS 090 (the OBS is the knob '
                                 'that selects the course) gives FROM; OBS 270 gives TO, with a valid signal and '
                                 'outside the ambiguity areas: close to overhead the station, or abeam it (90° '
                                 'from the selected course), the indication is unreliable. TO/FROM relates to '
                                 'selected course and position, not instantaneous heading. A centred needle '
                                 'therefore does not prove the aircraft is moving towards the station. '
                                 'Cross-check selected course, TO/FROM flag, position and tracking. Signal '
                                 'reception alone does not authorise a procedure.\n'
                                 '\n'
                                 '### What TO/FROM compares\n'
                                 'On the selected line and outside ambiguity areas, TO means following the '
                                 'selected direction would lead towards the station; FROM corresponds to the '
                                 'direction leading away. This describes geometry, not actual aircraft movement. '
                                 'Changing heading alone does not immediately change position or OBS; reversing '
                                 'OBS can reverse TO/FROM at fixed position.\n'
                                 '\n'
                                 'A centred needle places the aircraft on the selected line; it proves neither '
                                 'direction of motion nor station identity.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_001_C03',
                   'title': 'Calculer la distance oblique',
                   'title_en': 'Calculate slant range',
                   'content': 'Le DME (équipement de mesure de distance) mesure la distance oblique entre les '
                              'antennes. Dans le modèle géométrique local : s² = d² + h², avec s distance DME, d '
                              'distance horizontale et h différence de hauteur entre avion et station, toutes '
                              'dans la même unité. Exemple : d = 3,1 NM et h = 0,85 NM donnent s ≈ 3,214 NM, '
                              'arrondi au millième. À la verticale, s = h, pas zéro. Pour convertir la hauteur, '
                              'utiliser 1 NM = 6 076 ft environ ; soustraire l’altitude de la station à celle de '
                              'l’avion.\n'
                              '\n'
                              '### Retrouver la distance horizontale\n'
                              "La distance oblique est l'hypoténuse, donc jamais plus petite que la hauteur "
                              'relative dans ce modèle. Pour chercher la distance horizontale : d = √(s² − h²), '
                              'après conversion de h en NM. Soustraire directement h à s traite à tort un '
                              'triangle comme une ligne.\n'
                              '\n'
                              'Exemple guidé ci-dessus : 3,1² + 0,85² = 9,61 + 0,7225 = 10,3325 ; s = √10,3325 ≈ '
                              '3,214 NM. Pour vérifier sans perdre de précision, conserver s² = 10,3325 : '
                              '10,3325 − 0,7225 = 9,61, puis √9,61 = 3,1 NM. Ne pas réinjecter une distance '
                              'prématurément arrondie comme si elle était exacte. La hauteur relative vient de '
                              "l'altitude avion moins l'altitude de la station, pas de l'altitude AMSL seule. On "
                              'suppose ici les altitudes exactes et de même référence, et on néglige la courbure '
                              'terrestre. Un nombre négatif sous la racine signale une donnée fausse, pas une '
                              'distance horizontale négative.',
                   'content_en': 'DME (distance measuring equipment) measures slant range between antennas. In '
                                 'the local geometric model: s² = d² + h², where s is DME range, d horizontal '
                                 'distance and h aircraft-to-station height difference, all in the same unit. '
                                 'Example: d = 3.1 NM and h = 0.85 NM give s ≈ 3.214 NM, rounded to three '
                                 'decimal places. Directly overhead, s = h, not zero. For height conversion use '
                                 'approximately 1 NM = 6,076 ft; subtract station elevation from aircraft '
                                 'altitude.\n'
                                 '\n'
                                 '### Recover horizontal distance\n'
                                 'Slant range is the hypotenuse, so it cannot be smaller than relative height in '
                                 'this model. To find horizontal distance: d = √(s² − h²), after converting h to '
                                 'NM. Directly subtracting h from s treats a triangle as a straight line.\n'
                                 '\n'
                                 'For the worked example above: 3.1² + 0.85² = 9.61 + 0.7225 = 10.3325; s = '
                                 '√10.3325 ≈ 3.214 NM. Check without losing precision by retaining s² = 10.3325: '
                                 '10.3325 − 0.7225 = 9.61, then √9.61 = 3.1 NM. Do not feed a prematurely '
                                 'rounded distance back into the calculation as if exact. Relative height is '
                                 'aircraft altitude minus station elevation, not AMSL altitude alone. Altitudes '
                                 'are assumed exact here, with the same reference, and Earth curvature is '
                                 'neglected. A negative number under the root means one input is wrong, not a '
                                 'negative horizontal distance.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_001_C04',
                   'title': 'Reconnaître les limites',
                   'title_en': 'Recognise limitations',
                   'content': 'L’écart entre distance oblique et horizontale est surtout sensible près de la '
                              'verticale et à grande hauteur relative. Le DME ne donne pas un cap. La vitesse '
                              'sol affichée par un DME vient de la variation de distance : elle peut être '
                              'inférieure à la vitesse sol réelle, et elle est nulle sur un arc DME, où l’avion '
                              'avance sans se rapprocher. Loin de la station, si la route fait un angle avec la '
                              'direction de celle-ci, le DME n’affiche que la part dirigée vers elle : vitesse '
                              'sol × cosinus de l’angle. Même en route vers la station, l’effet de distance '
                              'oblique devient important près de celle-ci. Un DME d’approche peut être installé '
                              'ailleurs qu’au seuil : utiliser la référence publiée. Les principes techniques '
                              'sont universels ; les procédures et autorisations restent celles du cadre EASA et '
                              'des publications applicables.\n'
                              '\n'
                              '### Interpréter un rapprochement et une référence\n'
                              'À hauteur constante, approcher la station réduit la distance horizontale, mais la '
                              'composante verticale subsiste : le DME ne tend pas vers zéro au passage à la '
                              "verticale. Pour une même hauteur, son écart relatif à l'horizontale devient plus "
                              'important près de la station.\n'
                              '\n'
                              'Le déplacement tangent à un arc peut laisser la distance constante : variation '
                              "DME faible et vitesse sol élevée peuvent coexister. Il faut d'autres informations "
                              "pour déduire la vitesse sol. Enfin, pour passer d'une distance station à une "
                              'distance seuil, placer les points sur un croquis et traiter la hauteur ; '
                              "n'appliquer aucun décalage fixe sans géométrie et référence publiées. Une "
                              'identification incorrecte ne devient pas correcte parce que la distance paraît '
                              'plausible.',
                   'content_en': 'Slant-versus-horizontal difference is most noticeable near overhead and at '
                                 'large relative height. DME does not provide heading. The groundspeed shown by '
                                 'a DME comes from the change in distance: it can be lower than the actual '
                                 'groundspeed, and it is zero on a DME arc, where the aircraft moves without '
                                 'getting closer. Far from the station, if the track makes an angle with the '
                                 'direction of the station, the DME shows only the part directed towards it: '
                                 'groundspeed × cosine of the angle. Even when tracking towards the station, '
                                 'slant geometry matters close to it. An approach DME may be located away from '
                                 'the threshold: use the published reference. Technical principles are '
                                 'universal; procedures and approvals remain those of the EASA framework and '
                                 'applicable publications.\n'
                                 '\n'
                                 '### Interpret closure and reference\n'
                                 'At constant height, approaching the station reduces horizontal distance but '
                                 'the vertical component remains: DME does not tend to zero directly overhead. '
                                 'For the same height, its relative difference from horizontal distance grows '
                                 'near the station.\n'
                                 '\n'
                                 'Tangential motion along an arc can leave range unchanged: low DME range rate '
                                 'can coexist with high groundspeed. Other information is needed to infer '
                                 'groundspeed. Finally, to convert station distance into threshold distance, '
                                 'plot the points and account for height; apply no fixed offset without geometry '
                                 'and a published reference. Incorrect identification does not become correct '
                                 'because range looks plausible.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_062_001_C03',
                    'concept_title': 'Calculer la distance oblique',
                    'level': 3,
                    'question': 'L’annexe donne la distance DME, l’altitude de l’avion et celle de la station (1 '
                                'NM = 6 076 ft). À quelle distance horizontale de la station êtes-vous ?',
                    'question_en': 'The appendix gives the DME distance, the aircraft altitude and the station '
                                   'elevation (1 NM = 6,076 ft). What is your horizontal distance from the '
                                   'station?',
                    'options': ['2,6 NM', '2,79 NM', '2,4 NM', '1,6 NM'],
                    'options_en': ['2.6 NM', '2.79 NM', '2.4 NM', '1.6 NM'],
                    'correct_answer': '2,4 NM',
                    'explanation': 'Hauteur au-dessus de la station : 6 876 − 800 = 6 076 ft, soit 1 NM. '
                                   'Distance horizontale : √(2,6² − 1²) = √5,76 = 2,4 NM. 2,6 est la distance '
                                   'oblique, celle que le DME affiche ; 1,6 soustrait les longueurs au lieu des '
                                   'carrés ; 2,79 ajoute les carrés.',
                    'explanation_en': 'Height above the station: 6,876 − 800 = 6,076 ft, or 1 NM. Horizontal '
                                      'distance: √(2.6² − 1²) = √5.76 = 2.4 NM. 2.6 is the slant range, the one '
                                      'the DME shows; 1.6 subtracts the lengths instead of the squares; 2.79 '
                                      'adds the squares.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C01',
                    'concept_title': 'Radial et route vers la station',
                    'level': 3,
                    'question': 'Vous êtes sur le radial 225 d’un VOR. Quelle route magnétique mène vers la '
                                'station ?',
                    'question_en': 'You are on the 225 radial of a VOR. Which magnetic course leads to the '
                                   'station?',
                    'options': ['045°', '225°', '135°', '315°'],
                    'options_en': ['045°', '225°', '135°', '315°'],
                    'correct_answer': '045°',
                    'explanation': 'Un radial part de la station : pour y aller, prenez la direction opposée, '
                                   '225 − 180 = 045. 225 vous en éloigne ; 135 et 315 ne font qu’un quart de '
                                   'tour. Le cap à prendre dépend en plus du vent.',
                    'explanation_en': 'A radial starts from the station: to go there, take the opposite '
                                      'direction, 225 − 180 = 045. 225 takes you away from it; 135 and 315 are '
                                      'only a quarter-turn. The heading to fly also depends on the wind.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C01',
                    'concept_title': 'Radial et route vers la station',
                    'level': 3,
                    'question': 'Le VOR est identifié, l’aiguille est centrée, l’OBS est sur 315 et l’indicateur '
                                'affiche FROM. Que savez-vous avec certitude ?',
                    'question_en': 'The VOR is identified, the needle is centred, the OBS is set to 315 and the '
                                   'indicator shows FROM. What do you know for certain?',
                    'options': ['Votre route sol est 315°',
                                'Vous êtes sur le radial 315',
                                'Vous êtes sur le radial 135',
                                'Votre cap est 135°'],
                    'options_en': ['Your ground track is 315°',
                                   'You are on the 315 radial',
                                   'You are on the 135 radial',
                                   'Your heading is 135°'],
                    'correct_answer': 'Vous êtes sur le radial 315',
                    'explanation': 'Aiguille centrée, OBS 315 et FROM : vous êtes sur le radial 315. Avec TO, ce '
                                   'serait le radial opposé, 135. Le VOR ne connaît ni votre route ni votre cap '
                                   ': vous pouvez couper ce radial sans le suivre. 135° est la route qui '
                                   'ramènerait à la station, pas un cap que l’instrument vous attribue.',
                    'explanation_en': 'Needle centred, OBS 315 and FROM: you are on the 315 radial. With TO, it '
                                      'would be the opposite radial, 135. The VOR knows neither your track nor '
                                      'your heading: you may be crossing this radial without following it. 135° '
                                      'is the course that would lead back to the station, not a heading the '
                                      'instrument assigns to you.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C01',
                    'concept_title': 'Radial et route vers la station',
                    'level': 3,
                    'question': 'Vous suivez la route magnétique 130 vers un VOR ; à cause du vent, votre cap '
                                'est 125. Quels sont, dans cet ordre, votre radial et votre route sol ?',
                    'question_en': 'You are tracking 130 magnetic towards a VOR; because of the wind, your '
                                   'heading is 125. What are, in this order, your radial and your ground track?',
                    'options': ['130 / 130', '305 / 125', '310 / 125', '310 / 130'],
                    'options_en': ['130 / 130', '305 / 125', '310 / 125', '310 / 130'],
                    'correct_answer': '310 / 130',
                    'explanation': 'Vous allez vers la station sur la route 130 : vous êtes donc sur le radial '
                                   'opposé, 310. La route sol reste 130, car le cap 125 ne fait que compenser le '
                                   'vent. 130/130 confond radial et route ; 305/125 part du cap ; 310/125 prend '
                                   'le cap pour la route.',
                    'explanation_en': 'You are going towards the station on track 130: you are therefore on the '
                                      'opposite radial, 310. Ground track remains 130, because heading 125 only '
                                      'compensates for the wind. 130/130 confuses radial with track; 305/125 '
                                      'starts from heading; 310/125 takes heading for track.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C02',
                    'concept_title': 'Interpréter TO/FROM',
                    'level': 3,
                    'question': 'Vous êtes sur le radial 055, l’OBS est sur 235 et l’aiguille est centrée. Votre '
                                'cap est momentanément 060. Qu’affiche l’indicateur, et pourquoi ?',
                    'question_en': 'You are on the 055 radial, the OBS is set to 235 and the needle is centred. '
                                   'Your heading is momentarily 060. What does the indicator show, and why?',
                    'options': ['FROM, car l’avion s’éloigne de la station',
                                'TO, car l’avion se rapproche de la station',
                                'TO, car la route sélectionnée mène à la station',
                                'FROM, car la route sélectionnée part de la station'],
                    'options_en': ['FROM, because the aircraft is moving away from the station',
                                   'TO, because the aircraft is getting closer to the station',
                                   'TO, because the selected course leads to the station',
                                   'FROM, because the selected course starts from the station'],
                    'correct_answer': 'TO, car la route sélectionnée mène à la station',
                    'explanation': '235 est l’opposé de 055 : suivre la route sélectionnée mènerait à la '
                                   'station, donc TO. L’indicateur ne tient compte que de votre position et de '
                                   'l’OBS, jamais du cap. Au cap 060, vous vous éloignez de la station, et TO '
                                   'reste pourtant affiché : déduire l’indication du mouvement de l’avion est '
                                   'l’erreur la plus fréquente. FROM s’afficherait avec l’OBS sur 055.',
                    'explanation_en': '235 is the opposite of 055: following the selected course would lead to '
                                      'the station, hence TO. The indicator only takes account of your position '
                                      'and the OBS, never of heading. On heading 060 you are moving away from '
                                      'the station, and yet TO stays displayed: deducing the indication from the '
                                      'movement of the aircraft is the most common error. FROM would be shown '
                                      'with the OBS on 055.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C02',
                    'concept_title': 'Interpréter TO/FROM',
                    'level': 3,
                    'question': 'Vous êtes sur le radial 145. Vous réglez l’OBS sur 325, puis sur 145 ; '
                                'l’aiguille est centrée les deux fois. Qu’affiche l’indicateur ?',
                    'question_en': 'You are on the 145 radial. You set the OBS to 325, then to 145; the needle '
                                   'is centred both times. What does the indicator show?',
                    'options': ['FROM puis FROM', 'TO puis FROM', 'FROM puis TO', 'TO puis TO'],
                    'options_en': ['FROM then FROM', 'TO then FROM', 'FROM then TO', 'TO then TO'],
                    'correct_answer': 'TO puis FROM',
                    'explanation': '325 est la route vers la station : TO. 145 est la route qui s’en éloigne : '
                                   'FROM. Vous n’avez pas bougé, mais la route sélectionnée s’est inversée, donc '
                                   'l’indication aussi. Deux indications identiques oublient cette inversion ; '
                                   'FROM puis TO intervertit les deux routes.',
                    'explanation_en': '325 is the course to the station: TO. 145 is the course away from it: '
                                      'FROM. You have not moved, but the selected course has been reversed, and '
                                      'so has the indication. Two identical indications forget this reversal; '
                                      'FROM then TO swaps the two courses.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C02',
                    'concept_title': 'Interpréter TO/FROM',
                    'level': 3,
                    'question': 'Vous volez au cap 020 vers un VOR : OBS sur 020, indicateur TO, aiguille '
                                'centrée, vent nul. Vous faites demi-tour et suivez le même axe au cap 200, sans '
                                'toucher à l’OBS. Une fois revenu sur l’axe, qu’affiche l’indicateur, et que '
                                'fait la distance à la station ?',
                    'question_en': 'You are flying heading 020 towards a VOR: OBS on 020, indicator TO, needle '
                                   'centred, no wind. You reverse course and follow the same line on heading '
                                   '200, without touching the OBS. Once back on the line, what does the '
                                   'indicator show, and what does the distance to the station do?',
                    'options': ['TO, et la distance augmente',
                                'FROM, et la distance augmente',
                                'TO, et la distance diminue',
                                'FROM, et la distance diminue'],
                    'options_en': ['TO, and the distance increases',
                                   'FROM, and the distance increases',
                                   'TO, and the distance decreases',
                                   'FROM, and the distance decreases'],
                    'correct_answer': 'TO, et la distance augmente',
                    'explanation': 'Vous êtes toujours sur le radial 200, avec l’OBS sur 020 : la route '
                                   'sélectionnée mène encore à la station, donc TO. Le cap n’entre pas dans '
                                   'cette indication. Mais au cap 200 vous vous éloignez : la distance augmente. '
                                   'FROM croit que l’indicateur suit le demi-tour ; une distance qui diminue '
                                   'croit que TO veut dire « l’avion se rapproche ».',
                    'explanation_en': 'You are still on the 200 radial, with the OBS on 020: the selected course '
                                      'still leads to the station, hence TO. Heading plays no part in this '
                                      'indication. But on heading 200 you are moving away: the distance '
                                      'increases. FROM assumes that the indicator follows the course reversal; a '
                                      'decreasing distance assumes that TO means “the aircraft is getting '
                                      'closer”.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C03',
                    'concept_title': 'Calculer la distance oblique',
                    'level': 3,
                    'question': 'Vous passez à 5 278 ft AMSL à la verticale d’une station DME située à 2 240 ft '
                                'AMSL (1 NM = 6 076 ft). Quelle distance lisez-vous ?',
                    'question_en': 'You pass at 5,278 ft AMSL directly overhead a DME station located at 2,240 '
                                   'ft AMSL (1 NM = 6,076 ft). What distance do you read?',
                    'options': ['0,87 NM', '1,24 NM', '0 NM', '0,50 NM'],
                    'options_en': ['0.87 NM', '1.24 NM', '0 NM', '0.50 NM'],
                    'correct_answer': '0,50 NM',
                    'explanation': 'À la verticale, le DME affiche votre hauteur au-dessus de la station : 5 278 '
                                   '− 2 240 = 3 038 ft, soit 0,50 NM. 0,87 oublie l’altitude de la station, 1,24 '
                                   'l’ajoute. Zéro est la distance horizontale, pas la distance oblique '
                                   'affichée.',
                    'explanation_en': 'Overhead, the DME shows your height above the station: 5,278 − 2,240 = '
                                      '3,038 ft, or 0.50 NM. 0.87 forgets the station elevation, 1.24 adds it. '
                                      'Zero is the horizontal distance, not the slant range shown.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C03',
                    'concept_title': 'Calculer la distance oblique',
                    'level': 3,
                    'question': 'Le DME affiche 6,5 NM et vous volez 2,5 NM plus haut que la station. Quelle est '
                                'votre distance horizontale à la station ?',
                    'question_en': 'The DME reads 6.5 NM and you are flying 2.5 NM higher than the station. What '
                                   'is your horizontal distance from the station?',
                    'options': ['9 NM', '6 NM', '4 NM', '6,96 NM'],
                    'options_en': ['9 NM', '6 NM', '4 NM', '6.96 NM'],
                    'correct_answer': '6 NM',
                    'explanation': '√(6,5² − 2,5²) = √36 = 6 NM. 4 soustrait les longueurs, 9 les ajoute, 6,96 '
                                   'ajoute leurs carrés. Contrôle rapide : la distance horizontale ne dépasse '
                                   'jamais la distance affichée.',
                    'explanation_en': '√(6.5² − 2.5²) = √36 = 6 NM. 4 subtracts the lengths, 9 adds them, 6.96 '
                                      'adds their squares. Quick check: horizontal distance never exceeds the '
                                      'distance shown.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C03',
                    'concept_title': 'Calculer la distance oblique',
                    'level': 3,
                    'question': 'Vous relevez la distance DME et votre hauteur au-dessus de la station. Lequel '
                                'de ces relevés est impossible, donc signe d’une donnée fausse ?',
                    'question_en': 'You note the DME distance and your height above the station. Which of these '
                                   'readings is impossible, and therefore a sign of a wrong figure?',
                    'options': ['DME 1,9 NM, hauteur 1,2 NM',
                                'DME 1,2 NM, hauteur 1,2 NM',
                                'DME 0,7 NM, hauteur 1,2 NM',
                                'DME 1,9 NM, hauteur 0,7 NM'],
                    'options_en': ['DME 1.9 NM, height 1.2 NM',
                                   'DME 1.2 NM, height 1.2 NM',
                                   'DME 0.7 NM, height 1.2 NM',
                                   'DME 1.9 NM, height 0.7 NM'],
                    'correct_answer': 'DME 0,7 NM, hauteur 1,2 NM',
                    'explanation': 'Le DME mesure la distance oblique, le plus grand côté du triangle : elle ne '
                                   'peut pas être plus petite que votre hauteur au-dessus de la station. Avec '
                                   '0,7 et 1,2 NM, 0,7² − 1,2² est négatif : une des deux données est fausse. '
                                   '1,2 et 1,2 NM est possible : vous êtes à la verticale. Les deux autres '
                                   'relevés donnent une distance horizontale d’environ 1,5 et 1,8 NM.',
                    'explanation_en': 'The DME measures slant range, the longest side of the triangle: it cannot '
                                      'be smaller than your height above the station. With 0.7 and 1.2 NM, 0.7² '
                                      '− 1.2² is negative: one of the two figures is wrong. 1.2 and 1.2 NM is '
                                      'possible: you are overhead. The other two readings give a horizontal '
                                      'distance of about 1.5 and 1.8 NM.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C03',
                    'concept_title': 'Calculer la distance oblique',
                    'level': 3,
                    'question': 'Vous volez à 10 500 ft AMSL et la station DME est à 1 386 ft AMSL (1 NM = 6 076 '
                                'ft). À quelle hauteur au-dessus de la station êtes-vous, en NM ?',
                    'question_en': 'You are flying at 10,500 ft AMSL and the DME station is at 1,386 ft AMSL (1 '
                                   'NM = 6,076 ft). How high above the station are you, in NM?',
                    'options': ['1,73 NM', '1,96 NM', '0,23 NM', '1,50 NM'],
                    'options_en': ['1.73 NM', '1.96 NM', '0.23 NM', '1.50 NM'],
                    'correct_answer': '1,50 NM',
                    'explanation': '(10 500 − 1 386) / 6 076 = 9 114 / 6 076 = 1,50 NM. C’est cette hauteur qui '
                                   'sert à calculer la distance horizontale. 1,73 oublie l’altitude de la '
                                   'station, 1,96 l’ajoute, 0,23 ne convertit qu’elle.',
                    'explanation_en': '(10,500 − 1,386) / 6,076 = 9,114 / 6,076 = 1.50 NM. This is the height '
                                      'used to calculate horizontal distance. 1.73 forgets the station '
                                      'elevation, 1.96 adds it, 0.23 converts that elevation alone.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C04',
                    'concept_title': 'Reconnaître les limites',
                    'level': 3,
                    'question': 'Vous volez à 1 NM de hauteur au-dessus d’une station DME. De combien la '
                                'distance affichée dépasse-t-elle la distance horizontale, à 10 NM puis à 1 NM '
                                'de la station ?',
                    'question_en': 'You are flying at a height of 1 NM above a DME station. By how much does the '
                                   'distance shown exceed the horizontal distance, at 10 NM then at 1 NM from '
                                   'the station?',
                    'options': ['0,05 NM puis 0,41 NM',
                                '0,41 NM puis 0,05 NM',
                                '0,41 NM puis 0,41 NM',
                                '0,05 NM puis 0,05 NM'],
                    'options_en': ['0.05 NM then 0.41 NM',
                                   '0.41 NM then 0.05 NM',
                                   '0.41 NM then 0.41 NM',
                                   '0.05 NM then 0.05 NM'],
                    'correct_answer': '0,05 NM puis 0,41 NM',
                    'explanation': 'À 10 NM : √(10² + 1²) = 10,05 NM, soit 0,05 NM de trop. À 1 NM : √(1² + 1²) '
                                   '= 1,41 NM, soit 0,41 NM de trop. La hauteur pèse d’autant plus que la '
                                   'distance horizontale est petite ; loin de la station, l’écart devient '
                                   'négligeable. Un écart constant oublie que l’on ajoute des carrés, pas des '
                                   'longueurs ; l’ordre inverse suppose que l’écart grandit avec la distance.',
                    'explanation_en': 'At 10 NM: √(10² + 1²) = 10.05 NM, i.e. 0.05 NM too much. At 1 NM: √(1² + '
                                      '1²) = 1.41 NM, i.e. 0.41 NM too much. Height matters all the more as the '
                                      'horizontal distance is small; far from the station, the difference '
                                      'becomes negligible. A constant difference forgets that squares are added, '
                                      'not lengths; the reverse order assumes that the difference grows with '
                                      'distance.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C04',
                    'concept_title': 'Reconnaître les limites',
                    'level': 3,
                    'question': 'Votre vitesse sol est de 150 kt. Votre route fait un angle de 60° avec la '
                                'direction de la station DME, dont vous êtes encore loin (sin 60° = 0,87 ; cos '
                                '60° = 0,5). Quelle vitesse sol le DME affiche-t-il ?',
                    'question_en': 'Your groundspeed is 150 kt. Your track makes an angle of 60° with the '
                                   'direction of the DME station, which is still far away (sin 60° = 0.87; cos '
                                   '60° = 0.5). What groundspeed does the DME show?',
                    'options': ['150 kt', '130 kt', '75 kt', '0 kt'],
                    'options_en': ['150 kt', '130 kt', '75 kt', '0 kt'],
                    'correct_answer': '75 kt',
                    'explanation': 'Le DME calcule la vitesse à partir de la variation de distance : il ne voit '
                                   'que la part dirigée vers la station, 150 × cos 60° = 75 kt. 130 kt prend le '
                                   'sinus, c’est-à-dire la part perpendiculaire ; 150 kt n’est affiché que si '
                                   'vous allez droit vers la station ou en venez ; 0 kt est le cas d’un arc DME, '
                                   'où la distance ne change pas.',
                    'explanation_en': 'The DME works out speed from the change in distance: it sees only the '
                                      'part directed towards the station, 150 × cos 60° = 75 kt. 130 kt uses the '
                                      'sine, that is, the perpendicular part; 150 kt is shown only if you fly '
                                      'straight to or from the station; 0 kt is the case of a DME arc, where the '
                                      'distance does not change.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C04',
                    'concept_title': 'Reconnaître les limites',
                    'level': 3,
                    'question': 'En finale, le DME affiche 5,2 NM, comptés jusqu’à son antenne, placée dans '
                                'l’axe de la piste, 0,8 NM après le seuil. Sans tenir compte de la hauteur, à '
                                'quelle distance du seuil êtes-vous ?',
                    'question_en': 'On final, the DME reads 5.2 NM, measured to its antenna, which stands on the '
                                   'runway axis 0.8 NM beyond the threshold. Ignoring height, how far are you '
                                   'from the threshold?',
                    'options': ['4,4 NM', '6,0 NM', '5,2 NM', '0,8 NM'],
                    'options_en': ['4.4 NM', '6.0 NM', '5.2 NM', '0.8 NM'],
                    'correct_answer': '4,4 NM',
                    'explanation': 'Les 5,2 NM vont de l’avion à l’antenne, placée après le seuil : retirez les '
                                   '0,8 NM entre le seuil et l’antenne, soit 4,4 NM. 6,0 les ajoute ; 5,2 oublie '
                                   'le décalage ; 0,8 n’est que la distance du seuil à l’antenne. La carte '
                                   'd’approche dit où se trouve le DME et d’où se compte sa distance.',
                    'explanation_en': 'The 5.2 NM run from the aircraft to the antenna, located beyond the '
                                      'threshold: subtract the 0.8 NM between threshold and antenna, giving 4.4 '
                                      'NM. 6.0 adds them; 5.2 forgets the offset; 0.8 is only the '
                                      'threshold-to-antenna distance. The approach chart shows where the DME is '
                                      'and where its distance is measured from.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_001_C04',
                    'concept_title': 'Reconnaître les limites',
                    'level': 3,
                    'question': 'Vous réglez un VOR/DME avant de l’utiliser. Qu’est-ce qui confirme que vous '
                                'recevez bien la station de la carte ?',
                    'question_en': 'You tune a VOR/DME before using it. What confirms that you are receiving the '
                                   'station shown on the chart?',
                    'options': ['Une distance DME plausible pour votre position',
                                'Un indicatif morse identique à celui de la carte',
                                'Une fréquence affichée identique à celle de la carte',
                                'Une aiguille stable et un drapeau TO ou FROM visible'],
                    'options_en': ['A DME distance that is plausible for your position',
                                   'A Morse identifier identical to the one on the chart',
                                   'A selected frequency identical to the one on the chart',
                                   'A steady needle and a visible TO or FROM flag'],
                    'correct_answer': 'Un indicatif morse identique à celui de la carte',
                    'explanation': 'Seul l’indicatif est émis par la station elle-même. La fréquence affichée '
                                   'montre ce que vous avez réglé, pas ce que vous recevez : une autre station '
                                   'peut utiliser la même. Une distance plausible et une aiguille stable '
                                   'montrent qu’un signal est reçu, sans dire lequel. Si l’indicatif est '
                                   'différent ou absent, n’utilisez pas la station : vérifiez la fréquence et la '
                                   'carte.',
                    'explanation_en': 'Only the identifier is transmitted by the station itself. The selected '
                                      'frequency shows what you set, not what you are receiving: another station '
                                      'may use the same one. A plausible distance and a steady needle show that '
                                      'a signal is received, without saying which. If the identifier is '
                                      'different or missing, do not use the station: check the frequency and the '
                                      'chart.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'}]}
    save(data)
    path = ROOT / 'content/fr/ir/navigation/IR_062_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for field in ('question', 'question_en'):
        lang = 'en/' if field.endswith('_en') else ''
        result['questions'][0][field] += f'\n\n![IR_062_001](/illustrations/{lang}ir-062-001-exercise.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
