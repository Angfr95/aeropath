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
                  'learning_objective': 'Tirer des distances de coordonnées, calculer caps et vitesses sol avec '
                                        'le vent, prévoir une heure d’arrivée UTC et la corriger en vol.',
                  'learning_objective_en': 'Work out distances from coordinates, calculate headings and '
                                           'groundspeeds with wind, predict a UTC arrival time and correct it in '
                                           'flight.',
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
                                   'title': 'Un degré de longitude rétrécit vers le pôle',
                                   'title_en': 'A degree of longitude shrinks towards the pole',
                                   'subtitle': 'Sur la sphère, puis sur la carte de Mercator.',
                                   'subtitle_en': 'On the sphere, then on the Mercator chart.',
                                   'alt': 'À gauche, un globe : un degré de longitude vaut 60 NM à l’équateur et '
                                          '30 NM à 60° de latitude, où le cosinus vaut 0,5. À droite, une carte '
                                          'de Mercator : entre A et B, la loxodromie est droite et garde une '
                                          'route constante ; l’orthodromie, plus courte, est courbée vers le '
                                          'pôle.',
                                   'alt_en': 'On the left, a globe: one degree of longitude is worth 60 NM at '
                                             'the equator and 30 NM at 60° of latitude, where the cosine is 0.5. '
                                             'On the right, a Mercator chart: between A and B, the rhumb line is '
                                             'straight and keeps a constant track; the great circle, shorter, '
                                             'bends towards the pole.'}},
     'concepts': [{'concept_id': 'ATPL_061_001_C01',
                   'title': 'Lire les coordonnées',
                   'title_en': 'Read coordinates',
                   'content': 'La latitude mesure l’angle au nord ou au sud de l’équateur ; la longitude l’angle '
                              'à l’est ou à l’ouest du méridien origine. Une minute de latitude mesure en '
                              'moyenne un mille nautique (NM), soit 1 852 m ; un degré de latitude vaut donc 60 '
                              'NM. Deux points du même méridien séparés de 2°30′ de latitude sont distants '
                              'd’environ 150 NM. Pour la longitude, cette règle ne vaut que sur l’équateur : les '
                              'autres parallèles sont des cercles plus petits.\n'
                              '\n'
                              '### Lire avant de calculer\n'
                              'Les minutes ne sont pas des centièmes de degré : 51°10′ = 51 + 10/60 = 51,17°. '
                              'Convertissez ainsi, ou comptez tout en minutes d’arc. Regardez ensuite '
                              'l’hémisphère : au nord de l’équateur, une latitude qui augmente à longitude '
                              'constante signifie une route vraie plein nord. Les distances de ce chapitre '
                              'supposent une Terre sphérique ; l’erreur reste inférieure à 1 %.',
                   'content_en': 'Latitude measures angle north or south of the equator; longitude measures '
                                 'angle east or west of the prime meridian. One minute of latitude measures on '
                                 'average one nautical mile (NM), i.e. 1,852 m; one degree of latitude is '
                                 'therefore 60 NM. Two points on the same meridian separated by 2°30′ latitude '
                                 'are approximately 150 NM apart. For longitude, this rule holds only on the '
                                 'equator: the other parallels are smaller circles.\n'
                                 '\n'
                                 '### Read before calculating\n'
                                 'Minutes are not hundredths of a degree: 51°10′ = 51 + 10/60 = 51.17°. Convert '
                                 'in this way, or count everything in arcminutes. Then look at the hemisphere: '
                                 'north of the equator, a latitude that increases at constant longitude means a '
                                 'true track due north. The distances in this chapter assume a spherical Earth; '
                                 'the error stays below 1%.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_061_001_C02',
                   'title': 'Distance sur un parallèle',
                   'title_en': 'Distance along a parallel',
                   'content': 'Sur un parallèle de latitude φ, distance ≈ 60 × différence de longitude en degrés '
                              '× cos φ, en NM. À 60° de latitude, cos φ = 0,5 : 4° de longitude représentent 120 '
                              'NM le long du parallèle. L’orthodromie entre les deux mêmes points est plus '
                              'courte, sauf sur l’équateur. Vérifier le passage du méridien 180° : entre 179°E '
                              'et 179°W, le petit écart est 2°, pas 358°.\n'
                              '\n'
                              '### Pourquoi le cosinus ?\n'
                              'Un parallèle est un cercle de rayon R cos φ, où R est le rayon de la Terre : plus '
                              'la latitude est élevée, plus un degré de longitude est court. La formule suppose '
                              'que la latitude ne change pas. Entre deux points de latitudes différentes, elle '
                              'ne mesure que la partie est–ouest du trajet. Sur une route à plusieurs branches, '
                              'calculez chaque distance, puis chaque temps avec la vitesse sol de la branche, et '
                              'n’arrondissez l’heure qu’à la fin.',
                   'content_en': 'Along a parallel at latitude φ, distance ≈ 60 × longitude difference in '
                                 'degrees × cos φ, in NM. At latitude 60°, cos φ = 0.5: 4° longitude represents '
                                 '120 NM along the parallel. The great circle between the same two points is '
                                 'shorter, except on the equator. Check the 180° meridian crossing: between '
                                 '179°E and 179°W, the smaller difference is 2°, not 358°.\n'
                                 '\n'
                                 '### Why the cosine?\n'
                                 'A parallel is a circle of radius R cos φ, where R is the radius of the Earth: '
                                 'the higher the latitude, the shorter a degree of longitude. The formula '
                                 'assumes that the latitude does not change. Between two points at different '
                                 'latitudes, it measures just the east–west part of the flight. On a route with '
                                 'several legs, calculate each distance, then each time with the groundspeed of '
                                 'the leg, and round the time only at the end.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_061_001_C03',
                   'title': 'Orthodromie et loxodromie',
                   'title_en': 'Great circle and rhumb line',
                   'content': 'L’orthodromie est l’arc de grand cercle qui relie deux points : c’est le chemin '
                              'le plus court. La loxodromie coupe tous les méridiens sous le même angle : sa '
                              'route vraie est constante. Sur une carte Mercator, la loxodromie est une droite ; '
                              'l’orthodromie est une courbe bombée vers le pôle de l’hémisphère survolé. Les '
                              'méridiens et l’équateur sont les deux à la fois. Ailleurs, la route vraie d’une '
                              'orthodromie change en chemin, parce que les méridiens convergent vers les pôles. '
                              'Ce changement, la convergence, vaut environ l’écart de longitude × sin de la '
                              'latitude moyenne.\n'
                              '\n'
                              '### De la route au cap\n'
                              'La loxodromie fixe la route au sol, pas le cap : si le vent change, le cap change '
                              'aussi. Sur une orthodromie, la route change en chemin : il faut recalculer la '
                              'dérive par tronçons, même si le vent reste le même. La route la plus courte n’est '
                              'pas forcément la plus rapide : un vent de face plus fort peut annuler le gain de '
                              'distance. Sur une nouvelle route, refaites donc le triangle des vitesses. Et un '
                              'point de passage imposé ne se supprime pas sans clairance.',
                   'content_en': 'A great-circle route is the arc of great circle that joins two points: it is '
                                 'the shortest path. A rhumb line crosses all meridians at the same angle: its '
                                 'true track is constant. On a Mercator chart, the rhumb line is a straight '
                                 'line; the great circle is a curve bulging towards the pole of the hemisphere '
                                 'being flown over. The meridians and the equator are both at once. Elsewhere, '
                                 'the true track of a great circle changes along the way, because the meridians '
                                 'converge towards the poles. This change, the convergence, is approximately the '
                                 'difference of longitude × sin of the mean latitude.\n'
                                 '\n'
                                 '### From track to heading\n'
                                 'A rhumb line fixes the track over the ground, not the heading: if the wind '
                                 'changes, the heading changes too. Along a great circle, the track changes '
                                 'along the way: drift must be recalculated by segments, even if the wind stays '
                                 'the same. The shortest route is not necessarily the quickest: a stronger '
                                 'headwind can cancel the distance saved. On a new route, therefore, solve the '
                                 'wind triangle again. And a required waypoint cannot be skipped without a '
                                 'clearance.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_061_001_C04',
                   'title': 'Conventions de cap et temps',
                   'title_en': 'Heading and time conventions',
                   'content': 'Route magnétique = route vraie + déclinaison Ouest, ou − déclinaison Est ; '
                              'ramenez le résultat entre 000° et 359°. Calculez d’abord le cap vrai, avec un '
                              'vent donné par rapport au nord vrai, puis convertissez ce cap en magnétique. En '
                              'temps universel (UTC), notez la date quand vous passez minuit : 23:40 + 1 h 35 = '
                              '01:15 le lendemain. La Terre tourne de 15° par heure : la longitude donne l’heure '
                              'solaire moyenne (LMT), à raison de 4 min par degré. L’heure légale, elle, est '
                              'fixée par chaque État et avance souvent d’une heure en été. Exemple : avec UTC + '
                              '1 h en hiver et UTC + 2 h en été, 08:00, heure légale, le 10 décembre correspond '
                              'à 07:00 UTC.\n'
                              '\n'
                              '### Construire le triangle, puis le journal de navigation\n'
                              'Le déplacement de l’avion au sol est la somme de deux vecteurs : sa vitesse dans '
                              'l’air et le vent. Le vent est nommé par sa **provenance** : un vent du nord '
                              'pousse vers le sud. Pour rester sur la route, tournez le nez du côté d’où vient '
                              'le vent. Dans ce chapitre, vents et routes sont donnés par rapport au nord vrai ; '
                              'la vitesse vraie dans l’air (TAS) et le vent sont constants sur chaque branche. '
                              'La vitesse sol se note GS.\n'
                              '\n'
                              'Décomposez le vent sur la route : Wtr est la composante qui pousse **vers la '
                              'droite** (négative vers la gauche), Wlong celle qui agit dans le sens de la route '
                              '(positive de l’arrière, négative de face). Avec δ = cap vrai − route vraie : TAS '
                              'sin δ = −Wtr, puis GS = TAS cos δ + Wlong. Si le vent W est exactement de '
                              'travers, la correction vaut arcsin(W/TAS), du côté du vent, et GS = √(TAS²−W²). '
                              'S’il est dans l’axe, δ = 0 et GS = TAS ± W. Ne retranchez pas un vent de travers '
                              'de la TAS. Réglez la calculatrice en degrés.\n'
                              '\n'
                              '**Exemple :** 84 NM vers l’ouest, TAS 160 kt, vent du 000° vrai pour 32 kt, '
                              'déclinaison 5° Est. Le vent pousse vers le sud : visez au nord de l’ouest. '
                              'Correction : arcsin(32/160) = 11,54° ; cap vrai 281,54°, cap magnétique 276,54°. '
                              'GS = √(160²−32²) = 156,77 kt ; durée = 60 × 84/156,77 = 32,15 min. Pour obtenir '
                              'un cap compas, il faudrait encore corriger la déviation, propre au compas de '
                              'l’avion.\n'
                              '\n'
                              'Dans le journal de navigation, écrivez une ligne par branche : distance, route '
                              'vraie, vent, cap vrai, GS, cap magnétique, temps. Additionnez les temps en '
                              'minutes, puis ajoutez-les à l’heure UTC de départ, avec la date. En vol, '
                              'remplacez le temps prévu des branches terminées par le temps réel, et ne '
                              'recalculez que les branches qui restent. Pour comparer votre arrivée à '
                              'l’ouverture d’un terrain, convertissez l’heure légale en UTC avec le décalage en '
                              'vigueur ce jour-là : la longitude ne le donne pas.',
                   'content_en': 'Magnetic track = true track + west variation, or − east variation; bring the '
                                 'result between 000° and 359°. First calculate the true heading, with a wind '
                                 'given relative to true north, then convert this heading to magnetic. In '
                                 'coordinated universal time (UTC), note the date when you pass midnight: 23:40 '
                                 '+ 1 h 35 = 01:15 the next day. The Earth turns 15° per hour: longitude gives '
                                 'local mean time (LMT), at 4 min per degree. The time in use is set by each '
                                 'State and is often moved one hour ahead in summer (daylight saving time). '
                                 'Example: with UTC + 1 h in winter and UTC + 2 h in summer, 08:00 local time on '
                                 '10 December is 07:00 UTC.\n'
                                 '\n'
                                 '### Build the wind triangle, then the navigation log\n'
                                 'The movement of the aircraft over the ground is the sum of two vectors: its '
                                 'velocity through the air and the wind. Wind is named for where it comes '
                                 '**from**: a north wind pushes south. To stay on track, turn the nose towards '
                                 'the side the wind comes from. In this chapter, winds and tracks are given '
                                 'relative to true north; the true airspeed (TAS) and the wind are constant on '
                                 'each leg. The groundspeed is written GS.\n'
                                 '\n'
                                 'Resolve the wind along the track: Wcross is the component that pushes '
                                 '**towards the right** (negative towards the left), Walong the one acting in '
                                 'the direction of the track (positive from behind, negative from ahead). With δ '
                                 '= true heading − true track: TAS sin δ = −Wcross, then GS = TAS cos δ + '
                                 'Walong. If the wind W is exactly across the track, the correction is '
                                 'arcsin(W/TAS), towards the wind, and GS = √(TAS²−W²). If it is along the '
                                 'track, δ = 0 and GS = TAS ± W. Do not subtract a crosswind from the TAS. Set '
                                 'the calculator to degrees.\n'
                                 '\n'
                                 '**Example:** 84 NM westbound, TAS 160 kt, wind from 000° true at 32 kt, '
                                 'variation 5° east. The wind pushes south: aim north of west. Correction: '
                                 'arcsin(32/160) = 11.54°; true heading 281.54°, magnetic heading 276.54°. GS = '
                                 '√(160²−32²) = 156.77 kt; time = 60 × 84/156.77 = 32.15 min. To obtain a '
                                 'compass heading, you would also have to correct for deviation, which is '
                                 'specific to the aircraft’s compass.\n'
                                 '\n'
                                 'In the navigation log, write one line per leg: distance, true track, wind, '
                                 'true heading, GS, magnetic heading, time. Add the times in minutes, then add '
                                 'them to the UTC departure time, with the date. In flight, replace the planned '
                                 'time of completed legs with the actual time, and recalculate just the legs '
                                 'that remain. To compare your arrival with the opening of an aerodrome, convert '
                                 'local time to UTC with the offset in force on that day: longitude does not '
                                 'give it.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 061',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_061_001_C01',
                    'concept_title': 'Lire les coordonnées',
                    'level': 3,
                    'question': 'D’après l’annexe, à quelle distance et dans quelle direction se trouve B par '
                                'rapport à A ?',
                    'question_en': 'According to the appendix, how far and in which direction is B from A?',
                    'options': ['50 NM vers le nord',
                                '50 NM vers le sud',
                                '54 NM vers le nord',
                                '54 NM vers le sud'],
                    'options_en': ['50 NM to the north',
                                   '50 NM to the south',
                                   '54 NM to the north',
                                   '54 NM to the south'],
                    'correct_answer': '50 NM vers le nord',
                    'explanation': 'Les deux points ont la même longitude : seule la latitude change. 52°00′ − '
                                   '51°10′ = 50′, soit 50 NM. La latitude nord augmente de A à B : B est au nord '
                                   'de A. 54 NM lit 51°10′ comme 51,10° : les minutes ne sont pas des centièmes '
                                   'de degré. « Vers le sud » donne la direction de A vue de B, ou lit la '
                                   'latitude comme dans l’hémisphère Sud.',
                    'explanation_en': 'Both points have the same longitude: only the latitude changes. 52°00′ − '
                                      '51°10′ = 50′, i.e. 50 NM. The north latitude increases from A to B: B is '
                                      'north of A. 54 NM reads 51°10′ as 51.10°: minutes are not hundredths of a '
                                      'degree. “To the south” gives the direction of A seen from B, or reads the '
                                      'latitude as in the southern hemisphere.',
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
                    'question': 'Sur quelles lignes du globe un arc d’une minute mesure-t-il environ 1 NM ?',
                    'question_en': 'Along which lines on the globe does an arc of one minute measure about 1 NM?',
                    'options': ['Tous les méridiens et tous les parallèles',
                                'Le méridien origine et tous les parallèles',
                                'Le méridien origine et l’équateur',
                                'Tous les méridiens et l’équateur'],
                    'options_en': ['All the meridians and all the parallels',
                                   'The prime meridian and all the parallels',
                                   'The prime meridian and the equator',
                                   'All the meridians and the equator'],
                    'correct_answer': 'Tous les méridiens et l’équateur',
                    'explanation': 'Les méridiens et l’équateur ont le rayon de la Terre : une minute d’arc y '
                                   'mesure environ 1 NM, soit 1 852 m. Un autre parallèle est un cercle plus '
                                   'petit : une minute de longitude y vaut 1 NM × cos de la latitude, donc 0,5 '
                                   'NM à 60°. Le méridien origine sert à compter les longitudes ; il a la même '
                                   'longueur que les autres méridiens.',
                    'explanation_en': 'The meridians and the equator have the radius of the Earth: one minute of '
                                      'arc along them measures about 1 NM, i.e. 1,852 m. Any other parallel is a '
                                      'smaller circle: one minute of longitude there is 1 NM × cos of the '
                                      'latitude, so 0.5 NM at 60°. The prime meridian is used to count '
                                      'longitudes; it has the same length as the other meridians.',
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
                    'question': 'BC suit le parallèle 52°N, comme le montre l’annexe. Quelle est la distance de '
                                'B à C, à 0,1 NM près ?',
                    'question_en': 'BC follows the 52°N parallel, as the appendix shows. What is the distance '
                                   'from B to C, to the nearest 0.1 NM?',
                    'options': ['341,1 NM', '136,7 NM', '129,3 NM', '210,0 NM'],
                    'options_en': ['341.1 NM', '136.7 NM', '129.3 NM', '210.0 NM'],
                    'correct_answer': '129,3 NM',
                    'explanation': 'Écart de longitude : 8°20′ − 4°50′ = 3°30′ = 3,5°. Distance : 60 × 3,5 × '
                                   '0,6157 = 129,3 NM. 210,0 NM oublie le cosinus, 341,1 NM divise par lui. '
                                   '136,7 NM lit les minutes comme des centièmes : 8,20 − 4,50 = 3,70°.',
                    'explanation_en': 'Difference of longitude: 8°20′ − 4°50′ = 3°30′ = 3.5°. Distance: 60 × 3.5 '
                                      '× 0.6157 = 129.3 NM. 210.0 NM forgets the cosine, 341.1 NM divides by it. '
                                      '136.7 NM reads the minutes as hundredths: 8.20 − 4.50 = 3.70°.',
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
                    'question': 'Avec le vent de l’annexe, combien de temps dure la branche BC, à 0,1 min près ?',
                    'question_en': 'With the wind in the appendix, how long does leg BC take, to the nearest 0.1 '
                                   'min?',
                    'options': ['66,3 min', '40,8 min', '45,6 min', '51,7 min'],
                    'options_en': ['66.3 min', '40.8 min', '45.6 min', '51.7 min'],
                    'correct_answer': '40,8 min',
                    'explanation': 'BC va vers l’est et le vent vient de l’ouest : il est arrière, GS = 170 + 20 '
                                   '= 190 kt. Pour 129,3 NM : 129,3/190 × 60 = 40,8 min. 45,6 min oublie le vent '
                                   '(170 kt) ; 51,7 min le compte de face (150 kt) ; 66,3 min prend 210 NM, sans '
                                   'le cosinus.',
                    'explanation_en': 'BC goes east and the wind comes from the west: it is a tailwind, GS = 170 '
                                      '+ 20 = 190 kt. For 129.3 NM: 129.3/190 × 60 = 40.8 min. 45.6 min forgets '
                                      'the wind (170 kt); 51.7 min counts it as a headwind (150 kt); 66.3 min '
                                      'uses 210 NM, without the cosine.',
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
                    'question': 'Deux points sont sur le parallèle 48°N, l’un à 175°40′E, l’autre à 177°50′W. '
                                'Avec cos 48° = 0,6691, quelle distance les sépare le long du parallèle, par le '
                                'côté le plus court ?',
                    'question_en': 'Two points lie on the 48°N parallel, one at 175°40′E, the other at 177°50′W. '
                                   'With cos 48° = 0.6691, what is the distance between them along the parallel, '
                                   'the shorter way round?',
                    'options': ['261 NM', '87 NM', '390 NM', '285 NM'],
                    'options_en': ['261 NM', '87 NM', '390 NM', '285 NM'],
                    'correct_answer': '261 NM',
                    'explanation': 'Le côté le plus court passe par le méridien 180° : 4°20′ d’une part, 2°10′ '
                                   'de l’autre, soit 6°30′ = 6,5°. Distance : 60 × 6,5 × 0,6691 = 261 NM. 390 NM '
                                   'oublie le cosinus. 87 NM soustrait les deux longitudes (2°10′), alors '
                                   'qu’elles sont de part et d’autre du 180°. 285 NM lit les minutes comme des '
                                   'centièmes (7,10°).',
                    'explanation_en': 'The shorter way passes through the 180° meridian: 4°20′ on one side, '
                                      '2°10′ on the other, i.e. 6°30′ = 6.5°. Distance: 60 × 6.5 × 0.6691 = 261 '
                                      'NM. 390 NM forgets the cosine. 87 NM subtracts the two longitudes '
                                      '(2°10′), although they are on either side of 180°. 285 NM reads the '
                                      'minutes as hundredths (7.10°).',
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
                    'question': 'Vous appliquez aux points A et C de l’annexe la formule 60 × écart de longitude '
                                '× cos 52°. Comparé à la distance directe de A à C, le résultat est-il trop '
                                'court ou trop long, et pourquoi ?',
                    'question_en': 'You apply the formula 60 × difference of longitude × cos 52° to points A and '
                                   'C in the appendix. Compared with the direct distance from A to C, is the '
                                   'result too short or too long, and why?',
                    'options': ['Trop court : les deux longitudes Ouest devaient s’additionner',
                                'Trop long : l’orthodromie est plus courte que le parallèle',
                                'Trop long : le cosinus de la latitude moyenne est plus petit',
                                'Trop court : l’écart de latitude entre A et C n’est pas compté'],
                    'options_en': ['Too short: the two west longitudes should be added',
                                   'Too long: the great circle is shorter than the parallel',
                                   'Too long: the cosine of the mean latitude is smaller',
                                   'Too short: the latitude difference from A to C is left out'],
                    'correct_answer': 'Trop court : l’écart de latitude entre A et C n’est pas compté',
                    'explanation': 'La formule ne mesure que la partie est–ouest, le long d’un parallèle. Or C '
                                   'est aussi 50 NM plus au nord que A : la distance directe est plus longue. '
                                   'Deux longitudes Ouest se soustraient. La latitude moyenne, 51°35′, a un '
                                   'cosinus un peu plus grand que cos 52°, pas plus petit. L’orthodromie est '
                                   'plus courte que le parallèle entre deux points de même latitude, ce qui '
                                   'n’est pas le cas ici.',
                    'explanation_en': 'The formula measures only the east–west part, along a parallel. But C is '
                                      'also 50 NM farther north than A: the direct distance is longer. Two west '
                                      'longitudes are subtracted. The mean latitude, 51°35′, has a cosine '
                                      'slightly larger than cos 52°, not smaller. The great circle is shorter '
                                      'than the parallel between two points at the same latitude, which is not '
                                      'the case here.',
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
                    'question': 'Un logiciel propose la route directe de A à C, plus courte que le trajet par B. '
                                'Pour savoir si vous arriverez plus tôt, par quelle vitesse divisez-vous la '
                                'distance A–C ?',
                    'question_en': 'Software suggests the direct route from A to C, shorter than the flight via '
                                   'B. To find out whether you will arrive earlier, by which speed do you divide '
                                   'the distance A–C?',
                    'options': ['La moyenne des GS trouvées sur AB et sur BC',
                                'La GS déjà trouvée sur la plus longue des branches',
                                'La GS trouvée en refaisant le triangle sur A–C',
                                'La TAS, puisqu’elle est la même sur les deux trajets'],
                    'options_en': ['The mean of the GS found on AB and on BC',
                                   'The GS already found on the longer of the legs',
                                   'The GS found by solving the triangle again on A–C',
                                   'The TAS, since it is the same on both routes'],
                    'correct_answer': 'La GS trouvée en refaisant le triangle sur A–C',
                    'explanation': 'Le même vent n’agit pas de la même façon sur une autre route : refaites le '
                                   'triangle des vitesses pour A–C, puis divisez la distance par la vitesse sol '
                                   'trouvée. Les vitesses sol d’AB et de BC, ou leur moyenne, valent pour '
                                   'd’autres routes ; la TAS oublie le vent. Une route plus courte peut même '
                                   'prendre plus de temps si le vent de face y est plus fort. Et si le passage '
                                   'par B est imposé, on ne le supprime pas sans clairance.',
                    'explanation_en': 'The same wind does not act in the same way on another track: solve the '
                                      'wind triangle again for A–C, then divide the distance by the groundspeed '
                                      'found. The groundspeeds on AB and BC, or their mean, apply to other '
                                      'tracks; the TAS forgets the wind. A shorter route may even take longer if '
                                      'the headwind is stronger there. And if passing B is required, it cannot '
                                      'be skipped without a clearance.',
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
                    'question': 'Le vent et la déclinaison varient en chemin. Qu’est-ce qui reste constant pour '
                                'un avion qui suit une loxodromie ?',
                    'question_en': 'The wind and the variation change along the way. What stays constant for an '
                                   'aircraft following a rhumb line?',
                    'options': ['Son cap magnétique', 'Sa route vraie', 'Son cap vrai', 'Sa route magnétique'],
                    'options_en': ['Its magnetic heading',
                                   'Its true track',
                                   'Its true heading',
                                   'Its magnetic track'],
                    'correct_answer': 'Sa route vraie',
                    'explanation': 'Une loxodromie coupe tous les méridiens sous le même angle : cet angle est '
                                   'la route vraie, qui reste donc constante. Le cap vrai change avec le vent, '
                                   'puisqu’il contient la correction de dérive. La route magnétique change avec '
                                   'la déclinaison. Le cap magnétique change avec les deux.',
                    'explanation_en': 'A rhumb line crosses all meridians at the same angle: this angle is the '
                                      'true track, which therefore stays constant. The true heading changes with '
                                      'the wind, since it includes the drift correction. The magnetic track '
                                      'changes with the variation. The magnetic heading changes with both.',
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
                    'question': 'Sur une carte Mercator, le trajet de B à C de l’annexe est un segment '
                                'horizontal. Comment le décrire ?',
                    'question_en': 'On a Mercator chart, the flight from B to C in the appendix is a horizontal '
                                   'segment. How can it be described?',
                    'options': ['Une loxodromie, de route vraie 090°',
                                'Une orthodromie, de route vraie 090°',
                                'Une loxodromie, de route magnétique 090°',
                                'Une orthodromie, de route magnétique 090°'],
                    'options_en': ['A rhumb line, with a true track of 090°',
                                   'A great circle, with a true track of 090°',
                                   'A rhumb line, with a magnetic track of 090°',
                                   'A great circle, with a magnetic track of 090°'],
                    'correct_answer': 'Une loxodromie, de route vraie 090°',
                    'explanation': 'Sur une carte Mercator, une droite est une loxodromie. Horizontale, elle '
                                   'suit un parallèle ; vers l’est, sa route vraie est 090°. L’orthodromie de B '
                                   'à C serait une courbe bombée vers le pôle. Avec 6° de déclinaison Ouest, la '
                                   'route magnétique est 096°, pas 090°.',
                    'explanation_en': 'On a Mercator chart, a straight line is a rhumb line. Being horizontal, '
                                      'it follows a parallel; eastbound, its true track is 090°. The great '
                                      'circle from B to C would be a curve bulging towards the pole. With 6° '
                                      'west variation, the magnetic track is 096°, not 090°.',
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
                    'question': 'Vous suivez l’orthodromie de B à C : sa route vraie passe de 088,6° au départ à '
                                '091,4° à l’arrivée. Le vent vient du 270° vrai pour 20 kt. Quel cap vrai '
                                'faut-il prendre ?',
                    'question_en': 'You follow the great circle from B to C: its true track goes from 088.6° at '
                                   'the start to 091.4° at the end. The wind is from 270° true at 20 kt. What '
                                   'true heading should you fly?',
                    'options': ['Un cap constant, celui de la route moyenne, sans correction de dérive',
                                'Un cap constant, celui de la route moyenne, corrigé de la dérive',
                                'Un cap qui suit la route du moment, sans correction de dérive',
                                'Un cap qui suit la route du moment, corrigé de la dérive'],
                    'options_en': ['A constant heading, that of the mean track, without drift correction',
                                   'A constant heading, that of the mean track, corrected for drift',
                                   'A heading that follows the track of the moment, without drift correction',
                                   'A heading that follows the track of the moment, corrected for drift'],
                    'correct_answer': 'Un cap qui suit la route du moment, corrigé de la dérive',
                    'explanation': 'Les méridiens convergent vers le pôle : la route vraie d’une orthodromie '
                                   'change en chemin, ici de 2,8° (3,5° d’écart de longitude × sin 52°). Le cap '
                                   'doit suivre ce changement ; garder la route moyenne, 090°, ferait suivre le '
                                   'parallèle. Le vent, presque arrière, vient d’abord un peu de la gauche, puis '
                                   'un peu de la droite : la dérive est faible, mais elle change elle aussi en '
                                   'chemin.',
                    'explanation_en': 'The meridians converge towards the pole: the true track of a great circle '
                                      'changes along the way, here by 2.8° (3.5° difference of longitude × sin '
                                      '52°). The heading must follow this change; keeping the mean track, 090°, '
                                      'would make you follow the parallel. The wind, almost a tailwind, comes '
                                      'slightly from the left at first, then slightly from the right: the drift '
                                      'is small, but it also changes along the way.',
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
                    'question': 'Avec le vent de l’annexe, quels cap vrai, cap magnétique et vitesse sol '
                                'permettent de rester sur la route de A à B ?',
                    'question_en': 'With the wind in the appendix, which true heading, magnetic heading and '
                                   'groundspeed keep you on track from A to B?',
                    'options': ['353,2° / 347,2° / 170,0 kt',
                                '006,8° / 000,8° / 168,8 kt',
                                '353,2° / 359,2° / 168,8 kt',
                                '006,8° / 012,8° / 170,0 kt'],
                    'options_en': ['353.2° / 347.2° / 170.0 kt',
                                   '006.8° / 000.8° / 168.8 kt',
                                   '353.2° / 359.2° / 168.8 kt',
                                   '006.8° / 012.8° / 170.0 kt'],
                    'correct_answer': '353,2° / 359,2° / 168,8 kt',
                    'explanation': 'La route est plein nord et le vent vient de l’ouest : il pousse à droite, il '
                                   'faut viser à gauche. Correction : arcsin(20/170) = 6,8°, donc cap vrai '
                                   '353,2°. Déclinaison 6° Ouest : cap magnétique 353,2 + 6 = 359,2°. GS = '
                                   '√(170² − 20²) = 168,8 kt. 006,8° corrige du mauvais côté ; 347,2° et 000,8° '
                                   'retirent la déclinaison Ouest au lieu de l’ajouter ; 170,0 kt est la TAS, '
                                   'sans l’effet du vent de travers.',
                    'explanation_en': 'The track is due north and the wind comes from the west: it pushes to the '
                                      'right, so you must aim left. Correction: arcsin(20/170) = 6.8°, so true '
                                      'heading 353.2°. Variation 6° west: magnetic heading 353.2 + 6 = 359.2°. '
                                      'GS = √(170² − 20²) = 168.8 kt. 006.8° corrects to the wrong side; 347.2° '
                                      'and 000.8° subtract west variation instead of adding it; 170.0 kt is the '
                                      'TAS, without the effect of the crosswind.',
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
                    'question': 'Sur la branche BC de l’annexe, le vent passe au 360° vrai pour 30 kt ; la TAS '
                                'ne change pas. Quel cap magnétique faut-il prendre, et combien de temps dure la '
                                'branche ?',
                    'question_en': 'On leg BC in the appendix, the wind changes to 360° true at 30 kt; the TAS '
                                   'does not change. What magnetic heading should you fly, and how long does the '
                                   'leg take?',
                    'options': ['096,0° et 45,6 min',
                                '085,8° et 46,4 min',
                                '106,2° et 46,4 min',
                                '073,8° et 45,6 min'],
                    'options_en': ['096.0° and 45.6 min',
                                   '085.8° and 46.4 min',
                                   '106.2° and 46.4 min',
                                   '073.8° and 45.6 min'],
                    'correct_answer': '085,8° et 46,4 min',
                    'explanation': 'La route est 090° et le vent du nord pousse vers le sud : il faut viser au '
                                   'nord de l’est. Correction : arcsin(30/170) = 10,2°, donc cap vrai 079,8° et '
                                   'cap magnétique 079,8 + 6 = 085,8°. GS = √(170² − 30²) = 167,3 kt ; '
                                   '129,3/167,3 × 60 = 46,4 min. 106,2° corrige du mauvais côté ; 073,8° retire '
                                   'la déclinaison Ouest ; 096,0° ne corrige pas la dérive ; 45,6 min divise par '
                                   'la TAS, 170 kt.',
                    'explanation_en': 'The track is 090° and the north wind pushes south: you must aim north of '
                                      'east. Correction: arcsin(30/170) = 10.2°, so true heading 079.8° and '
                                      'magnetic heading 079.8 + 6 = 085.8°. GS = √(170² − 30²) = 167.3 kt; '
                                      '129.3/167.3 × 60 = 46.4 min. 106.2° corrects to the wrong side; 073.8° '
                                      'subtracts west variation; 096.0° does not correct for drift; 45.6 min '
                                      'divides by the TAS, 170 kt.',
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
                    'question': 'Vous partez de A à l’heure de l’annexe et le vent ne change pas en route. À '
                                'quelle heure arrivez-vous à C, à la minute la plus proche ?',
                    'question_en': 'You leave A at the time given in the appendix and the wind does not change '
                                   'on the way. What time do you arrive at C, to the nearest minute?',
                    'options': ['00:21 UTC le 13 novembre',
                                '00:21 UTC le 12 novembre',
                                '00:25 UTC le 13 novembre',
                                '00:25 UTC le 12 novembre'],
                    'options_en': ['00:21 UTC on 13 November',
                                   '00:21 UTC on 12 November',
                                   '00:25 UTC on 13 November',
                                   '00:25 UTC on 12 November'],
                    'correct_answer': '00:21 UTC le 13 novembre',
                    'explanation': 'AB : vent de travers, GS = √(170² − 20²) = 168,8 kt, 50 NM en 17,8 min. BC : '
                                   'vent arrière, GS = 190 kt, 129,3 NM en 40,8 min. Total 58,6 min : 23:22 + '
                                   '58,6 min = 00:20,6, soit 00:21. Minuit est passé en vol : la date devient le '
                                   '13 novembre, et garder le 12 oublie ce changement. 00:25 divise les deux '
                                   'distances par la TAS, sans le vent.',
                    'explanation_en': 'AB: crosswind, GS = √(170² − 20²) = 168.8 kt, 50 NM in 17.8 min. BC: '
                                      'tailwind, GS = 190 kt, 129.3 NM in 40.8 min. Total 58.6 min: 23:22 + 58.6 '
                                      'min = 00:20.6, i.e. 00:21. Midnight passes during the flight: the date '
                                      'becomes 13 November, and keeping the 12th forgets this change. 00:25 '
                                      'divides both distances by the TAS, without the wind.',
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
                    'question': 'En réalité, la branche AB a pris 22 min. Au passage de B, le vent devient 360° '
                                'vrai pour 50 kt ; la TAS reste de 170 kt. À quelle heure arriverez-vous à C, à '
                                'la minute la plus proche ?',
                    'question_en': 'Leg AB actually took 22 min. As you pass B, the wind becomes 360° true at 50 '
                                   'kt; the TAS stays at 170 kt. What time will you arrive at C, to the nearest '
                                   'minute?',
                    'options': ['00:25 UTC le 13 novembre',
                                '00:28 UTC le 13 novembre',
                                '00:30 UTC le 13 novembre',
                                '00:32 UTC le 13 novembre'],
                    'options_en': ['00:25 UTC on 13 November',
                                   '00:28 UTC on 13 November',
                                   '00:30 UTC on 13 November',
                                   '00:32 UTC on 13 November'],
                    'correct_answer': '00:32 UTC le 13 novembre',
                    'explanation': 'Sur BC, le vent est de travers : GS = √(170² − 50²) = 162,5 kt, et '
                                   '129,3/162,5 × 60 = 47,7 min. Depuis A : 22 + 47,7 = 69,7 min ; parti à 23:22 '
                                   'le 12, vous arrivez à 00:31,7, soit 00:32 le 13 novembre. 00:30 oublie le '
                                   'vent de travers (170 kt) ; 00:25 garde l’ancien vent arrière (190 kt) ; '
                                   '00:28 garde les 17,8 min prévues sur AB au lieu des 22 min réelles.',
                    'explanation_en': 'On BC, the wind is a crosswind: GS = √(170² − 50²) = 162.5 kt, and '
                                      '129.3/162.5 × 60 = 47.7 min. Since A: 22 + 47.7 = 69.7 min; having left '
                                      'at 23:22 on the 12th, you arrive at 00:31.7, i.e. 00:32 on 13 November. '
                                      '00:30 forgets the crosswind (170 kt); 00:25 keeps the previous tailwind '
                                      '(190 kt); 00:28 keeps the 17.8 min planned on AB instead of the actual 22 '
                                      'min.',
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
                    'question': 'Un terrain situé à 081°W suit une heure légale égale à UTC − 5 h en hiver et '
                                'UTC − 4 h en été. Le 15 janvier, il ouvre à 09:00, heure légale. À quelle heure '
                                'UTC ouvre-t-il ?',
                    'question_en': 'An aerodrome at 081°W keeps a local time of UTC − 5 h in winter and UTC − 4 '
                                   'h in summer. On 15 January, it opens at 09:00 local time. At what time does '
                                   'it open in UTC?',
                    'options': ['04:00 UTC', '13:00 UTC', '14:00 UTC', '14:24 UTC'],
                    'options_en': ['04:00 UTC', '13:00 UTC', '14:00 UTC', '14:24 UTC'],
                    'correct_answer': '14:00 UTC',
                    'explanation': 'En janvier, l’heure légale est UTC − 5 h ; donc UTC = 09:00 + 5 h = 14:00. '
                                   '04:00 applique le décalage à l’envers. 13:00 prend le décalage d’été. 14:24 '
                                   'part de la longitude, 81° × 4 min = 5 h 24 : c’est l’écart d’heure solaire '
                                   'moyenne, pas celui de l’heure légale.',
                    'explanation_en': 'In January, local time is UTC − 5 h; so UTC = 09:00 + 5 h = 14:00. 04:00 '
                                      'applies the offset the wrong way. 13:00 uses the summer offset. 14:24 '
                                      'starts from the longitude, 81° × 4 min = 5 h 24: this is the difference '
                                      'in local mean time, not in the time kept by the aerodrome.',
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
