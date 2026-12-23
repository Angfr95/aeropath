"""Bilingual teaching content; independent cases and explained mechanisms."""
import json
from shared.authoring import save
from shared.content import ROOT


def build():
    data = {'metadata': {'module_id': 'ATPL_033_001',
                  'program': 'ATPL',
                  'subject': 'flight_planning',
                  'chapter_title': 'Point équitemps et point de retour',
                  'chapter_title_en': 'Equal-time point and safe return',
                  'reference_checked_on': '2026-10-01',
                  'learning_objective': 'Calculer le point équitemps et le point de retour, les recalculer quand '
                                        'le vent change, et savoir ce qu’il reste à vérifier avant de choisir un '
                                        'terrain.',
                  'learning_objective_en': 'Calculate the point of equal time and the point of safe return, '
                                           'recalculate them when the wind changes, and know what remains to be '
                                           'checked before choosing an aerodrome.',
                  'estimated_duration_minutes': 35,
                  'difficulty': 'advanced',
                  'prerequisites': ['Vitesses sol et vent aligné ; distance/temps ; débit en kg/h ; allocations '
                                    'de carburant distinctes / Groundspeed and aligned wind; distance/time; kg/h '
                                    'fuel flow; separate fuel allocations'],
                  'exam_subject': '033',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                  'official_subject_format': {'questions': 42,
                                              'minutes': 120,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — recueil Aircrew / Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'ATPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['ATPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/atpl-033-001.svg',
                                   'title': 'Deux points, deux questions',
                                   'title_en': 'Two points, two questions',
                                   'subtitle': 'Route de 600 NM, 4 h de carburant pour l’aller-retour.',
                                   'subtitle_en': 'A 600 NM route, 4 h of fuel for the way out and back.',
                                   'alt': 'Route A–B de 600 NM, 120 kt vers B et 180 kt vers A. Au PET, le '
                                          'point équitemps, à 360 NM de A, il faut 2 h pour rejoindre A comme '
                                          'B. Le point de retour, à 288 NM, est atteint en 2,4 h et permet de '
                                          'revenir en 1,6 h, soit 4 h en tout.',
                                   'alt_en': 'Route A–B of 600 NM, 120 kt towards B and 180 kt towards A. At '
                                             'the PET, the point of equal time, 360 NM from A, it takes 2 h to '
                                             'reach either A or B. The point of safe return, at 288 NM, is '
                                             'reached in 2.4 h and allows a return in 1.6 h, 4 h in all.'}},
     'concepts': [{'concept_id': 'ATPL_033_001_C01',
                   'title': 'Définir les hypothèses',
                   'title_en': 'Define the assumptions',
                   'content': 'Le point équitemps, PET (point of equal time) ou ETP, est l’endroit de la route '
                              'A–B d’où revenir à A prend autant de temps que continuer vers B. Il ne dit ni si '
                              'le carburant suffit, ni si l’on peut se poser à l’arrivée : au PET, c’est l’état '
                              'des terrains (météo, piste, approches) qui fait choisir. Dans ce chapitre, la '
                              'route est droite, les vitesses sol sont constantes, et on ne compte ni virage, ni '
                              'montée, ni descente. Notons D la distance A–B, H la vitesse sol vers A et O la '
                              'vitesse sol vers B. Prenez les vitesses de la situation étudiée : une panne '
                              'moteur les change.\n'
                              '\n'
                              '### Le point de retour\n'
                              'Le point de retour, PSR (point of safe return) ou PNR (point of no return), est '
                              'le point le plus éloigné d’où l’on peut encore revenir à A sans entamer les '
                              'réserves. « Safe » ne garantit ni la météo ni l’approche à l’arrivée. Pour chaque '
                              'trajet : temps (h) = distance (NM) / vitesse sol (kt) ; carburant (kg) = temps '
                              '(h) × débit (kg/h). Un vent de face ou arrière change la vitesse sol, pas le '
                              'débit, qui dépend de la puissance, de l’altitude et de la masse.',
                   'content_en': 'The point of equal time (PET), also called equal-time point (ETP), is the '
                                 'place on route A–B from which returning to A takes as long as continuing to B. '
                                 'It says neither whether the fuel is sufficient nor whether you can land on '
                                 'arrival: at the PET, the state of the aerodromes (weather, runway, approaches) '
                                 'decides. In this chapter the route is straight, groundspeeds are constant, and '
                                 'turns, climb and descent are not counted. Let D be the A–B distance, H the '
                                 'groundspeed towards A and O the groundspeed towards B. Use the speeds of the '
                                 'situation being studied: an engine failure changes them.\n'
                                 '\n'
                                 '### The point of safe return\n'
                                 'The point of safe return (PSR), also called point of no return (PNR), is the '
                                 'farthest point from which you can still return to A without using the '
                                 'reserves. “Safe” guarantees neither the weather nor the approach on arrival. '
                                 'For each flight: time (h) = distance (NM) / groundspeed (kt); fuel (kg) = time '
                                 '(h) × fuel flow (kg/h). A headwind or tailwind changes the groundspeed, not '
                                 'the fuel flow, which depends on power, altitude and mass.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_033_001_C02',
                   'title': 'Calculer et contrôler le point équitemps',
                   'title_en': 'Calculate and cross-check the point of equal time',
                   'content': 'À la distance x de A : temps retour = x/H ; temps poursuite = (D−x)/O. Leur '
                              'égalité donne x = D×H/(H+O). Exemple : D = 600 NM, H = 180 kt, O = 120 kt ; x = '
                              '360 NM de A. Contrôle : 360/180 = 2 h et 240/120 = 2 h. On mesure x depuis A, et '
                              'non depuis B. Le PET n’est au milieu que si H = O. Plus le retour est rapide, '
                              'plus le PET est loin de A : le vent le déplace vers le côté d’où il souffle.\n'
                              '\n'
                              '### Temps égaux ne signifie pas carburants égaux\n'
                              'Au PET, le temps est le même des deux côtés, mais le carburant est ce temps '
                              'multiplié par le débit de chaque trajet : si les débits diffèrent, les carburants '
                              'aussi. Pour prévoir l’heure de passage, divisez la distance qui vous sépare du '
                              'PET par la vitesse sol vers B, puis ajoutez ce temps à l’heure actuelle. Le temps '
                              'déjà volé ne compte ni dans le temps vers A, ni dans le temps vers B. Si le vent '
                              'change, recalculez H et O pour la suite du vol ; le carburant déjà brûlé, lui, ne '
                              'change pas.',
                   'content_en': 'At distance x from A: return time = x/H; continuation time = (D−x)/O. Equality '
                                 'gives x = D×H/(H+O). Example: D = 600 NM, H = 180 kt, O = 120 kt; x = 360 NM '
                                 'from A. Cross-check: 360/180 = 2 h and 240/120 = 2 h. Measure x from A, not B. '
                                 'The PET is halfway only if H = O. The faster the return, the farther the PET '
                                 'is from A: the wind moves it towards the side it blows from.\n'
                                 '\n'
                                 '### Equal times do not mean equal fuel\n'
                                 'At the PET, the time is the same on both sides, but the fuel is this time '
                                 'multiplied by the fuel flow of each flight: if the fuel flows differ, so do '
                                 'the fuel quantities. To predict the time of passage, divide the distance '
                                 'between you and the PET by the groundspeed towards B, then add this time to '
                                 'the current time. The time already flown counts neither in the time to A nor '
                                 'in the time to B. If the wind changes, recalculate H and O for the rest of the '
                                 'flight; the fuel already burned does not change.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_033_001_C03',
                   'title': 'Calculer le point de retour',
                   'title_en': 'Calculate the point of safe return',
                   'content': 'Le point de retour dépend de l’autonomie disponible pour l’aller-retour, une fois '
                              'les réserves mises de côté. Si le débit est le même dans les deux sens, notons E '
                              'cette autonomie en heures et G la vitesse sol à l’aller. À une distance x : x/G + '
                              'x/H = E, donc x = E×G×H/(G+H). Exemple : E = 4 h, G = 120 kt, H = 180 kt ; x = '
                              '288 NM. Temps aller = 2,4 h, retour = 1,6 h. En vol réel, prenez les '
                              'consommations du plan de vol exploitation, puis celles que vous mesurez.\n'
                              '\n'
                              '### Débits différents : compter en kg par NM\n'
                              'Notons F le carburant disponible pour l’aller-retour, fG le débit à l’aller et fH '
                              'le débit au retour. Chaque NM consomme fG/G kg à l’aller et fH/H kg au retour. Au '
                              'point de retour : F = x fG/G + x fH/H, donc x = F/(fG/G + fH/H). Ne remplacez pas '
                              'les deux débits par leur moyenne : l’aller et le retour ne durent pas le même '
                              'temps. Si les débits sont égaux, on retrouve la formule précédente.\n'
                              '\n'
                              '**Exemple :** F = 1 120 kg ; à l’aller, G = 160 kt et fG = 240 kg/h ; au retour, '
                              'H = 200 kt et fH = 260 kg/h. Chaque NM consomme 1,5 kg à l’aller et 1,3 kg au '
                              'retour : x = 1 120/2,8 = 400 NM. Contrôle : aller 2,5 h et 600 kg ; retour 2 h et '
                              '520 kg ; total 1 120 kg. La moyenne des deux débits, 250 kg/h, donnerait 398 NM. '
                              'Si le vent ou le débit change en route, additionnez le temps et le carburant de '
                              'chaque tronçon.',
                   'content_en': 'The PSR depends on the endurance available for the out-and-back flight, once '
                                 'the reserves are set aside. If the fuel flow is the same in both directions, '
                                 'let E be this endurance in hours and G the outbound groundspeed. At distance '
                                 'x: x/G + x/H = E, so x = E×G×H/(G+H). Example: E = 4 h, G = 120 kt, H = 180 '
                                 'kt; x = 288 NM. Outbound time = 2.4 h; return = 1.6 h. On a real flight, use '
                                 'the fuel burn from the operational flight plan, then the burn you measure.\n'
                                 '\n'
                                 '### Different fuel flows: count in kg per NM\n'
                                 'Let F be the fuel available for the out-and-back flight, fG the outbound fuel '
                                 'flow and fH the return fuel flow. Each NM burns fG/G kg outbound and fH/H kg '
                                 'on the return. At the PSR: F = x fG/G + x fH/H, hence x = F/(fG/G + fH/H). Do '
                                 'not replace the two fuel flows with their mean: the outbound and return '
                                 'flights do not last the same time. If the fuel flows are equal, the previous '
                                 'formula is found again.\n'
                                 '\n'
                                 '**Example:** F = 1,120 kg; outbound, G = 160 kt and fG = 240 kg/h; on the '
                                 'return, H = 200 kt and fH = 260 kg/h. Each NM burns 1.5 kg outbound and 1.3 kg '
                                 'on the return: x = 1,120/2.8 = 400 NM. Check: outbound 2.5 h and 600 kg; '
                                 'return 2 h and 520 kg; total 1,120 kg. The mean of the two fuel flows, 250 '
                                 'kg/h, would give 398 NM. If the wind or the fuel flow changes along the way, '
                                 'add up the time and fuel of each segment.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_033_001_C04',
                   'title': 'Décider et actualiser',
                   'title_en': 'Decide and update',
                   'content': 'Avec les vitesses des deux premiers exemples (120 kt vers B, 180 kt vers A), le '
                              'point de retour, à 288 NM, vient avant le PET, à 360 NM. L’un dit jusqu’où vous '
                              'pouvez aller et encore revenir, l’autre quel terrain est le plus rapide à '
                              'rejoindre. Après une panne, l’altitude, les vitesses et les débits changent. Les '
                              'vitesses sol suffisent pour recalculer le PET ; pour le point de retour, il faut '
                              'aussi les nouveaux débits. Servez-vous du vent réel et du carburant mesuré, puis '
                              'vérifiez la météo, les NOTAM et l’ouverture des terrains. L’autonomie E se déduit '
                              'du carburant : 900 kg réservés à l’aller-retour, à 225 kg/h, donnent E = 4 h.\n'
                              '\n'
                              '### En vol : repartir du carburant mesuré\n'
                              'À x0 NM de A, notons Frest le carburant mesuré **moins** la réserve protégée. Si '
                              'vous continuez de y NM avant de faire demi-tour, le retour mesure x0+y. Il vous '
                              'faut y fG/G + (x0+y) fH/H. Au maximum, y = (Frest − x0 fH/H)/(fG/G + fH/H). Si le '
                              'numérateur est négatif, même un retour immédiat entame la réserve.\n'
                              '\n'
                              '**Exemple :** à 80 NM de A, 824 kg mesurés dont 160 kg protégés, donc Frest = 664 '
                              'kg. Valeurs révisées : G = 160 kt, fG = 240 kg/h ; H = 200 kt, fH = 260 kg/h. Un '
                              'retour immédiat brûle 104 kg. Il reste 560 kg, soit y = 560/2,8 = 200 NM : '
                              'demi-tour au plus tard à 280 NM de A. Contrôle : 300 kg pour continuer de 200 NM '
                              '+ 364 kg pour revenir de 280 NM = 664 kg. Ne retirez pas le carburant déjà brûlé '
                              ': la mesure de 824 kg en tient compte.\n'
                              '\n'
                              'Regardez aussi l’heure : le carburant peut suffire alors que le terrain ferme '
                              'avant votre retour. Les réserves de ces exemples sont des chiffres de calcul, pas '
                              'des valeurs réglementaires.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 033 comporte 42 questions en 120 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'With the speeds of the two initial examples (120 kt towards B, 180 kt towards '
                                 'A), the PSR, at 288 NM, comes before the PET, at 360 NM. One tells you how far '
                                 'you can go and still return, the other which aerodrome is quicker to reach. '
                                 'After a failure, altitude, speeds and fuel flows change. Groundspeeds are '
                                 'enough to recalculate the PET; the PSR also needs the new fuel flows. Use the '
                                 'actual wind and the measured fuel, then check the weather, the NOTAMs and the '
                                 'aerodrome opening hours. Endurance E follows from the fuel: 900 kg set aside '
                                 'for the out-and-back flight, at 225 kg/h, gives E = 4 h.\n'
                                 '\n'
                                 '### In flight: start from the measured fuel\n'
                                 'At x0 NM from A, let Frem be the measured fuel **minus** the protected '
                                 'reserve. If you continue y NM before turning back, the return is x0+y long. '
                                 'You need y fG/G + (x0+y) fH/H. At most, y = (Frem − x0 fH/H)/(fG/G + fH/H). If '
                                 'the numerator is negative, even an immediate return uses some of the reserve.\n'
                                 '\n'
                                 '**Example:** at 80 NM from A, 824 kg measured including 160 kg protected, so '
                                 'Frem = 664 kg. Revised values: G = 160 kt, fG = 240 kg/h; H = 200 kt, fH = 260 '
                                 'kg/h. An immediate return burns 104 kg. That leaves 560 kg, i.e. y = 560/2.8 = '
                                 '200 NM: turn back at the latest 280 NM from A. Check: 300 kg to continue 200 '
                                 'NM + 364 kg to return from 280 NM = 664 kg. Do not subtract the fuel already '
                                 'burned: the measurement of 824 kg accounts for it.\n'
                                 '\n'
                                 'Also look at the time: the fuel may be sufficient although the aerodrome '
                                 'closes before you get back. The reserves in these examples are figures for the '
                                 'calculation, not regulatory values.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 033 has 42 questions in 120 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Le vent vient de changer, comme le montre l’annexe. À quelle distance de A se '
                                'trouve maintenant le point équitemps ?',
                    'question_en': 'The wind has just changed, as the annex shows. How far from A is the point '
                                   'of equal time now?',
                    'options': ['490 NM', '350 NM', '420 NM', '280 NM'],
                    'options_en': ['490 NM', '350 NM', '420 NM', '280 NM'],
                    'correct_answer': '490 NM',
                    'explanation': 'Vers A, 245 kt ; vers B, 175 kt : x = 840 × 245/(245 + 175) = 490 NM. '
                                   'Contrôle : 490/245 = 2 h et 350/175 = 2 h. 350 NM est la distance depuis B, '
                                   '280 NM la distance depuis P. 420 NM, le milieu, demanderait deux vitesses '
                                   'égales.',
                    'explanation_en': 'Towards A, 245 kt; towards B, 175 kt: x = 840 × 245/(245 + 175) = 490 NM. '
                                      'Check: 490/245 = 2 h and 350/175 = 2 h. 350 NM is the distance from B, '
                                      '280 NM the distance from P. 420 NM, the midpoint, would require two equal '
                                      'speeds.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Au point P de l’annexe, combien de minutes faut-il pour revenir à A, et combien '
                                'pour continuer jusqu’à B ?',
                    'question_en': 'At point P in the annex, how many minutes does it take to return to A, and '
                                   'how many to continue to B?',
                    'options': ['72,0 / 154,3', '111,4 / 276,0', '51,4 / 72,0', '51,4 / 216,0'],
                    'options_en': ['72.0 / 154.3', '111.4 / 276.0', '51.4 / 72.0', '51.4 / 216.0'],
                    'correct_answer': '51,4 / 216,0',
                    'explanation': 'Avec les vitesses d’après le changement de vent : 210/245 × 60 = 51,4 min '
                                   'vers A et 630/175 × 60 = 216 min vers B. Inverser les deux vitesses donne '
                                   '72,0 et 154,3 min. Ajouter l’heure déjà volée entre A et P donne 111,4 et '
                                   '276,0 min. Compter 210 NM au lieu de 630 NM vers B donne 72,0 min.',
                    'explanation_en': 'With the speeds after the wind change: 210/245 × 60 = 51.4 min to A and '
                                      '630/175 × 60 = 216 min to B. Swapping the two speeds gives 72.0 and 154.3 '
                                      'min. Adding the hour already flown between A and P gives 111.4 and 276.0 '
                                      'min. Counting 210 NM instead of 630 NM to B gives 72.0 min.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Au point équitemps de l’annexe, combien de carburant faut-il pour rejoindre A, '
                                'et combien pour rejoindre B, sans compter la réserve protégée ?',
                    'question_en': 'At the point of equal time in the annex, how much fuel is needed to reach A, '
                                   'and how much to reach B, not counting the protected reserve?',
                    'options': ['574 / 574 kg', '252 / 1 008 kg', '588 / 560 kg', '560 / 588 kg'],
                    'options_en': ['574 / 574 kg', '252 / 1,008 kg', '588 / 560 kg', '560 / 588 kg'],
                    'correct_answer': '588 / 560 kg',
                    'explanation': 'Le point équitemps est à 490 NM de A, soit 2 h de vol de chaque côté. Vers A '
                                   ': 2 × 294 = 588 kg ; vers B : 2 × 280 = 560 kg. Les temps sont égaux, pas '
                                   'les carburants, car les débits diffèrent. 560 / 588 kg inverse les débits, '
                                   '574 / 574 kg prend leur moyenne, 252 / 1 008 kg part du point P et non du '
                                   'point équitemps.',
                    'explanation_en': 'The point of equal time is 490 NM from A, i.e. 2 h of flight either way. '
                                      'To A: 2 × 294 = 588 kg; to B: 2 × 280 = 560 kg. The times are equal, not '
                                      'the fuel quantities, because the fuel flows differ. 560 / 588 kg swaps '
                                      'the fuel flows, 574 / 574 kg takes their mean, 252 / 1,008 kg starts from '
                                      'point P and not from the point of equal time.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C01',
                    'concept_title': 'Définir les hypothèses',
                    'level': 3,
                    'question': 'Sur une route de A vers B, qu’est-ce qui est égal quand vous passez au PET ?',
                    'question_en': 'On a route from A to B, what is equal when you pass the PET?',
                    'options': ['Le temps déjà volé depuis A et le temps pour continuer vers B',
                                'Le temps pour revenir à A et le temps pour continuer vers B',
                                'Le carburant pour revenir à A et celui pour continuer vers B',
                                'La distance pour revenir à A et celle pour continuer vers B'],
                    'options_en': ['The time already flown from A and the time to continue to B',
                                   'The time to return to A and the time to continue to B',
                                   'The fuel to return to A and the fuel to continue to B',
                                   'The distance to return to A and the distance to continue to B'],
                    'correct_answer': 'Le temps pour revenir à A et le temps pour continuer vers B',
                    'explanation': 'Au PET, le point équitemps, revenir à A prend autant de temps que continuer '
                                   'vers B. Les distances diffèrent dès que les deux vitesses sol diffèrent, et '
                                   'les carburants dès que les débits diffèrent. Le temps déjà volé n’est pas le '
                                   'temps du retour : un vent de face à l’aller devient un vent arrière au '
                                   'retour.',
                    'explanation_en': 'At the PET, the point of equal time, returning to A takes as long as '
                                      'continuing to B. The distances differ as soon as the two groundspeeds '
                                      'differ, and the fuel quantities as soon as the fuel flows differ. The '
                                      'time already flown is not the return time: a headwind outbound becomes a '
                                      'tailwind on the return.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Une route mesure 910 NM et la vitesse sol est de 260 kt dans les deux sens. À '
                                'quelle distance du départ se trouve le point équitemps, et en combien de temps '
                                'rejoint-on de là l’une ou l’autre extrémité ?',
                    'question_en': 'A route is 910 NM long and the groundspeed is 260 kt in both directions. How '
                                   'far from departure is the point of equal time, and how long does it take '
                                   'from there to reach either end?',
                    'options': ['455 NM et 105 min',
                                '455 NM et 210 min',
                                '260 NM et 60 min',
                                '650 NM et 150 min'],
                    'options_en': ['455 NM and 105 min',
                                   '455 NM and 210 min',
                                   '260 NM and 60 min',
                                   '650 NM and 150 min'],
                    'correct_answer': '455 NM et 105 min',
                    'explanation': 'À vitesses égales, le point équitemps est au milieu : 910/2 = 455 NM, soit '
                                   '455/260 × 60 = 105 min de chaque côté. 210 min est la durée de toute la '
                                   'route. À 260 NM, on revient en 60 min, mais il en faut 150 pour continuer ; '
                                   'à 650 NM, c’est l’inverse.',
                    'explanation_en': 'With equal speeds, the point of equal time is halfway: 910/2 = 455 NM, '
                                      'i.e. 455/260 × 60 = 105 min either way. 210 min is the time for the whole '
                                      'route. At 260 NM, the return takes 60 min, but it takes 150 to continue; '
                                      'at 650 NM, it is the other way round.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'La route A–B mesure 840 NM. La vitesse sol vers B reste de 175 kt, mais celle '
                                'vers A passe de 245 à 210 kt. Où se trouve alors le point équitemps, mesuré '
                                'depuis A ?',
                    'question_en': 'Route A–B is 840 NM long. The groundspeed towards B stays at 175 kt, but the '
                                   'groundspeed towards A drops from 245 to 210 kt. Where is the point of equal '
                                   'time then, measured from A?',
                    'options': ['490 NM, comme avant',
                                '535 NM, plus éloigné de A',
                                '382 NM, plus proche de A',
                                '458 NM, plus proche de A'],
                    'options_en': ['490 NM, as before',
                                   '535 NM, farther from A',
                                   '382 NM, closer to A',
                                   '458 NM, closer to A'],
                    'correct_answer': '458 NM, plus proche de A',
                    'explanation': 'x = 840 × 210/(210 + 175) = 458 NM. Le retour est plus lent : pour que les '
                                   'temps restent égaux, le point se rapproche de A. 490 NM était sa place avant '
                                   'le changement. 382 NM est la distance depuis B. 535 NM garde 245 kt au '
                                   'numérateur et prend 210 kt au dénominateur.',
                    'explanation_en': 'x = 840 × 210/(210 + 175) = 458 NM. The return is slower: for the times '
                                      'to stay equal, the point moves closer to A. 490 NM was its place before '
                                      'the change. 382 NM is the distance from B. 535 NM keeps 245 kt in the '
                                      'numerator and uses 210 kt in the denominator.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C01',
                    'concept_title': 'Définir les hypothèses',
                    'level': 3,
                    'question': 'Au point équitemps entre A et B, vous devez vous dérouter ; le carburant suffit '
                                'dans les deux cas. La vitesse sol est plus élevée vers A, mais la visibilité y '
                                'est sous les minimums d’approche. À B, la piste est ouverte et le temps est '
                                'clair. Que décidez-vous ?',
                    'question_en': 'At the point of equal time between A and B, you must divert; the fuel is '
                                   'sufficient either way. The groundspeed is higher towards A, but the '
                                   'visibility there is below the approach minima. At B, the runway is open and '
                                   'the weather is clear. What do you decide?',
                    'options': ['Rejoindre A : la vitesse sol est plus élevée, vous arriverez plus tôt',
                                'Rejoindre B : la distance est plus courte, vous arriverez plus tôt',
                                'Rejoindre B : le temps de vol est le même et vous pourrez vous poser',
                                'Rejoindre A ou B : le temps de vol est le même, le choix est libre'],
                    'options_en': ['Go to A: the groundspeed is higher, you will arrive earlier',
                                   'Go to B: the distance is shorter, you will arrive earlier',
                                   'Go to B: the flight time is the same and you can land there',
                                   'Go to A or B: the flight time is the same, the choice is free'],
                    'correct_answer': 'Rejoindre B : le temps de vol est le même et vous pourrez vous poser',
                    'explanation': 'Au point équitemps, A et B sont au même temps de vol : la vitesse plus '
                                   'élevée vers A compense une distance plus longue, et B, plus proche, se '
                                   'rejoint moins vite. Le calcul ne dit rien de l’arrivée. À A, la visibilité '
                                   'interdit l’approche ; à B, vous pourrez vous poser.',
                    'explanation_en': 'At the point of equal time, A and B are the same flight time away: the '
                                      'higher speed towards A makes up for a longer distance, and B, closer, is '
                                      'reached at a lower speed. The calculation says nothing about the arrival. '
                                      'At A, the visibility rules out the approach; at B, you will be able to '
                                      'land.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'Vous disposez de 1 485 kg de carburant pour un aller-retour, réserves non '
                                'comprises. À l’aller : vitesse sol 198 kt et 297 kg/h. Au retour : 264 kt et '
                                '330 kg/h. À quelle distance du départ se trouve le point de retour ?',
                    'question_en': 'You have 1,485 kg of fuel for an out-and-back flight, reserves not included. '
                                   'Outbound: groundspeed 198 kt and 297 kg/h. Return: 264 kt and 330 kg/h. How '
                                   'far from departure is the point of safe return?',
                    'options': ['535,9 NM', '540 NM', '990 NM', '1 188 NM'],
                    'options_en': ['535.9 NM', '540 NM', '990 NM', '1,188 NM'],
                    'correct_answer': '540 NM',
                    'explanation': 'Chaque NM consomme 297/198 = 1,5 kg à l’aller et 330/264 = 1,25 kg au '
                                   'retour, soit 2,75 kg : 1 485/2,75 = 540 NM. Contrôle : 810 kg à l’aller + '
                                   '675 kg au retour = 1 485 kg. Compter l’aller seul donne 990 NM ; le retour '
                                   'seul, 1 188 NM. La moyenne des deux débits, 313,5 kg/h, donne 535,9 NM : '
                                   'c’est faux, car l’aller dure plus longtemps que le retour.',
                    'explanation_en': 'Each NM burns 297/198 = 1.5 kg outbound and 330/264 = 1.25 kg on the '
                                      'return, i.e. 2.75 kg: 1,485/2.75 = 540 NM. Check: 810 kg outbound + 675 '
                                      'kg on the return = 1,485 kg. Counting just the outbound flight gives 990 '
                                      'NM; just the return, 1,188 NM. The mean of the two fuel flows, 313.5 '
                                      'kg/h, gives 535.9 NM: this is wrong, because the outbound flight lasts '
                                      'longer than the return.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'Vous êtes au point P de l’annexe. Vous mettez de côté la réserve protégée et le '
                                'carburant d’un retour immédiat vers A. Combien reste-t-il pour aller plus loin ?',
                    'question_en': 'You are at point P in the annex. You set aside the protected reserve and the '
                                   'fuel for an immediate return to A. How much is left to go further?',
                    'options': ['588 kg', '840 kg', '1 092 kg', '336 kg'],
                    'options_en': ['588 kg', '840 kg', '1,092 kg', '336 kg'],
                    'correct_answer': '588 kg',
                    'explanation': 'Sans la réserve, il reste 1 092 − 252 = 840 kg. Un retour immédiat, avec la '
                                   'vitesse et le débit d’après le changement de vent, brûle 210/245 × 294 = 252 '
                                   'kg. Il reste donc 840 − 252 = 588 kg. 840 kg oublie le retour ; 1 092 kg '
                                   'oublie aussi la réserve ; 336 kg retire 252 kg de trop. Le carburant brûlé '
                                   'de A à P ne se retire pas : la mesure faite à P en tient déjà compte.',
                    'explanation_en': 'Without the reserve, 1,092 − 252 = 840 kg is left. An immediate return, '
                                      'with the speed and fuel flow after the wind change, burns 210/245 × 294 = '
                                      '252 kg. So 840 − 252 = 588 kg is left. 840 kg forgets the return; 1,092 '
                                      'kg also forgets the reserve; 336 kg subtracts 252 kg too much. The fuel '
                                      'burned from A to P is not subtracted: the measurement made at P already '
                                      'accounts for it.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'Vous êtes au point P de l’annexe. Combien de NM pouvez-vous encore parcourir '
                                'vers B, puis revenir à A sans entamer la réserve protégée ?',
                    'question_en': 'You are at point P in the annex. How many more NM can you fly towards B and '
                                   'still return to A without using the protected reserve?',
                    'options': ['300 NM supplémentaires',
                                '420 NM supplémentaires',
                                '120 NM supplémentaires',
                                '210 NM supplémentaires'],
                    'options_en': ['300 NM additional',
                                   '420 NM additional',
                                   '120 NM additional',
                                   '210 NM additional'],
                    'correct_answer': '210 NM supplémentaires',
                    'explanation': 'Chaque NM de plus consomme 280/175 = 1,6 kg à l’aller et 294/245 = 1,2 kg au '
                                   'retour, soit 2,8 kg. Une fois mis de côté la réserve et le retour immédiat, '
                                   'il reste 588 kg : 588/2,8 = 210 NM. Le demi-tour se fait au plus tard à 420 '
                                   'NM de A. 300 NM oublie le retour de P à A (840/2,8) ; 120 NM le compte deux '
                                   'fois. Contrôle : 210 × 1,6 + 420 × 1,2 = 840 kg.',
                    'explanation_en': 'Each extra NM burns 280/175 = 1.6 kg outbound and 294/245 = 1.2 kg on the '
                                      'return, i.e. 2.8 kg. Once the reserve and the immediate return are set '
                                      'aside, 588 kg is left: 588/2.8 = 210 NM. The turn-back is at the latest '
                                      '420 NM from A. 300 NM forgets the return from P to A (840/2.8); 120 NM '
                                      'counts it twice. Check: 210 × 1.6 + 420 × 1.2 = 840 kg.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'À l’aller, vous volez 3 h à 240 kg/h ; au retour, 2 h à 300 kg/h. Combien de '
                                'carburant faut-il pour l’aller-retour ?',
                    'question_en': 'Outbound, you fly 3 h at 240 kg/h; on the return, 2 h at 300 kg/h. How much '
                                   'fuel does the round trip take?',
                    'options': ['1 200 kg',
                                '1 500 kg',
                                '1 320 kg',
                                '1 350 kg'],
                    'options_en': ['1,200 kg',
                                   '1,500 kg',
                                   '1,320 kg',
                                   '1,350 kg'],
                    'correct_answer': '1 320 kg',
                    'explanation': 'Calculez chaque trajet avec son propre débit : 3 × 240 + 2 × 300 = 720 + 600 '
                                   '= 1 320 kg. Multiplier les 5 h par la moyenne des deux débits, 270 kg/h, '
                                   'donne 1 350 kg : c’est faux, car le trajet au débit le plus faible dure plus '
                                   'longtemps. Prendre partout le débit le plus faible donne 1 200 kg ; le plus '
                                   'élevé, 1 500 kg.',
                    'explanation_en': 'Calculate each flight with its own fuel flow: 3 × 240 + 2 × 300 = 720 + '
                                      '600 = 1,320 kg. Multiplying the 5 h by the mean of the two fuel flows, '
                                      '270 kg/h, gives 1,350 kg: this is wrong, because the flight with the '
                                      'lower fuel flow lasts longer. Using the lower fuel flow throughout gives '
                                      '1,200 kg; the higher one, 1,500 kg.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Vous êtes au point P de l’annexe. Vous voulez continuer 100 NM vers B, puis '
                                'revenir à A, en 115 min au plus. Combien de carburant et de temps faut-il, et '
                                'est-ce possible ?',
                    'question_en': 'You are at point P in the annex. You want to continue 100 NM towards B, then '
                                   'return to A, in 115 min at most. How much fuel and time does it take, and is '
                                   'it possible?',
                    'options': ['656 kg et 140,6 min : trop long',
                                '532 kg et 110,2 min : possible',
                                '280 kg et 58,8 min : possible',
                                '784 kg et 110,2 min : possible'],
                    'options_en': ['656 kg and 140.6 min: too long',
                                   '532 kg and 110.2 min: possible',
                                   '280 kg and 58.8 min: possible',
                                   '784 kg and 110.2 min: possible'],
                    'correct_answer': '532 kg et 110,2 min : possible',
                    'explanation': 'Aller : 100/175 h et 160 kg. Retour : 100 + 210 = 310 NM, soit 310/245 h et '
                                   '372 kg. Total : 532 kg, sous les 840 kg disponibles sans la réserve, et '
                                   '110,2 min, sous les 115 min : c’est possible. 280 kg et 58,8 min oublient '
                                   'les 210 NM entre P et A. 784 kg compte la réserve comme du carburant brûlé. '
                                   '656 kg et 140,6 min utilisent les valeurs vers B dans les deux sens.',
                    'explanation_en': 'Outbound: 100/175 h and 160 kg. Return: 100 + 210 = 310 NM, i.e. 310/245 '
                                      'h and 372 kg. Total: 532 kg, below the 840 kg available without the '
                                      'reserve, and 110.2 min, below the 115 min: it is possible. 280 kg and '
                                      '58.8 min forget the 210 NM between P and A. 784 kg counts the reserve as '
                                      'fuel burned. 656 kg and 140.6 min use the values towards B in both '
                                      'directions.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Vous continuez de P jusqu’au point équitemps de l’annexe, puis vous revenez à '
                                'A. Au demi-tour, quel carburant avez-vous à bord, et combien en faut-il pour '
                                'revenir avec la réserve protégée ?',
                    'question_en': 'You continue from P to the point of equal time in the annex, then return to '
                                   'A. At the turn-back, how much fuel do you have on board, and how much is '
                                   'needed to return with the protected reserve?',
                    'options': ['644 kg à bord ; 840 kg requis, manque 196 kg',
                                '392 kg à bord ; 840 kg requis, manque 448 kg',
                                '840 kg à bord ; 840 kg requis, équilibre',
                                '644 kg à bord ; 588 kg requis, marge 56 kg'],
                    'options_en': ['644 kg aboard; 840 kg required, short by 196 kg',
                                   '392 kg aboard; 840 kg required, short by 448 kg',
                                   '840 kg aboard; 840 kg required, balanced',
                                   '644 kg aboard; 588 kg required, margin 56 kg'],
                    'correct_answer': '644 kg à bord ; 840 kg requis, manque 196 kg',
                    'explanation': 'Le point équitemps est à 490 NM de A, donc à 280 NM de P. Y aller brûle '
                                   '280/175 × 280 = 448 kg : il reste 1 092 − 448 = 644 kg. Le retour demande '
                                   '588 kg, plus 252 kg de réserve : 840 kg. Il manque 196 kg, car le point '
                                   'équitemps est au-delà du point de retour. 588 kg requis oublie la réserve ; '
                                   '392 kg à bord la retire une fois de trop ; 840 kg à bord la retire à la '
                                   'place du carburant de l’aller.',
                    'explanation_en': 'The point of equal time is 490 NM from A, so 280 NM from P. Getting there '
                                      'burns 280/175 × 280 = 448 kg: 1,092 − 448 = 644 kg is left. The return '
                                      'needs 588 kg, plus 252 kg of reserve: 840 kg. It is 196 kg short, because '
                                      'the point of equal time is beyond the point of safe return. 588 kg '
                                      'required forgets the reserve; 392 kg aboard subtracts it once too often; '
                                      '840 kg aboard subtracts it instead of the outbound fuel.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Même situation que dans l’annexe, mais la vitesse sol vers A n’est que de 210 '
                                'kt ; les débits et le carburant ne changent pas. De P, combien de NM '
                                'pouvez-vous encore parcourir vers B, puis revenir à A sans entamer la réserve '
                                'protégée ?',
                    'question_en': 'Same situation as in the annex, but the groundspeed towards A is only 210 '
                                   'kt; the fuel flows and the fuel on board do not change. From P, how many '
                                   'more NM can you fly towards B and still return to A without using the '
                                   'protected reserve?',
                    'options': ['210 NM', '280 NM', '392 NM', '182 NM'],
                    'options_en': ['210 NM', '280 NM', '392 NM', '182 NM'],
                    'correct_answer': '182 NM',
                    'explanation': 'Au retour, chaque NM consomme maintenant 294/210 = 1,4 kg : revenir de P '
                                   'demande 210 × 1,4 = 294 kg. Il reste 840 − 294 = 546 kg pour 1,6 + 1,4 = 3,0 '
                                   'kg par NM, soit 182 NM. 210 NM est le résultat avec 245 kt vers A. 280 NM '
                                   'oublie le retour de P à A (840/3,0). 392 NM est la distance depuis A, pas '
                                   'depuis P.',
                    'explanation_en': 'On the return, each NM now burns 294/210 = 1.4 kg: returning from P takes '
                                      '210 × 1.4 = 294 kg. That leaves 840 − 294 = 546 kg for 1.6 + 1.4 = 3.0 kg '
                                      'per NM, i.e. 182 NM. 210 NM is the result with 245 kt towards A. 280 NM '
                                      'forgets the return from P to A (840/3.0). 392 NM is the distance from A, '
                                      'not from P.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Après une panne moteur, vous connaissez les nouvelles vitesses sol vers A et '
                                'vers B, mais pas encore les nouveaux débits. Que pouvez-vous déjà recalculer ?',
                    'question_en': 'After an engine failure, you know the new groundspeeds towards A and B, but '
                                   'not yet the new fuel flows. What can you already recalculate?',
                    'options': ['Le point de retour, mais pas le point équitemps',
                                'Le point équitemps et le point de retour',
                                'Le point équitemps, mais pas le point de retour',
                                'Ni le point équitemps, ni le point de retour'],
                    'options_en': ['The point of safe return, but not the point of equal time',
                                   'The point of equal time and the point of safe return',
                                   'The point of equal time, but not the point of safe return',
                                   'Neither the point of equal time nor the point of safe return'],
                    'correct_answer': 'Le point équitemps, mais pas le point de retour',
                    'explanation': 'Le point équitemps compare deux temps : la distance et les vitesses sol '
                                   'suffisent. Le point de retour compare un besoin au carburant disponible : il '
                                   'faut les nouveaux débits. Garder les débits d’avant la panne donnerait un '
                                   'point de retour faux, même si la distance n’a pas changé.',
                    'explanation_en': 'The point of equal time compares two times: distance and groundspeeds are '
                                      'enough. The point of safe return compares a need with the fuel available: '
                                      'the new fuel flows are required. Keeping the fuel flows from before the '
                                      'failure would give a wrong point of safe return, even though the distance '
                                      'has not changed.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'}]}
    save(data)
    path = ROOT / 'content/fr/atpl/flight_planning/ATPL_033_001_application.json'
    saved = json.loads(path.read_text(encoding='utf-8'))
    annexes = {1: 'atpl-033-001-revised-route', 2: 'atpl-033-001-revised-route', 3: 'atpl-033-001-revised-route', 9: 'atpl-033-001-revised-route', 10: 'atpl-033-001-revised-route', 12: 'atpl-033-001-revised-route', 13: 'atpl-033-001-revised-route', 14: 'atpl-033-001-revised-route'}
    for number, stem in annexes.items():
        for field, folder, label in [('question','','Dossier'),('question_en','en/','Dossier')]:
            saved['questions'][number-1][field] += f'\n\n![{label}](/illustrations/{folder}{stem}.svg)'
    path.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
