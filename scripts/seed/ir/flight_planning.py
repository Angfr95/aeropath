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
                  'learning_objective': "L'élève peut reconstruire un bilan IFR au même instant de référence, "
                                        "prévoir l'arrivée avec des données nouvelles et justifier une option "
                                        'sans masquer une allocation ou une incertitude.',
                  'learning_objective_en': 'The learner can reconstruct an IFR balance at a common reference '
                                           'instant, forecast arrival using new data and justify an option '
                                           'without hiding an allocation or uncertainty.',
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
                                   'alt': 'Préparer et actualiser un bilan IFR'}},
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
                              "distance en NM / GS en kt. La TAS décrit le déplacement dans l'air ; le vent "
                              'transforme ce mouvement en déplacement au sol. Pour un vent axial, soustraire le '
                              'vent de face ; avec vent de travers, utiliser le triangle des vitesses. Une GS '
                              'observée vaut distance réellement parcourue / durée ; elle ne démontre pas que le '
                              'vent restera identique sur le segment suivant.\n'
                              '\n'
                              '### Exemple guidé : un segment, hypothèses explicites\n'
                              'Segment fictif de 91,2 NM à GS constante 144 kt, débit constant 39 L/h, sans '
                              'autre phase incluse. Durée = 91,2/144 h = 0,6333… h, soit 38 min. Consommation = '
                              '(91,2/144) × 39 = 24,7 L. Vérification indépendante : 24,7/39 × 144 redonne 91,2 '
                              'NM. La distance est au sol et le débit correspond au régime donné. Ne pas écrire '
                              "les minutes comme des centièmes d'heure.\n"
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
                                 'Groundspeed links map displacement and time: hours = distance in NM / GS in '
                                 'kt. TAS describes motion through the air; wind transforms this into motion '
                                 'over the ground. For axial wind, subtract headwind; for crosswind, use the '
                                 'velocity triangle. Observed GS is actual distance covered / elapsed time; it '
                                 'does not prove wind will remain unchanged on the next segment.\n'
                                 '\n'
                                 '### Worked example: one segment, explicit assumptions\n'
                                 'A fictional 91.2 NM segment at constant GS 144 kt, constant flow 39 L/h, with '
                                 'no other phase included. Time = 91.2/144 h = 0.6333… h, or 38 min. Burn = '
                                 '(91.2/144) × 39 = 24.7 L. Independent check: 24.7/39 × 144 gives 91.2 NM '
                                 'again. Distance is over the ground and flow corresponds to the stated power '
                                 'setting. Do not write minutes as hundredths of an hour.\n'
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
                   'content': "### Séparer une quantité mesurée d'un engagement du plan\n"
                              "Le carburant total comprend l'inutilisable. Le carburant utilisable l'exclut déjà "
                              ": ne pas retrancher l'inutilisable une seconde fois. Une allocation décrit un "
                              "besoin ou une quantité à conserver ; elle n'est pas un réservoir supplémentaire. "
                              "La marge sur un plan n'est pas le carburant prévu à l'arrivée.\n"
                              '\n'
                              'Établir une ligne par phase et vérifier les inclusions : roulage, montée, '
                              'croisière, descente, approche, autres allocations et quantité protégée. Un total '
                              'trajet peut déjà contenir montée et descente. Ajouter de nouveau leurs fiches '
                              'crée un double comptage ; ajouter une marge volontaire distincte doit être '
                              "annoncé comme tel. Les besoins réels dépendent du régime d'exploitation, de "
                              "l'avion et des conditions : aucune quantité de ce chapitre ne fixe une réserve "
                              'réglementaire universelle.\n'
                              '\n'
                              '### Les cinq allocations du dossier\n'
                              'Le dossier pédagogique emploie cinq lignes, dont il faut connaître les limites :\n'
                              '- **Roulage :** consommation avant décollage, selon les inclusions données.\n'
                              '- **Trajet :** consommation du décollage à l’atterrissage à destination ; montée, '
                              'croisière, descente et approche sont comprises seulement comme le précise la '
                              'fiche. Une approche indiquée séparément doit être ajoutée une seule fois.\n'
                              '- **Aléa :** allocation pour les écarts de consommation envisagés dans le plan ; '
                              'elle ne remplace pas la réserve finale.\n'
                              '- **Dégagement :** besoin de rejoindre le dégagement depuis la destination, en '
                              'tenant compte de l’approche interrompue puis du trajet, de l’approche et de '
                              'l’atterrissage selon le scénario fourni.\n'
                              '- **Réserve finale :** quantité planifiée à protéger à l’atterrissage de '
                              'référence, destination ou dégagement selon le plan ; ce n’est pas une marge '
                              'disponible pour prolonger volontairement le vol normal.\n'
                              'Ces cinq postes structurent l’exercice, pas une liste exhaustive des exigences de '
                              'toute exploitation. Les quantités sont fournies, sans leur attribuer un minimum '
                              'réglementaire en litres. Vérifier les postes complémentaires, les inclusions et '
                              'le régime applicable pour un vol réel. Pour le cadre Part-NCO, NCO.OP.125(b) et '
                              'AMC3 NCO.OP.125(b) distinguent la réserve finale des aléas utilisables en '
                              'exploitation normale.\n'
                              '\n'
                              '### Options légitimes et protection de la réserve\n'
                              'Recalculer depuis la position actuelle, choisir un autre terrain approprié ou '
                              'obtenir une route plus courte peut être légitime après vérification des '
                              'contraintes. Conserver volontairement un projet qui prévoit d’entamer la réserve '
                              'finale n’est pas une option admissible de planification normale. Une urgence '
                              'réelle exige les actions et communications applicables ; elle ne se traite pas en '
                              'déclarant fictivement cette réserve « disponible ». Une quantité de dégagement ne '
                              'devient pas libre par simple changement d’étiquette : il faut replanifier et '
                              'satisfaire les exigences du nouveau projet.\n'
                              '\n'
                              '### Deux lectures du même bilan\n'
                              'En préparation : excédent = utilisable au départ − somme des allocations du plan. '
                              "En vol : arrivée prévue = utilisable restant − consommations futures jusqu'à "
                              'cette arrivée. Comparer ensuite cette arrivée aux quantités qui doivent encore '
                              'être protégées. Écrire ce qui est déjà inclus évite de soustraire une réserve '
                              "deux fois ou de la transformer silencieusement en carburant d'attente.\n"
                              '\n'
                              'Pour trouver une durée supplémentaire maximale sous les seules hypothèses de '
                              "l'exercice : retrancher d'abord trajet futur et quantité protégée du restant, "
                              "puis diviser le solde par le débit d'attente. Un solde négatif n'autorise aucune "
                              'attente ; un solde positif ne garantit ni autorisation ATC ni terrain approprié.',
                   'content_en': '### Separate a measured quantity from a planning commitment\n'
                                 'Total fuel includes unusable fuel. Usable fuel already excludes it: do not '
                                 'subtract unusable fuel again. An allocation describes a requirement or an '
                                 'amount to retain; it is not an extra tank. Surplus over a plan is not '
                                 'predicted arrival fuel.\n'
                                 '\n'
                                 'Use one line per phase and check inclusions: taxi, climb, cruise, descent, '
                                 'approach, other allocations and protected quantity. A trip total may already '
                                 'include climb and descent. Adding their separate worksheets again double '
                                 'counts them; any deliberately added margin must be identified separately. '
                                 'Actual requirements depend on operating regime, aircraft and conditions: no '
                                 'quantity in this chapter defines a universal regulatory reserve.\n'
                                 '\n'
                                 '### The five dossier allocations\n'
                                 'The training dossier uses five lines, with defined boundaries:\n'
                                 '- **Taxi:** consumption before take-off, with the stated inclusions.\n'
                                 '- **Trip:** consumption from take-off to landing at destination; climb, '
                                 'cruise, descent and approach are included as specified by the worksheet. Add a '
                                 'separately stated approach only once.\n'
                                 '- **Contingency:** an allowance for consumption deviations considered in the '
                                 'plan; it does not replace final reserve.\n'
                                 '- **Alternate:** the requirement to reach the alternate from destination, '
                                 'accounting for a missed approach followed by the route, approach and landing '
                                 'as specified in the scenario.\n'
                                 '- **Final reserve:** the planned quantity protected at the reference landing, '
                                 'at destination or alternate according to the plan; it is not spare fuel for '
                                 'deliberately extending normal flight.\n'
                                 'These five items structure the exercise, rather than exhaust every operating '
                                 'requirement. Quantities are supplied without assigning a universal regulatory '
                                 'minimum in litres. Check additional items, inclusions and the applicable '
                                 'operating regime for an actual flight. In the Part-NCO framework, '
                                 'NCO.OP.125(b) and AMC3 NCO.OP.125(b) distinguish final reserve from '
                                 'contingency fuel available in normal operations.\n'
                                 '\n'
                                 '### Legitimate options and reserve protection\n'
                                 'Recalculating from current position, selecting another suitable aerodrome or '
                                 'obtaining a shorter route may be legitimate after checking constraints. '
                                 'Deliberately retaining a plan that predicts using final reserve is not an '
                                 'admissible normal planning option. An actual emergency requires applicable '
                                 'actions and communications; it cannot be resolved by relabelling the reserve '
                                 'as available. Alternate fuel does not become spare merely by renaming it: '
                                 'replan and meet the requirements of the revised operation.\n'
                                 '\n'
                                 '### Two views of the same balance\n'
                                 'Before departure: surplus = usable departure fuel minus all plan allocations. '
                                 'In flight: predicted arrival = usable remaining minus future consumption to '
                                 'that arrival. Then compare arrival fuel with quantities still to be protected. '
                                 'Stating inclusions avoids subtracting reserve twice or silently converting it '
                                 'into holding fuel.\n'
                                 '\n'
                                 'To find maximum additional time under the exercise assumptions alone: first '
                                 'subtract future trip burn and protected quantity from remaining fuel, then '
                                 'divide the surplus by holding flow. A negative surplus permits no hold; a '
                                 'positive one guarantees neither ATC clearance nor aerodrome suitability.',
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
                              'calcul. Pour garantir un critère dans les hypothèses fournies, utiliser la borne '
                              "défavorable ; la moyenne de deux indications n'est pas automatiquement une mesure "
                              'plus exacte. Si débit ou durée sont également incertains, le besoin futur doit '
                              "être encadré lui aussi. Une marge calculée avec valeurs fixes n'exprime pas une "
                              'précision de jauge.\n'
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
                                 'If usable fuel is given as an interval, propagate both bounds. To guarantee an '
                                 'exercise criterion, use the adverse bound; averaging two indications does not '
                                 'automatically yield a more accurate measurement. If flow or time is also '
                                 'uncertain, future consumption must also be bounded. A margin calculated using '
                                 'fixed numbers does not state gauge accuracy.\n'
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
                              'Construire une ligne par option : route autorisée et utilisable, durée, '
                              "consommation jusqu'à l'arrivée, carburant d'arrivée, protection, météo, "
                              'procédure, équipement, piste et performances. Éliminer une incompatibilité '
                              'explicite avant de classer les durées. Un raccourci affiché par le navigateur '
                              'peut être calculable sans être autorisé. Une arrivée riche en carburant ne rend '
                              'pas une piste disponible.\n'
                              '\n'
                              "Une fermeture annoncée impose de comparer une heure d'arrivée avec la limite "
                              "donnée, en précisant si celle-ci est incluse. Si un besoin d'approche est une "
                              'quantité séparée, préciser également si son temps est inclus dans la durée : '
                              'quantité et temps sont deux informations distinctes.\n'
                              '\n'
                              "Une inconnue doit rester une inconnue. Si l'aptitude du terrain n'est pas "
                              'établie, rechercher météo, disponibilité et performances pertinentes au lieu de '
                              "déduire l'aptitude de la proximité. Une option peut satisfaire le critère "
                              'carburant sans être une décision opérationnelle complète. Les protections '
                              'fictives de ce chapitre ne définissent pas les seuils des messages MINIMUM FUEL '
                              'ou MAYDAY FUEL.\n'
                              '\n'
                              "**À restituer sans le cours :** nommer l'instant et les inclusions, reconstruire "
                              'une prévision, expliquer une erreur de double comptage et citer la donnée '
                              'manquante qui empêcherait de conclure. Les annexes de questions sont des dossiers '
                              "différents de l'exemple guidé.\n"
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 033 comporte 27 questions en 75 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': '### Decide against several constraints\n'
                                 'Use one line per option: cleared and usable route, time, consumption to '
                                 'arrival, arrival fuel, protection, weather, procedure, equipment, runway and '
                                 'performance. Reject an explicit incompatibility before ranking times. A '
                                 'shortcut displayed by the navigator may be calculable without being cleared. '
                                 'Arriving with ample fuel does not make a runway available.\n'
                                 '\n'
                                 'A stated closure requires comparing arrival time with the given limit, '
                                 'specifying whether that limit is inclusive. If approach fuel is a separate '
                                 'quantity, also establish whether approach time is included in the duration: '
                                 'fuel and time are separate inputs.\n'
                                 '\n'
                                 'An unknown must remain unknown. If aerodrome suitability is not established, '
                                 'obtain relevant weather, availability and performance information instead of '
                                 'inferring suitability from proximity. An option can satisfy the fuel criterion '
                                 'without being a complete operational decision. Fictional protected quantities '
                                 'here do not define MINIMUM FUEL or MAYDAY FUEL message thresholds.\n'
                                 '\n'
                                 '**Recall without the lesson:** identify the instant and inclusions, '
                                 'reconstruct a forecast, explain a double-counting error and state the missing '
                                 'information that would prevent a conclusion. Question annexes use different '
                                 'cases from the worked example.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 033 has 27 questions in 75 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 033',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_033_001_C01',
                    'concept_title': 'Construire le journal de navigation',
                    'level': 3,
                    'question': 'Une fiche donne un carburant « restant utilisable » au point de contrôle. Que '
                                'représente cette donnée avant les soustractions de planification ?',
                    'question_en': 'A worksheet gives “usable remaining fuel” at a checkpoint. What does this '
                                   'mean before planning subtractions?',
                    'options': ['Le contenu utilisable, protections encore comprises',
                                'Le solde libre après toutes les protections',
                                'Le contenu total, inutilisable encore compris',
                                'La seule quantité nécessaire jusqu’au terrain'],
                    'options_en': ['Usable contents, including fuel still protected',
                                   'Free surplus after all protected quantities',
                                   'Total contents, still including unusable fuel',
                                   'Only the fuel required to reach the aerodrome'],
                    'correct_answer': 'Le contenu utilisable, protections encore comprises',
                    'explanation': 'La mesure décrit ce qui peut alimenter le moteur ; une allocation reste à '
                                   'l’intérieur de ce contenu. Le solde libre retire déjà les engagements, le '
                                   'total inclut l’inutilisable, le besoin futur est une prévision : trois '
                                   'grandeurs distinctes.',
                    'explanation_en': 'The quantity describes fuel available to the engine; allocated fuel '
                                      'remains part of those contents. Free surplus already deducts commitments, '
                                      'total includes unusable fuel, and future requirement is a forecast: three '
                                      'different quantities.',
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
                    'question': 'À 16:47 UTC, il reste 63 NM à GS constante 108 kt jusqu’au point X. Aucun délai '
                                'ajouté. Quelle heure de passage obtient-on, arrondie à la minute ?',
                    'question_en': 'At 16:47 UTC, 63 NM remain at constant GS 108 kt to point X. No added delay. '
                                   'What passage time is obtained, rounded to the minute?',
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
                    'question': 'Deux segments : 66 NM à 132 kt sol et 32 L/h ; puis 77 NM à 154 kt sol et 28 '
                                'L/h. Aucun autre poste inclus. Quel couple durée totale / consommation ?',
                    'question_en': 'Two segments: 66 NM at GS 132 kt and 32 L/h; then 77 NM at GS 154 kt and 28 '
                                   'L/h. No other item included. Which total time / fuel pair?',
                    'options': ['60 min / 32 L', '30 min / 30 L', '60 min / 28 L', '60 min / 30 L'],
                    'options_en': ['60 min / 32 L', '30 min / 30 L', '60 min / 28 L', '60 min / 30 L'],
                    'correct_answer': '60 min / 30 L',
                    'explanation': 'Chaque segment prend une demi-heure : 16 L puis 14 L, donc 60 min et 30 L. '
                                   '32 L applique le premier débit aux deux phases ; 28 L applique le second aux '
                                   'deux ; 30 min omet une durée tout en additionnant les consommations. Ce '
                                   'total ne comprend pas roulage ni autres allocations.',
                    'explanation_en': 'Each segment takes half an hour: 16 L then 14 L, giving 60 min and 30 L. '
                                      '32 L applies the first flow throughout; 28 L applies the second '
                                      'throughout; 30 min omits one duration while adding both burns. Taxi and '
                                      'other allocations are excluded.',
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
                    'question': 'Le suivi donne 64 NM parcourus en 24 min, TAS 176 kt. Quelle valeur employer '
                                'comme GS observée de ce segment ?',
                    'question_en': 'Monitoring shows 64 NM covered in 24 min, TAS 176 kt. Which value is the '
                                   'observed GS for this segment?',
                    'options': ['266,67 kt', '160 kt', '176 kt', '2,67 kt'],
                    'options_en': ['266.67 kt', '160 kt', '176 kt', '2.67 kt'],
                    'correct_answer': '160 kt',
                    'explanation': '64 × 60/24 = 160 kt. 176 confond TAS et GS ; 2,67 est le résultat en NM/min '
                                   'étiqueté à tort kt ; 266,67 traite 24 min comme 0,24 h. Cette observation '
                                   'n’établit pas la GS future.',
                    'explanation_en': '64 × 60/24 = 160 kt. 176 confuses TAS with GS; 2.67 is NM/min incorrectly '
                                      'labelled kt; 266.67 treats 24 min as 0.24 h. This observation does not '
                                      'establish future GS.',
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
                    'question': 'Avant départ : 158 L au total, dont 7 L inutilisables. Plan complet fourni : '
                                '137 L utilisables, protections incluses. Quelle marge sur ce plan ?',
                    'question_en': 'Before departure: 158 L total, including 7 L unusable. Supplied complete '
                                   'plan: 137 L usable, protected quantities included. What surplus remains over '
                                   'this plan?',
                    'options': ['21 L', '7 L', '28 L', '14 L'],
                    'options_en': ['21 L', '7 L', '28 L', '14 L'],
                    'correct_answer': '14 L',
                    'explanation': 'Utilisable = 158 − 7 = 151 L ; marge = 151 − 137 = 14 L. 21 L inclut '
                                   'l’inutilisable ; 7 L le retire deux fois ; 28 L l’ajoute au total. Contrôle '
                                   ': 137 + 14 + 7 = 158 L. Les allocations fournies ne sont pas des minima '
                                   'universels.',
                    'explanation_en': 'Usable = 158 − 7 = 151 L; surplus = 151 − 137 = 14 L. 21 L includes '
                                      'unusable fuel; 7 L subtracts it twice; 28 L adds it to total. Check: 137 '
                                      '+ 14 + 7 = 158 L. The supplied allocations are not universal minima.',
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
                    'question': 'Annexe « journal » : les deux segments couvrent tout le trajet '
                                'décollage–atterrissage à destination, approche incluse ; les quatre autres '
                                'allocations sont distinctes. Avant roulage, 118 L utilisables. Quel couple '
                                'besoin total / marge sur le plan est correct ?',
                    'question_en': 'Log annex: the two segments cover the entire take-off-to-destination-landing '
                                   'trip, including approach; the other four allocations are separate. Before '
                                   'taxi, 118 L usable. Which total requirement / plan surplus pair is correct?',
                    'options': ['111 L / 7 L', '107 L / 11 L', '80 L / 38 L', '88 L / 30 L'],
                    'options_en': ['111 L / 7 L', '107 L / 11 L', '80 L / 38 L', '88 L / 30 L'],
                    'correct_answer': '111 L / 7 L',
                    'explanation': 'Premier segment : 58/116 = 0,5 h ; 0,5 × 34 = 17 L. Second : 81/108 = 0,75 h '
                                   '; 0,75 × 36 = 27 L. Trajet = 44 L ; besoin = 4 + 44 + 9 + 23 + 31 = 111 L ; '
                                   'marge = 118 − 111 = 7 L. 107/11 omet le roulage ; 80/38 omet la réserve '
                                   'finale ; 88/30 omet le dégagement. Contrôle : 7 + 31 + 23 + 9 + 44 + 4 = '
                                   '118. Ces quantités fictives ne démontrent pas la conformité d’un vol réel.',
                    'explanation_en': 'First segment: 58/116 = 0.5 h; 0.5 × 34 = 17 L. Second: 81/108 = 0.75 h; '
                                      '0.75 × 36 = 27 L. Trip = 44 L; requirement = 4 + 44 + 9 + 23 + 31 = 111 '
                                      'L; surplus = 118 − 111 = 7 L. 107/11 omits taxi; 80/38 omits final '
                                      'reserve; 88/30 omits alternate. Check: 7 + 31 + 23 + 9 + 44 + 4 = 118. '
                                      'These fictional quantities do not establish compliance of an actual '
                                      'flight.',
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
                    'question': 'Un plan distingue carburant prévu à l’arrivée et quantité protégée à cette '
                                'arrivée. Quelle opération donne la marge sur cette protection ?',
                    'question_en': 'A plan distinguishes predicted arrival fuel from the amount protected at '
                                   'that arrival. Which operation gives the surplus above that protection?',
                    'options': ['Besoin futur moins protection',
                                'Arrivée prévue moins protection',
                                'Restant actuel moins protection',
                                'Arrivée prévue plus protection'],
                    'options_en': ['Future requirement minus protection',
                                   'Predicted arrival minus protection',
                                   'Current remaining minus protection',
                                   'Predicted arrival plus protection'],
                    'correct_answer': 'Arrivée prévue moins protection',
                    'explanation': 'La marge compare deux quantités au même instant. Le restant actuel omet la '
                                   'consommation future ; additionner la protection la transforme en gain fictif '
                                   '; le besoin futur est ce qui sera consommé, pas ce qui restera. Les autres '
                                   'contraintes restent à vérifier.',
                    'explanation_en': 'Surplus compares two quantities at the same instant. Current remaining '
                                      'omits future burn; adding protection turns it into a fictional gain; '
                                      'future requirement is fuel to be consumed, not fuel that will remain. '
                                      'Other constraints still require checking.',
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
                    'question': 'Au point de décision : 92 L utilisables, besoin jusqu’à l’arrivée hors attente '
                                '46 L, protection à l’arrivée 28 L. Attente à 24 L/h constants. Durée maximale '
                                'arithmétique d’attente, protection incluse à la limite ?',
                    'question_en': 'At the decision point: 92 L usable, requirement to arrival excluding holding '
                                   '46 L, arrival protection 28 L. Holding at constant 24 L/h. Maximum '
                                   'arithmetic holding time, equality with protection permitted?',
                    'options': ['70 min', '18 min', '45 min', '115 min'],
                    'options_en': ['70 min', '18 min', '45 min', '115 min'],
                    'correct_answer': '45 min',
                    'explanation': 'Solde d’attente = 92−46−28 = 18 L ; 18/24 × 60 = 45 min. 115 min oublie la '
                                   'protection ; 70 min convertit la protection elle-même en durée ; 18 confond '
                                   'litres et minutes. C’est une limite du modèle, pas une autorisation '
                                   'd’attendre jusque-là.',
                    'explanation_en': 'Holding surplus = 92−46−28 = 18 L; 18/24 × 60 = 45 min. 115 min omits '
                                      'protection; 70 min converts protected fuel itself into time; 18 confuses '
                                      'litres with minutes. This is a model limit, not permission to hold until '
                                      'then.',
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
                    'question': 'À un point commun, surconsommation passée constatée 8 L ; restant utilisable '
                                'fiable 74 L. Besoin futur révisé 37 L, protection 22 L. Quelle marge prévue ?',
                    'question_en': 'At a common point, past excess burn is 8 L; reliable usable remaining is 74 '
                                   'L. Revised future requirement 37 L, protection 22 L. What predicted surplus '
                                   'remains?',
                    'options': ['15 L', '7 L', '23 L', '37 L'],
                    'options_en': ['15 L', '7 L', '23 L', '37 L'],
                    'correct_answer': '15 L',
                    'explanation': 'Arrivée = 74−37 = 37 L ; marge = 37−22 = 15 L. 7 retire encore les 8 L déjà '
                                   'reflétés dans le restant ; 23 les rajoute comme s’ils étaient disponibles ; '
                                   '37 confond arrivée et marge. Le besoin futur est déjà révisé dans l’énoncé.',
                    'explanation_en': 'Arrival = 74−37 = 37 L; surplus = 37−22 = 15 L. 7 subtracts the 8 L '
                                      'already reflected in remaining fuel again; 23 adds it back as if '
                                      'available; 37 confuses arrival with surplus. Future requirement is '
                                      'already revised in the question.',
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
                    'question': 'Départ utilisable 156 L ; restant fiable 96 L. Le plan prévoyait 48 L consommés '
                                'à ce même point. Surconsommation relative au prévu ?',
                    'question_en': 'Usable departure fuel 156 L; reliable remaining 96 L. The plan expected 48 L '
                                   'consumed at this same point. Excess burn relative to planned burn?',
                    'options': ['20 %', '12 %', '125 %', '25 %'],
                    'options_en': ['20 %', '12 %', '125 %', '25 %'],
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
                    'question': 'Annexe « décision » : à 14:06 UTC, 73 L utilisables ; réserve finale fournie à '
                                'protéger à l’atterrissage 29 L. Ajouter au trajet tabulé une approche de 5 min '
                                'consommant 8 L. Quelle option de planification normale satisfait les '
                                'contraintes fournies, avec sa marge au-dessus de la réserve ?',
                    'question_en': 'Decision annex: at 14:06 UTC, 73 L usable; supplied final reserve to protect '
                                   'at landing 29 L. Add a 5-minute approach consuming 8 L to each tabulated '
                                   'route. Which normal planning option meets the supplied constraints, with its '
                                   'surplus above reserve?',
                    'options': ['C, marge 16 L', 'C, marge 8 L', 'A, marge 21,8 L', 'B, marge 4 L'],
                    'options_en': ['C, surplus 16 L', 'C, surplus 8 L', 'A, surplus 21.8 L', 'B, surplus 4 L'],
                    'correct_answer': 'C, marge 8 L',
                    'explanation': 'A : 90/100 = 0,9 h, soit 54 min et 43,2 L ; arrivée à 15:05 avec 73 − 43,2 − '
                                   '8 = 21,8 L. Ce restant est inférieur aux 29 L protégés : marge −7,2 L ; '
                                   'l’option A est exclue du plan normal même si le terrain est ouvert. B : '
                                   '76/114 h = 40 min, 32 L ; arrivée à 14:51, après 14:45, malgré 73 − 32 − 8 − '
                                   '29 = 4 L de marge. C : 70/120 h = 35 min, 28 L ; arrivée à 14:46 ; restant '
                                   '37 L, marge 73 − 28 − 8 − 29 = 8 L. C/16 omet l’approche. C est admissible '
                                   'sous les seules hypothèses fournies ; une réserve entamée n’est pas une '
                                   'marge négociable.',
                    'explanation_en': 'A: 90/100 = 0.9 h, or 54 min and 43.2 L; arrival 15:05 with 73 − 43.2 − 8 '
                                      '= 21.8 L. This is below the protected 29 L: surplus −7.2 L; A is excluded '
                                      'from the normal plan even though open. B: 76/114 h = 40 min, 32 L; '
                                      'arrival 14:51, after 14:45, despite 73 − 32 − 8 − 29 = 4 L surplus. C: '
                                      '70/120 h = 35 min, 28 L; arrival 14:46; remaining 37 L, surplus 73 − 28 − '
                                      '8 − 29 = 8 L. C/16 omits approach. C is admissible under the supplied '
                                      'assumptions alone; using final reserve is not a negotiable margin.',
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
                    'question': 'Même annexe « décision », cas indépendant : l’aptitude de la piste C devient '
                                'inconnue ; A entamerait la réserve finale et B sera fermé à l’arrivée. Le bilan '
                                'carburant C est inchangé. Quelle information manque pour conserver C comme '
                                'option admissible ?',
                    'question_en': 'Same decision annex, independent case: C runway suitability becomes unknown; '
                                   'A would use final reserve and B will be closed on arrival. C fuel balance is '
                                   'unchanged. What information is missing to retain C as an admissible option?',
                    'options': ['La capacité maximale des réservoirs au départ',
                                'La marge de carburant calculée pour le terrain A',
                                'La compatibilité piste/performances à l’arrivée',
                                'La consommation passée avant le point actuel'],
                    'options_en': ['Maximum tank capacity at departure',
                                   'Calculated fuel surplus for aerodrome A',
                                   'Runway/performance compatibility on arrival',
                                   'Past burn before the current point'],
                    'correct_answer': 'La compatibilité piste/performances à l’arrivée',
                    'explanation': 'Il faut vérifier la compatibilité piste/performances de C aux conditions '
                                   'd’arrivée. La consommation passée est déjà reflétée dans le restant ; la '
                                   'capacité maximale ne fournit pas de carburant en vol ; calculer le bilan de '
                                   'A ne corrige pas son insuffisance par rapport à la réserve. Le carburant '
                                   'seul ne permet pas encore de confirmer une option complète.',
                    'explanation_en': 'Check C runway/performance compatibility at arrival conditions. Past burn '
                                      'is already reflected in remaining fuel; maximum tank capacity does not '
                                      'supply fuel in flight; calculating A fuel balance does not resolve its '
                                      'reserve shortfall. Fuel alone does not yet confirm a complete option.',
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
                    'question': 'Restant utilisable encadré entre 62 et 70 L ; futur trajet 29 L et approche '
                                'séparée 7 L, fixés par hypothèse. Protection 28 L. Quelle conclusion couvre '
                                'tout l’intervalle ?',
                    'question_en': 'Usable remaining bounded between 62 and 70 L; future route 29 L and separate '
                                   'approach 7 L, fixed by assumption. Protection 28 L. Which conclusion covers '
                                   'the entire interval?',
                    'options': ['Marge de +2 L : retenir le milieu de l’intervalle',
                                'Marge de +6 L : retenir la borne supérieure',
                                'Marge entre +5 et +13 L : critère garanti',
                                'Marge entre −2 et +6 L : critère non garanti'],
                    'options_en': ['Surplus +2 L: use the interval midpoint',
                                   'Surplus +6 L: use the upper bound',
                                   'Surplus +5 to +13 L: criterion guaranteed',
                                   'Surplus −2 to +6 L: criterion not guaranteed'],
                    'correct_answer': 'Marge entre −2 et +6 L : critère non garanti',
                    'explanation': 'Besoin futur 29+7 = 36 L ; marge = restant−36−28, donc −2 à +6 L. +2 utilise '
                                   'arbitrairement le milieu, +6 la borne favorable ; +5 à +13 omet l’approche. '
                                   'Un intervalle qui traverse zéro ne garantit pas la protection. Il faut '
                                   'réduire l’incertitude ou revoir les options.',
                    'explanation_en': 'Future requirement 29+7 = 36 L; surplus = remaining−36−28, hence −2 to +6 '
                                      'L. +2 arbitrarily uses the midpoint, +6 the favourable bound; +5 to +13 '
                                      'omits approach. An interval crossing zero does not guarantee protection. '
                                      'Reduce uncertainty or reassess options.',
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
                    'question': 'Une route directe est compatible avec relief et performances et économise 17 L, '
                                'mais la clairance actuelle impose le détour. Quelle base retenir pour le bilan '
                                'engagé avant réponse ATC ?',
                    'question_en': 'A direct route satisfies terrain and performance constraints and saves 17 L, '
                                   'but the current clearance requires the longer route. Which basis should the '
                                   'committed fuel plan retain before ATC replies?',
                    'options': ['Le détour avec le gain direct retiré de la protection',
                                'Le détour autorisé ; direct comme option conditionnelle',
                                'Le direct calculé ; gain déjà disponible au bilan',
                                'Le détour en réaffectant le dégagement sans replanification'],
                    'options_en': ['Longer route with saving deducted from protection',
                                   'Cleared longer route; direct as conditional option',
                                   'Calculated direct route; saving already available',
                                   'Longer route with alternate fuel reassigned without replanning'],
                    'correct_answer': 'Le détour autorisé ; direct comme option conditionnelle',
                    'explanation': 'Le détour autorisé reste la base ; le direct est une option conditionnelle à '
                                   'une clairance adaptée. Créditer son économie avant accord suppose une '
                                   'permission non reçue ; diminuer la protection masque le déficit ; réaffecter '
                                   'le dégagement sans replanifier ignore les exigences du projet. Une route '
                                   'plus courte ou un nouveau terrain peuvent devenir des solutions après '
                                   'validation des contraintes.',
                    'explanation_en': 'The cleared longer route remains the basis; direct is conditional on '
                                      'amended clearance. Crediting its saving before agreement assumes '
                                      'permission not received; reducing protection hides the deficit; '
                                      'reassigning alternate fuel without replanning ignores plan requirements. '
                                      'A shorter route or new aerodrome may become a solution after validating '
                                      'constraints.',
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
                    'question': 'Une moyenne passée de 42 L/h a été obtenue en montée. La suite sera au régime '
                                'de croisière, temps restant établi. Quelle donnée permet de choisir le débit '
                                'futur sans assimiler les deux phases ?',
                    'question_en': 'A historical average of 42 L/h was obtained in climb. The remainder uses '
                                   'cruise power, with remaining time established. Which input allows selection '
                                   'of future flow without equating the phases?',
                    'options': ['Le débit au régime et aux conditions futurs',
                                'La moyenne passée avec une majoration forfaitaire',
                                'Le débit de croisière à un autre niveau sans correction',
                                'Le carburant restant divisé par le temps déjà écoulé'],
                    'options_en': ['Flow for the future power setting and conditions',
                                   'Historical average with an arbitrary increment',
                                   'Cruise flow at another level without correction',
                                   'Remaining fuel divided by time already elapsed'],
                    'correct_answer': 'Le débit au régime et aux conditions futurs',
                    'explanation': 'Choisir une donnée applicable au régime et aux conditions futurs, issue des '
                                   'données de l’avion et recoupée en vol. Majorer arbitrairement le passé ne '
                                   'démontre pas sa représentativité ; un autre niveau peut modifier le débit ; '
                                   'restant divisé par temps écoulé mélange un stock avec la durée passée. Sans '
                                   'donnée applicable, une prévision précise ne peut pas être justifiée.',
                    'explanation_en': 'Select an input applicable to future power and conditions, from aircraft '
                                      'data and cross-checked in flight. Arbitrarily increasing historical flow '
                                      'does not establish representativeness; another level may change flow; '
                                      'remaining fuel divided by elapsed time mixes a stock with past duration. '
                                      'Without an applicable input, a precise forecast cannot be justified.',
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
