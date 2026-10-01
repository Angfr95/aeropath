"""Bilingual teaching content; independent cases and explained mechanisms."""
import json
from shared.authoring import save
from shared.content import ROOT


def build():
    data = {'metadata': {'module_id': 'ATPL_061_001',
                  'program': 'ATPL',
                  'subject': 'navigation',
                  'chapter_title': 'Coordonnées, routes et temps UTC',
                  'chapter_title_en': 'Coordinates, tracks and UTC',
                  'reference_checked_on': '2026-10-01',
                  'learning_objective': 'L’élève peut transformer un dossier de coordonnées en distances, '
                                        'calculer caps et vitesses sol avec le vent, réviser une arrivée UTC et '
                                        'préciser les limites du modèle.',
                  'learning_objective_en': 'The learner can turn a coordinate dossier into distances, calculate '
                                           'headings and groundspeeds with wind, revise a UTC arrival and state '
                                           'the model limitations.',
                  'estimated_duration_minutes': 35,
                  'difficulty': 'advanced',
                  'prerequisites': ['Degrés/minutes ; trigonométrie en degrés et vecteurs ; TAS/GS ; heures '
                                    'décimales / Degrees/minutes; degree-mode trigonometry and vectors; TAS/GS; '
                                    'decimal hours'],
                  'exam_subject': '061',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061',
                  'official_subject_format': {'questions': 55,
                                              'minutes': 135,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — recueil Aircrew / Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — navigation',
                               'url': 'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'},
                              {'title': 'NOAA — Mercator et loxodromie',
                               'url': 'https://www.nauticalcharts.noaa.gov/learn/nautical-cartography.html'},
                              {'title': 'FAA PHAK, chapitre 16 — triangle des vitesses',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/18_phak_ch16.pdf'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'ATPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['ATPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/atpl-061-001.svg',
                                   'alt': 'Coordonnées, routes et temps UTC'}},
     'concepts': [{'concept_id': 'ATPL_061_001_C01',
                   'title': 'Lire les coordonnées',
                   'title_en': 'Read coordinates',
                   'content': 'La latitude mesure l’angle au nord ou au sud de l’équateur ; la longitude l’angle '
                              'à l’est ou à l’ouest du méridien origine. Dans le modèle sphérique d’exercice, 1 '
                              'minute de latitude vaut environ 1 NM ; 1 degré de latitude vaut 60 NM. Deux '
                              'points du même méridien séparés de 2°30′ de latitude sont distants d’environ 150 '
                              'NM. Ne pas appliquer directement cette règle à une différence de longitude hors '
                              'de l’équateur.\n'
                              '\n'
                              '### Lire avant de calculer\n'
                              'Convertir degrés/minutes par degrés + minutes/60, ou travailler entièrement en '
                              'minutes d’arc. Les minutes ne sont pas des centièmes de degré. Identifier les '
                              'hémisphères et le trajet imposé : à longitude constante, une latitude nord '
                              'croissante correspond à une route vraie vers le nord. Les coordonnées fixent des '
                              'points, pas une durée ni une route autorisée. Les distances du chapitre utilisent '
                              'une sphère d’exercice ; une route opérationnelle demande les données et '
                              'contraintes appropriées.',
                   'content_en': 'Latitude measures angle north or south of the equator; longitude measures '
                                 'angle east or west of the prime meridian. In the exercise’s spherical model, '
                                 'one minute of latitude is approximately 1 NM; one degree is 60 NM. Two points '
                                 'on the same meridian separated by 2°30′ latitude are approximately 150 NM '
                                 'apart. Do not directly apply this rule to longitude differences away from the '
                                 'equator.\n'
                                 '\n'
                                 '### Read before calculating\n'
                                 'Convert degrees/minutes using degrees + minutes/60, or work entirely in '
                                 'arcminutes. Minutes are not hundredths of a degree. Identify hemispheres and '
                                 'the specified path: at constant longitude, increasing north latitude means a '
                                 'true track towards north. Coordinates establish points, not duration or an '
                                 'authorised route. Chapter distances use a training sphere; operational routing '
                                 'needs appropriate data and constraints.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_061_001_C02',
                   'title': 'Distance sur un parallèle',
                   'title_en': 'Distance along a parallel',
                   'content': 'Sur un parallèle de latitude φ, distance ≈ 60 × différence de longitude en degrés '
                              '× cos φ, en NM. À 60° de latitude, cos φ = 0,5 : 4° de longitude représentent 120 '
                              'NM le long du parallèle. Cette distance n’est généralement pas celle de '
                              'l’orthodromie entre les points. Vérifier le passage du méridien 180° : entre '
                              '179°E et 179°W, le petit écart est 2°, pas 358°.\n'
                              '\n'
                              '### Pourquoi le cosinus ?\n'
                              'Le rayon du cercle parallèle vaut R cos φ : sa circonférence et la longueur d’un '
                              'degré de longitude diminuent donc avec cos φ. La latitude reste constante sur la '
                              'branche considérée. Ne pas appliquer cette formule seule à deux points de '
                              'latitudes différentes ni remplacer une orthodromie par le parallèle. Dans un '
                              'dossier à plusieurs branches, calculer chaque distance selon sa géométrie, puis '
                              'utiliser sa propre vitesse sol. Conserver les décimales jusqu’à l’arrondi final '
                              'des horaires.',
                   'content_en': 'Along a parallel at latitude φ, distance ≈ 60 × longitude difference in '
                                 'degrees × cos φ, in NM. At latitude 60°, cos φ = 0.5: 4° longitude represents '
                                 '120 NM along the parallel. This generally differs from great-circle distance '
                                 'between the points. Check the 180° meridian crossing: between 179°E and 179°W, '
                                 'the smaller difference is 2°, not 358°.\n'
                                 '\n'
                                 '### Why the cosine?\n'
                                 'A latitude circle has radius R cos φ, so its circumference and the length of '
                                 'one degree of longitude shrink with cos φ. Latitude stays constant on that '
                                 'leg. Do not use this formula alone for points at different latitudes or '
                                 'substitute a parallel for a great circle. In a multi-leg dossier, calculate '
                                 'each distance using its geometry and then its own groundspeed. Keep decimals '
                                 'until the final time rounding.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_061_001_C03',
                   'title': 'Orthodromie et loxodromie',
                   'title_en': 'Great circle and rhumb line',
                   'content': 'Sur une sphère, l’arc mineur de grand cercle donne la plus courte distance entre '
                              'deux points non antipodaux. Une loxodromie coupe les méridiens sous un angle '
                              'constant : sa route vraie est constante. Sur une projection de Mercator, elle '
                              'apparaît droite, alors qu’une orthodromie est généralement courbe. Les méridiens '
                              'et l’équateur sont des cas particuliers de grands cercles. Pour une route '
                              'orthodromique, la route vraie change généralement en cours de trajet.\n'
                              '\n'
                              '### Géométrie et exécution d’une route\n'
                              'La loxodromie fixe la route vraie au sol, pas le cap de l’avion : un vent '
                              'changeant impose d’ajuster le cap pour rester sur cette route. Sur une '
                              'orthodromie, même le vent inchangé doit être recomposé par rapport à la route '
                              'locale qui varie. Une ligne droite sur Mercator ne prouve ni une distance '
                              'minimale ni un temps minimal. Un passage imposé par un point intermédiaire ne '
                              'peut pas être supprimé par un argument de plus courte distance ; les coordonnées '
                              'seules ne permettent pas de conclure à une clairance ou à l’absence d’obstacles.',
                   'content_en': 'On a sphere, the minor great-circle arc gives the shortest distance between '
                                 'two non-antipodal points. A rhumb line crosses meridians at a constant angle: '
                                 'its true course is constant. On a Mercator chart it appears straight, while a '
                                 'great circle generally curves. Meridians and the equator are special '
                                 'great-circle cases. True course generally changes along a great-circle route.\n'
                                 '\n'
                                 '### Geometry and flying the route\n'
                                 'A rhumb line fixes true ground track, not aircraft heading: changing wind '
                                 'requires heading adjustments to stay on track. Along a great circle, even '
                                 'unchanged wind must be resolved against the changing local track. A straight '
                                 'line on Mercator proves neither minimum distance nor minimum time. A required '
                                 'intermediate fix cannot be removed on shortest-distance grounds; coordinates '
                                 'alone establish neither clearance nor obstacle freedom.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_061_001_C04',
                   'title': 'Conventions de cap et temps',
                   'title_en': 'Heading and time conventions',
                   'content': 'Dans les exercices, route magnétique = route vraie − déclinaison Est, ou + '
                              'déclinaison Ouest ; normaliser entre 000° et 359°. Calculer le cap vrai avec un '
                              'vent exprimé en référence vraie, puis convertir ce cap en magnétique ; ne pas '
                              'confondre cap et route. Pour UTC, conserver la date lors du passage de minuit : '
                              '23:40 + 1 h 35 = 01:15 le lendemain. La rotation terrestre de 15° par heure donne '
                              'une différence de temps solaire, pas automatiquement le fuseau civil, qui suit '
                              'des choix administratifs.\n'
                              '\n'
                              '### Construire le triangle, puis le journal de navigation\n'
                              'Le vecteur sol est la somme du vecteur air et du vent. Le vent est nommé par sa '
                              '**provenance** : un vent du nord pousse vers le sud. Dans les exercices, '
                              'directions du vent et routes sont vraies, TAS et vent constants par branche. '
                              'Orienter le nez vers le vent pour annuler le déplacement traversier.\n'
                              '\n'
                              'En composantes le long de la route : noter Wtr le vent **vers la droite** (signé) '
                              'et Wlong le vent dans le sens de la route (positif arrière, négatif face). Avec δ '
                              '= cap vrai − route vraie, TAS sin δ = −Wtr. Sur la solution de marche avant, GS = '
                              'TAS cos δ + Wlong. Il faut |Wtr|<TAS et GS>0 pour cette solution. Pour un vent '
                              'purement traversier de module W, |δ|=arcsin(W/TAS), GS=√(TAS²−W²) ; pour un vent '
                              'aligné, δ=0 et GS=TAS±W. Ne pas retrancher un vent traversier entier à TAS. '
                              'Utiliser la calculatrice en degrés.\n'
                              '\n'
                              '**Exemple guidé indépendant :** branche de 84 NM vers l’ouest, TAS 160 kt, vent '
                              'provenant du 000° vrai à 32 kt, déclinaison 5° Est. Le vent pousse vers le sud ; '
                              'le nez doit viser au nord de l’ouest. δ=+arcsin(32/160)=+11,54° ; cap vrai '
                              '281,54°, cap magnétique 276,54°. GS=√(160²−32²)=156,77 kt ; '
                              'durée=60×84/156,77=32,15 min. Contrôle vectoriel : la composante air vers le nord '
                              'vaut 32 kt et annule le vent ; la composante restante est vers l’ouest. Une '
                              'déviation compas n’est pas une déclinaison : il faudrait une correction '
                              'supplémentaire pour demander un cap compas.\n'
                              '\n'
                              'Établir une ligne par branche : coordonnées → trajet → distance → route vraie → '
                              'vent/cap vrai/GS → cap magnétique → temps. Somme des temps en minutes, puis ajout '
                              'à UTC avec la date. En vol, remplacer le temps prévu des branches terminées par '
                              'le temps réel ; recalculer seulement les branches restantes avec leurs nouveaux '
                              'vents. Une heure civile d’ouverture nécessite le décalage UTC applicable à la '
                              'date ; la longitude ne le fournit pas.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 061 comporte 55 questions en 135 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'In these exercises, magnetic course = true course − east variation, or + west '
                                 'variation; normalise between 000° and 359°. Calculate true heading using wind '
                                 'in the true reference, then convert that heading to magnetic; distinguish '
                                 'heading from ground track. For UTC, retain the date across midnight: 23:40 + 1 '
                                 'h 35 = 01:15 next day. Earth’s rotation of 15° per hour gives a solar-time '
                                 'difference, not automatically the civil time zone, which follows '
                                 'administrative choices.\n'
                                 '\n'
                                 '### Build the wind triangle, then the navigation log\n'
                                 'Ground velocity is air velocity plus wind. Wind is named for where it comes '
                                 '**from**: north wind moves air south. Exercise wind directions and tracks are '
                                 'true, with constant TAS and wind on each leg. Point the nose into wind to '
                                 'cancel cross-track motion.\n'
                                 '\n'
                                 'Resolve components along the track: let Wcross be wind **towards the right** '
                                 '(signed) and Walong wind along track (positive tailwind, negative headwind). '
                                 'With δ = true heading − true track, TAS sin δ = −Wcross. For the '
                                 'forward-flight solution, GS = TAS cos δ + Walong. This solution requires '
                                 '|Wcross|<TAS and GS>0. For pure crosswind of magnitude W, |δ|=arcsin(W/TAS), '
                                 'GS=√(TAS²−W²); for aligned wind, δ=0 and GS=TAS±W. Do not subtract the whole '
                                 'crosswind from TAS. Use degree mode on the calculator.\n'
                                 '\n'
                                 '**Independent guided example:** 84 NM westbound leg, TAS 160 kt, wind from '
                                 '000° true at 32 kt, variation 5° east. Wind pushes south, so the nose must '
                                 'point north of west. δ=+arcsin(32/160)=+11.54°; true heading 281.54°, magnetic '
                                 'heading 276.54°. GS=√(160²−32²)=156.77 kt; time=60×84/156.77=32.15 min. Vector '
                                 'check: the 32 kt northward air component cancels wind; the remaining component '
                                 'points west. Compass deviation is not variation: a compass heading would need '
                                 'a further correction.\n'
                                 '\n'
                                 'Use a row per leg: coordinates → path → distance → true track → wind/true '
                                 'heading/GS → magnetic heading → time. Add times in minutes, then add to UTC '
                                 'with its date. In flight, replace planned times for completed legs with actual '
                                 'times; recalculate only remaining legs with their new winds. A civil opening '
                                 'time needs the UTC offset applicable on the date; longitude does not provide '
                                 'it.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 061 has 55 questions in 135 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_061_001_C01',
                    'concept_title': 'Lire les coordonnées',
                    'level': 3,
                    'question': 'Annexe : lire A et B. Quelle distance et quelle direction vraie décrit la '
                                'branche méridienne AB dans le modèle sphérique ?',
                    'question_en': 'Annex: read A and B. What distance and true direction describe meridian leg '
                                   'AB in the spherical model?',
                    'options': ['50 NM vers le nord',
                                '90 NM vers le nord',
                                '54 NM vers le nord',
                                '60 NM vers le nord'],
                    'options_en': ['50 NM northbound',
                                   '90 NM northbound',
                                   '54 NM northbound',
                                   '60 NM northbound'],
                    'correct_answer': '50 NM vers le nord',
                    'explanation': '52°00′−51°10′=0°50′, donc 50 NM. La longitude est identique et la latitude '
                                   'nord augmente. 90 soustrait 5200−5110 comme des minutes ; 54 lit 51°10′ '
                                   'comme 51,10° ; 60 ignore les dix minutes initiales. Le temps exige ensuite '
                                   'la vitesse sol.',
                    'explanation_en': '52°00′−51°10′=0°50′, hence 50 NM. Longitude is unchanged and north '
                                      'latitude increases. 90 subtracts 5200−5110 as minutes; 54 reads 51°10′ as '
                                      '51.10°; 60 ignores the initial ten minutes. Time then needs groundspeed.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C01',
                    'concept_title': 'Lire les coordonnées',
                    'level': 3,
                    'question': 'Dans le modèle sphérique du cours, une minute d’arc de latitude représente '
                                'approximativement quelle distance ?',
                    'question_en': 'In the course’s spherical model, approximately what distance does one '
                                   'arcminute of latitude represent?',
                    'options': ['60 NM', '1/60 NM', '1 km', '1 NM'],
                    'options_en': ['60 NM', '1/60 NM', '1 km', '1 NM'],
                    'correct_answer': '1 NM',
                    'explanation': 'Une minute de latitude représente environ 1 NM dans ce modèle. 60 NM '
                                   'correspond à un degré ; 1/60 NM divise une seconde fois par 60 et correspond '
                                   'à une seconde d’arc du modèle ; 1 km confond mille nautique et kilomètre. '
                                   'Cette règle ne s’étend pas directement aux minutes de longitude hors '
                                   'équateur.',
                    'explanation_en': 'One latitude minute represents about 1 NM in this model. 60 NM is a '
                                      'degree; 1/60 NM divides by 60 again and corresponds to one arcsecond in '
                                      'the model; 1 km confuses nautical miles and kilometres. This rule does '
                                      'not directly apply to longitude minutes away from the equator.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C02',
                    'concept_title': 'Distance sur un parallèle',
                    'level': 3,
                    'question': 'Annexe : BC suit le parallèle indiqué. Utiliser le cosinus fourni. Quelle '
                                'distance à 0,1 NM près ?',
                    'question_en': 'Annex: BC follows the stated parallel. Use the supplied cosine. What '
                                   'distance to 0.1 NM?',
                    'options': ['341,1 NM', '136,7 NM', '129,3 NM', '210,0 NM'],
                    'options_en': ['341.1 NM', '136.7 NM', '129.3 NM', '210.0 NM'],
                    'correct_answer': '129,3 NM',
                    'explanation': 'À l’ouest, 008°20′ à 004°50′ donne 3°30′=3,5°. d=60×3,5×0,6157=129,297 NM. '
                                   '210 omet cos φ ; 341,1 divise par cos φ ; 136,7 traite les minutes comme '
                                   'centièmes (8,20−4,50=3,70). Ce résultat concerne le parallèle imposé, pas '
                                   'une orthodromie libre.',
                    'explanation_en': 'West longitudes 008°20′ to 004°50′ differ by 3°30′=3.5°. '
                                      'd=60×3.5×0.6157=129.297 NM. 210 omits cos φ; 341.1 divides by cos φ; '
                                      '136.7 treats minutes as hundredths (8.20−4.50=3.70). This is for the '
                                      'specified parallel, not an unrestricted great circle.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C02',
                    'concept_title': 'Distance sur un parallèle',
                    'level': 3,
                    'question': 'Annexe, vent initial : après calcul de la distance BC, quelle durée sur BC à '
                                '0,1 min près ?',
                    'question_en': 'Annex, initial wind: after calculating BC distance, what BC duration to 0.1 '
                                   'min?',
                    'options': ['66,3 min', '40,8 min', '45,6 min', '51,7 min'],
                    'options_en': ['66.3 min', '40.8 min', '45.6 min', '51.7 min'],
                    'correct_answer': '40,8 min',
                    'explanation': 'BC va vers l’est ; le vent du 270° est arrière : GS=170+20=190 kt. Distance '
                                   '129,297 NM, donc 60×129,297/190=40,831 min. 45,6 utilise TAS ; 51,7 inverse '
                                   'le vent (150 kt) ; 66,3 utilise 210 NM sans cosinus. Conserver les décimales '
                                   'pour l’horaire total.',
                    'explanation_en': 'BC goes east; wind from 270° is a tailwind: GS=170+20=190 kt. Distance '
                                      '129.297 NM, so 60×129.297/190=40.831 min. 45.6 uses TAS; 51.7 reverses '
                                      'wind (150 kt); 66.3 uses 210 NM without the cosine. Retain decimals for '
                                      'total timing.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C02',
                    'concept_title': 'Distance sur un parallèle',
                    'level': 3,
                    'question': 'Autre dossier : deux points à 48°N, longitudes 175°40′E et 177°50′W. Parcours '
                                'court le long du parallèle par le méridien 180° ; cos48°=0,6691. Distance au NM '
                                'près ?',
                    'question_en': 'Separate dossier: two points at 48°N, longitudes 175°40′E and 177°50′W. '
                                   'Short path along the parallel across 180°; cos48°=0.6691. Distance to the '
                                   'nearest NM?',
                    'options': ['261 NM', '87 NM', '390 NM', '285 NM'],
                    'options_en': ['261 NM', '87 NM', '390 NM', '285 NM'],
                    'correct_answer': '261 NM',
                    'explanation': 'Écart court : 4°20′ jusqu’à 180°, puis 2°10′, soit 6°30′=6,5°. '
                                   'Distance=60×6,5×0,6691=260,949 NM. 87 soustrait les magnitudes et obtient '
                                   '2°10′ ; 390 omet cos φ ; 285 obtient à tort 7,10° après calcul décimal '
                                   '180−175,40+180−177,50. Franchir 180° ne change pas automatiquement la date '
                                   'UTC.',
                    'explanation_en': 'Short difference: 4°20′ to 180°, then 2°10′, totalling 6°30′=6.5°. '
                                      'Distance=60×6.5×0.6691=260.949 NM. 87 subtracts magnitudes to get 2°10′; '
                                      '390 omits cos φ; 285 wrongly obtains 7.10° by decimal arithmetic '
                                      '180−175.40+180−177.50. Crossing 180° does not automatically change the '
                                      'UTC date.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C02',
                    'concept_title': 'Distance sur un parallèle',
                    'level': 3,
                    'question': 'Pour la liaison directe A–C, on propose la formule de distance sur un '
                                'parallèle. Quelle analyse est correcte ?',
                    'question_en': 'For direct A–C, the parallel-distance formula is proposed. Which analysis is '
                                   'correct?',
                    'options': ['Deux longitudes Ouest nécessitent leur somme dans la formule',
                                'Le cosinus de latitude n’est utilisable qu’à l’équateur',
                                'Prendre la latitude moyenne suffit pour une distance A–C exacte',
                                'Les latitudes diffèrent : la formule seule ne décrit pas A–C'],
                    'options_en': ['Two west longitudes require adding them in the formula',
                                   'The latitude cosine can only be used at the equator',
                                   'Using mean latitude is enough for an exact A–C distance',
                                   'Latitudes differ: this formula alone does not describe A–C'],
                    'correct_answer': 'Les latitudes diffèrent : la formule seule ne décrit pas A–C',
                    'explanation': 'La formule décrit un arc de latitude constante, alors que A et C n’ont pas '
                                   'la même latitude. Deux longitudes Ouest se soustraient ici ; le cosinus '
                                   'réduit justement la longueur hors équateur ; la latitude moyenne ne rétablit '
                                   'pas la composante nord–sud manquante. Définir et calculer le trajet A–C '
                                   'approprié.',
                    'explanation_en': 'The formula describes a constant-latitude arc, but A and C have different '
                                      'latitudes. Two west longitudes are subtracted here; the cosine '
                                      'specifically reduces length away from the equator; mean latitude does not '
                                      'restore the missing north–south component. Define and calculate the '
                                      'appropriate A–C path.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C03',
                    'concept_title': 'Orthodromie et loxodromie',
                    'level': 3,
                    'question': 'Le dossier impose un passage par B. Un logiciel propose l’arc mineur A–C, plus '
                                'court que A–B–C sur la sphère. Quel usage de cette information est justifié ?',
                    'question_en': 'The dossier requires passage through B. Software proposes the minor A–C arc, '
                                   'shorter than A–B–C on the sphere. What use of this information is justified?',
                    'options': ['Déduire une arrivée plus tôt sans recalculer le vent',
                                'Conserver les temps AB–BC pour le nouveau trajet direct',
                                'Comparer la géométrie, puis vérifier toute modification de route',
                                'Remplacer AB–BC puisque la distance calculée est moindre'],
                    'options_en': ['Infer earlier arrival without recalculating wind',
                                   'Keep AB–BC times for the new direct path',
                                   'Compare geometry, then verify any route amendment',
                                   'Replace AB–BC because calculated distance is shorter'],
                    'correct_answer': 'Comparer la géométrie, puis vérifier toute modification de route',
                    'explanation': 'La distance minimale est une propriété géométrique, pas une autorisation de '
                                   'supprimer B. Le changement exige vérification des contraintes et, s’il est '
                                   'retenu, de nouveaux vents et temps. Distance moindre ne suffit pas à prouver '
                                   'temps moindre ; les temps de l’ancienne route ne s’appliquent pas à la '
                                   'nouvelle.',
                    'explanation_en': 'Minimum distance is a geometric property, not permission to omit B. A '
                                      'change needs constraint checks and, if adopted, new wind and time '
                                      'calculations. Shorter distance alone does not prove shorter time; '
                                      'old-route times do not apply to the new route.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C03',
                    'concept_title': 'Orthodromie et loxodromie',
                    'level': 3,
                    'question': 'Quelle grandeur une loxodromie conserve-t-elle par définition ?',
                    'question_en': 'Which quantity does a rhumb line maintain by definition?',
                    'options': ['Le rapport constant entre TAS et vitesse sol',
                                'L’angle de la route vraie avec les méridiens',
                                'Le cap vrai de l’avion malgré un vent changeant',
                                'L’angle de la route avec les méridiens magnétiques'],
                    'options_en': ['A constant ratio of TAS to groundspeed',
                                   'True-track angle to the meridians',
                                   'Aircraft true heading despite changing wind',
                                   'Track angle to magnetic meridians'],
                    'correct_answer': 'L’angle de la route vraie avec les méridiens',
                    'explanation': 'La définition porte sur la direction du trajet par rapport au nord vrai '
                                   'local. Le cap dépend du vent ; la référence magnétique dépend de la '
                                   'déclinaison ; TAS/GS dépend du triangle des vitesses. Aucun de ces trois '
                                   'éléments n’est fixé par la géométrie loxodromique.',
                    'explanation_en': 'The definition concerns path direction relative to local true north. '
                                      'Heading depends on wind; magnetic reference depends on variation; TAS/GS '
                                      'depends on the wind triangle. Rhumb-line geometry fixes none of those '
                                      'three quantities.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C03',
                    'concept_title': 'Orthodromie et loxodromie',
                    'level': 3,
                    'question': 'BC est dessiné comme un segment horizontal sur une carte Mercator, à la '
                                'latitude de l’annexe. Quelle interprétation convient au trajet vers C ?',
                    'question_en': 'BC is drawn as a horizontal segment on a Mercator chart at the annex '
                                   'latitude. Which interpretation fits travel towards C?',
                    'options': ['Parallèle, route vraie 090°, loxodromie',
                                'Grand cercle, route vraie 090°, orthodromie',
                                'Parallèle, route magnétique 090°, loxodromie',
                                'Parallèle, route vraie 270°, loxodromie'],
                    'options_en': ['Parallel, true track 090°, rhumb line',
                                   'Great circle, true track 090°, great-circle route',
                                   'Parallel, magnetic track 090°, rhumb line',
                                   'Parallel, true track 270°, rhumb line'],
                    'correct_answer': 'Parallèle, route vraie 090°, loxodromie',
                    'explanation': 'Le parallèle non équatorial est une loxodromie, pas un grand cercle. Les '
                                   'longitudes Ouest diminuent vers C : on va vers l’est, route vraie 090° et '
                                   'non 270°. La route magnétique serait 096° avec la déclinaison donnée ; ce '
                                   'n’est pas le cap si le vent comporte du travers.',
                    'explanation_en': 'The non-equatorial parallel is a rhumb line, not a great circle. West '
                                      'longitudes decrease towards C: travel is eastbound, true track 090° '
                                      'rather than 270°. Magnetic track would be 096° with the supplied '
                                      'variation; this is not heading when wind has a cross-track component.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C03',
                    'concept_title': 'Orthodromie et loxodromie',
                    'level': 3,
                    'question': 'Variante géométrique BC : le logiciel fournit pour l’orthodromie une route '
                                'vraie initiale 088,6° et finale 091,4°. Même vent vrai du 270°/20 kt. Comment '
                                'établir caps et temps ?',
                    'question_en': 'BC geometric variant: software gives initial true track 088.6° and final '
                                   'track 091.4° for the great circle. Same true wind from 270°/20 kt. How '
                                   'should headings and times be established?',
                    'options': ['Garder le cap 090° et la vitesse sol de la branche parallèle',
                                'Moyenner les deux routes puis garder ce cap tout le trajet',
                                'Convertir les routes en magnétique et les utiliser comme caps',
                                'Recomposer le vent sur les routes locales puis sommer les temps'],
                    'options_en': ['Keep heading 090° and the parallel leg’s groundspeed',
                                   'Average both tracks and hold that heading throughout',
                                   'Convert tracks to magnetic and use them as headings',
                                   'Resolve wind against local tracks, then sum times'],
                    'correct_answer': 'Recomposer le vent sur les routes locales puis sommer les temps',
                    'explanation': 'La convergence des méridiens fait varier la route de l’orthodromie ; la '
                                   'composante de vent varie donc relativement à cette route. Garder 090° ou sa '
                                   'moyenne ne suit pas exactement la courbe ; la conversion magnétique n’annule '
                                   'pas la dérive. Les deux angles seuls ne donnent pas un journal complet : '
                                   'utiliser les distances et conditions des tronçons.',
                    'explanation_en': 'Meridian convergence changes great-circle track, so wind components '
                                      'relative to track change too. Holding 090° or the mean does not follow '
                                      'the curve exactly; magnetic conversion does not cancel drift. Two angles '
                                      'alone do not give a complete log: use segment distances and conditions.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C04',
                    'concept_title': 'Conventions de cap et temps',
                    'level': 3,
                    'question': 'Annexe, AB et vent initial : quel triplet cap vrai / cap magnétique / GS, à 0,1 '
                                'près ? Annuler la dérive sur la route imposée.',
                    'question_en': 'Annex, AB with initial wind: which true heading / magnetic heading / GS '
                                   'triplet, to 0.1? Cancel drift on the specified track.',
                    'options': ['353,2° / 347,2° / 168,8 kt',
                                '000,0° / 006,0° / 170,0 kt',
                                '353,2° / 359,2° / 168,8 kt',
                                '006,8° / 012,8° / 168,8 kt'],
                    'options_en': ['353.2° / 347.2° / 168.8 kt',
                                   '000.0° / 006.0° / 170.0 kt',
                                   '353.2° / 359.2° / 168.8 kt',
                                   '006.8° / 012.8° / 168.8 kt'],
                    'correct_answer': '353,2° / 359,2° / 168,8 kt',
                    'explanation': 'AB est au nord. Le vent de l’ouest pousse à droite : viser à gauche, '
                                   'δ=−arcsin(20/170)=−6,756°. Cap vrai 353,244°, puis +6° Ouest donne 359,244° '
                                   'magnétique ; GS=√(170²−20²)=168,819 kt. 006,8° inverse la correction de '
                                   'dérive ; 347,2° inverse le signe de déclinaison ; 000°/170 ignore le '
                                   'travers. Aucun cap compas n’est demandé.',
                    'explanation_en': 'AB is northbound. West wind pushes right: aim left, '
                                      'δ=−arcsin(20/170)=−6.756°. True heading 353.244°, then +6° west gives '
                                      'magnetic 359.244°; GS=√(170²−20²)=168.819 kt. 006.8° reverses drift '
                                      'correction; 347.2° reverses variation; 000°/170 ignores crosswind. No '
                                      'compass heading is requested.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C04',
                    'concept_title': 'Conventions de cap et temps',
                    'level': 3,
                    'question': 'Annexe : sur BC seulement, le vent devient 360° vrai/30 kt, TAS inchangée. Quel '
                                'cap magnétique et quelle durée sur BC, à 0,1 près ?',
                    'question_en': 'Annex: on BC only, wind becomes 360° true/30 kt, TAS unchanged. What '
                                   'magnetic heading and BC duration, to 0.1?',
                    'options': ['096,0° et 45,6 min',
                                '085,8° et 46,4 min',
                                '106,2° et 46,4 min',
                                '073,8° et 46,4 min'],
                    'options_en': ['096.0° and 45.6 min',
                                   '085.8° and 46.4 min',
                                   '106.2° and 46.4 min',
                                   '073.8° and 46.4 min'],
                    'correct_answer': '085,8° et 46,4 min',
                    'explanation': 'Route est 090°. Le vent du nord pousse au sud : cap '
                                   'vrai=90−arcsin(30/170)=79,836° ; cap magnétique=85,836°. '
                                   'GS=√(170²−30²)=167,332 kt ; durée=60×129,297/167,332=46,362 min. 106,2° vise '
                                   'du mauvais côté ; 073,8° soustrait la déclinaison Ouest ; 096°/45,6 ignore '
                                   'le travers et utilise TAS comme GS.',
                    'explanation_en': 'Track is east, 090°. North wind pushes south: true '
                                      'heading=90−arcsin(30/170)=79.836°; magnetic heading=85.836°. '
                                      'GS=√(170²−30²)=167.332 kt; time=60×129.297/167.332=46.362 min. 106.2° '
                                      'aims to the wrong side; 073.8° subtracts west variation; 096°/45.6 '
                                      'ignores crosswind and uses TAS as GS.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C04',
                    'concept_title': 'Conventions de cap et temps',
                    'level': 3,
                    'question': 'Annexe, vent initial sur les deux branches, passage par B sans délai. Quelle '
                                'arrivée à C, arrondie à la minute la plus proche après le calcul complet ?',
                    'question_en': 'Annex, initial wind on both legs, no delay at B. What arrival at C, rounded '
                                   'to the nearest minute after the complete calculation?',
                    'options': ['00:21 UTC le 13 novembre',
                                '00:21 UTC le 12 novembre',
                                '00:25 UTC le 13 novembre',
                                '00:19 UTC le 13 novembre'],
                    'options_en': ['00:21 UTC on 13 November',
                                   '00:21 UTC on 12 November',
                                   '00:25 UTC on 13 November',
                                   '00:19 UTC on 13 November'],
                    'correct_answer': '00:21 UTC le 13 novembre',
                    'explanation': 'AB : 60×50/√(170²−20²)=17,770 min. BC : 60×129,297/190=40,831 min. Total '
                                   '58,601 min ; 23:22 le 12 +58 min 36 s≈00:20:36 le 13, arrondi 00:21. Le 12 '
                                   'oublie le changement de date ; 00:25 utilise TAS sur les deux branches ; '
                                   '00:19 ajoute le vent comme arrière sur AB aussi. N’arrondir qu’à la fin.',
                    'explanation_en': 'AB: 60×50/√(170²−20²)=17.770 min. BC: 60×129.297/190=40.831 min. Total '
                                      '58.601 min; 23:22 on the 12th +58 min 36 s≈00:20:36 on the 13th, rounded '
                                      '00:21. The 12th omits date rollover; 00:25 uses TAS on both legs; 00:19 '
                                      'adds tailwind on AB too. Round only at the end.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C04',
                    'concept_title': 'Conventions de cap et temps',
                    'level': 3,
                    'question': 'Révision du dossier : AB a réellement pris 24 min ; sur BC, vent maintenant '
                                '360° vrai/30 kt, TAS 170 kt. Aucun délai à B. Nouvelle arrivée à C, à la minute '
                                'la plus proche ?',
                    'question_en': 'Dossier revision: AB actually took 24 min; on BC, wind is now 360° true/30 '
                                   'kt, TAS 170 kt. No delay at B. Revised arrival at C, to the nearest minute?',
                    'options': ['00:27 UTC le 13 novembre',
                                '00:26 UTC le 13 novembre',
                                '00:32 UTC le 12 novembre',
                                '00:32 UTC le 13 novembre'],
                    'options_en': ['00:27 UTC on 13 November',
                                   '00:26 UTC on 13 November',
                                   '00:32 UTC on 12 November',
                                   '00:32 UTC on 13 November'],
                    'correct_answer': '00:32 UTC le 13 novembre',
                    'explanation': 'BC : 129,297 NM à √(170²−30²)=167,332 kt, soit 46,362 min. Depuis départ : '
                                   '24+46,362=70,362 min ; 23:22 le 12 donne 00:32:22 le 13, arrondi 00:32. '
                                   '00:27 conserve l’ancien vent BC ; 00:26 conserve le temps prévu AB au lieu '
                                   'du réel ; le 12 oublie minuit. Le nouveau vent ne réécrit pas le temps déjà '
                                   'observé.',
                    'explanation_en': 'BC: 129.297 NM at √(170²−30²)=167.332 kt, taking 46.362 min. Since '
                                      'departure: 24+46.362=70.362 min; 23:22 on the 12th gives 00:32:22 on the '
                                      '13th, rounded 00:32. 00:27 retains old BC wind; 00:26 uses planned AB '
                                      'time instead of actual; the 12th omits midnight. New wind does not '
                                      'rewrite observed elapsed time.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'},
                   {'concept_id': 'ATPL_061_001_C04',
                    'concept_title': 'Conventions de cap et temps',
                    'level': 3,
                    'question': 'Arrivée à C : 00:32 UTC le 13 novembre. Ouverture : 01:00 heure civile locale, '
                                'sans décalage UTC ni date locale d’ouverture. Quelle méthode permet de comparer '
                                'ces horaires ?',
                    'question_en': 'Arrival at C: 00:32 UTC on 13 November. Opening: 01:00 local civil time, '
                                   'without UTC offset or local opening date. Which method allows these times to '
                                   'be compared?',
                    'options': ['Comparer directement 00:32 et 01:00 sur le même cadran',
                                'Reprendre le décalage d’un vol estival sans vérifier la date',
                                'Obtenir le décalage applicable et la date locale d’ouverture',
                                'Appliquer les 19 min 20 s Ouest issus de la longitude'],
                    'options_en': ['Compare 00:32 and 01:00 directly on the same clock',
                                   'Reuse a summer flight’s offset without checking the date',
                                   'Obtain the applicable offset and local opening date',
                                   'Apply 19 min 20 s west derived from longitude'],
                    'correct_answer': 'Obtenir le décalage applicable et la date locale d’ouverture',
                    'explanation': 'Il faut exprimer arrivée et ouverture sur la même référence datée. Les 4°50′ '
                                   'Ouest donnent 19 min 20 s de temps solaire moyen, pas le fuseau civil. '
                                   'Comparer les cadrans ignore le décalage ; réutiliser l’été suppose une règle '
                                   'saisonnière non fournie. Sans le décalage applicable et la date, aucune '
                                   'conclusion avant/après ouverture n’est établie.',
                    'explanation_en': 'Arrival and opening need the same dated time reference. 4°50′ west gives '
                                      '19 min 20 s of mean solar time, not a civil time zone. Comparing clock '
                                      'readings ignores the offset; reusing summer assumes an unsupplied '
                                      'seasonal rule. Without the applicable offset and date, arrival before or '
                                      'after opening is not established.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:061'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 061'}]}
    save(data)
    path = ROOT / 'content/fr/atpl/navigation/ATPL_061_001_application.json'
    saved = json.loads(path.read_text(encoding='utf-8'))
    annexes = {1: 'atpl-061-001-route-log', 3: 'atpl-061-001-route-log', 4: 'atpl-061-001-route-log', 6: 'atpl-061-001-route-log', 9: 'atpl-061-001-route-log', 11: 'atpl-061-001-route-log', 12: 'atpl-061-001-route-log', 13: 'atpl-061-001-route-log', 14: 'atpl-061-001-route-log'}
    for number, stem in annexes.items():
        for field, folder, label in [('question','','Dossier'),('question_en','en/','Dossier')]:
            saved['questions'][number-1][field] += f'\n\n![{label}](/illustrations/{folder}{stem}.svg)'
    path.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
