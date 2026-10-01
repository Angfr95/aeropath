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
                  'illustration': {'src': '/illustrations/ir-062-001.svg', 'alt': 'VOR et distance oblique DME'}},
     'concepts': [{'concept_id': 'IR_062_001_C01',
                   'title': 'Radial et route vers la station',
                   'title_en': 'Radial and course to the station',
                   'content': '![IR_062_001](/illustrations/ir-062-001.svg)\n'
                              '\n'
                              'Un radial VOR est une direction depuis la station, généralement référencée au '
                              'nord magnétique de la station. Un avion à l’est sur le radial 090 peut suivre une '
                              'route 270 vers la station : radial et route suivie sont différents. Le cap dépend '
                              'aussi du vent. Pour les exercices, tous les angles utilisent la même référence '
                              'magnétique, sans écart de déclinaison entre avion et station. Identifier la '
                              'station, vérifier sa disponibilité et la validité des indications avant emploi.\n'
                              '\n'
                              '### Dessiner avant de choisir un cap\n'
                              "Tracer d'abord station → avion : c'est le radial. Inverser cette direction donne "
                              "la route vers la station, sous la référence magnétique commune de l'exercice. "
                              'Normaliser dans un tour complet. Le cap peut être différent pour corriger le vent '
                              "; il ne redéfinit pas le radial sur lequel l'avion se trouve. Un même cap est "
                              'compatible avec plusieurs positions autour de la station.\n'
                              '\n'
                              '**Méthode guidée :** marquer la position, tracer la route souhaitée, puis '
                              'seulement envisager le cap de correction. Avec le vent inconnu, on peut '
                              'déterminer une route géométrique sans déterminer le cap nécessaire.',
                   'content_en': '![IR_062_001](/illustrations/en/ir-062-001.svg)\n'
                                 '\n'
                                 'A VOR radial is a direction from the station, normally referenced to station '
                                 'magnetic north. An aircraft east of the station on radial 090 can track 270 '
                                 'towards it: radial and flown course differ. Heading also depends on wind. '
                                 'Exercise angles use the same magnetic reference, with no variation difference '
                                 'between aircraft and station. Identify the station and check availability and '
                                 'indication validity before use.\n'
                                 '\n'
                                 '### Draw before choosing a heading\n'
                                 'First draw station → aircraft: that is the radial. Reverse that direction to '
                                 "obtain the inbound course under the exercise's common magnetic reference. "
                                 'Normalise within a full circle. Heading may differ to correct for wind; it '
                                 'does not redefine the radial occupied. The same heading is compatible with '
                                 'several positions around the station.\n'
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
                              'hors zone d’ambiguïté et avec signal valide. TO/FROM se rapporte à la route '
                              'sélectionnée et à la position, pas au cap instantané. Une aiguille centrée ne '
                              'prouve donc pas que l’avion se dirige vers la station. Vérifier ensemble route '
                              'sélectionnée, drapeau TO/FROM, position et suivi de route. Ne pas déduire une '
                              'autorisation de procédure de la seule présence d’un signal.\n'
                              '\n'
                              '### Ce que TO/FROM compare\n'
                              "Sur l'axe sélectionné et hors ambiguïté, TO signifie que suivre la direction "
                              'sélectionnée conduirait vers la station ; FROM correspond à la direction qui en '
                              'éloigne. La question porte sur cette géométrie, pas sur ce que fait réellement '
                              "l'avion. Changer seulement le cap ne change pas immédiatement la position ni "
                              "l'OBS ; inverser l'OBS peut en revanche inverser TO/FROM à position fixe.\n"
                              '\n'
                              "Une aiguille centrée situe l'avion sur la ligne sélectionnée dans les hypothèses "
                              "fournies ; elle ne prouve ni le sens de déplacement ni l'identité de la station. "
                              "Les exercices d'axe centré ne justifient pas une interprétation générale d'une "
                              'aiguille déviée ou de la zone de passage station.',
                   'content_en': 'On radial 090 and exactly on the course line, OBS 090 gives FROM; OBS 270 '
                                 'gives TO, outside ambiguity areas with a valid signal. TO/FROM relates to '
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
                                 'A centred needle places the aircraft on the selected line under the supplied '
                                 'assumptions; it proves neither direction of motion nor station identity. These '
                                 'centred-line exercises do not establish a general interpretation of deflected '
                                 'needles or station-passage ambiguity.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_001_C03',
                   'title': 'Calculer la distance oblique',
                   'title_en': 'Calculate slant range',
                   'content': 'Le DME mesure la distance oblique entre les antennes. Dans le modèle géométrique '
                              'local : s² = d² + h², avec s distance DME, d distance horizontale et h différence '
                              'de hauteur entre avion et station, toutes dans la même unité. Exemple fictif : d '
                              '= 3,1 NM et h = 0,85 NM donnent s ≈ 3,214 NM, arrondi au millième. À la '
                              'verticale, s = h, pas zéro. Pour convertir la hauteur, utiliser 1 NM = 6 076 ft '
                              'environ ; soustraire l’altitude de la station à celle de l’avion. Les arrondis de '
                              'cet exercice ne sont pas une spécification de précision du récepteur.\n'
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
                              "l'altitude avion moins l'altitude de la station, pas de l'altitude AMSL seule. "
                              'Dans les exercices, ces altitudes sont géométriques, de même référence ; erreurs '
                              'et courbure terrestre sont négligées. Un radicand négatif indique des données ou '
                              'hypothèses incompatibles, pas une distance horizontale négative.',
                   'content_en': 'DME measures slant range between antennas. In the local geometric model: s² = '
                                 'd² + h², where s is DME range, d horizontal distance and h aircraft-to-station '
                                 'height difference, all in the same unit. Fictional example: d = 3.1 NM and h = '
                                 '0.85 NM give s ≈ 3.214 NM, rounded to three decimal places. Directly overhead, '
                                 's = h, not zero. For height conversion use approximately 1 NM = 6,076 ft; '
                                 'subtract station elevation from aircraft altitude. Exercise rounding is not a '
                                 'receiver accuracy specification.\n'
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
                                 'aircraft altitude minus station elevation, not AMSL altitude alone. Exercise '
                                 'altitudes are geometric, use the same reference and neglect errors and Earth '
                                 'curvature. A negative radicand indicates incompatible inputs or assumptions, '
                                 'not negative horizontal distance.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_001_C04',
                   'title': 'Reconnaître les limites',
                   'title_en': 'Recognise limitations',
                   'content': 'L’écart entre distance oblique et horizontale est surtout sensible près de la '
                              'verticale et à grande hauteur relative. Le DME ne donne pas un cap. L’affichage '
                              'de vitesse dérivé de la variation de distance ne représente pas nécessairement la '
                              'vitesse sol : en arc à distance constante, l’avion se déplace alors que la '
                              'distance varie peu. Même en route vers la station, l’effet de distance oblique '
                              'devient important près de celle-ci. Un DME d’approche peut être installé ailleurs '
                              'qu’au seuil : utiliser la référence publiée. Les principes techniques sont '
                              'universels ; les procédures et autorisations restent celles du cadre EASA et des '
                              'publications applicables.\n'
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
                                 'large relative height. DME does not provide heading. Speed derived from '
                                 'changing range need not equal groundspeed: on a constant-range arc, the '
                                 'aircraft moves while range changes little. Even when tracking towards the '
                                 'station, slant geometry matters close to it. An approach DME may be located '
                                 'away from the threshold: use the published reference. Technical principles are '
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
                    'question': 'Annexe géométrique : altitudes géométriques de même référence, 1 NM = 6 076 ft '
                                '; erreurs négligées. Quelle distance horizontale sépare avion et station ?',
                    'question_en': 'Geometry annex: geometric altitudes using the same reference, 1 NM = 6,076 '
                                   'ft; errors neglected. What horizontal distance separates aircraft and '
                                   'station?',
                    'options': ['2,6 NM', '2,79 NM', '2,4 NM', '1,6 NM'],
                    'options_en': ['2.6 NM', '2.79 NM', '2.4 NM', '1.6 NM'],
                    'correct_answer': '2,4 NM',
                    'explanation': 'Hauteur relative = 6 876−800 = 6 076 ft = 1 NM ; d = √(2,6²−1²) = √5,76 = '
                                   '2,4 NM. 1,6 soustrait les longueurs ; 2,6 assimile oblique et horizontale ; '
                                   '2,79 ajoute les carrés au lieu de retirer h². Le modèle ne fixe pas la '
                                   'précision réelle du récepteur.',
                    'explanation_en': 'Relative height = 6,876−800 = 6,076 ft = 1 NM; d = √(2.6²−1²) = √5.76 = '
                                      '2.4 NM. 1.6 subtracts lengths; 2.6 equates slant and horizontal ranges; '
                                      '2.79 adds squares instead of subtracting h². The model does not specify '
                                      'actual receiver accuracy.',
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
                    'question': 'Sur le radial 225, même référence magnétique, quelle route mène vers la station '
                                '?',
                    'question_en': 'On radial 225, using one magnetic reference, which course leads towards the '
                                   'station?',
                    'options': ['045°', '225°', '135°', '315°'],
                    'options_en': ['045°', '225°', '135°', '315°'],
                    'correct_answer': '045°',
                    'explanation': '225−180 = 045. 225 garde la direction sortante ; 135 et 315 effectuent un '
                                   'quart de tour, pas un demi-tour. La route est déterminée, le cap exige le '
                                   'vent.',
                    'explanation_en': '225−180 = 045. 225 retains the outbound direction; 135 and 315 make a '
                                      'quarter-turn instead of a half-turn. Course is determined; heading '
                                      'requires wind.',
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
                    'question': 'Signal identifié valide, aiguille centrée, OBS 315 et FROM, hors ambiguïté. '
                                'Quelle donnée est établie ?',
                    'question_en': 'Identified valid signal, centred needle, OBS 315 and FROM, outside '
                                   'ambiguity. What is established?',
                    'options': ['Route réellement suivie égale à 315',
                                'Position sur le radial 315',
                                'Position sur le radial 135',
                                'Cap de l’avion égal à 315'],
                    'options_en': ['Actual ground track equals 315',
                                   'Position on radial 315',
                                   'Position on radial 135',
                                   'Aircraft heading equals 315'],
                    'correct_answer': 'Position sur le radial 315',
                    'explanation': 'FROM sur l’axe 315 situe l’avion sur le radial 315. 135 correspondrait au '
                                   'côté opposé avec TO ; cap et route réelle ne sont pas donnés par cet '
                                   'indicateur. Un avion peut être sur cet axe sans le suivre.',
                    'explanation_en': 'FROM on selected line 315 places the aircraft on radial 315. 135 would be '
                                      'the opposite side with TO; heading and actual track are not supplied by '
                                      'this indication. An aircraft can lie on the line without following it.',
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
                    'question': 'Pour suivre une route magnétique 130 vers le VOR, le vent impose un cap 125. '
                                'Quelle paire radial occupé / route sol correspond à l’axe entrant, références '
                                'communes ?',
                    'question_en': 'To track magnetic course 130 towards the VOR, wind requires heading 125. '
                                   'Which occupied radial / ground track pair corresponds to the inbound line, '
                                   'using common references?',
                    'options': ['130 / 130', '305 / 125', '310 / 125', '310 / 130'],
                    'options_en': ['130 / 130', '305 / 125', '310 / 125', '310 / 130'],
                    'correct_answer': '310 / 130',
                    'explanation': 'L’axe entrant 130 est sur le radial réciproque 310. 130/130 confond radial '
                                   'et route entrante ; 305/125 construit l’axe à partir du cap ; 310/125 '
                                   'conserve le radial mais confond cap et route. La correction de vent ne '
                                   'change pas la définition du radial.',
                    'explanation_en': 'Inbound 130 lies on reciprocal radial 310. 130/130 confuses radial with '
                                      'inbound track; 305/125 constructs the line from heading; 310/125 retains '
                                      'radial but substitutes heading for track. Wind correction does not change '
                                      'radial definition.',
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
                    'question': 'Avion sur radial 055, OBS 235, aiguille centrée et signal valide hors '
                                'ambiguïté. Cap instantané 060. Quelle lecture TO/FROM est cohérente ?',
                    'question_en': 'Aircraft on radial 055, OBS 235, centred needle and valid signal outside '
                                   'ambiguity. Instantaneous heading 060. Which TO/FROM interpretation is '
                                   'consistent?',
                    'options': ['OFF, car le cap diffère de la route sélectionnée',
                                'TO, donc la distance station diminue effectivement',
                                'TO, car la route sélectionnée mène vers la station',
                                'FROM, car le nez pointe vers le secteur sortant'],
                    'options_en': ['OFF, because heading differs from selected course',
                                   'TO, therefore actual station range is decreasing',
                                   'TO, because selected course leads towards the station',
                                   'FROM, because the nose points towards the outbound sector'],
                    'correct_answer': 'TO, car la route sélectionnée mène vers la station',
                    'explanation': '235 est réciproque de 055 : TO décrit la géométrie sélectionnée. Le cap '
                                   'n’impose ni FROM ni OFF ; la distance réelle dépend du mouvement et du vent, '
                                   'pas du drapeau seul. Affirmer que la distance diminue ajoute une conclusion '
                                   'non démontrée.',
                    'explanation_en': '235 is reciprocal to 055: TO describes selected geometry. Heading imposes '
                                      'neither FROM nor OFF; actual range depends on motion and wind, not the '
                                      'flag alone. Claiming that range decreases adds an unsupported conclusion.',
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
                    'question': 'Position fixe sur radial 145, signal valide hors ambiguïté. L’OBS passe de 325 '
                                'à 145 et reste centré. Quelle séquence attend-on ?',
                    'question_en': 'Fixed position on radial 145, valid signal outside ambiguity. OBS changes '
                                   'from 325 to 145 and remains centred. Which sequence is expected?',
                    'options': ['FROM puis FROM', 'TO puis FROM', 'FROM puis TO', 'TO puis TO'],
                    'options_en': ['FROM then FROM', 'TO then FROM', 'FROM then TO', 'TO then TO'],
                    'correct_answer': 'TO puis FROM',
                    'explanation': '325 sélectionne la direction entrante, 145 la sortante. FROM/TO inverse les '
                                   'deux références ; TO/TO et FROM/FROM ignorent le retournement de l’OBS. La '
                                   'position n’a pas changé, seule la direction sélectionnée a changé.',
                    'explanation_en': '325 selects inbound, 145 outbound. FROM/TO reverses the references; TO/TO '
                                      'and FROM/FROM ignore OBS reversal. Position has not changed; selected '
                                      'direction has.',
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
                    'question': 'Pendant un bref changement de cap, on néglige le déplacement. Position, OBS et '
                                'signal restent inchangés hors ambiguïté. Quel effet attendre sur TO/FROM ?',
                    'question_en': 'During a brief heading change, displacement is neglected. Position, OBS and '
                                   'signal stay unchanged outside ambiguity. What happens to TO/FROM?',
                    'options': ['Il reste déterminé par la même géométrie',
                                'Il s’inverse dès que le nez passe l’axe',
                                'Il suit le sens instantané du virage',
                                'Il devient OFF pendant la rotation'],
                    'options_en': ['It remains determined by the same geometry',
                                   'It reverses as the nose crosses the line',
                                   'It follows the instantaneous turn direction',
                                   'It becomes OFF during rotation'],
                    'correct_answer': 'Il reste déterminé par la même géométrie',
                    'explanation': 'Le cap seul n’entre pas dans la géométrie TO/FROM. Inversion au passage du '
                                   'nez et suivi du virage confondent attitude/orientation avec position ; OFF '
                                   'concerne une validité non perdue par hypothèse. Le déplacement est '
                                   'explicitement négligé.',
                    'explanation_en': 'Heading alone does not enter TO/FROM geometry. Reversal as the nose '
                                      'crosses and following the turn confuse orientation with position; OFF '
                                      'concerns validity, which is retained by assumption. Displacement is '
                                      'explicitly neglected.',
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
                    'question': 'À la verticale : avion 5 278 ft AMSL géométriques, station 2 240 ft AMSL ; 1 NM '
                                '= 6 076 ft. DME idéal ?',
                    'question_en': 'Directly overhead: aircraft geometric altitude 5,278 ft AMSL, station 2,240 '
                                   'ft AMSL; 1 NM = 6,076 ft. Ideal DME?',
                    'options': ['0,87 NM', '1,24 NM', '0 NM', '0,50 NM'],
                    'options_en': ['0.87 NM', '1.24 NM', '0 NM', '0.50 NM'],
                    'correct_answer': '0,50 NM',
                    'explanation': 'Écart vertical = 3 038 ft, soit 0,50 NM. 0,87 emploie l’altitude avion seule '
                                   '; 1,24 ajoute l’altitude station ; zéro confond distance oblique et '
                                   'horizontale. À la verticale, l’horizontale est nulle, pas l’oblique.',
                    'explanation_en': 'Vertical separation = 3,038 ft, or 0.50 NM. 0.87 uses aircraft altitude '
                                      'alone; 1.24 adds station elevation; zero confuses slant with horizontal '
                                      'range. Overhead horizontal distance is zero, not slant range.',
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
                    'question': 'DME idéal 6,5 NM, différence de hauteur 2,5 NM ; modèle local. Distance '
                                'horizontale ?',
                    'question_en': 'Ideal DME 6.5 NM, height difference 2.5 NM; local model. Horizontal '
                                   'distance?',
                    'options': ['9 NM', '6 NM', '4 NM', '6,96 NM'],
                    'options_en': ['9 NM', '6 NM', '4 NM', '6.96 NM'],
                    'correct_answer': '6 NM',
                    'explanation': '√(6,5²−2,5²) = √36 = 6. 4 soustrait directement les longueurs ; 6,96 ajoute '
                                   'leurs carrés ; 9 ajoute les longueurs. Contrôle : 6²+2,5² redonne 6,5². La '
                                   'distance horizontale doit être inférieure à l’oblique.',
                    'explanation_en': '√(6.5²−2.5²) = √36 = 6. 4 directly subtracts lengths; 6.96 adds their '
                                      'squares; 9 adds lengths. Check: 6²+2.5² returns 6.5². Horizontal distance '
                                      'must be below slant range.',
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
                    'question': 'Un dossier donne DME 0,7 NM et hauteur relative géométrique 1,2 NM. Erreurs '
                                'supposées nulles. Quelle réponse respecte le modèle ?',
                    'question_en': 'A dossier gives DME 0.7 NM and geometric relative height 1.2 NM. Errors '
                                   'assumed zero. Which response respects the model?',
                    'options': ['Retenir 1,9 NM en additionnant les distances',
                                'Retenir 1,39 NM en ajoutant les carrés',
                                'Revoir données et références avant de calculer d',
                                'Retenir 0,5 NM en prenant la différence positive'],
                    'options_en': ['Use 1.9 NM from adding distances',
                                   'Use 1.39 NM from adding squares',
                                   'Recheck inputs and references before calculating d',
                                   'Use 0.5 NM from the positive difference'],
                    'correct_answer': 'Revoir données et références avant de calculer d',
                    'explanation': 's²−h² = 0,49−1,44 est négatif : l’hypoténuse ne peut pas être plus petite '
                                   'que h. La différence positive masque l’incompatibilité ; somme et somme des '
                                   'carrés emploient une mauvaise relation. Le dossier ne permet pas d’accuser '
                                   'un capteur précis.',
                    'explanation_en': 's²−h² = 0.49−1.44 is negative: the hypotenuse cannot be smaller than h. '
                                      'Positive difference hides the incompatibility; sum and sum of squares use '
                                      'the wrong relation. The dossier does not identify a particular faulty '
                                      'sensor.',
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
                    'question': 'Pour un calcul DME local, altitudes géométriques avion 10 500 ft et station 1 '
                                '386 ft AMSL ; 1 NM = 6 076 ft. Quelle hauteur relative en NM ?',
                    'question_en': 'For a local DME calculation, geometric altitudes are aircraft 10,500 ft and '
                                   'station 1,386 ft AMSL; 1 NM = 6,076 ft. Relative height in NM?',
                    'options': ['1,73 NM', '1,96 NM', '0,23 NM', '1,50 NM'],
                    'options_en': ['1.73 NM', '1.96 NM', '0.23 NM', '1.50 NM'],
                    'correct_answer': '1,50 NM',
                    'explanation': '(10 500−1 386)/6 076 = 1,50. 1,73 oublie l’altitude station ; 1,96 l’ajoute '
                                   '; 0,23 convertit la station seule. Les altitudes doivent partager une '
                                   'référence, et non une simple unité commune.',
                    'explanation_en': '(10,500−1,386)/6,076 = 1.50. 1.73 omits station elevation; 1.96 adds it; '
                                      '0.23 converts station elevation alone. Altitudes need a common reference, '
                                      'not merely a common unit.',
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
                    'question': 'Deux positions ont la même hauteur relative : A éloignée de la station, B '
                                'proche de la verticale. Où l’assimilation DME = distance horizontale '
                                'produit-elle le plus grand écart relatif ?',
                    'question_en': 'Two positions have equal relative height: A far from the station, B near '
                                   'overhead. Where does equating DME with horizontal distance create the '
                                   'greatest relative discrepancy?',
                    'options': ['En B, où la hauteur pèse davantage dans l’oblique',
                                'En A, où la distance horizontale est plus grande',
                                'Écart relatif identique, puisque la hauteur est identique',
                                'En celle dont le cap pointe le plus vers la station'],
                    'options_en': ['At B, where height contributes more to slant range',
                                   'At A, where horizontal distance is greater',
                                   'Equal relative discrepancy because height is equal',
                                   'At whichever has heading closest to the station'],
                    'correct_answer': 'En B, où la hauteur pèse davantage dans l’oblique',
                    'explanation': 's/d = √(1+(h/d)²) : à h fixée, réduire d augmente le rapport. A confond '
                                   'longueur totale et proportion verticale ; égalité ignore le dénominateur ; '
                                   'le cap n’intervient pas dans ce triangle. À la verticale exacte, le rapport '
                                   'à d n’est plus défini.',
                    'explanation_en': 's/d = √(1+(h/d)²): at fixed h, reducing d increases the ratio. A confuses '
                                      'total length with vertical proportion; equality ignores the denominator; '
                                      'heading is absent from this triangle. Exactly overhead, the ratio to d is '
                                      'undefined.',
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
                    'question': 'Arc DME de rayon constant, hauteur constante ; la distance affichée reste '
                                'stable tandis que l’avion se déplace. Quelle grandeur peut être proche de zéro '
                                'sans que la GS le soit ?',
                    'question_en': 'Constant-radius DME arc at constant height; displayed range stays stable '
                                   'while the aircraft moves. Which quantity can be near zero without GS being '
                                   'near zero?',
                    'options': ['La vitesse tangentielle le long de l’arc',
                                'La vitesse air corrigée du vent tangentiel',
                                'Le taux de variation de distance à la station',
                                'La distance totale parcourue le long de l’arc'],
                    'options_en': ['Tangential speed along the arc',
                                   'Airspeed corrected for tangential wind',
                                   'Rate of change of distance to the station',
                                   'Total distance travelled along the arc'],
                    'correct_answer': 'Le taux de variation de distance à la station',
                    'explanation': 'Le DME voit le rapprochement/éloignement, pas toute la composante '
                                   'tangentielle. Distance parcourue et vitesse tangentielle restent non nulles '
                                   'dans le scénario ; corriger la vitesse air du vent donnerait le mouvement '
                                   'sol, pas la variation radiale seule. Une GS chiffrée exige d’autres données.',
                    'explanation_en': 'DME sees closure/recession, not the entire tangential component. '
                                      'Travelled distance and tangential speed remain non-zero here; correcting '
                                      'airspeed for wind gives ground motion, not radial change alone. Numerical '
                                      'GS needs other data.',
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
                    'question': 'Géométrie fictive en ligne : avion, seuil, station DME dans cet ordre. Hauteur '
                                'relative négligée ; DME 5,2 NM, station 0,8 NM au-delà du seuil. Distance '
                                'avion-seuil ?',
                    'question_en': 'Fictional collinear geometry: aircraft, threshold, DME station in that '
                                   'order. Relative height neglected; DME 5.2 NM, station 0.8 NM beyond '
                                   'threshold. Aircraft-to-threshold distance?',
                    'options': ['4,4 NM', '6,0 NM', '5,2 NM', '0,8 NM'],
                    'options_en': ['4.4 NM', '6.0 NM', '5.2 NM', '0.8 NM'],
                    'correct_answer': '4,4 NM',
                    'explanation': '5,2 inclut avion-seuil puis seuil-station : retirer 0,8 donne 4,4. 6 ajoute '
                                   'un tronçon déjà inclus ; 5,2 ignore le décalage ; 0,8 ne mesure que '
                                   'seuil-station. Le résultat dépend de cet ordre des points et de la hauteur '
                                   'négligée, pas d’une correction universelle.',
                    'explanation_en': '5.2 includes aircraft-to-threshold plus threshold-to-station: subtract '
                                      '0.8 to get 4.4. 6 adds an included segment; 5.2 ignores offset; 0.8 '
                                      'measures threshold-to-station only. The result depends on point order and '
                                      'neglected height, not a universal correction.',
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
                    'question': 'Avant utilisation, distance plausible et aiguille stable, mais identification '
                                'reçue différente de celle du dossier. Quelle vérification résout l’incertitude '
                                'prioritaire ?',
                    'question_en': 'Before use, range is plausible and needle stable, but received '
                                   'identification differs from the dossier. Which check addresses the primary '
                                   'uncertainty?',
                    'options': ['Conserver la sélection si TO/FROM concorde avec le cap',
                                'Vérifier installation sélectionnée, identification et données publiées',
                                'Comparer seulement la distance avec le temps de vol prévu',
                                'Recentrer l’aiguille pour confirmer l’identité de l’installation'],
                    'options_en': ['Retain selection if TO/FROM agrees with heading',
                                   'Check selected facility, identification and published information',
                                   'Compare only range with expected flight time',
                                   'Centre the needle to confirm facility identity'],
                    'correct_answer': 'Vérifier installation sélectionnée, identification et données publiées',
                    'explanation': 'La discordance porte sur l’identité : vérifier sélection et publication '
                                   'avant de fonder la navigation dessus. Une distance cohérente peut appartenir '
                                   'à une autre station ; centrer une aiguille ne vérifie pas l’identité ; '
                                   'TO/FROM ne se valide pas par le cap. Aucun diagnostic unique de panne n’est '
                                   'fourni.',
                    'explanation_en': 'The discrepancy concerns identity: check selection and publication before '
                                      'basing navigation on it. A plausible distance may belong to another '
                                      'station; centring a needle does not verify identity; heading does not '
                                      'validate TO/FROM. No unique failure diagnosis is provided.',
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
