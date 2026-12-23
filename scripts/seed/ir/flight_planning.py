"""IR 033: bilingual reasoning and independent planning cases."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'IR_033_001',
                  'program': 'IR',
                  'subject': 'flight_planning',
                  'chapter_title': 'Préparer et actualiser un bilan IFR',
                  'chapter_title_en': 'Prepare and update an IFR flight log',
                  'reference_checked_on': '2026-09-26',
                  'learning_objective': 'L’élève sait refaire un bilan carburant IFR à un instant donné, prévoir '
                                        'le carburant à l’arrivée avec des données nouvelles et choisir un '
                                        'terrain sans oublier une réserve ni une incertitude.',
                  'learning_objective_en': 'The learner can redo an IFR fuel balance at a given instant, '
                                           'forecast arrival fuel using new data and choose an aerodrome without '
                                           'overlooking a reserve or an uncertainty.',
                  'estimated_duration_minutes': 55,
                  'difficulty': 'advanced',
                  'prerequisites': ['Conversions minutes/heures ; vitesses air et sol / Minutes-hours '
                                    'conversion; airspeed and groundspeed',
                                    'Carburant total et utilisable ; lecture de tableaux / Total and usable '
                                    'fuel; reading tables'],
                  'exam_subject': '033',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033',
                  'official_subject_format': {'questions': 27,
                                              'minutes': 75,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'EASA — NCO.OP.125(b), AMC3 : protection de la réserve finale (révision '
                                        'mars 2026)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'IR(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['IR', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/ir-033-001.svg',
                                   'title': 'Cinq postes, puis la marge',
                                   'title_en': 'Five items, then the margin',
                                   'subtitle': 'Chaque litre utilisable n’est compté qu’une fois ; la réserve '
                                               'finale reste à bord.',
                                   'subtitle_en': 'Every usable litre is counted once only; the final reserve '
                                                  'stays on board.',
                                   'alt': 'Profil d’un vol IFR et barre de carburant aux mêmes couleurs : '
                                          'roulage, trajet, aléa, dégagement, réserve finale de 45 minutes, puis '
                                          'marge.',
                                   'alt_en': 'Profile of an IFR flight and fuel bar in matching colours: taxi, '
                                             'trip, contingency, alternate, 45-minute final reserve, then '
                                             'margin.'}},
     'concepts': [{'concept_id': 'IR_033_001_C01',
                   'title': 'Construire le journal de navigation',
                   'title_en': 'Build the navigation log',
                   'content': '### Choisir la bonne référence avant de calculer\n'
                              'Un journal IFR rassemble route utilisable, distances, niveaux, vent, vitesses '
                              'sol, durées et carburant. Au stade de la préparation, une route prévue ne '
                              'constitue pas encore une clairance. En vol, distinguer ce qui est prévu, autorisé '
                              "et réellement effectué. Noter l'instant auquel se rapportent distance et "
                              'carburant restant ; additionner une phase déjà effectuée à un trajet restant la '
                              'compterait deux fois.\n'
                              '\n'
                              'La vitesse sol relie déplacement sur la carte et durée : temps en heures = '
                              'distance en NM / vitesse sol (GS) en kt. La vitesse propre (TAS) décrit le '
                              "déplacement dans l'air ; le vent transforme ce mouvement en déplacement au sol. "
                              'Pour un vent axial, soustraire le vent de face ; avec vent de travers, utiliser '
                              'le triangle des vitesses. Une GS observée vaut distance réellement parcourue / '
                              'durée ; elle ne démontre pas que le vent restera identique sur le segment '
                              'suivant.\n'
                              '\n'
                              '### Exemple guidé : un segment\n'
                              'Segment de 91,2 NM à 144 kt de vitesse sol constante, avec un débit constant de '
                              '39 L/h. Durée = 91,2/144 h = 0,6333… h, soit 38 min. Consommation = (91,2/144) × '
                              '39 = 24,7 L. Vérification indépendante : 24,7/39 × 144 redonne 91,2 NM. La '
                              'distance est au sol et le débit correspond au régime donné. Ne pas écrire les '
                              "minutes comme des centièmes d'heure.\n"
                              '\n'
                              'Pour plusieurs segments, calculer chaque durée et chaque consommation avant '
                              "addition. Une moyenne simple des vitesses n'est généralement pas la vitesse "
                              "moyenne du trajet. Pour une heure limite, calculer d'abord la durée disponible, "
                              "puis comparer au temps requis ; conserver la précision avant l'arrondi demandé.",
                   'content_en': '### Choose the reference before calculating\n'
                                 'An IFR log combines usable route, distances, levels, wind, groundspeeds, times '
                                 'and fuel. During planning, a proposed route is not yet a clearance. In flight, '
                                 'distinguish planned, cleared and actually flown. Record the instant to which '
                                 'distance and remaining fuel refer; adding a completed phase to the remaining '
                                 'journey counts it twice.\n'
                                 '\n'
                                 'Groundspeed links map displacement and time: hours = distance in NM / '
                                 'groundspeed (GS) in kt. True airspeed (TAS) describes motion through the air; '
                                 'wind transforms this into motion over the ground. For axial wind, subtract '
                                 'headwind; for crosswind, use the velocity triangle. Observed GS is actual '
                                 'distance covered / elapsed time; it does not prove wind will remain unchanged '
                                 'on the next segment.\n'
                                 '\n'
                                 '### Worked example: one segment\n'
                                 'A 91.2 NM segment at a constant groundspeed of 144 kt and a constant flow of '
                                 '39 L/h. Time = 91.2/144 h = 0.6333… h, or 38 min. Burn = (91.2/144) × 39 = '
                                 '24.7 L. Independent check: 24.7/39 × 144 gives 91.2 NM again. Distance is over '
                                 'the ground and flow corresponds to the stated power setting. Do not write '
                                 'minutes as hundredths of an hour.\n'
                                 '\n'
                                 'For several segments, calculate each time and burn before summing. A simple '
                                 "average of speeds is generally not the journey's average speed. For a time "
                                 'limit, first calculate available time, then compare with required time; retain '
                                 'precision until the requested rounding.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['IR']},
                  {'concept_id': 'IR_033_001_C02',
                   'title': 'Séparer les allocations de carburant',
                   'title_en': 'Separate fuel allocations',
                   'content': '### Ce qui est à bord, ce qui est déjà promis\n'
                              "Le carburant total comprend l'inutilisable. Le carburant utilisable l'exclut déjà "
                              ": ne pas retrancher l'inutilisable une seconde fois. Chaque poste du plan "
                              '(trajet, dégagement, réserve…) est une part de ce carburant, pas un réservoir de '
                              "plus. La marge sur un plan n'est pas le carburant prévu à l'arrivée.\n"
                              '\n'
                              'Établir une ligne par phase et vérifier ce que chacune comprend : roulage, '
                              'montée, croisière, descente, approche, autres postes et réserve à conserver. Un '
                              'total trajet peut déjà contenir montée et descente. Ajouter de nouveau leurs '
                              'fiches crée un double comptage ; ajouter une marge volontaire distincte doit être '
                              'annoncé comme tel. Les besoins réels dépendent du type d’exploitation, de l’avion '
                              'et des conditions.\n'
                              '\n'
                              '### Les cinq postes du plan carburant\n'
                              'Un plan carburant comporte cinq lignes principales :\n'
                              '- **Roulage :** consommation avant décollage, selon les inclusions données.\n'
                              '- **Trajet :** consommation du décollage à l’atterrissage à destination ; montée, '
                              'croisière, descente et approche sont comprises seulement comme le précise la '
                              'fiche. Une approche indiquée séparément doit être ajoutée une seule fois.\n'
                              '- **Aléa :** carburant pour les écarts de consommation envisagés dans le plan ; '
                              'il ne remplace pas la réserve finale.\n'
                              '- **Dégagement :** besoin de rejoindre le dégagement depuis la destination, en '
                              'tenant compte de l’approche interrompue puis du trajet, de l’approche et de '
                              'l’atterrissage selon le scénario fourni.\n'
                              '- **Réserve finale :** carburant qui doit encore être à bord à l’atterrissage, à '
                              'destination ou au dégagement. En Part-NCO (règles européennes des vols non '
                              'commerciaux en avion simple), pour un avion en IFR, elle couvre au moins 45 '
                              'minutes de vol à la vitesse d’attente, à 1 500 ft au-dessus du terrain (moyen de '
                              'conformité AMC1 NCO.OP.125(b)). On ne prévoit jamais de l’entamer.\n'
                              'D’autres postes peuvent s’ajouter selon l’exploitation. En Part-NCO, la réserve '
                              'finale ne sert jamais de carburant pour les aléas ; quand elle ne peut plus être '
                              'conservée, c’est une urgence carburant (AMC3 NCO.OP.125(b)).\n'
                              '\n'
                              '### Options légitimes et protection de la réserve\n'
                              'Recalculer depuis la position actuelle, choisir un autre terrain approprié ou '
                              'obtenir une route plus courte peut être légitime après vérification des '
                              'contraintes. On ne poursuit pas un vol qui prévoit d’entamer la réserve finale. '
                              'Le carburant de dégagement ne devient pas libre parce qu’on en a besoin : il faut '
                              'refaire le plan, avec un autre terrain ou une autre route.\n'
                              '\n'
                              '### Le même bilan, avant le départ et en vol\n'
                              'En préparation : marge = utilisable au départ − somme des postes du plan. En vol '
                              ": arrivée prévue = utilisable restant − consommations futures jusqu'à cette "
                              'arrivée. Comparez ensuite ce carburant à la réserve qui doit rester à bord. '
                              'Écrire ce qui est déjà compté évite de retirer une réserve deux fois, ou de la '
                              'dépenser en attente sans s’en rendre compte.\n'
                              '\n'
                              'Pour trouver le temps d’attente maximal : retirez du restant le trajet à venir et '
                              'la réserve à conserver, puis divisez le solde par le débit d’attente. Un solde '
                              "négatif n'autorise aucune attente ; un solde positif ne garantit ni autorisation "
                              'ATC ni terrain approprié.',
                   'content_en': '### What is on board, what is already committed\n'
                                 'Total fuel includes unusable fuel. Usable fuel already excludes it: do not '
                                 'subtract unusable fuel again. Each item of the plan (trip, alternate, '
                                 'reserve…) is a share of that fuel, not an extra tank. Surplus over a plan is '
                                 'not predicted arrival fuel.\n'
                                 '\n'
                                 'Use one line per phase and check what each one includes: taxi, climb, cruise, '
                                 'descent, approach, other items and the reserve to be kept. A trip total may '
                                 'already include climb and descent. Adding their separate worksheets again '
                                 'double counts them; any deliberately added margin must be identified '
                                 'separately. Actual requirements depend on the type of operation, the aircraft '
                                 'and the conditions.\n'
                                 '\n'
                                 '### The five items of the fuel plan\n'
                                 'A fuel plan has five main lines:\n'
                                 '- **Taxi:** consumption before take-off, with the stated inclusions.\n'
                                 '- **Trip:** consumption from take-off to landing at destination; climb, '
                                 'cruise, descent and approach are included as specified by the worksheet. Add a '
                                 'separately stated approach only once.\n'
                                 '- **Contingency:** fuel for the consumption deviations considered in the plan; '
                                 'it does not replace the final reserve.\n'
                                 '- **Alternate:** the requirement to reach the alternate from destination, '
                                 'accounting for a missed approach followed by the route, approach and landing '
                                 'as specified in the scenario.\n'
                                 '- **Final reserve:** fuel that must still be on board at landing, at the '
                                 'destination or the alternate. Under Part-NCO (European rules for '
                                 'non-commercial flights in simple aircraft), for an aeroplane under IFR, it '
                                 'covers at least 45 minutes at holding speed, 1,500 ft above the aerodrome '
                                 '(acceptable means of compliance AMC1 NCO.OP.125(b)). Never plan to use it.\n'
                                 'Other items may be added depending on the operation. Under Part-NCO, the final '
                                 'reserve is never used as contingency fuel; when it can no longer be kept, this '
                                 'is a fuel emergency (AMC3 NCO.OP.125(b)).\n'
                                 '\n'
                                 '### Legitimate options and reserve protection\n'
                                 'Recalculating from current position, selecting another suitable aerodrome or '
                                 'obtaining a shorter route may be legitimate after checking constraints. Do not '
                                 'continue a flight that predicts using the final reserve. Alternate fuel does '
                                 'not become free because you need it: make a new plan, with another aerodrome '
                                 'or another route.\n'
                                 '\n'
                                 '### The same balance, before departure and in flight\n'
                                 'Before departure: margin = usable departure fuel minus the sum of the plan '
                                 'items. In flight: predicted arrival = usable remaining minus future '
                                 'consumption to that arrival. Then compare that fuel with the reserve that must '
                                 'remain on board. Writing down what is already counted avoids subtracting a '
                                 'reserve twice, or spending it in the hold without noticing.\n'
                                 '\n'
                                 'To find the maximum holding time: subtract the trip still to fly and the '
                                 'reserve to be kept from the fuel remaining, then divide the balance by the '
                                 'holding flow. A negative surplus permits no hold; a positive one guarantees '
                                 'neither ATC clearance nor aerodrome suitability.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['IR']},
                  {'concept_id': 'IR_033_001_C03',
                   'title': 'Réviser les estimées en vol',
                   'title_en': 'Revise estimates in flight',
                   'content': '### Actualiser sans retirer deux fois le passé\n'
                              'Comparer prévu et constaté au même point. Consommé déduit = utilisable au départ '
                              '− utilisable restant constaté. Surconsommation = consommé déduit − consommé prévu '
                              "; son pourcentage, lorsqu'il est demandé par rapport au prévu, utilise le prévu "
                              'au dénominateur. Une différence arithmétique ne diagnostique pas une fuite : '
                              "vérifier les données et traiter toute anomalie selon les procédures de l'avion.\n"
                              '\n'
                              'Si le carburant restant est déjà constaté, une surconsommation passée est déjà '
                              "reflétée dans ce nombre. Prévoir l'arrivée en retranchant les besoins futurs, pas "
                              "en retirant encore l'écart passé. En revanche, cet écart peut conduire à réviser "
                              "un débit futur si les conditions qui l'expliquent vont persister. Une moyenne "
                              'passée ne prouve pas ce débit futur après changement de puissance ou de niveau.\n'
                              '\n'
                              "### Conserver l'incertitude\n"
                              'Si la donnée utilisable est un intervalle, propager ses deux bornes dans le '
                              'calcul. Pour être certain de garder la réserve, prenez la borne défavorable ; la '
                              'moyenne de deux indications n’est pas forcément plus exacte. Si le débit ou la '
                              'durée sont eux aussi incertains, encadrez de même le carburant encore '
                              'nécessaire.\n'
                              '\n'
                              "L'actualisation porte aussi sur l'heure : une nouvelle GS change la durée, le "
                              "carburant et éventuellement la disponibilité à l'arrivée. Ne pas valider ces "
                              'trois aspects à des instants différents.',
                   'content_en': '### Update without subtracting the past twice\n'
                                 'Compare plan and observation at the same point. Inferred burn = usable '
                                 'departure fuel minus observed usable remaining. Excess burn = inferred burn '
                                 'minus planned burn; a percentage relative to plan uses planned burn as '
                                 'denominator. An arithmetic difference does not diagnose a leak: check inputs '
                                 'and treat anomalies under aircraft procedures.\n'
                                 '\n'
                                 'When remaining fuel has already been observed, past excess burn is already '
                                 'reflected in that number. Predict arrival by subtracting future requirements, '
                                 'without subtracting the past discrepancy again. However, that discrepancy may '
                                 'justify revising future flow if its cause will persist. A historical average '
                                 'does not establish future flow after a power or level change.\n'
                                 '\n'
                                 '### Retain uncertainty\n'
                                 'If usable fuel is given as an interval, propagate both bounds. To be certain '
                                 'of keeping the reserve, use the unfavourable bound; averaging two indications '
                                 'is not necessarily more accurate. If flow or time is also uncertain, bound the '
                                 'fuel still needed in the same way.\n'
                                 '\n'
                                 'Update time as well: new GS changes duration, fuel and possibly availability '
                                 'on arrival. Do not validate these three aspects at different reference '
                                 'instants.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['IR']},
                  {'concept_id': 'IR_033_001_C04',
                   'title': 'Vérifier la faisabilité du projet',
                   'title_en': 'Check plan feasibility',
                   'content': '### Décider sur plusieurs contraintes\n'
                              'Écrire une ligne par terrain possible : route autorisée et utilisable, durée, '
                              'consommation, carburant à l’arrivée, réserve, météo, procédure, équipement, piste '
                              'et performances. Éliminer une incompatibilité explicite avant de classer les '
                              'durées. Un raccourci affiché par le navigateur peut être calculable sans être '
                              'autorisé. Une arrivée riche en carburant ne rend pas une piste disponible. Pour '
                              'la piste, comparez la longueur disponible à la distance d’atterrissage, avec la '
                              'masse et le vent prévus à l’arrivée.\n'
                              '\n'
                              "Une fermeture annoncée impose de comparer une heure d'arrivée avec la limite "
                              "donnée, en précisant si celle-ci est incluse. Si un besoin d'approche est une "
                              'quantité séparée, préciser également si son temps est inclus dans la durée : '
                              'quantité et temps sont deux informations distinctes.\n'
                              '\n'
                              "Une inconnue doit rester une inconnue. Si l'aptitude du terrain n'est pas "
                              'établie, rechercher météo, disponibilité et performances pertinentes au lieu de '
                              "déduire l'aptitude de la proximité. Avoir assez de carburant ne suffit pas pour "
                              'retenir un terrain.\n'
                              '\n'
                              '**Messages carburant (NCO.OP.185, SERA.11012).** Annoncez « MINIMUM FUEL » quand '
                              'vous n’avez plus qu’un seul terrain possible et que tout changement de clairance '
                              'ou retard risque de vous faire poser avec moins que la réserve finale : ce n’est '
                              'pas encore une urgence et cela ne donne pas de priorité. Annoncez « MAYDAY MAYDAY '
                              'MAYDAY FUEL » quand le carburant prévu à l’atterrissage sur le terrain sûr le '
                              'plus proche est inférieur à la réserve finale.\n'
                              '\n'
                              '**À savoir refaire sans le cours :** dire à quel instant et pour quelles phases '
                              'le calcul est fait, refaire la prévision, repérer un double comptage et dire '
                              'quelle donnée manque pour décider.',
                   'content_en': '### Decide against several constraints\n'
                                 'Write one line per possible aerodrome: cleared and usable route, time, fuel '
                                 'burn, fuel on arrival, reserve, weather, procedure, equipment, runway and '
                                 'performance. Reject an explicit incompatibility before ranking times. A '
                                 'shortcut displayed by the navigator may be calculable without being cleared. '
                                 'Arriving with ample fuel does not make a runway available. For the runway, '
                                 'compare the length available with the landing distance, using the mass and '
                                 'wind expected on arrival.\n'
                                 '\n'
                                 'A stated closure requires comparing arrival time with the given limit, '
                                 'specifying whether that limit is inclusive. If approach fuel is a separate '
                                 'quantity, also establish whether approach time is included in the duration: '
                                 'fuel and time are separate inputs.\n'
                                 '\n'
                                 'An unknown must remain unknown. If aerodrome suitability is not established, '
                                 'obtain relevant weather, availability and performance information instead of '
                                 'inferring suitability from proximity. Having enough fuel is not enough to '
                                 'select an aerodrome.\n'
                                 '\n'
                                 '**Fuel messages (NCO.OP.185, SERA.11012).** Declare “MINIMUM FUEL” when you '
                                 'are committed to one aerodrome and any change of clearance or delay may make '
                                 'you land with less than the final reserve: this is not yet an emergency and '
                                 'gives no priority. Declare “MAYDAY MAYDAY MAYDAY FUEL” when the fuel expected '
                                 'at landing at the nearest safe aerodrome is less than the final reserve.\n'
                                 '\n'
                                 '**Be able to do without the lesson:** say at what instant and for which phases '
                                 'the calculation is made, redo the forecast, spot a double count and say which '
                                 'information is missing to decide.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_033_001_C01',
                    'concept_title': 'Construire le journal de navigation',
                    'level': 3,
                    'question': 'À un point de contrôle, votre journal de navigation indique le carburant « '
                                'restant utilisable ». Que comprend ce chiffre ?',
                    'question_en': 'At a checkpoint, your navigation log shows the “usable fuel remaining”. What '
                                   'does this figure include?',
                    'options': ['Le carburant consommable, réserve finale comprise',
                                'Le carburant consommable, réserve finale déduite',
                                'Tout le carburant à bord, réserve finale comprise',
                                'Tout le carburant à bord, réserve finale déduite'],
                    'options_en': ['The fuel that can be burned, final reserve included',
                                   'The fuel that can be burned, final reserve deducted',
                                   'All the fuel on board, final reserve included',
                                   'All the fuel on board, final reserve deducted'],
                    'correct_answer': 'Le carburant consommable, réserve finale comprise',
                    'explanation': '« Utilisable » veut dire que le moteur peut le consommer : l’inutilisable, '
                                   'compris dans « tout le carburant à bord », est donc déjà exclu. Les réserves '
                                   '(dégagement, réserve finale), elles, sont encore dedans : ce sont des parts '
                                   'de ce carburant, pas des réservoirs à part. Déduire la réserve finale donne '
                                   'une autre grandeur, celle dont on dispose avant de l’entamer.',
                    'explanation_en': '“Usable” means the engine can burn it: unusable fuel, which is part of '
                                      '“all the fuel on board”, is therefore already excluded. The reserves '
                                      '(alternate, final reserve), however, are still included: they are shares '
                                      'of this fuel, not separate tanks. Deducting the final reserve gives '
                                      'another quantity, the fuel available before starting to use it.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C01',
                    'concept_title': 'Construire le journal de navigation',
                    'level': 3,
                    'question': 'À 16:47 UTC, vous êtes à 63 NM du point X et votre vitesse sol est de 108 kt, '
                                'constante. À quelle heure passez-vous X ?',
                    'question_en': 'At 16:47 UTC you are 63 NM from point X and your groundspeed is a constant '
                                   '108 kt. At what time do you pass X?',
                    'options': ['18:30 UTC', '17:50 UTC', '17:22 UTC', '17:45 UTC'],
                    'options_en': ['18:30 UTC', '17:50 UTC', '17:22 UTC', '17:45 UTC'],
                    'correct_answer': '17:22 UTC',
                    'explanation': '63/108 × 60 = 35 min ; 16:47 + 35 = 17:22. 17:45 prend 0,58 h pour 58 min ; '
                                   '18:30 inverse le rapport distance/vitesse, obtenant environ 103 min ; 17:50 '
                                   'traite les 63 NM comme 63 min. Cette heure dépend de la GS constante '
                                   'supposée.',
                    'explanation_en': '63/108 × 60 = 35 min; 16:47 + 35 = 17:22. 17:45 treats 0.58 h as 58 min; '
                                      '18:30 reverses distance/speed, yielding about 103 min; 17:50 treats 63 NM '
                                      'as 63 min. This time depends on the assumed constant GS.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C01',
                    'concept_title': 'Construire le journal de navigation',
                    'level': 3,
                    'question': 'Votre route compte deux segments : 66 NM à 132 kt de vitesse sol et 32 L/h, '
                                'puis 77 NM à 154 kt et 28 L/h. Quels sont le temps total et la consommation sur '
                                'ces deux segments ?',
                    'question_en': 'Your route has two segments: 66 NM at a groundspeed of 132 kt and 32 L/h, '
                                   'then 77 NM at 154 kt and 28 L/h. What are the total time and the fuel burned '
                                   'over these two segments?',
                    'options': ['60 min / 32 L', '30 min / 30 L', '30 min / 32 L', '60 min / 30 L'],
                    'options_en': ['60 min / 32 L', '30 min / 30 L', '30 min / 32 L', '60 min / 30 L'],
                    'correct_answer': '60 min / 30 L',
                    'explanation': 'Chaque segment prend une demi-heure : 66/132 h, puis 77/154 h, soit 60 min '
                                   'en tout. Consommation : 0,5 × 32 = 16 L, puis 0,5 × 28 = 14 L, soit 30 L. 32 '
                                   'L applique le premier débit à l’heure entière ; 30 min ne compte qu’un des '
                                   'deux segments. Le roulage et les réserves ne sont pas compris dans ce total.',
                    'explanation_en': 'Each segment takes half an hour: 66/132 h, then 77/154 h, giving 60 min '
                                      'in all. Burn: 0.5 × 32 = 16 L, then 0.5 × 28 = 14 L, giving 30 L. 32 L '
                                      'applies the first flow to the whole hour; 30 min counts only one of the '
                                      'two segments. Taxi and reserves are not included in this total.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C01',
                    'concept_title': 'Construire le journal de navigation',
                    'level': 3,
                    'question': 'Vous avez parcouru 64 NM en 24 min, avec une TAS de 176 kt. Le vent soufflait '
                                'dans l’axe de la route. Quel était ce vent ?',
                    'question_en': 'You have covered 64 NM in 24 min at a TAS of 176 kt. The wind was blowing '
                                   'along the track. What was this wind?',
                    'options': ['91 kt de l’arrière', '16 kt de face', '16 kt de l’arrière', '91 kt de face'],
                    'options_en': ['91 kt tailwind', '16 kt headwind', '16 kt tailwind', '91 kt headwind'],
                    'correct_answer': '16 kt de face',
                    'explanation': 'Vitesse sol : 64 × 60/24 = 160 kt. Elle est inférieure à la TAS de 176 kt : '
                                   'le vent est de face, 176 − 160 = 16 kt. Un vent arrière donnerait une '
                                   'vitesse sol supérieure à la TAS. 91 kt vient de 24 min lues comme 0,24 h : '
                                   '64/0,24 ≈ 267 kt, soit 267 − 176 = 91. Rien ne dit que ce vent restera le '
                                   'même ensuite.',
                    'explanation_en': 'Groundspeed: 64 × 60/24 = 160 kt. It is lower than the TAS of 176 kt: the '
                                      'wind is a headwind, 176 − 160 = 16 kt. A tailwind would give a '
                                      'groundspeed higher than the TAS. 91 kt comes from reading 24 min as 0.24 '
                                      'h: 64/0.24 ≈ 267 kt, i.e. 267 − 176 = 91. Nothing says this wind will '
                                      'stay the same afterwards.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C02',
                    'concept_title': 'Séparer les allocations de carburant',
                    'level': 3,
                    'question': 'Avant le départ, vous avez 158 L à bord, dont 7 L inutilisables. Le vol demande '
                                '137 L, toutes réserves comprises. Quelle marge vous reste-t-il ?',
                    'question_en': 'Before departure you have 158 L on board, of which 7 L is unusable. The '
                                   'flight requires 137 L, all reserves included. What margin do you have left?',
                    'options': ['21 L', '7 L', '28 L', '14 L'],
                    'options_en': ['21 L', '7 L', '28 L', '14 L'],
                    'correct_answer': '14 L',
                    'explanation': 'Utilisable = 158 − 7 = 151 L ; marge = 151 − 137 = 14 L. 21 L inclut '
                                   'l’inutilisable ; 7 L le retire deux fois ; 28 L l’ajoute au total. Contrôle '
                                   ': 137 + 14 + 7 = 158 L.',
                    'explanation_en': 'Usable = 158 − 7 = 151 L; surplus = 151 − 137 = 14 L. 21 L includes '
                                      'unusable fuel; 7 L subtracts it twice; 28 L adds it to total. Check: 137 '
                                      '+ 14 + 7 = 158 L.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C02',
                    'concept_title': 'Séparer les allocations de carburant',
                    'level': 3,
                    'question': 'Journal de navigation en annexe : les deux segments couvrent tout le trajet, du '
                                'décollage à l’atterrissage, approche comprise ; les quatre autres postes s’y '
                                'ajoutent. Avant le roulage, vous avez 118 L utilisables. Quels sont le besoin '
                                'total du vol et la marge ?',
                    'question_en': 'Navigation log in the appendix: the two segments cover the whole trip, from '
                                   'take-off to landing, approach included; the other four items are added to '
                                   'it. Before taxi you have 118 L usable. What are the total fuel required for '
                                   'the flight and the margin?',
                    'options': ['111 L / 7 L', '107 L / 11 L', '80 L / 38 L', '88 L / 30 L'],
                    'options_en': ['111 L / 7 L', '107 L / 11 L', '80 L / 38 L', '88 L / 30 L'],
                    'correct_answer': '111 L / 7 L',
                    'explanation': 'Premier segment : 58/116 = 0,5 h ; 0,5 × 34 = 17 L. Second : 81/108 = 0,75 h '
                                   '; 0,75 × 36 = 27 L. Trajet = 44 L ; besoin = 4 + 44 + 9 + 23 + 31 = 111 L ; '
                                   'marge = 118 − 111 = 7 L. 107/11 omet le roulage ; 80/38 omet la réserve '
                                   'finale ; 88/30 omet le dégagement. Contrôle : 7 + 31 + 23 + 9 + 44 + 4 = '
                                   '118.',
                    'explanation_en': 'First segment: 58/116 = 0.5 h; 0.5 × 34 = 17 L. Second: 81/108 = 0.75 h; '
                                      '0.75 × 36 = 27 L. Trip = 44 L; requirement = 4 + 44 + 9 + 23 + 31 = 111 '
                                      'L; surplus = 118 − 111 = 7 L. 107/11 omits taxi; 80/38 omits final '
                                      'reserve; 88/30 omits alternate. Check: 7 + 31 + 23 + 9 + 44 + 4 = 118.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C02',
                    'concept_title': 'Séparer les allocations de carburant',
                    'level': 3,
                    'question': 'Vous connaissez quatre quantités : le carburant restant, la consommation du '
                                'trajet restant, le carburant prévu à l’arrivée et la réserve finale. Quel '
                                'calcul donne votre marge à l’arrivée ?',
                    'question_en': 'You know four quantities: the fuel remaining, the burn for the remaining '
                                   'trip, the fuel expected on arrival and the final reserve. Which calculation '
                                   'gives your margin on arrival?',
                    'options': ['Carburant restant − réserve finale',
                                'Carburant prévu à l’arrivée − réserve finale',
                                'Carburant prévu à l’arrivée − consommation du trajet restant',
                                'Carburant restant − consommation du trajet restant'],
                    'options_en': ['Fuel remaining − final reserve',
                                   'Fuel expected on arrival − final reserve',
                                   'Fuel expected on arrival − burn for the remaining trip',
                                   'Fuel remaining − burn for the remaining trip'],
                    'correct_answer': 'Carburant prévu à l’arrivée − réserve finale',
                    'explanation': 'On compare deux quantités au même instant : le carburant qui restera à '
                                   'l’arrivée et la réserve à y conserver. Retirer la réserve du restant actuel '
                                   'oublie ce que vous allez encore consommer. Retirer le trajet du carburant '
                                   'prévu à l’arrivée le compte deux fois. Restant moins trajet donne le '
                                   'carburant prévu à l’arrivée, pas la marge.',
                    'explanation_en': 'Compare two quantities at the same instant: the fuel that will remain on '
                                      'arrival and the reserve to be kept there. Subtracting the reserve from '
                                      'current fuel forgets what you have yet to burn. Subtracting the trip from '
                                      'the fuel expected on arrival counts it twice. Fuel remaining minus the '
                                      'trip gives the fuel expected on arrival, not the margin.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C02',
                    'concept_title': 'Séparer les allocations de carburant',
                    'level': 3,
                    'question': 'Vous avez 92 L utilisables. Il faut 46 L pour rejoindre la destination et vous '
                                'poser, et 28 L doivent rester à l’atterrissage. En attente, l’avion consomme 24 '
                                'L/h. Combien de temps pouvez-vous attendre au maximum ?',
                    'question_en': 'You have 92 L usable. You need 46 L to reach the destination and land, and '
                                   '28 L must remain at landing. In the hold, the aircraft burns 24 L/h. What is '
                                   'the longest you can hold?',
                    'options': ['70 min', '18 min', '45 min', '115 min'],
                    'options_en': ['70 min', '18 min', '45 min', '115 min'],
                    'correct_answer': '45 min',
                    'explanation': 'Solde d’attente = 92−46−28 = 18 L ; 18/24 × 60 = 45 min. 115 min oublie la '
                                   'réserve de 28 L ; 70 min convertit cette réserve en durée ; 18 confond '
                                   'litres et minutes. C’est un maximum calculé : décidez avant d’y arriver.',
                    'explanation_en': 'Holding surplus = 92−46−28 = 18 L; 18/24 × 60 = 45 min. 115 min omits the '
                                      '28 L reserve; 70 min converts that reserve into time; 18 confuses litres '
                                      'with minutes. This is a calculated maximum: make your decision before you '
                                      'reach it.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C03',
                    'concept_title': 'Réviser les estimées en vol',
                    'level': 3,
                    'question': 'Au point de contrôle, vous avez consommé 8 L de plus que prévu ; il reste 74 L '
                                'utilisables. D’après la nouvelle estimation, il faut encore 37 L jusqu’à '
                                'l’arrivée, où 22 L doivent rester. Quelle marge prévoyez-vous ?',
                    'question_en': 'At the checkpoint you have burned 8 L more than planned; 74 L usable remain. '
                                   'The new estimate is that 37 L more are needed to arrival, where 22 L must '
                                   'remain. What margin do you expect?',
                    'options': ['15 L', '7 L', '23 L', '37 L'],
                    'options_en': ['15 L', '7 L', '23 L', '37 L'],
                    'correct_answer': '15 L',
                    'explanation': 'Arrivée = 74−37 = 37 L ; marge = 37−22 = 15 L. 7 retire encore les 8 L déjà '
                                   'reflétés dans le restant ; 23 les rajoute comme s’ils étaient disponibles ; '
                                   '37 confond arrivée et marge. Les 37 L tiennent déjà compte de la nouvelle '
                                   'consommation.',
                    'explanation_en': 'Arrival = 74−37 = 37 L; surplus = 37−22 = 15 L. 7 subtracts the 8 L '
                                      'already reflected in remaining fuel again; 23 adds it back as if '
                                      'available; 37 confuses arrival with surplus. The 37 L already take the '
                                      'new consumption into account.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C03',
                    'concept_title': 'Réviser les estimées en vol',
                    'level': 3,
                    'question': 'Au départ, vous aviez 156 L utilisables ; il en reste 96 L. Le plan prévoyait '
                                '48 L consommés à ce point. De quel pourcentage dépassez-vous la consommation '
                                'prévue ?',
                    'question_en': 'At departure you had 156 L usable; 96 L remain. The plan expected 48 L '
                                   'burned by this point. By what percentage does your burn exceed the plan?',
                    'options': ['20 %', '12 %', '125 %', '25 %'],
                    'options_en': ['20%', '12%', '125%', '25%'],
                    'correct_answer': '25 %',
                    'explanation': 'Consommé = 156−96 = 60 L ; excès = 60−48 = 12 L ; 12/48 × 100 = 25 %. 20 % '
                                   'utilise le consommé réel comme dénominateur ; 12 % confond quantité et '
                                   'pourcentage ; 125 % est le consommé total rapporté au prévu, pas son excès. '
                                   'Le calcul ne prouve pas une fuite.',
                    'explanation_en': 'Burn = 156−96 = 60 L; excess = 60−48 = 12 L; 12/48 × 100 = 25%. 20% uses '
                                      'actual burn as denominator; 12% confuses quantity with percentage; 125% '
                                      'is total burn relative to plan, not the excess. This calculation does not '
                                      'prove a leak.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C03',
                    'concept_title': 'Réviser les estimées en vol',
                    'level': 3,
                    'question': 'Il est 14:06 UTC et il vous reste 73 L utilisables (annexe). Vous devez vous '
                                'poser sur un terrain ouvert, avec au moins 29 L de réserve finale. L’approche '
                                'ajoute 5 min et 8 L à chaque trajet. Quel terrain choisissez-vous, et avec '
                                'quelle marge au-dessus de la réserve ?',
                    'question_en': 'It is 14:06 UTC and you have 73 L usable remaining (appendix). You must land '
                                   'at an open aerodrome with at least 29 L of final reserve. The approach adds '
                                   '5 min and 8 L to each route. Which aerodrome do you choose, and with what '
                                   'margin above the reserve?',
                    'options': ['Terrain C, marge 16 L',
                                'Terrain C, marge 8 L',
                                'Terrain A, marge 21,8 L',
                                'Terrain B, marge 4 L'],
                    'options_en': ['Aerodrome C, margin 16 L',
                                   'Aerodrome C, margin 8 L',
                                   'Aerodrome A, margin 21.8 L',
                                   'Aerodrome B, margin 4 L'],
                    'correct_answer': 'Terrain C, marge 8 L',
                    'explanation': 'A : 90/100 = 0,9 h, soit 54 min et 43,2 L ; arrivée à 15:05 avec 73 − 43,2 − '
                                   '8 = 21,8 L. C’est moins que les 29 L de réserve : marge −7,2 L ; A est exclu '
                                   'même s’il est ouvert. B : 76/114 h = 40 min, 32 L ; arrivée à 14:51, après '
                                   '14:45, malgré 73 − 32 − 8 − 29 = 4 L de marge. C : 70/120 h = 35 min, 28 L ; '
                                   'arrivée à 14:46 ; restant 37 L, marge 73 − 28 − 8 − 29 = 8 L. C/16 omet '
                                   'l’approche. On ne prévoit jamais de se poser avec moins que la réserve '
                                   'finale.',
                    'explanation_en': 'A: 90/100 = 0.9 h, or 54 min and 43.2 L; arrival 15:05 with 73 − 43.2 − 8 '
                                      '= 21.8 L. This is less than the 29 L reserve: margin −7.2 L; A is ruled '
                                      'out even though it is open. B: 76/114 h = 40 min, 32 L; arrival 14:51, '
                                      'after 14:45, despite 73 − 32 − 8 − 29 = 4 L surplus. C: 70/120 h = 35 '
                                      'min, 28 L; arrival 14:46; remaining 37 L, surplus 73 − 28 − 8 − 29 = 8 L. '
                                      'C/16 omits the approach. Never plan to land with less than the final '
                                      'reserve.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C03',
                    'concept_title': 'Réviser les estimées en vol',
                    'level': 3,
                    'question': 'Parmi les trois terrains de l’annexe, vous en avez choisi un qui convient pour '
                                'l’heure et le carburant. Un NOTAM annonce ensuite que sa piste est raccourcie '
                                'par des travaux. Que devez-vous comparer à la longueur encore disponible ?',
                    'question_en': 'Among the three aerodromes in the appendix, you have chosen one that suits '
                                   'the time and the fuel. A NOTAM then announces that its runway has been '
                                   'shortened by works. What must you compare with the length still available?',
                    'options': ['La distance d’atterrissage, avec la masse et le vent du départ',
                                'La distance de décollage, avec la masse et le vent du départ',
                                'La distance d’atterrissage, avec la masse et le vent de l’arrivée',
                                'La distance de décollage, avec la masse et le vent de l’arrivée'],
                    'options_en': ['Landing distance, with the mass and wind at departure',
                                   'Take-off distance, with the mass and wind at departure',
                                   'Landing distance, with the mass and wind on arrival',
                                   'Take-off distance, with the mass and wind on arrival'],
                    'correct_answer': 'La distance d’atterrissage, avec la masse et le vent de l’arrivée',
                    'explanation': 'Vous allez vous poser : c’est la distance d’atterrissage nécessaire qu’il '
                                   'faut comparer à celle annoncée par le NOTAM, avec la masse, le vent et '
                                   'l’état de la piste prévus à l’arrivée. Les conditions du départ ne valent '
                                   'plus : l’avion s’est allégé et le vent n’est pas le même. La distance de '
                                   'décollage comptera pour repartir, pas pour choisir où se poser. Le carburant '
                                   'ne suffit jamais à lui seul pour retenir un terrain.',
                    'explanation_en': 'You are going to land: the landing distance required must be compared '
                                      'with the distance announced in the NOTAM, using the mass, wind and runway '
                                      'condition expected on arrival. Departure conditions no longer apply: the '
                                      'aircraft is lighter and the wind is not the same. Take-off distance will '
                                      'matter for leaving again, not for choosing where to land. Fuel alone is '
                                      'never enough to select an aerodrome.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C03',
                    'concept_title': 'Réviser les estimées en vol',
                    'level': 3,
                    'question': 'Vos jauges donnent entre 62 et 70 L utilisables. Il faut encore 29 L de trajet '
                                'et 7 L d’approche, et 28 L doivent rester à l’atterrissage. Quelle marge '
                                'prévoyez-vous au-dessus de cette réserve ?',
                    'question_en': 'Your gauges show between 62 and 70 L usable. You still need 29 L for the '
                                   'route and 7 L for the approach, and 28 L must remain at landing. What margin '
                                   'do you expect above this reserve?',
                    'options': ['Entre +5 et +13 L',
                                'Entre −9 et −1 L',
                                'Entre +26 et +34 L',
                                'Entre −2 et +6 L'],
                    'options_en': ['Between +5 and +13 L',
                                   'Between −9 and −1 L',
                                   'Between +26 and +34 L',
                                   'Between −2 and +6 L'],
                    'correct_answer': 'Entre −2 et +6 L',
                    'explanation': 'Il faut encore 29 + 7 = 36 L, et 28 L doivent rester. Marge : 62 − 36 − 28 = '
                                   '−2 L au pire, 70 − 36 − 28 = +6 L au mieux. Entre +5 et +13 L oublie '
                                   'l’approche ; entre −9 et −1 L la compte deux fois ; entre +26 et +34 L '
                                   'oublie la réserve. Pour être certain de garder la réserve, on retient la '
                                   'borne défavorable, −2 L : vérifiez la quantité réelle ou choisissez un '
                                   'terrain plus proche.',
                    'explanation_en': 'You still need 29 + 7 = 36 L, and 28 L must remain. Margin: 62 − 36 − 28 '
                                      '= −2 L at worst, 70 − 36 − 28 = +6 L at best. Between +5 and +13 L omits '
                                      'the approach; between −9 and −1 L counts it twice; between +26 and +34 L '
                                      'omits the reserve. To be certain of keeping the reserve, use the '
                                      'unfavourable bound, −2 L: check the actual quantity or choose a closer '
                                      'aerodrome.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C04',
                    'concept_title': 'Vérifier la faisabilité du projet',
                    'level': 3,
                    'question': 'Il vous reste 95 L utilisables. Votre route autorisée demande encore 52 L ; '
                                'vous avez demandé une directe qui économiserait 17 L, sans réponse du contrôle. '
                                'Il faut garder 10 L de dégagement et 28 L de réserve finale. Sur quelle marge '
                                'pouvez-vous compter à cet instant ?',
                    'question_en': 'You have 95 L usable remaining. Your cleared route needs another 52 L; you '
                                   'have requested a direct route that would save 17 L, with no reply from ATC. '
                                   'You must keep 10 L for the alternate and 28 L as final reserve. What margin '
                                   'can you count on at this moment?',
                    'options': ['22 L', '5 L', '15 L', '32 L'],
                    'options_en': ['22 L', '5 L', '15 L', '32 L'],
                    'correct_answer': '5 L',
                    'explanation': 'Seule la route autorisée compte : 95 − 52 − 10 − 28 = 5 L. 22 L ajoute déjà '
                                   'les 17 L de la directe, qui n’est pas accordée ; 15 L oublie le carburant de '
                                   'dégagement ; 32 L cumule les deux erreurs. Si la directe est accordée, '
                                   'refaites le calcul à ce moment-là.',
                    'explanation_en': 'Only the cleared route counts: 95 − 52 − 10 − 28 = 5 L. 22 L already adds '
                                      'the 17 L of the direct route, which has not been approved; 15 L forgets '
                                      'the alternate fuel; 32 L combines both errors. If the direct route is '
                                      'approved, redo the calculation then.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'},
                   {'concept_id': 'IR_033_001_C04',
                    'concept_title': 'Vérifier la faisabilité du projet',
                    'level': 3,
                    'question': 'En montée, l’avion a consommé 42 L/h en moyenne. La suite du vol se fera en '
                                'croisière. Quel débit utilisez-vous pour prévoir la consommation restante ?',
                    'question_en': 'In the climb, the aircraft burned 42 L/h on average. The rest of the flight '
                                   'will be in cruise. Which fuel flow do you use to predict the remaining burn?',
                    'options': ['Le débit du manuel de vol, pour ce niveau et cette puissance',
                                'Le débit moyen constaté depuis le décollage, montée comprise',
                                'Le débit du manuel de vol, pour cette puissance au niveau de la mer',
                                'Le débit moyen constaté en montée, corrigé du changement de niveau'],
                    'options_en': ['The flight manual flow, for this level and this power',
                                   'The average flow observed since take-off, climb included',
                                   'The flight manual flow, for this power at sea level',
                                   'The average flow observed in the climb, corrected for the level change'],
                    'correct_answer': 'Le débit du manuel de vol, pour ce niveau et cette puissance',
                    'explanation': 'Le débit dépend de la puissance, du niveau et du mélange : prenez celui que '
                                   'le manuel de vol donne pour la croisière prévue, puis vérifiez-le en vol. '
                                   'Les moyennes constatées décrivent la montée, à une autre puissance : '
                                   'corriger le niveau n’y suffit pas. Le débit au niveau de la mer n’est pas '
                                   'celui de votre altitude.',
                    'explanation_en': 'Fuel flow depends on power, level and mixture: take the value the flight '
                                      'manual gives for the planned cruise, then check it in flight. The '
                                      'observed averages describe the climb, at a different power: correcting '
                                      'for level is not enough. The sea-level flow is not that of your altitude.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:033'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13596'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 033'}]}
    save(data)
    path = ROOT / 'content/fr/ir/flight_planning/IR_033_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for index, annex in ((5, 'log'), (10, 'options'), (11, 'options')):
        for field in ('question', 'question_en'):
            lang = 'en/' if field.endswith('_en') else ''
            result['questions'][index][field] += f'\n\n![IR_033_001](/illustrations/{lang}ir-033-001-{annex}.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
