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
                  'learning_objective': 'L’élève peut calculer ETP et limite de retour, réviser un bilan '
                                        'temps/carburant après changement de vent et préciser les conditions '
                                        'encore inconnues.',
                  'learning_objective_en': 'The learner can calculate an ETP and return limit, revise time and '
                                           'fuel balances after a wind change, and identify conditions that '
                                           'remain unknown.',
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
                                   'alt': 'Point équitemps et point de retour'}},
     'concepts': [{'concept_id': 'ATPL_033_001_C01',
                   'title': 'Définir les hypothèses',
                   'title_en': 'Define the assumptions',
                   'content': 'On étudie une route rectiligne A–B, avec vitesses sol constantes, tous moteurs en '
                              'fonctionnement et sans temps de virage, montée ou descente. Le point équitemps '
                              '(ETP) est celui où revenir à A et poursuivre vers B demandent le même temps. Il '
                              'ne garantit ni carburant suffisant ni accessibilité météo des terrains. Noter D '
                              'la distance A–B, H la vitesse sol vers A et O la vitesse sol vers B. Toutes les '
                              'vitesses doivent correspondre au scénario étudié.\n'
                              '\n'
                              '### Fixer le périmètre du bilan\n'
                              'Le point de retour est aussi nommé PSR (point of safe return) ou PNR selon le '
                              'contexte. Ici il désigne la limite calculée pour revenir à A en protégeant les '
                              'allocations exclues ; « safe » ne certifie pas la météo ni la faisabilité de '
                              'l’approche. Pour une branche, temps en h = NM/kt et carburant en kg = temps × '
                              'kg/h. Un vent strictement aligné transforme TAS en GS ; les débits restent ceux '
                              'du profil fourni, même si les vitesses changent. Ne pas déduire le débit du seul '
                              'vent. Les exercices excluent virage, montée et descente uniquement lorsqu’ils le '
                              'disent.',
                   'content_en': 'Consider a straight A–B route with constant groundspeeds, all engines '
                                 'operating and no turning, climb or descent time. The equal-time point (ETP) is '
                                 'where returning to A and continuing to B take the same time. It does not '
                                 'guarantee sufficient fuel or suitable weather at either airfield. Let D be A–B '
                                 'distance, H groundspeed towards A and O groundspeed towards B. All speeds must '
                                 'match the scenario.\n'
                                 '\n'
                                 '### Set the balance boundary\n'
                                 'The return point is also called PSR (point of safe return) or PNR depending on '
                                 'context. Here it is the calculated limit for returning to A while protecting '
                                 'excluded allocations; “safe” does not certify weather or approach feasibility. '
                                 'For a leg, time in h = NM/kt and fuel in kg = time × kg/h. Strictly aligned '
                                 'wind converts TAS to GS; fuel flows remain those supplied for the profile even '
                                 'when speeds change. Do not infer fuel flow from wind alone. Exercises exclude '
                                 'turns, climb and descent only when stated.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_033_001_C02',
                   'title': 'Calculer et contrôler le point équitemps',
                   'title_en': 'Calculate and cross-check the ETP',
                   'content': 'À la distance x de A : temps retour = x/H ; temps poursuite = (D−x)/O. Leur '
                              'égalité donne x = D×H/(H+O). Exemple : D = 600 NM, H = 180 kt, O = 120 kt ; x = '
                              '360 NM de A. Contrôle : 360/180 = 2 h et 240/120 = 2 h. On mesure x depuis A, et '
                              'non depuis B. L’ETP n’est au milieu que si H = O. Une hausse de H, les autres '
                              'données constantes, éloigne l’ETP de A.\n'
                              '\n'
                              '### Temps égaux ne signifie pas carburants égaux\n'
                              'À l’ETP, multiplier le temps commun par le débit propre à chaque direction. Si '
                              'les débits diffèrent, les besoins diffèrent. Pour prévoir l’heure de passage à '
                              'l’ETP depuis une position actuelle x0, utiliser (x−x0)/G futur, puis l’ajouter à '
                              'l’heure actuelle. Le temps déjà volé ne s’ajoute pas aux temps restant vers A ou '
                              'B. Après changement de vent, recalculer H et O pour les trajets futurs, sans '
                              'recalculer rétroactivement le carburant effectivement consommé.',
                   'content_en': 'At distance x from A: return time = x/H; continuation time = (D−x)/O. Equality '
                                 'gives x = D×H/(H+O). Example: D = 600 NM, H = 180 kt, O = 120 kt; x = 360 NM '
                                 'from A. Cross-check: 360/180 = 2 h and 240/120 = 2 h. Measure x from A, not B. '
                                 'ETP is halfway only if H = O. Increasing H with other inputs fixed moves the '
                                 'ETP farther from A.\n'
                                 '\n'
                                 '### Equal times do not mean equal fuel\n'
                                 'At the ETP, multiply the common time by the fuel flow for each direction. '
                                 'Different flows give different requirements. To predict ETP passage from '
                                 'current position x0, use (x−x0)/future G and add it to current time. Elapsed '
                                 'flight time is not added to remaining times towards A or B. After a wind '
                                 'change, recalculate H and O for future travel, without retrospectively '
                                 'recalculating fuel actually consumed.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_033_001_C03',
                   'title': 'Calculer le point de retour',
                   'title_en': 'Calculate the safe-return point',
                   'content': 'Le point de retour dépend de l’autonomie utilisable pour l’aller-retour, après '
                              'exclusion des réserves et autres allocations imposées au scénario. Avec débit '
                              'constant identique dans les deux sens, notons E cette autonomie en heures et G la '
                              'vitesse sol à l’aller. À une distance x : x/G + x/H = E, donc x = E×G×H/(G+H). '
                              'Exemple fictif : E = 4 h, G = 120 kt, H = 180 kt ; x = 288 NM. Temps aller = 2,4 '
                              'h, retour = 1,6 h. Ce modèle simplifié ne remplace pas un calcul opérationnel '
                              'avec les consommations réelles.\n'
                              '\n'
                              '### Débits différents : revenir au bilan par branche\n'
                              'Noter F l’allocation utilisable pour les deux branches, fG le débit aller et fH '
                              'le débit retour. Le coût aller par NM est fG/G ; celui du retour est fH/H. À la '
                              'limite : F = x fG/G + x fH/H, donc x = F/(fG/G + fH/H). Cette équation dérive de '
                              'la somme des deux consommations ; elle évite d’inventer une autonomie unique avec '
                              'la moyenne arithmétique des débits. Si les débits sont identiques, on retrouve le '
                              'modèle précédent.\n'
                              '\n'
                              '**Exemple guidé distinct, conditions constantes :** F=1120 kg ; G=160 kt, fG=240 '
                              'kg/h ; H=200 kt, fH=260 kg/h. Coûts : 1,5 et 1,3 kg/NM. Limite x=1120/2,8=400 NM. '
                              'Contrôle séparé : aller 2,5 h et 600 kg ; retour 2 h et 520 kg ; somme 1120 kg. '
                              'Une moyenne non pondérée des débits serait fausse parce que les temps des '
                              'branches diffèrent. Si les conditions varient par tronçon, additionner chaque '
                              'temps et consommation au lieu d’appliquer un coût unique.',
                   'content_en': 'The safe-return point depends on usable out-and-back endurance after excluding '
                                 'reserves and other scenario allocations. With equal constant fuel flow in both '
                                 'directions, let E be that endurance in hours and G outbound groundspeed. At '
                                 'distance x: x/G + x/H = E, so x = E×G×H/(G+H). Fictional example: E = 4 h, G = '
                                 '120 kt, H = 180 kt; x = 288 NM. Outbound time = 2.4 h; return = 1.6 h. This '
                                 'simplified model does not replace operational calculations using actual '
                                 'consumption.\n'
                                 '\n'
                                 '### Unequal flows: return to the leg balance\n'
                                 'Let F be the fuel allocated to both legs, fG outbound flow and fH return flow. '
                                 'Outbound fuel per NM is fG/G; return fuel per NM is fH/H. At the limit: F = x '
                                 'fG/G + x fH/H, hence x = F/(fG/G + fH/H). This equation comes from adding both '
                                 'fuel burns; it avoids inventing a single endurance from an arithmetic mean of '
                                 'flows. Equal flows recover the previous model.\n'
                                 '\n'
                                 '**Separate guided example, constant conditions:** F=1120 kg; G=160 kt, fG=240 '
                                 'kg/h; H=200 kt, fH=260 kg/h. Costs: 1.5 and 1.3 kg/NM. Limit x=1120/2.8=400 '
                                 'NM. Separate check: outbound 2.5 h and 600 kg; return 2 h and 520 kg; total '
                                 '1120 kg. An unweighted mean of flows is wrong because leg times differ. If '
                                 'conditions vary by segment, add each time and burn rather than applying one '
                                 'cost throughout.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_033_001_C04',
                   'title': 'Décider et actualiser',
                   'title_en': 'Decide and update',
                   'content': 'Dans l’exemple, le point de retour à 288 NM est atteint avant l’ETP à 360 NM. Les '
                              'deux points répondent à des questions différentes. Des débits différents imposent '
                              'de raisonner en carburant par branche ; une panne impose un nouveau scénario de '
                              'vitesses, altitude et consommation. Réévaluer avec vent réel, carburant mesuré, '
                              'météo, NOTAM et disponibilité des terrains. Pour 900 kg dédiés à l’aller-retour '
                              'et un débit constant de 225 kg/h, E = 4 h. Les 900 kg sont une allocation '
                              'd’exercice : ils n’incluent pas une réserve légale universelle.\n'
                              '\n'
                              '### Révision en vol : repartir du restant mesuré\n'
                              'À x0 de A, soit Frest le carburant mesuré restant **moins** les allocations '
                              'protégées. Si l’on poursuit y NM avant de revenir, la distance retour est x0+y. '
                              'Le besoin futur vaut y fG/G + (x0+y) fH/H. La limite supplémentaire est donc y = '
                              '(Frest − x0 fH/H)/(fG/G + fH/H). Un numérateur négatif indique que même le retour '
                              'immédiat dépasse cette allocation ; un résultat positif n’autorise pas à ignorer '
                              'météo, procédures ou autres contraintes.\n'
                              '\n'
                              '**Exemple guidé de révision :** à x0=80 NM, 824 kg mesurés dont 160 kg protégés, '
                              'donc Frest=664 kg. Vitesses/débits actualisés : G=160, fG=240 ; H=200, fH=260. '
                              'Retour immédiat : 104 kg. Il reste 560 kg pour la poursuite et l’allongement du '
                              'retour, soit y=560/2,8=200 NM ; position limite 280 NM de A. Contrôle : 300 kg '
                              'pour les 200 NM futurs + 364 kg pour revenir de 280 NM =664 kg. Les 160 kg '
                              'restent protégés. Ne pas soustraire encore la consommation déjà reflétée dans la '
                              'mesure de 824 kg.\n'
                              '\n'
                              'Comparer aussi les durées et heures limites fournies : une solution en carburant '
                              'peut échouer en temps. Les masses protégées de ces exemples sont des hypothèses '
                              'pédagogiques, pas des réserves réglementaires universelles. Une panne ou une '
                              'route modifiée exige les nouveaux profils, les consommations et les terrains '
                              'appropriés ; l’absence d’une donnée doit être signalée.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 033 comporte 42 questions en 120 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'In this example, the safe-return point at 288 NM is reached before the ETP at '
                                 '360 NM. The points answer different questions. Different fuel flows require '
                                 'fuel calculations by leg; a failure requires a new speed, altitude and '
                                 'consumption scenario. Reassess using actual wind, measured fuel, weather, '
                                 'NOTAMs and airfield availability. With 900 kg allocated to out-and-back flight '
                                 'and constant flow of 225 kg/h, E = 4 h. The 900 kg is an exercise allocation, '
                                 'not a universal legal reserve.\n'
                                 '\n'
                                 '### In-flight revision: start from measured remaining fuel\n'
                                 'At x0 from A, let Frem be measured fuel remaining **minus** protected '
                                 'allocations. If continuing y NM before returning, return distance is x0+y. '
                                 'Future burn is y fG/G + (x0+y) fH/H. The additional-distance limit is '
                                 'therefore y = (Frem − x0 fH/H)/(fG/G + fH/H). A negative numerator means even '
                                 'immediate return exceeds this allocation; a positive result does not remove '
                                 'weather, procedure or other constraints.\n'
                                 '\n'
                                 '**Guided revision example:** at x0=80 NM, measured fuel is 824 kg including '
                                 '160 kg protected, so Frem=664 kg. Updated speeds/flows: G=160, fG=240; H=200, '
                                 'fH=260. Immediate return costs 104 kg. There is 560 kg for continuation and '
                                 'the extra return distance, giving y=560/2.8=200 NM; the limiting position is '
                                 '280 NM from A. Check: 300 kg for the future 200 NM + 364 kg to return from 280 '
                                 'NM =664 kg. The 160 kg stays protected. Do not subtract again burn already '
                                 'reflected in the 824 kg measurement.\n'
                                 '\n'
                                 'Also compare supplied durations and time limits: a fuel-feasible solution may '
                                 'fail on time. Protected masses in these examples are training assumptions, not '
                                 'universal regulatory reserves. A failure or changed route needs updated '
                                 'profiles, fuel flows and suitable airfields; missing data must be identified.\n'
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
                    'question': 'Annexe : après la révision du vent, calculer l’ETP depuis A. Vitesses futures '
                                'constantes, sans virage, montée ni descente. Quelle position ?',
                    'question_en': 'Annex: after the wind revision, calculate the ETP from A. Constant future '
                                   'speeds, no turn, climb or descent. Which position?',
                    'options': ['490 NM', '350 NM', '420 NM', '588 NM'],
                    'options_en': ['490 NM', '350 NM', '420 NM', '588 NM'],
                    'correct_answer': '490 NM',
                    'explanation': 'H=245, O=175 : x=840×245/(245+175)=490 NM. Contrôle : 490/245=2 h et '
                                   '(840−490)/175=2 h. 350 mesure depuis B ou inverse H/O ; 420 suppose des '
                                   'vitesses égales ; 588 double O au dénominateur au lieu de sommer H+O. Aucun '
                                   'bilan carburant n’est encore fait.',
                    'explanation_en': 'H=245, O=175: x=840×245/(245+175)=490 NM. Check: 490/245=2 h and '
                                      '(840−490)/175=2 h. 350 measures from B or swaps H/O; 420 assumes equal '
                                      'speeds; 588 doubles O in the denominator instead of adding H+O. No fuel '
                                      'assessment has yet been made.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Annexe, au point P : quels temps restants vers A et B, en minutes à 0,1 près ? '
                                'Conditions futures constantes, sans autres temps.',
                    'question_en': 'Annex, at P: what remaining times to A and B, in minutes to 0.1? Constant '
                                   'future conditions, no other time allowances.',
                    'options': ['72,0 / 154,3', '111,4 / 276,0', '51,4 / 72,0', '51,4 / 216,0'],
                    'options_en': ['72.0 / 154.3', '111.4 / 276.0', '51.4 / 72.0', '51.4 / 216.0'],
                    'correct_answer': '51,4 / 216,0',
                    'explanation': 'Retour : 60×210/245=51,43 min ; poursuite : 60×(840−210)/175=216 min. '
                                   '72/154,3 inverse les vitesses directionnelles ; 111,4/276 ajoute l’heure '
                                   'déjà volée ; 51,4/72 utilise AP au lieu de PB vers B. Il s’agit des temps '
                                   'futurs depuis P, pas depuis le départ.',
                    'explanation_en': 'Return: 60×210/245=51.43 min; continuation: 60×(840−210)/175=216 min. '
                                      '72/154.3 swaps directional speeds; 111.4/276 adds the hour already flown; '
                                      '51.4/72 uses AP instead of PB towards B. These are future times from P, '
                                      'not elapsed times from departure.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Annexe : au point d’égalité des temps futurs, quels carburants de trajet vers A '
                                'et B, hors allocation protégée ?',
                    'question_en': 'Annex: at the point of equal future times, what trip fuel is needed towards '
                                   'A and B, excluding the protected allocation?',
                    'options': ['574 / 574 kg', '252 / 1008 kg', '588 / 560 kg', '560 / 588 kg'],
                    'options_en': ['574 / 574 kg', '252 / 1008 kg', '588 / 560 kg', '560 / 588 kg'],
                    'correct_answer': '588 / 560 kg',
                    'explanation': 'L’ETP est à 490 NM : chaque trajet dure 2 h. Retour 2×294=588 kg ; poursuite '
                                   '2×280=560 kg. 560/588 permute les débits ; 574/574 remplace les débits par '
                                   'leur moyenne ; 252/1008 calcule les trajets depuis P. L’égalité des temps '
                                   'n’implique pas celle des consommations.',
                    'explanation_en': 'ETP is 490 NM from A: each trip takes 2 h. Return 2×294=588 kg; '
                                      'continuation 2×280=560 kg. 560/588 swaps flows; 574/574 substitutes their '
                                      'mean; 252/1008 calculates travel from P. Equal times do not imply equal '
                                      'burns.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C01',
                    'concept_title': 'Définir les hypothèses',
                    'level': 3,
                    'question': 'Quelle égalité définit l’ETP dans un scénario fixé ?',
                    'question_en': 'Which equality defines the ETP in a fixed scenario?',
                    'options': ['Temps déjà volé et temps jusqu’à destination',
                                'Temps futurs vers les deux terrains',
                                'Carburants futurs vers les deux terrains',
                                'Distances restant vers les deux terrains'],
                    'options_en': ['Elapsed time and time to destination',
                                   'Future times to the two airfields',
                                   'Future fuel burns to the two airfields',
                                   'Remaining distances to the two airfields'],
                    'correct_answer': 'Temps futurs vers les deux terrains',
                    'explanation': 'Le critère porte sur les deux temps à partir du même point. Les carburants '
                                   'peuvent différer avec les débits ; les distances peuvent différer avec les '
                                   'vitesses sol ; le temps déjà volé n’entre pas dans cette égalité. La '
                                   'définition seule ne valide aucun terrain.',
                    'explanation_en': 'The criterion compares two times from the same point. Burns may differ '
                                      'with flows; distances may differ with groundspeeds; elapsed time is not '
                                      'part of this equality. The definition alone does not validate either '
                                      'airfield.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Autre route de 910 NM, vitesses sol égales à 260 kt dans les deux sens. Quel '
                                'ETP depuis le départ et quel temps futur vers chaque extrémité ?',
                    'question_en': 'Another route is 910 NM long, with equal groundspeeds of 260 kt both ways. '
                                   'What ETP from departure and future time to either end?',
                    'options': ['455 NM et 105 min',
                                '455 NM et 210 min',
                                '260 NM et 60 min',
                                '650 NM et 150 min'],
                    'options_en': ['455 NM and 105 min',
                                   '455 NM and 210 min',
                                   '260 NM and 60 min',
                                   '650 NM and 150 min'],
                    'correct_answer': '455 NM et 105 min',
                    'explanation': 'Vitesses égales : 910/2=455 NM ; 60×455/260=105 min de chaque côté. 210 min '
                                   'est le temps de toute la route ; 260 NM choisit arbitrairement une heure ; '
                                   '650 NM donne 150 min au retour mais seulement 60 min vers l’arrivée. '
                                   'Contrôler les deux temps, pas un seul.',
                    'explanation_en': 'Equal speeds: 910/2=455 NM; 60×455/260=105 min either way. 210 min is the '
                                      'full-route time; 260 NM arbitrarily selects one hour; 650 NM gives 150 '
                                      'min back but only 60 min onward. Check both times, not just one.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C02',
                    'concept_title': 'Calculer et contrôler le point équitemps',
                    'level': 3,
                    'question': 'Sur A–B=840 NM, O reste 175 kt mais H diminue de 245 à 210 kt. Nouveau ETP '
                                'depuis A, au NM près ?',
                    'question_en': 'On A–B=840 NM, O stays 175 kt but H falls from 245 to 210 kt. New ETP from '
                                   'A, to the nearest NM?',
                    'options': ['490 NM, position conservée',
                                '535 NM, plus éloigné de A',
                                '382 NM, mesure depuis A',
                                '458 NM, plus proche de A'],
                    'options_en': ['490 NM, position retained',
                                   '535 NM, farther from A',
                                   '382 NM, measured from A',
                                   '458 NM, closer to A'],
                    'correct_answer': '458 NM, plus proche de A',
                    'explanation': 'x=840×210/(210+175)=458,18 NM. Un retour plus lent exige d’être plus près de '
                                   'A pour égaliser les temps. 490 conserve H ancien ; 535 garde 245 au '
                                   'numérateur avec le nouveau dénominateur ; 382 donne la distance depuis B. '
                                   'Vérification : 458,18/210≈381,82/175.',
                    'explanation_en': 'x=840×210/(210+175)=458.18 NM. A slower return requires being nearer A '
                                      'for equal times. 490 retains old H; 535 keeps 245 in the numerator with '
                                      'the new denominator; 382 gives distance from B. Check: '
                                      '458.18/210≈381.82/175.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C01',
                    'concept_title': 'Définir les hypothèses',
                    'level': 3,
                    'question': 'Un calcul donne des temps égaux vers A et B et un carburant suffisant dans les '
                                'deux cas. Météo et disponibilité des approches ne sont pas dans le dossier. '
                                'Quelle conclusion est justifiée ?',
                    'question_en': 'A calculation gives equal times to A and B and sufficient fuel both ways. '
                                   'Weather and approach availability are absent. Which conclusion is justified?',
                    'options': ['Le terrain au débit moindre devient automatiquement approprié',
                                'La distance moindre suffit pour désigner le terrain utilisable',
                                'Bilan temps/carburant établi ; accessibilité à vérifier',
                                'Les deux terrains sont validés par l’égalité des temps'],
                    'options_en': ['The lower-flow direction automatically gives a suitable field',
                                   'The shorter distance is enough to identify a usable airfield',
                                   'Time/fuel balance established; suitability needs checking',
                                   'Equal times validate both airfields'],
                    'correct_answer': 'Bilan temps/carburant établi ; accessibilité à vérifier',
                    'explanation': 'Les calculs n’établissent que les critères fournis. L’ETP ne fournit pas de '
                                   'météo ; un débit faible réduit un besoin sans valider l’approche ; une '
                                   'distance moindre ne prouve ni ouverture ni accessibilité. Il manque des '
                                   'données pour choisir opérationnellement le terrain.',
                    'explanation_en': 'The calculations establish only the supplied criteria. ETP supplies no '
                                      'weather; lower flow reduces a requirement without validating an approach; '
                                      'shorter distance proves neither availability nor suitability. Operational '
                                      'airfield selection needs more data.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'Autre aller-retour depuis le départ : allocation 1485 kg, aller 198 kt/297 '
                                'kg/h, retour 264 kt/330 kg/h. Conditions constantes, aucun autre temps ou '
                                'carburant à ajouter. Limite de retour depuis le départ ?',
                    'question_en': 'Separate out-and-back flight from departure: allocation 1485 kg, outbound '
                                   '198 kt/297 kg/h, return 264 kt/330 kg/h. Constant conditions, no other time '
                                   'or fuel allowances. Return limit from departure?',
                    'options': ['535,9 NM', '540 NM', '990 NM', '1188 NM'],
                    'options_en': ['535.9 NM', '540 NM', '990 NM', '1188 NM'],
                    'correct_answer': '540 NM',
                    'explanation': 'Coûts 297/198=1,5 et 330/264=1,25 kg/NM : x=1485/2,75=540 NM. Contrôle : 810 '
                                   'kg aller +675 kg retour=1485. 990 ignore le retour ; 1188 ignore l’aller ; '
                                   '535,9 utilise la moyenne non pondérée 313,5 kg/h avec la formule '
                                   'd’autonomie. Les débits diffèrent et les temps aussi.',
                    'explanation_en': 'Costs 297/198=1.5 and 330/264=1.25 kg/NM: x=1485/2.75=540 NM. Check: 810 '
                                      'kg out +675 kg back=1485. 990 ignores return; 1188 ignores outbound '
                                      'travel; 535.9 uses the unweighted mean of 313.5 kg/h in the endurance '
                                      'formula. Both flows and times differ.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'Annexe, au point P : après protection de l’allocation et financement du retour '
                                'immédiat, quelle masse reste pour une poursuite et l’allongement correspondant '
                                'du retour ?',
                    'question_en': 'Annex, at P: after protecting the allocation and covering immediate return, '
                                   'what mass remains for further travel and its additional return distance?',
                    'options': ['588 kg', '840 kg', '1092 kg', '336 kg'],
                    'options_en': ['588 kg', '840 kg', '1092 kg', '336 kg'],
                    'correct_answer': '588 kg',
                    'explanation': 'Disponible pour les trajets : 1092−252=840 kg. Retour immédiat : '
                                   '(210/245)×294=252 kg. Solde 588 kg. 840 ne finance pas le retour immédiat ; '
                                   '1092 omet les deux retraits ; 336 retire encore les 252 kg déjà consommés '
                                   'sur AP alors que la mesure les a déjà pris en compte.',
                    'explanation_en': 'Available for travel: 1092−252=840 kg. Immediate return: '
                                      '(210/245)×294=252 kg. Balance 588 kg. 840 does not cover immediate '
                                      'return; 1092 omits both deductions; 336 subtracts again the 252 kg '
                                      'already burned on AP although the measurement already reflects it.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'Annexe, à P : quelle distance supplémentaire maximale avant demi-tour respecte '
                                'l’allocation protégée ? Conditions futures constantes, aucun autre poste.',
                    'question_en': 'Annex, at P: what maximum additional distance before turning back preserves '
                                   'the protected allocation? Constant future conditions, no other allowances.',
                    'options': ['300 NM supplémentaires',
                                '420 NM supplémentaires',
                                '120 NM supplémentaires',
                                '210 NM supplémentaires'],
                    'options_en': ['300 NM additional',
                                   '420 NM additional',
                                   '120 NM additional',
                                   '210 NM additional'],
                    'correct_answer': '210 NM supplémentaires',
                    'explanation': 'Futur : 1,6y+1,2(210+y)=840, donc 2,8y=588 et y=210 NM. La position limite '
                                   'est 420 NM de A. 300 omet le retour de la distance déjà parcourue ; 420 '
                                   'confond distance totale et supplémentaire ; 120 finance deux fois le retour '
                                   'immédiat (840−2×252)/2,8. Contrôle : 336+504=840 kg.',
                    'explanation_en': 'Future burn: 1.6y+1.2(210+y)=840, so 2.8y=588 and y=210 NM. Limiting '
                                      'position is 420 NM from A. 300 omits return over distance already flown; '
                                      '420 confuses total and additional distance; 120 covers immediate return '
                                      'twice, (840−2×252)/2.8. Check: 336+504=840 kg.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C03',
                    'concept_title': 'Calculer le point de retour',
                    'level': 3,
                    'question': 'Avec des débits constants mais différents et des temps aller/retour inégaux, '
                                'quelle méthode donne le bilan exact du modèle ?',
                    'question_en': 'With constant but different flows and unequal outbound/return times, which '
                                   'method gives the exact model balance?',
                    'options': ['Multiplier le temps total par le débit le plus faible',
                                'Multiplier le temps total par le débit le plus élevé',
                                'Sommer chaque débit multiplié par son temps',
                                'Multiplier le temps total par la moyenne simple des débits'],
                    'options_en': ['Multiply total time by the lower flow',
                                   'Multiply total time by the higher flow',
                                   'Add each flow multiplied by its own time',
                                   'Multiply total time by the simple mean of flows'],
                    'correct_answer': 'Sommer chaque débit multiplié par son temps',
                    'explanation': 'Le carburant est une somme de produits f×t. La moyenne simple exige ici des '
                                   'temps égaux ; le débit faible sous-estime la branche plus coûteuse ; le '
                                   'débit élevé peut majorer le besoin mais ne donne pas le bilan exact demandé. '
                                   'Une moyenne pondérée par les temps serait équivalente à la somme.',
                    'explanation_en': 'Fuel is a sum of f×t products. The simple mean would require equal times '
                                      'here; the lower flow underestimates the more costly leg; the higher flow '
                                      'may bound the requirement but is not the exact balance requested. A '
                                      'time-weighted mean would be equivalent to the sum.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Annexe : poursuivre 100 NM depuis P puis revenir à A. Maximum de temps futur '
                                'imposé pour l’exercice : 115 min. Quelle consommation et quelle durée, sans '
                                'autre poste ?',
                    'question_en': 'Annex: continue 100 NM from P then return to A. Exercise maximum future '
                                   'time: 115 min. What burn and duration, with no other allowances?',
                    'options': ['532 kg ; 140,6 min, temps dépassé',
                                '532 kg ; 110,2 min, deux critères satisfaits',
                                '280 kg ; 58,8 min, deux critères satisfaits',
                                '784 kg ; 110,2 min, deux critères satisfaits'],
                    'options_en': ['532 kg; 140.6 min, time exceeded',
                                   '532 kg; 110.2 min, both criteria met',
                                   '280 kg; 58.8 min, both criteria met',
                                   '784 kg; 110.2 min, both criteria met'],
                    'correct_answer': '532 kg ; 110,2 min, deux critères satisfaits',
                    'explanation': 'Aller futur 100/175 h et 160 kg ; retour 310/245 h et 372 kg. Total 532 '
                                   'kg≤840 et 60×(100/175+310/245)=110,20 min≤115. 280/58,8 omet les 210 NM de '
                                   'retour déjà derrière P ; 784 compte la protection de 252 kg comme '
                                   'consommation ; 140,6 applique 175 kt au retour aussi. Les critères chiffrés '
                                   'passent, sans établir l’accessibilité de A.',
                    'explanation_en': 'Future outbound leg 100/175 h and 160 kg; return 310/245 h and 372 kg. '
                                      'Total 532 kg≤840 and 60×(100/175+310/245)=110.20 min≤115. 280/58.8 omits '
                                      'the 210 NM behind P on return; 784 counts the protected 252 kg as burn; '
                                      '140.6 uses 175 kt on return too. Numerical criteria pass without '
                                      'establishing A’s suitability.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Annexe : poursuivre depuis P jusqu’à l’ETP révisé puis revenir à A. À l’ETP, '
                                'comparer carburant total prévu à bord et besoin retour incluant l’allocation '
                                'protégée.',
                    'question_en': 'Annex: continue from P to the revised ETP then return to A. At the ETP, '
                                   'compare expected total fuel aboard with return requirement including the '
                                   'protected allocation.',
                    'options': ['644 kg à bord ; 840 kg requis, manque 196 kg',
                                '392 kg à bord ; 840 kg requis, manque 448 kg',
                                '840 kg à bord ; 840 kg requis, équilibre',
                                '644 kg à bord ; 588 kg requis, marge 56 kg'],
                    'options_en': ['644 kg aboard; 840 kg required, short by 196 kg',
                                   '392 kg aboard; 840 kg required, short by 448 kg',
                                   '840 kg aboard; 840 kg required, balanced',
                                   '644 kg aboard; 588 kg required, margin 56 kg'],
                    'correct_answer': '644 kg à bord ; 840 kg requis, manque 196 kg',
                    'explanation': 'ETP à 490, donc 280 NM futurs : (280/175)×280=448 kg ; à bord 1092−448=644 '
                                   'kg. Retour 588 +protection 252=840 kg : manque 196. 392 soustrait la '
                                   'protection d’un côté puis l’ajoute de l’autre ; 840 à bord soustrait la '
                                   'consommation passée AP au lieu du trajet futur ; 588 requis omet la '
                                   'protection. Ne pas confondre ETP et limite de retour.',
                    'explanation_en': 'ETP at 490, hence 280 future NM: (280/175)×280=448 kg; aboard '
                                      '1092−448=644 kg. Return 588 +protected 252=840 kg: short by 196. 392 '
                                      'subtracts the protection on one side then adds it on the other; 840 '
                                      'aboard subtracts past AP burn instead of future travel; 588 required '
                                      'omits protection. ETP and return limit are different.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Variante au point P de l’annexe : seul H diminue à 210 kt, débit retour '
                                'toujours 294 kg/h. Même carburant mesuré. Nouvelle distance supplémentaire '
                                'maximale avant retour ?',
                    'question_en': 'Variant at P in the annex: only H falls to 210 kt, return flow still 294 '
                                   'kg/h. Same measured fuel. New maximum additional distance before return?',
                    'options': ['210 NM', '280 NM', '392 NM', '182 NM'],
                    'options_en': ['210 NM', '280 NM', '392 NM', '182 NM'],
                    'correct_answer': '182 NM',
                    'explanation': 'Retour coûte 294/210=1,4 kg/NM ; retour immédiat 294 kg. '
                                   'y=(840−294)/(1,6+1,4)=182 NM. Contrôle '
                                   '182×1,6+(210+182)×1,4=291,2+548,8=840. 210 conserve l’ancien calcul ; 280 '
                                   'oublie le retour immédiat ; 392 est la position depuis A, pas la distance '
                                   'supplémentaire. Seuls les trajets futurs sont actualisés.',
                    'explanation_en': 'Return costs 294/210=1.4 kg/NM; immediate return is 294 kg. '
                                      'y=(840−294)/(1.6+1.4)=182 NM. Check '
                                      '182×1.6+(210+182)×1.4=291.2+548.8=840. 210 retains the old calculation; '
                                      '280 omits immediate return; 392 is position from A, not additional '
                                      'distance. Only future travel is updated.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'ATPL_033_001_C04',
                    'concept_title': 'Décider et actualiser',
                    'level': 3,
                    'question': 'Après une panne, des vitesses sol révisées sont disponibles mais pas les débits '
                                'du nouveau profil. Quel travail peut être établi sans inventer les données '
                                'manquantes ? Comparaison rectiligne sans temps additionnel dans le modèle.',
                    'question_en': 'After a failure, revised groundspeeds are available but flows for the new '
                                   'profile are not. What can be established without inventing missing data? '
                                   'Straight-route comparison with no additional time in the model.',
                    'options': ['Nouvelle limite carburant en utilisant le débit moyen précédent',
                                'Équivalence entre nouvel ETP et limite de retour',
                                'ETP temporel du profil ; retour carburant encore à recalculer',
                                'Ancienne limite de retour, puisque la distance totale reste fixe'],
                    'options_en': ['New fuel limit using the previous mean flow',
                                   'Equivalence of new ETP and return limit',
                                   'Time-based ETP for the profile; fuel return limit still pending',
                                   'Old return limit, because total distance is unchanged'],
                    'correct_answer': 'ETP temporel du profil ; retour carburant encore à recalculer',
                    'explanation': 'Avec distances et vitesses cohérentes, on peut comparer les temps. La limite '
                                   'carburant exige les nouveaux débits et allocations : ni distance inchangée '
                                   'ni moyenne ancienne ne les établissent. Assimiler ETP et retour confond '
                                   'temps et carburant. Les actions et terrains appropriés relèvent en plus des '
                                   'procédures et conditions réelles.',
                    'explanation_en': 'Consistent distances and speeds allow time comparison. The fuel limit '
                                      'needs updated flows and allocations: unchanged distance and an old mean '
                                      'do not supply them. Equating ETP with the return limit confuses time and '
                                      'fuel. Appropriate actions and airfields additionally depend on actual '
                                      'procedures and conditions.',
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
