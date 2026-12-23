"""Authored FR/EN teaching content: worked method and independent applications."""
from shared.authoring import save

def build():
    data = {'metadata': {'module_id': 'CPL_033_001',
                  'program': 'CPL',
                  'subject': 'flight_planning',
                  'chapter_title': 'Bilan carburant et suivi du vol',
                  'chapter_title_en': 'Fuel accounting and flight monitoring',
                  'reference_checked_on': '2026-09-29',
                  'learning_objective': 'Établir un plan carburant poste par poste, suivre la consommation en vol et '
                                        'choisir un terrain en gardant la réserve finale.',
                  'learning_objective_en': 'Build a fuel plan item by item, monitor consumption in flight and choose '
                                           'an aerodrome while keeping the final reserve.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Temps décimal et conversions minutes/heures',
                                    'Vitesse air et vitesse sol',
                                    'Volume, masse et densité'],
                  'exam_subject': '033',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                  'official_subject_format': {'questions': 33,
                                              'minutes': 90,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — navigation, calculs de temps et carburant',
                               'url': 'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'CPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['CPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/cpl-033-001.svg',
                                   'title': 'Ce qui reste à l’arrivée décide',
                                   'title_en': 'What is left on arrival decides',
                                   'subtitle': 'Retrancher les besoins à venir, puis comparer à la quantité à '
                                               'garder.',
                                   'subtitle_en': 'Take away what is still to be burnt, then compare with the '
                                                  'amount to keep.',
                                   'alt': 'Avec 61 L utilisables et 25 L à garder : l’option A demande 40 L et '
                                          'laisse 21 L, il manque 4 L ; l’option B demande 29 L et laisse 32 '
                                          'L, marge 7 L.',
                                   'alt_en': 'With 61 L usable and 25 L to keep: option A needs 40 L and '
                                             'leaves 21 L, 4 L short; option B needs 29 L and leaves 32 L, a 7 '
                                             'L margin.'}},
     'concepts': [{'concept_id': 'CPL_033_001_C01',
                   'title': 'Relier distance, temps et consommation',
                   'title_en': 'Relate distance, time and consumption',
                   'content': 'Le temps de parcours se calcule avec la vitesse sol, le carburant avec le débit de la '
                              'phase de vol. Temps en heures = distance en NM / vitesse sol en kt. Carburant = temps '
                              '× débit. Exemple : 165 NM à 110 kt prennent 1,5 h ; à 38 L/h, l’avion consomme 57 L. 1 '
                              'h 30 min vaut 1,5 h, pas 1,30 h. Ajoutez ensuite la montée et la descente si le calcul '
                              'ne les comprend pas déjà.\n'
                              '\n'
                              '### Construire le calcul par phase\n'
                              'Avant de multiplier, écrire distance, GS, durée et débit pour chaque phase. Le débit '
                              'dépend de la puissance, de la configuration et des conditions ; ne pas appliquer le '
                              'débit de croisière à toute une montée sans données appropriées. La vitesse sol décrit '
                              "le déplacement sur la carte, alors que la vitesse air décrit le mouvement dans l'air. "
                              'Une distance en NM divisée par des kt donne des heures ; multiplier par 60 pour les '
                              'minutes.\n'
                              '\n'
                              '**Exemple guidé :** 84 NM à 112 kt donnent 0,75 h, soit 45 min. À 36 L/h, consommation '
                              "27 L. Puis 30 NM à 90 kt donnent un tiers d'heure, soit 20 min ; à 30 L/h, 10 L. Pour "
                              'ces deux segments : 65 min et 37 L. Additionner les durées et les consommations ; la '
                              'moyenne arithmétique des deux GS ne permet pas, en général, de calculer le temps '
                              'total.\n'
                              '\n'
                              '**Erreur expliquée :** 1 h 15 min vaut 1 + 15/60 = 1,25 h. Écrire 1,15 h retire six '
                              "minutes au calcul. Garder les fractions jusqu'au résultat final ; transformer "
                              "prématurément un tiers d'heure en 0,3 sous-estime déjà le carburant du second "
                              'segment.\n'
                              '\n'
                              'Le manuel donne souvent une quantité toute faite pour la montée ou l’approche : '
                              'ajoutez-la telle quelle, sans la multiplier par une durée. Vérifiez où commence et où '
                              'finit chaque phase, pour ne rien compter deux fois.\n'
                              '\n'
                              'Le schéma en tête de page compare deux options avec 61 L utilisables et 25 L à garder '
                              ': une seule respecte la réserve.',
                   'content_en': 'Travel time is calculated with groundspeed, fuel with the flow of the flight phase. '
                                 'Time in hours = distance in NM / groundspeed in kt. Fuel = time × flow. Example: '
                                 '165 NM at 110 kt takes 1.5 h; at 38 L/h, the aircraft uses 57 L. 1 h 30 min is 1.5 '
                                 'h, not 1.30 h. Then add climb and descent if the calculation does not already '
                                 'include them.\n'
                                 '\n'
                                 '### Build the calculation by phase\n'
                                 'Before multiplying, record distance, GS, duration and flow for each phase. Flow '
                                 'depends on power, configuration and conditions; do not apply cruise flow to an '
                                 'entire climb without suitable data. Groundspeed describes displacement on a chart; '
                                 'airspeed describes motion through air. NM divided by knots gives hours; multiply by '
                                 '60 for minutes.\n'
                                 '\n'
                                 '**Worked example:** 84 NM at 112 kt gives 0.75 h, or 45 minutes. At 36 L/h, burn is '
                                 '27 L. Then 30 NM at 90 kt gives one third of an hour, or 20 minutes; at 30 L/h, 10 '
                                 'L. Totals: 65 minutes and 37 L. Add times and burns; the arithmetic average of both '
                                 'groundspeeds generally does not give total travel time.\n'
                                 '\n'
                                 '**Explained error:** 1 h 15 min is 1 + 15/60 = 1.25 h. Writing 1.15 h removes six '
                                 'minutes. Retain fractions until the final result; prematurely rounding one third to '
                                 '0.3 already underestimates second-segment fuel.\n'
                                 '\n'
                                 'The manual often gives a ready-made quantity for the climb or the approach: add it '
                                 'as it is, without multiplying it by a time. Check where each phase starts and ends, '
                                 'so that nothing is counted twice.\n'
                                 '\n'
                                 'The diagram at the top of the page compares two options with 61 L usable and 25 L '
                                 'to keep: only one keeps the reserve.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_033_001_C02',
                   'title': 'Construire le plan carburant',
                   'title_en': 'Build the fuel plan',
                   'content': 'Un plan carburant additionne plusieurs postes : le roulage, l’étape, la réserve de '
                              'route (pour les imprévus), le dégagement et la réserve finale. Exemple : 5 + 60 + 6 + '
                              '12 + 20 = 103 L. Avec 110 L utilisables au départ, vous avez 7 L de plus que '
                              'nécessaire. La réserve finale n’est pas du carburant à consommer : on prévoit de se '
                              'poser avec elle. En transport commercial, elle vaut au moins 45 min d’attente à 1 500 '
                              'ft au-dessus de l’aérodrome pour un avion à pistons, et 30 min pour un avion à turbine '
                              '(CAT.OP.MPA.181). Distinguez toujours le carburant total, l’utilisable et '
                              'l’inutilisable.\n'
                              '\n'
                              '### Ce qu’il y a dans les réservoirs, ce que demande le plan\n'
                              'Écrivez d’abord le carburant utilisable. Si le chiffre donné est déjà « utilisable », '
                              'ne retirez pas l’inutilisable une seconde fois. Notez ensuite chaque poste et ce qu’il '
                              'comprend : roulage, montée, croisière, descente, réserve de route, dégagement, réserve '
                              'finale. Les quantités exigées dépendent de l’exploitation : un vol privé et un vol '
                              'commercial n’ont pas les mêmes règles.\n'
                              '\n'
                              '**Bilan guidé :** 100 L au total dont 4 inutilisables donnent 96 L utilisables. Le '
                              'plan demande 4 L de roulage, 37 L d’étape, 8 L de réserve de route et de dégagement, '
                              'et 25 L de réserve finale, soit 74 L : vous avez 22 L de plus que nécessaire. Si '
                              'l’énoncé donne directement « 96 L utilisables », c’est encore 22 L, pas 18.\n'
                              '\n'
                              'Cet excédent n’est pas le carburant à l’arrivée. Après le roulage et l’étape, il reste '
                              '96 − 4 − 37 = 55 L à bord : 8 L pour les imprévus et le dégagement, 25 L de réserve '
                              'finale et 22 L libres. Les deux calculs doivent se retrouver : 8 + 25 + 22 = 55.\n'
                              '\n'
                              '**À faire vous-même :** tracez une ligne du parking à l’arrivée ; notez ce qui est '
                              'consommé et ce qui doit rester. Si un poste augmente, refaites le total, sans jamais '
                              'rogner la réserve finale pour que le compte tombe juste.',
                   'content_en': 'A fuel plan adds several items: taxi fuel, trip fuel, contingency fuel (for the '
                                 'unexpected), alternate fuel and final reserve fuel. Example: 5 + 60 + 6 + 12 + 20 = '
                                 '103 L. With 110 L usable at departure, you have 7 L more than required. The final '
                                 'reserve is not fuel to be used: you plan to land with it. In commercial air '
                                 'transport, it is at least 45 min of holding at 1,500 ft above the aerodrome for a '
                                 'piston-engined aeroplane, and 30 min for a turbine-engined aeroplane '
                                 '(CAT.OP.MPA.181). Always distinguish total, usable and unusable fuel.\n'
                                 '\n'
                                 '### What is in the tanks, what the plan requires\n'
                                 'First write down the usable fuel. If the figure given is already “usable”, do not '
                                 'remove the unusable fuel a second time. Then note each item and what it includes: '
                                 'taxi, climb, cruise, descent, contingency, alternate, final reserve. The quantities '
                                 'required depend on the operation: a private flight and a commercial flight do not '
                                 'follow the same rules.\n'
                                 '\n'
                                 '**Worked balance:** 100 L total including 4 unusable gives 96 L usable. The plan '
                                 'requires 4 L for taxi, 37 L for the trip, 8 L for contingency and alternate, and a '
                                 '25 L final reserve, i.e. 74 L: you have 22 L more than required. If the question '
                                 'directly states “96 L usable”, it is still 22 L, not 18.\n'
                                 '\n'
                                 'This surplus is not the arrival fuel. After taxi and trip, 96 − 4 − 37 = 55 L is '
                                 'still on board: 8 L for contingency and alternate, 25 L final reserve and 22 L '
                                 'free. The two calculations must agree: 8 + 25 + 22 = 55.\n'
                                 '\n'
                                 '**Try it yourself:** draw a line from parking to arrival; note what is used and '
                                 'what must remain. If one item increases, redo the total, without ever trimming the '
                                 'final reserve to make the figures fit.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_033_001_C03',
                   'title': 'Mesurer les écarts',
                   'title_en': 'Measure deviations',
                   'content': 'En vol, comparez régulièrement le carburant prévu, les jauges et le temps écoulé, sans '
                              'oublier que les jauges sont peu précises. Si vous aviez prévu 40 L et que vous en avez '
                              'consommé 45, vous êtes à +5 L, soit 12,5 % de plus que prévu. Cherchez la cause et '
                              'recalculez l’arrivée. Avec 70 L utilisables, une réserve finale de 20 L et un débit de '
                              '50 L/h, il vous reste 1 h de vol avant d’entamer la réserve ; ce n’est pas une '
                              'autorisation de voler une heure de plus.\n'
                              '\n'
                              "### Transformer un écart en prévision d'arrivée\n"
                              'Comparez toujours au même point du trajet. Vous êtes parti avec 96 L utilisables et il '
                              'en reste 61 : vous avez consommé 35 L. Le plan prévoyait 28 L à ce point : vous êtes à '
                              '+7 L, soit 7/28 = 25 % de plus que prévu. On divise par la prévision, pas par la '
                              'consommation. Ce calcul ne prouve pas à lui seul une fuite : vérifiez le plein au '
                              'départ, les jauges, le temps écoulé, le régime et le mélange, sans écarter un signe '
                              'anormal.\n'
                              '\n'
                              '**Recalcul guidé :** il reste 42 min à 50 L/h (0,7 × 50 = 35 L), plus 5 L d’approche, '
                              'soit 40 L. Vous arriverez avec 61 − 40 = 21 L : il en manque 4 pour garder une réserve '
                              'finale de 25 L. Les 7 L déjà consommés en trop ne se retirent pas une seconde fois : '
                              'ils ne sont plus dans les 61 L.\n'
                              '\n'
                              'Le débit moyen depuis le départ n’est pas forcément celui de la suite du vol : une '
                              'autre puissance demande une autre valeur. Si deux indications ne concordent pas, ne '
                              'retenez pas d’office la plus favorable : comparez-les au calcul, appliquez la '
                              'procédure et gardez une marge tant que le doute existe.',
                   'content_en': 'In flight, regularly compare the planned fuel, the gauges and the elapsed time, '
                                 'remembering that gauges are not very accurate. If you planned 40 L and have used '
                                 '45, you are at +5 L, i.e. 12.5% more than planned. Look for the cause and '
                                 'recalculate the arrival. With 70 L usable, a final reserve of 20 L and a flow of 50 '
                                 'L/h, you have 1 h of flight before using the reserve; this is not permission to fly '
                                 'for another hour.\n'
                                 '\n'
                                 '### Turn a deviation into an arrival prediction\n'
                                 'Always compare at the same point of the route. You left with 96 L usable and 61 L '
                                 'remains: you have used 35 L. The plan was 28 L by this point: you are at +7 L, i.e. '
                                 '7/28 = 25% more than planned. Divide by the plan, not by the fuel used. This '
                                 'calculation alone does not prove a leak: check the departure fuel, the gauges, the '
                                 'elapsed time, the power setting and the mixture, without dismissing an abnormal '
                                 'sign.\n'
                                 '\n'
                                 '**Worked replan:** 42 min remains at 50 L/h (0.7 × 50 = 35 L), plus 5 L for the '
                                 'approach, i.e. 40 L. You will arrive with 61 − 40 = 21 L: 4 L short of a 25 L final '
                                 'reserve. The 7 L already used in excess is not subtracted a second time: it is no '
                                 'longer in the 61 L.\n'
                                 '\n'
                                 'The average flow since departure is not necessarily that of the rest of the flight: '
                                 'another power setting needs another value. If two indications disagree, do not '
                                 'simply pick the more favourable one: compare them with the calculation, apply the '
                                 'procedure and keep a margin as long as there is doubt.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_033_001_C04',
                   'title': 'Réviser une décision',
                   'title_en': 'Revise a decision',
                   'content': 'Un vent de face réduit la vitesse sol et augmente le carburant du trajet. Pour 132 NM '
                              'à 35 L/h, il faut 1,2 h et 42 L à 110 kt, mais 1,5 h et 52,5 L à 88 kt, soit 10,5 L de '
                              'plus. Il faut parfois choisir un terrain plus proche ou s’arrêter pour faire le plein. '
                              'Pour passer d’un volume à une masse, utilisez la masse volumique donnée : 100 L à 0,72 '
                              'kg/L pèsent 72 kg. Elle dépend du carburant et de sa température ; un litre ne pèse '
                              'pas un kilogramme.\n'
                              '\n'
                              '### Choisir un terrain\n'
                              'Pour chaque terrain, vérifiez la route, la météo, la piste, le carburant à l’arrivée '
                              'et la réserve finale à garder. Le plus proche ne convient pas si sa piste, sa météo ou '
                              'vos performances l’excluent. Avoir deux heures d’autonomie ne garantit pas non plus '
                              'qu’un terrain utilisable se trouve à moins de deux heures.\n'
                              '\n'
                              '**Cas guidé :** il vous reste 61 L utilisables et votre réserve finale est de 25 L. Le '
                              'terrain D demande 40 L, le terrain E 29 L, et les deux pistes conviennent. Vous '
                              'arriveriez en D avec 21 L, moins que la réserve ; en E avec 32 L, soit 7 L de plus. '
                              'Vous choisissez E, après avoir vérifié sa météo.\n'
                              '\n'
                              '**Conversion :** masse = volume × masse volumique. Pour ajouter 18 kg de carburant à '
                              '0,75 kg/L, il faut 18/0,75 = 24 L. Vérifiez ensuite la capacité des réservoirs, la '
                              'masse et le centrage.\n'
                              '\n'
                              'Refaites ce calcul pendant tout le vol, tant qu’il vous reste un choix. Deux annonces '
                              'dépendent de la réserve finale. MINIMUM FUEL : vous n’avez plus qu’un terrain '
                              'possible, et tout changement de clairance risque de vous faire atterrir avec moins que '
                              'la réserve finale ; ce n’est pas encore une urgence. MAYDAY MAYDAY MAYDAY FUEL : même '
                              'au terrain le plus proche où vous pouvez vous poser en sécurité, il vous restera moins '
                              'que cette réserve (SERA.11012, CAT.OP.MPA.185).\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La '
                              'matière 033 comporte 33 questions en 90 minutes dans le tableau EASA cité. Ce chapitre '
                              'ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. '
                              'Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'A headwind reduces groundspeed and increases the trip fuel. For 132 NM at 35 L/h, '
                                 'you need 1.2 h and 42 L at 110 kt, but 1.5 h and 52.5 L at 88 kt, i.e. 10.5 L more. '
                                 'You sometimes have to choose a closer aerodrome or stop to refuel. To convert a '
                                 'volume to a mass, use the density given: 100 L at 0.72 kg/L weighs 72 kg. It '
                                 'depends on the fuel and its temperature; one litre does not weigh one kilogram.\n'
                                 '\n'
                                 '### Choose an aerodrome\n'
                                 'For each aerodrome, check the route, the weather, the runway, the arrival fuel and '
                                 'the final reserve to keep. The nearest one is no use if its runway, its weather or '
                                 'your performance rules it out. Having two hours of endurance does not guarantee '
                                 'either that a usable aerodrome lies within two hours.\n'
                                 '\n'
                                 '**Worked case:** you have 61 L usable left and your final reserve is 25 L. '
                                 'Aerodrome D takes 40 L, aerodrome E 29 L, and both runways are suitable. You would '
                                 'arrive at D with 21 L, less than the reserve; at E with 32 L, i.e. 7 L more. You '
                                 'choose E, after checking its weather.\n'
                                 '\n'
                                 '**Conversion:** mass = volume × density. To add 18 kg of fuel at 0.75 kg/L, you '
                                 'need 18/0.75 = 24 L. Then check tank capacity, mass and CG.\n'
                                 '\n'
                                 'Redo this calculation throughout the flight, while you still have a choice. Two '
                                 'calls depend on the final reserve. MINIMUM FUEL: only one aerodrome is left to you, '
                                 'and any change of clearance may make you land with less than the final reserve; it '
                                 'is not yet an emergency. MAYDAY MAYDAY MAYDAY FUEL: even at the nearest aerodrome '
                                 'where a safe landing is possible, you will have less than this reserve (SERA.11012, '
                                 'CAT.OP.MPA.185).\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject '
                                 '033 has 33 questions in 90 minutes in the cited EASA table. This chapter covers '
                                 'only part of the subject and is not a full paper. EASA framework, including with '
                                 'English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_033_001_C01',
                    'concept_title': 'Relier distance, temps et consommation',
                    'level': 3,
                    'question': 'Vous parcourez 90 NM à 120 kt de vitesse sol, puis 40 NM à 80 kt. Combien de temps '
                                'dure le trajet ?',
                    'question_en': 'You fly 90 NM at a groundspeed of 120 kt, then 40 NM at 80 kt. How long does the '
                                   'trip take?',
                    'options': ['1 h 15 min', '1 h 18 min', '1 h 25 min', '1 h 05 min'],
                    'options_en': ['1 h 15 min', '1 h 18 min', '1 h 25 min', '1 h 05 min'],
                    'correct_answer': '1 h 15 min',
                    'explanation': '90/120 = 45 min et 40/80 = 30 min, soit 1 h 15 min. 1 h 18 min divise 130 NM par '
                                   'la moyenne simple de 100 kt, 1 h 25 min lit mal 1,25 h et 1 h 05 min garde 120 kt '
                                   'pour tout le trajet.',
                    'explanation_en': '90/120 = 45 min and 40/80 = 30 min, i.e. 1 h 15 min. 1 h 18 min divides 130 NM '
                                      'by the simple average of 100 kt, 1 h 25 min misreads 1.25 h and 1 h 05 min '
                                      'keeps 120 kt for the whole trip.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C01',
                    'concept_title': 'Relier distance, temps et consommation',
                    'level': 3,
                    'question': 'Vous parcourez 90 NM à 120 kt de vitesse sol avec un débit de 32 L/h, puis 40 NM à '
                                '80 kt avec un débit de 28 L/h. Combien de carburant consommez-vous ?',
                    'question_en': 'You fly 90 NM at a groundspeed of 120 kt with a fuel flow of 32 L/h, then 40 NM '
                                   'at 80 kt with a fuel flow of 28 L/h. How much fuel do you use?',
                    'options': ['40 L', '35 L', '37,5 L', '38 L'],
                    'options_en': ['40 L', '35 L', '37.5 L', '38 L'],
                    'correct_answer': '38 L',
                    'explanation': '45 min à 32 L/h font 24 L, 30 min à 28 L/h font 14 L : 38 L. 40 applique 32 L/h '
                                   'partout, 35 applique 28 L/h partout et 37,5 prend la moyenne des deux débits, '
                                   'alors que les durées sont différentes.',
                    'explanation_en': '45 min at 32 L/h is 24 L, 30 min at 28 L/h is 14 L: 38 L. 40 applies 32 L/h '
                                      'throughout, 35 applies 28 L/h throughout and 37.5 uses the average of the two '
                                      'flows although the durations differ.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C01',
                    'concept_title': 'Relier distance, temps et consommation',
                    'level': 3,
                    'question': 'Vous volez pendant 1 h 24 min avec un débit de 35 L/h. Combien de carburant '
                                'consommez-vous ?',
                    'question_en': 'You fly for 1 h 24 min with a fuel flow of 35 L/h. How much fuel do you use?',
                    'options': ['14 L', '59 L', '49 L', '43,4 L'],
                    'options_en': ['14 L', '59 L', '49 L', '43.4 L'],
                    'correct_answer': '49 L',
                    'explanation': '24/60 = 0,4 h ; 1,4 × 35 = 49 L. 43,4 traite 1 h 24 comme 1,24 h ; 14 omet '
                                   "l'heure entière. Additionner 35 et 24 pour obtenir 59 mélange un débit et une "
                                   'durée.',
                    'explanation_en': '24/60 = 0.4 h; 1.4 × 35 = 49 L. 43.4 treats 1 h 24 as 1.24 h; 14 omits the '
                                      'full hour. Adding 35 and 24 to get 59 mixes a flow and a duration.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C02',
                    'concept_title': 'Construire le plan carburant',
                    'level': 3,
                    'question': 'Votre plan prévoit 4 L de roulage, 8 L de montée, 38 L de croisière, 6 L pour la '
                                'descente et l’approche, 9 L de réserve de route et de dégagement, et 24 L de réserve '
                                'finale. Combien de carburant utilisable vous faut-il au départ ?',
                    'question_en': 'Your plan allows 4 L for taxi, 8 L for climb, 38 L for cruise, 6 L for descent '
                                   'and approach, 9 L for contingency and alternate, and a 24 L final reserve. How '
                                   'much usable fuel do you need at the start?',
                    'options': ['97 L', '89 L', '85 L', '65 L'],
                    'options_en': ['97 L', '89 L', '85 L', '65 L'],
                    'correct_answer': '89 L',
                    'explanation': '4 + 8 + 38 + 6 + 9 + 24 = 89 L. 85 oublie le roulage, 65 oublie la réserve finale '
                                   'et 97 compte la montée deux fois.',
                    'explanation_en': '4 + 8 + 38 + 6 + 9 + 24 = 89 L. 85 omits taxi, 65 omits the final reserve and '
                                      '97 counts the climb twice.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C02',
                    'concept_title': 'Construire le plan carburant',
                    'level': 3,
                    'question': 'Vos réservoirs contiennent 98 L, dont 4 L inutilisables. Votre plan demande 83 L '
                                'utilisables. Combien de litres avez-vous en plus du nécessaire ?',
                    'question_en': 'Your tanks contain 98 L, of which 4 L is unusable. Your plan requires 83 L of '
                                   'usable fuel. How many litres do you have above what is required?',
                    'options': ['11 L', '15 L', '7 L', '19 L'],
                    'options_en': ['11 L', '15 L', '7 L', '19 L'],
                    'correct_answer': '11 L',
                    'explanation': '98 − 4 = 94 L utilisables, donc 94 − 83 = 11 L de plus que nécessaire. 15 compte '
                                   'le carburant inutilisable, 7 le retire deux fois et 19 l’ajoute au lieu de le '
                                   'retirer.',
                    'explanation_en': '98 − 4 = 94 L usable, so 94 − 83 = 11 L more than required. 15 counts the '
                                      'unusable fuel, 7 removes it twice and 19 adds it instead of removing it.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C02',
                    'concept_title': 'Construire le plan carburant',
                    'level': 3,
                    'question': 'Votre devis indique 87 L de carburant utilisable, et le manuel 4 L de carburant '
                                'inutilisable. Votre plan demande 76 L utilisables. Quelle est votre marge ?',
                    'question_en': 'Your fuel sheet shows 87 L of usable fuel, and the manual gives 4 L of unusable '
                                   'fuel. Your plan requires 76 L of usable fuel. What is your margin?',
                    'options': ['7 L', '15 L', '4 L', '11 L'],
                    'options_en': ['7 L', '15 L', '4 L', '11 L'],
                    'correct_answer': '11 L',
                    'explanation': 'Le carburant « utilisable » ne comprend déjà plus les 4 L : 87 − 76 = 11 L. 7 les '
                                   'retire une seconde fois, 15 les ajoute et 4 est la quantité inutilisable '
                                   'elle-même.',
                    'explanation_en': 'The “usable” fuel already excludes the 4 L: 87 − 76 = 11 L. 7 removes them a '
                                      'second time, 15 adds them and 4 is the unusable quantity itself.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C03',
                    'concept_title': 'Mesurer les écarts',
                    'level': 3,
                    'question': 'Vous avez décollé avec 100 L utilisables et il en reste 64. Le plan prévoyait 30 L '
                                'consommés à ce point du vol. De combien de litres dépassez-vous la prévision ?',
                    'question_en': 'You took off with 100 L usable and 64 L remains. The plan was to have used 30 L '
                                   'by this point of the flight. By how many litres are you over the plan?',
                    'options': ['34 L', '20 L', '6 L', '36 L'],
                    'options_en': ['34 L', '20 L', '6 L', '36 L'],
                    'correct_answer': '6 L',
                    'explanation': 'Vous avez consommé 100 − 64 = 36 L, soit 36 − 30 = 6 L de trop. 36 est la '
                                   'consommation totale, 34 compare le carburant restant à la consommation prévue et '
                                   '20 est l’écart en pour cent, pas en litres. Vérifiez aussi le plein au départ et '
                                   'les jauges.',
                    'explanation_en': 'You have used 100 − 64 = 36 L, i.e. 36 − 30 = 6 L too much. 36 is the total '
                                      'used, 34 compares the fuel remaining with the planned burn and 20 is the '
                                      'difference as a percentage, not in litres. Also check the departure fuel and '
                                      'the gauges.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C03',
                    'concept_title': 'Mesurer les écarts',
                    'level': 3,
                    'question': 'À mi-parcours, vous deviez avoir consommé 25 L ; vous en avez consommé 30. De quel '
                                'pourcentage dépassez-vous la prévision ?',
                    'question_en': 'Halfway, you should have used 25 L; you have used 30 L. By what percentage are '
                                   'you over the plan?',
                    'options': ['120 %', '20 %', '16,7 %', '5 %'],
                    'options_en': ['120%', '20%', '16.7%', '5%'],
                    'correct_answer': '20 %',
                    'explanation': 'L’écart de 5 L se compare à la prévision : 5/25 = 20 %. 16,7 % le compare aux 30 '
                                   'L consommés, 120 % compare la consommation totale à la prévision et 5 % confond '
                                   'litres et pour cent.',
                    'explanation_en': 'The 5 L difference is compared with the plan: 5/25 = 20%. 16.7% compares it '
                                      'with the 30 L used, 120% compares the total used with the plan and 5% confuses '
                                      'litres with per cent.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C03',
                    'concept_title': 'Mesurer les écarts',
                    'level': 3,
                    'question': 'Il vous reste 64 L utilisables. Il faut encore 45 min de vol à 40 L/h, puis 5 L pour '
                                'l’approche. Votre réserve finale est de 24 L. Combien de litres aurez-vous à '
                                'l’arrivée en plus de cette réserve ?',
                    'question_en': 'You have 64 L of usable fuel left. You still need 45 min of flight at 40 L/h, '
                                   'then 5 L for the approach. Your final reserve is 24 L. How many litres above this '
                                   'reserve will you have on arrival?',
                    'options': ['5 L', '17 L', '10 L', '29 L'],
                    'options_en': ['5 L', '17 L', '10 L', '29 L'],
                    'correct_answer': '5 L',
                    'explanation': '45 min à 40 L/h font 30 L, plus 5 L d’approche : vous arriverez avec 64 − 35 = 29 '
                                   'L, soit 29 − 24 = 5 L de plus que la réserve. 29 est le carburant à l’arrivée, 10 '
                                   'oublie l’approche et 17 prend 45 min pour 0,45 h.',
                    'explanation_en': '45 min at 40 L/h is 30 L, plus 5 L for the approach: you will arrive with 64 − '
                                      '35 = 29 L, i.e. 29 − 24 = 5 L above the reserve. 29 is the arrival fuel, 10 '
                                      'omits the approach and 17 takes 45 min as 0.45 h.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C04',
                    'concept_title': 'Réviser une décision',
                    'level': 3,
                    'question': 'Vous devez parcourir 180 NM à 100 kt de vitesse sol, avec un débit de 40 L/h. '
                                'Combien de carburant consommerez-vous ?',
                    'question_en': 'You have to fly 180 NM at a groundspeed of 100 kt, with a fuel flow of 40 L/h. '
                                   'How much fuel will you use?',
                    'options': ['59 L', '22 L', '80 L', '72 L'],
                    'options_en': ['59 L', '22 L', '80 L', '72 L'],
                    'correct_answer': '72 L',
                    'explanation': '180/100 = 1,8 h, et 1,8 × 40 = 72 L. 80 arrondit la durée à 2 h, 59 écrit 1 h 48 '
                                   'min comme 1,48 h et 22 inverse la division (100/180).',
                    'explanation_en': '180/100 = 1.8 h, and 1.8 × 40 = 72 L. 80 rounds the time to 2 h, 59 writes 1 h '
                                      '48 min as 1.48 h and 22 inverts the division (100/180).',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C04',
                    'concept_title': 'Réviser une décision',
                    'level': 3,
                    'question': 'Vous aviez prévu 180 NM à 120 kt de vitesse sol et 40 L/h, avec 7 L de plus que '
                                'nécessaire. Le vent de face ramène votre vitesse sol à 100 kt. Que devient cette '
                                'marge ?',
                    'question_en': 'You had planned 180 NM at a groundspeed of 120 kt and 40 L/h, with 7 L more than '
                                   'required. A headwind brings your groundspeed down to 100 kt. What happens to this '
                                   'margin?',
                    'options': ['Déficit de 12 L', 'Excédent de 19 L', 'Déficit de 5 L', 'Excédent de 5 L'],
                    'options_en': ['12 L deficit', '19 L surplus', '5 L deficit', '5 L surplus'],
                    'correct_answer': 'Déficit de 5 L',
                    'explanation': 'À 120 kt, le trajet prend 1,5 h et 60 L ; à 100 kt, 1,8 h et 72 L, soit 12 L de '
                                   'plus. 7 − 12 = −5 : il manque 5 L. Un déficit de 12 L oublie la marge de départ, '
                                   'un excédent de 19 L ajoute la consommation au lieu de la retirer et un excédent '
                                   'de 5 L inverse le signe.',
                    'explanation_en': 'At 120 kt, the trip takes 1.5 h and 60 L; at 100 kt, 1.8 h and 72 L, i.e. 12 L '
                                      'more. 7 − 12 = −5: you are 5 L short. A 12 L deficit forgets the initial '
                                      'margin, a 19 L surplus adds the burn instead of removing it and a 5 L surplus '
                                      'reverses the sign.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C04',
                    'concept_title': 'Réviser une décision',
                    'level': 3,
                    'question': 'Vous devez ajouter 21,6 kg de carburant. Sa masse volumique est de 0,72 kg/L. '
                                'Combien de litres faut-il ajouter ?',
                    'question_en': 'You need to add 21.6 kg of fuel. Its density is 0.72 kg/L. How many litres must '
                                   'be added?',
                    'options': ['3 L', '30 L', '15,552 L', '21,6 L'],
                    'options_en': ['3 L', '30 L', '15.552 L', '21.6 L'],
                    'correct_answer': '30 L',
                    'explanation': 'Volume = masse ÷ masse volumique : 21,6/0,72 = 30 L. 15,552 multiplie au lieu de '
                                   'diviser, 21,6 prend un litre pour un kilogramme et 3 est une erreur de virgule. '
                                   'Vérifiez ensuite la capacité des réservoirs et le centrage.',
                    'explanation_en': 'Volume = mass ÷ density: 21.6/0.72 = 30 L. 15.552 multiplies instead of '
                                      'dividing, 21.6 takes one litre as one kilogram and 3 is a decimal-point error. '
                                      'Then check tank capacity and CG.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C03',
                    'concept_title': 'Mesurer les écarts',
                    'level': 3,
                    'question': 'Il vous reste 58 L utilisables et vous devez vous poser avec au moins 24 L, votre '
                                'réserve finale. À 42 L/h, plus 4 L pour l’approche, A est à 40 min, B à 30 min et C '
                                'à 50 min. La piste de B ne convient pas à votre avion ; A et C conviennent. Où '
                                'allez-vous, et avec combien de carburant à l’arrivée ?',
                    'question_en': 'You have 58 L of usable fuel left and must land with at least 24 L, your final '
                                   'reserve. At 42 L/h, plus 4 L for the approach, A is 40 min away, B 30 min and C '
                                   '50 min. B’s runway is not suitable for your aircraft; A and C are suitable. Where '
                                   'do you go, and with how much fuel on arrival?',
                    'options': ['Terrain A, 26 L à l’arrivée', 'Terrain B, 33 L à l’arrivée', 'Terrain C, 19 L à l’arrivée', 'Terrain A, 30 L à l’arrivée'],
                    'options_en': ['Aerodrome A, 26 L on arrival', 'Aerodrome B, 33 L on arrival', 'Aerodrome C, 19 L on arrival', 'Aerodrome A, 30 L on '
                                                                                            'arrival'],
                    'correct_answer': 'Terrain A, 26 L à l’arrivée',
                    'explanation': 'A demande 28 L de vol et 4 L d’approche : vous arrivez avec 26 L, plus que les 24 '
                                   'L à garder. B laisserait 33 L, mais sa piste ne convient pas. C laisserait 19 L, '
                                   'moins que la réserve finale. 30 L pour A oublie l’approche.',
                    'explanation_en': 'A takes 28 L of flight and 4 L of approach: you arrive with 26 L, more than '
                                      'the 24 L to keep. B would leave 33 L, but its runway is not suitable. C would '
                                      'leave 19 L, less than the final reserve. 30 L for A omits the approach.',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/cpl-033-001-options.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'CPL_033_001_C02',
                    'concept_title': 'Construire le plan carburant',
                    'level': 3,
                    'question': 'Le manuel donne 7 L pour la montée. Votre logiciel annonce 45 L pour le trajet, '
                                'montée comprise. Il faut aussi 3 L de roulage et 22 L de réserve finale. Combien de '
                                'carburant utilisable vous faut-il au départ ?',
                    'question_en': 'The manual gives 7 L for the climb. Your software shows 45 L for the trip, climb '
                                   'included. You also need 3 L for taxi and a 22 L final reserve. How much usable '
                                   'fuel do you need at the start?',
                    'options': ['77 L',
                                '63 L',
                                '48 L',
                                '70 L'],
                    'options_en': ['77 L',
                                   '63 L',
                                   '48 L',
                                   '70 L'],
                    'correct_answer': '70 L',
                    'explanation': 'La montée est déjà dans les 45 L : 45 + 3 + 22 = 70 L. 77 la compte deux fois, 63 '
                                   'la retire et 48 oublie la réserve finale. Avant d’additionner, vérifiez toujours '
                                   'ce que chaque chiffre comprend.',
                    'explanation_en': 'The climb is already in the 45 L: 45 + 3 + 22 = 70 L. 77 counts it twice, 63 '
                                      'removes it and 48 omits the final reserve. Before adding, always check what '
                                      'each figure includes.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'},
                   {'concept_id': 'CPL_033_001_C01',
                    'concept_title': 'Relier distance, temps et consommation',
                    'level': 3,
                    'question': 'Votre TAS est de 125 kt, avec un vent de face constant de 25 kt, exactement dans '
                                'l’axe. Combien de temps vous faut-il pour parcourir 150 NM ?',
                    'question_en': 'Your TAS is 125 kt, with a constant 25 kt headwind directly on the nose. How long '
                                   'do you need to fly 150 NM?',
                    'options': ['1 h', '1 h 50 min', '1 h 30 min', '1 h 12 min'],
                    'options_en': ['1 h', '1 h 50 min', '1 h 30 min', '1 h 12 min'],
                    'correct_answer': '1 h 30 min',
                    'explanation': 'Vitesse sol : 125 − 25 = 100 kt. 150/100 = 1,5 h, soit 1 h 30 min. 1 h 12 min '
                                   'utilise la TAS, 1 h prend le vent dans le mauvais sens et 1 h 50 min lit mal 1,5 '
                                   'h.',
                    'explanation_en': 'Groundspeed: 125 − 25 = 100 kt. 150/100 = 1.5 h, i.e. 1 h 30 min. 1 h 12 min '
                                      'uses TAS, 1 h takes the wind the wrong way and 1 h 50 min misreads 1.5 h.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                    'explanation_illustration': '/illustrations/cpl-fuel-method.svg'}]}
    save(data)
