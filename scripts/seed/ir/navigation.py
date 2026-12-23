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
                                   'alt': 'À gauche, un avion à l’est d’un VOR est sur le radial 090 et suit '
                                          'la route 270 au cap 280. À droite, un triangle : 3,1 NM au sol, '
                                          '0,85 NM de hauteur, 3,2 NM lus au DME.',
                                   'alt_en': 'Left, an aircraft east of a VOR is on radial 090 and flies track '
                                             '270 on heading 280. Right, a triangle: 3.1 NM over the ground, '
                                             '0.85 NM of height, 3.2 NM read on the DME.'}},
     'concepts': [{'concept_id': 'IR_062_001_C01',
                   'title': 'Radial et route vers la station',
                   'title_en': 'Radial and course to the station',
                   'content': '![IR_062_001](/illustrations/ir-062-001.svg)\n'
                              '\n'
                              'Un radial VOR est une direction depuis la station, généralement référencée au '
                              'nord magnétique de la station. Un avion à l’est sur le radial 090 peut suivre une '
                              'route 270 vers la station : radial et route suivie sont différents. Le cap dépend '
                              'aussi du vent. Ici, tous les angles utilisent la même référence magnétique, sans '
                              'écart de déclinaison entre avion et station. Identifier la station, vérifier sa '
                              'disponibilité et la validité des indications avant emploi.\n'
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
                   'content_en': '![IR_062_001](/illustrations/en/ir-062-001.svg)\n'
                                 '\n'
                                 'A VOR radial is a direction from the station, normally referenced to station '
                                 'magnetic north. An aircraft east of the station on radial 090 can track 270 '
                                 'towards it: radial and flown course differ. Heading also depends on wind. '
                                 'Here, all angles use the same magnetic reference, with no variation difference '
                                 'between aircraft and station. Identify the station and check availability and '
                                 'indication validity before use.\n'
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
                   'content': 'Sur le radial 090 et exactement sur l’axe, OBS 090 donne FROM ; OBS 270 donne TO, '
                              'avec un signal valide et hors zone d’ambiguïté : près de la verticale de la '
                              'station, ou par son travers (à 90° de la route sélectionnée), l’indication n’est '
                              'pas fiable. TO/FROM se rapporte à la route sélectionnée et à la position, pas au '
                              'cap instantané. Une aiguille centrée ne prouve donc pas que l’avion se dirige '
                              'vers la station. Vérifier ensemble route sélectionnée, drapeau TO/FROM, position '
                              'et suivi de route. Ne pas déduire une autorisation de procédure de la seule '
                              'présence d’un signal.\n'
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
                   'content_en': 'On radial 090 and exactly on the course line, OBS 090 gives FROM; OBS 270 '
                                 'gives TO, with a valid signal and outside the ambiguity areas: close to '
                                 'overhead the station, or abeam it (90° from the selected course), the '
                                 'indication is unreliable. TO/FROM relates to selected course and position, not '
                                 'instantaneous heading. A centred needle therefore does not prove the aircraft '
                                 'is moving towards the station. Cross-check selected course, TO/FROM flag, '
                                 'position and tracking. Signal reception alone does not authorise a procedure.\n'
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
                   'content': 'Le DME mesure la distance oblique entre les antennes. Dans le modèle géométrique '
                              'local : s² = d² + h², avec s distance DME, d distance horizontale et h différence '
                              'de hauteur entre avion et station, toutes dans la même unité. Exemple : d = 3,1 '
                              'NM et h = 0,85 NM donnent s ≈ 3,214 NM, arrondi au millième. À la verticale, s = '
                              'h, pas zéro. Pour convertir la hauteur, utiliser 1 NM = 6 076 ft environ ; '
                              'soustraire l’altitude de la station à celle de l’avion.\n'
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
                   'content_en': 'DME measures slant range between antennas. In the local geometric model: s² = '
                                 'd² + h², where s is DME range, d horizontal distance and h aircraft-to-station '
                                 'height difference, all in the same unit. Example: d = 3.1 NM and h = 0.85 NM '
                                 'give s ≈ 3.214 NM, rounded to three decimal places. Directly overhead, s = h, '
                                 'not zero. For height conversion use approximately 1 NM = 6,076 ft; subtract '
                                 'station elevation from aircraft altitude.\n'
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
                              'avance sans se rapprocher. Même en route vers la station, l’effet de distance '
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
                              'plausible.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 062 comporte 44 questions en 60 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Slant-versus-horizontal difference is most noticeable near overhead and at '
                                 'large relative height. DME does not provide heading. The groundspeed shown by '
                                 'a DME comes from the change in distance: it can be lower than the actual '
                                 'groundspeed, and it is zero on a DME arc, where the aircraft moves without '
                                 'getting closer. Even when tracking towards the station, slant geometry matters '
                                 'close to it. An approach DME may be located away from the threshold: use the '
                                 'published reference. Technical principles are universal; procedures and '
                                 'approvals remain those of the EASA framework and applicable publications.\n'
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
                                 'because range looks plausible.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 062 has 44 questions in 60 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_062_001_C03',
                    'concept_title': 'Calculer la distance oblique',
                    'level': 3,
                    'question': 'L’annexe donne la distance DME, l’altitude de l’avion et celle de la station (1 '
                                'NM = 6 076 ft). À quelle distance horizontale de la station êtes-vous ?',
                    'question_en': 'The annex gives the DME distance, the aircraft altitude and the station '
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
                                'Votre cap est 315°'],
                    'options_en': ['Your ground track is 315°',
                                   'You are on the 315 radial',
                                   'You are on the 135 radial',
                                   'Your heading is 315°'],
                    'correct_answer': 'Vous êtes sur le radial 315',
                    'explanation': 'Aiguille centrée, OBS 315 et FROM : vous êtes sur le radial 315. Avec TO, ce '
                                   'serait le radial opposé, 135. Le VOR ne connaît ni votre cap ni votre route '
                                   ': vous pouvez couper ce radial sans le suivre.',
                    'explanation_en': 'Needle centred, OBS 315 and FROM: you are on the 315 radial. With TO, it '
                                      'would be the opposite radial, 135. The VOR knows neither your heading nor '
                                      'your track: you may be crossing this radial without following it.',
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
                    'options': ['OFF, car votre cap diffère de la route sélectionnée',
                                'TO, car vous vous rapprochez de la station',
                                'TO, car la route sélectionnée mène vers la station',
                                'FROM, car votre nez pointe à l’opposé de la station'],
                    'options_en': ['OFF, because your heading differs from the selected course',
                                   'TO, because you are getting closer to the station',
                                   'TO, because the selected course leads towards the station',
                                   'FROM, because your nose points away from the station'],
                    'correct_answer': 'TO, car la route sélectionnée mène vers la station',
                    'explanation': '235 est l’opposé de 055 : suivre la route sélectionnée mènerait à la '
                                   'station, donc TO. L’indicateur ne tient compte que de votre position et de '
                                   'l’OBS, jamais du cap. Au cap 060, vous vous éloignez même de la station, et '
                                   'TO reste affiché. OFF signale un signal inutilisable.',
                    'explanation_en': '235 is the opposite of 055: following the selected course would lead to '
                                      'the station, hence TO. The indicator only takes account of your position '
                                      'and the OBS, never of heading. On heading 060 you are even moving away '
                                      'from the station, and TO stays displayed. OFF means the signal is '
                                      'unusable.',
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
                    'question': 'Vous changez de cap sans toucher à l’OBS, si vite que votre position n’a '
                                'presque pas changé. Que fait l’indicateur TO/FROM ?',
                    'question_en': 'You change heading without touching the OBS, so quickly that your position '
                                   'has hardly changed. What does the TO/FROM indicator do?',
                    'options': ['Il garde la même indication',
                                'Il s’inverse quand le nez passe l’axe',
                                'Il suit le sens du virage',
                                'Il passe sur OFF pendant le virage'],
                    'options_en': ['It keeps the same indication',
                                   'It reverses when the nose crosses the line',
                                   'It follows the direction of turn',
                                   'It goes to OFF during the turn'],
                    'correct_answer': 'Il garde la même indication',
                    'explanation': 'TO/FROM dépend de deux choses : votre position et l’OBS. Le cap n’y entre '
                                   'pas : ni le passage du nez par l’axe ni le sens du virage ne changent '
                                   'l’indication. OFF n’apparaît que si le signal devient inutilisable.',
                    'explanation_en': 'TO/FROM depends on two things: your position and the OBS. Heading plays '
                                      'no part: neither the nose crossing the line nor the direction of turn '
                                      'changes the indication. OFF appears only if the signal becomes unusable.',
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
                                   'l’ajoute. Zéro est la distance horizontale, pas la distance oblique affichée.',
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
                    'question': 'Le DME affiche 0,7 NM, mais vous volez 1,2 NM plus haut que la station. Quelle '
                                'distance horizontale en déduisez-vous ?',
                    'question_en': 'The DME reads 0.7 NM, but you are flying 1.2 NM higher than the station. '
                                   'What horizontal distance do you deduce?',
                    'options': ['1,9 NM : on additionne les distances',
                                '1,39 NM : on additionne les carrés',
                                'Aucune : une des deux données est fausse',
                                '0,5 NM : on prend la différence'],
                    'options_en': ['1.9 NM: the distances are added',
                                   '1.39 NM: the squares are added',
                                   'None: one of the two figures is wrong',
                                   '0.5 NM: the difference is taken'],
                    'correct_answer': 'Aucune : une des deux données est fausse',
                    'explanation': 'Le DME mesure la distance oblique : elle ne peut pas être plus petite que '
                                   'votre hauteur au-dessus de la station. Ici, 0,7² − 1,2² est négatif : '
                                   'vérifiez les deux données avant de calculer. Les autres réponses donnent un '
                                   'nombre, mais cachent l’erreur.',
                    'explanation_en': 'The DME measures slant range: it cannot be smaller than your height above '
                                      'the station. Here, 0.7² − 1.2² is negative: check both figures before '
                                      'calculating. The other answers give a number, but hide the error.',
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
                    'question': 'À la même hauteur au-dessus d’une station DME, l’avion A en est loin et l’avion '
                                'B est presque à sa verticale. Pour lequel la distance DME s’écarte-t-elle le '
                                'plus, en proportion, de la distance horizontale ?',
                    'question_en': 'At the same height above a DME station, aircraft A is far from it and '
                                   'aircraft B is almost overhead. For which one does the DME distance differ '
                                   'most, in proportion, from the horizontal distance?',
                    'options': ['B, car la hauteur compte davantage près de la station',
                                'A, car sa distance horizontale est plus grande',
                                'Autant pour les deux, car la hauteur est la même',
                                'Celui dont le cap pointe le plus vers la station'],
                    'options_en': ['B, because height matters more near the station',
                                   'A, because its horizontal distance is greater',
                                   'The same for both, because the height is the same',
                                   'The one whose heading points most towards the station'],
                    'correct_answer': 'B, car la hauteur compte davantage près de la station',
                    'explanation': 'Loin de la station, distance oblique et distance horizontale sont presque '
                                   'égales. Près de la verticale, la distance horizontale tend vers zéro alors '
                                   'que le DME affiche encore la hauteur : à hauteur égale, l’écart est donc le '
                                   'plus grand pour B. Le cap n’y change rien.',
                    'explanation_en': 'Far from the station, slant range and horizontal distance are almost '
                                      'equal. Near overhead, horizontal distance tends to zero while the DME '
                                      'still shows the height: at equal height, the difference is therefore '
                                      'greatest for B. Heading makes no difference.',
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
                    'question': 'Vous suivez un arc DME à hauteur constante : la distance affichée ne change '
                                'pas. Qu’est-ce qui est alors presque nul, bien que l’avion avance ?',
                    'question_en': 'You are flying a DME arc at constant height: the distance shown does not '
                                   'change. What is then almost zero, although the aircraft is moving?',
                    'options': ['Sa vitesse sol le long de l’arc',
                                'Sa vitesse air corrigée du vent',
                                'Sa vitesse de rapprochement de la station',
                                'La distance qu’il parcourt sur l’arc'],
                    'options_en': ['Its groundspeed along the arc',
                                   'Its airspeed corrected for wind',
                                   'Its closing speed towards the station',
                                   'The distance it covers along the arc'],
                    'correct_answer': 'Sa vitesse de rapprochement de la station',
                    'explanation': 'Sur l’arc, vous tournez autour de la station sans vous en rapprocher. Or le '
                                   'DME calcule la vitesse sol à partir de la variation de distance : il affiche '
                                   'alors zéro, bien que votre vitesse sol réelle soit normale. Cette lecture '
                                   'n’est juste que si vous allez droit vers la station ou en venez, loin d’elle.',
                    'explanation_en': 'On the arc, you circle the station without getting closer. The DME works '
                                      'out groundspeed from the change in distance: it then reads zero, although '
                                      'your actual groundspeed is normal. That reading is correct only when you '
                                      'fly straight to or from the station, far from it.',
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
                    'question': 'Vous réglez un VOR/DME : la distance est plausible et l’aiguille stable, mais '
                                'l’indicatif morse reçu n’est pas celui de la carte. Que faites-vous ?',
                    'question_en': 'You tune a VOR/DME: the distance is plausible and the needle steady, but the '
                                   'Morse identifier received is not the one on the chart. What do you do?',
                    'options': ['Vous l’utilisez si TO/FROM concorde avec le cap',
                                'Vous vérifiez la fréquence, l’indicatif et la carte',
                                'Vous comparez la distance au temps de vol prévu',
                                'Vous recentrez l’aiguille pour confirmer la station'],
                    'options_en': ['You use it if TO/FROM agrees with the heading',
                                   'You check the frequency, the identifier and the chart',
                                   'You compare the distance with the expected flight time',
                                   'You recentre the needle to confirm the station'],
                    'correct_answer': 'Vous vérifiez la fréquence, l’indicatif et la carte',
                    'explanation': 'Vous recevez peut-être une autre station : ne l’utilisez pas avant d’avoir '
                                   'vérifié la fréquence, l’indicatif et la carte. Une distance plausible ou une '
                                   'aiguille centrée ne prouvent pas que c’est la bonne, et TO/FROM ne dépend '
                                   'pas du cap.',
                    'explanation_en': 'You may be receiving another station: do not use it until you have '
                                      'checked the frequency, the identifier and the chart. A plausible distance '
                                      'or a centred needle does not prove it is the right one, and TO/FROM does '
                                      'not depend on heading.',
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
