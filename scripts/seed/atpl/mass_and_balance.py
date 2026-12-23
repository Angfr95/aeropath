"""Bilingual teaching content, revised after individual pedagogical review."""
from shared.authoring import save


def build():
    data = {'metadata': {'module_id': 'ATPL_031_001',
                  'program': 'ATPL',
                  'subject': 'mass_and_balance',
                  'chapter_title': 'Masses opérationnelles et évolution du centrage',
                  'chapter_title_en': 'Operating masses and CG evolution',
                  'reference_checked_on': '2026-09-29',
                  'learning_objective': 'Établir un bilan de masses, trouver la limite la plus contraignante, '
                                        'lire une enveloppe de centrage et repérer un dépassement en cours de '
                                        'vol.',
                  'learning_objective_en': 'Build a mass balance, find the most restrictive limit, read a CG '
                                           'envelope and spot an exceedance during the flight.',
                  'estimated_duration_minutes': 55,
                  'difficulty': 'advanced',
                  'prerequisites': ['Masse, moments et centrage',
                                    'DOM, charge marchande et carburant utilisable',
                                    'Proportions et pourcentage MAC'],
                  'exam_subject': '031',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031',
                  'official_subject_format': {'questions': 25,
                                              'minutes': 75,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA Weight and Balance Handbook — principes techniques',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'ATPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['ATPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/atpl-031-001.svg',
                                   'title': 'La plus petite marge décide',
                                   'title_en': 'The smallest margin decides',
                                   'subtitle': 'Trois masses, trois limites : on vérifie chacune.',
                                   'subtitle_en': 'Three masses, three limits: check each one.',
                                   'alt': 'Masse sans carburant 38 000 kg pour une limite de 39 000 : marge 1 '
                                          '000 kg. Décollage 47 800 kg pour 49 000 : marge 1 200 kg. '
                                          'Atterrissage 41 800 kg pour 42 000 : marge 200 kg, la plus petite.',
                                   'alt_en': 'Zero fuel mass 38,000 kg against a limit of 39,000: margin 1,000 '
                                             'kg. Take-off 47,800 kg against 49,000: margin 1,200 kg. Landing '
                                             '41,800 kg against 42,000: margin 200 kg, the smallest.'}},
     'concepts': [{'concept_id': 'ATPL_031_001_C01',
                   'title': 'Distinguer les étapes du bilan',
                   'title_en': 'Distinguish mass stages',
                   'content': 'Exemple : la masse à vide en ordre d’exploitation (DOM, dry operating mass) est '
                              'de 30 000 kg et la charge marchande de 8 000 kg. La masse sans carburant (ZFM, '
                              'zero fuel mass) vaut donc 38 000 kg. Ajouter 10 000 kg de carburant bloc donne '
                              'une masse au parking de 48 000 kg. Après 200 kg de roulage, la masse au décollage '
                              'vaut 47 800 kg. Avec 6 000 kg de carburant trajet consommés après décollage, la '
                              'masse prévue à l’atterrissage vaut 41 800 kg. Ne pas soustraire le roulage deux '
                              'fois.\n'
                              '\n'
                              '### Identifier le contenu de chaque masse\n'
                              '\n'
                              'La DOM est la masse de l’avion prêt pour un type d’exploitation donné, équipage '
                              'et équipements compris, sans carburant utilisable ni charge marchande. Certains '
                              'documents écrivent encore DOW (dry operating weight). Ce n’est pas la masse de la '
                              'structure vide. Vérifier ce que le document d’exploitation inclut déjà, pour ne '
                              'pas ajouter deux fois équipage ou équipements.\n'
                              '\n'
                              'Suivez la chronologie : DOM + charge marchande = ZFM ; ZFM + carburant bloc = '
                              'masse au parking ; parking − roulage = décollage ; décollage − trajet = '
                              'atterrissage prévu. Rien d’autre n’est ajouté ni retiré entre ces étapes.\n'
                              '\n'
                              '**Contrôle par le carburant restant :** 10 000 − 200 − 6 000 = 3 800 kg. ZFM 38 '
                              '000 + restant 3 800 = **41 800 kg**, identique au calcul par soustractions '
                              'successives. Déduire encore 200 kg au stade atterrissage compterait le roulage '
                              'deux fois.\n'
                              '\n'
                              'Ce bilan ne dit pas si les 3 800 kg restants suffisent aux réserves '
                              'réglementaires : c’est le rôle de la préparation du carburant.',
                   'content_en': 'Example: the dry operating mass (DOM) is 30,000 kg and the traffic load 8,000 '
                                 'kg. The zero fuel mass (ZFM) is therefore 38,000 kg. Adding 10,000 kg block '
                                 'fuel gives 48,000 kg ramp mass. After 200 kg taxi fuel, take-off mass is '
                                 '47,800 kg. With 6,000 kg trip fuel consumed after take-off, planned landing '
                                 'mass is 41,800 kg. Do not subtract taxi fuel twice.\n'
                                 '\n'
                                 '### Identify what each mass includes\n'
                                 '\n'
                                 'The DOM is the mass of the aircraft ready for a given type of operation, crew '
                                 'and equipment included, without usable fuel or traffic load. Some documents '
                                 'still write DOW (dry operating weight). It is not the mass of the empty '
                                 'structure. Check what the operating document already includes to avoid adding '
                                 'crew or equipment twice.\n'
                                 '\n'
                                 'Follow the chronology: DOM + traffic load = ZFM; ZFM + block fuel = ramp mass; '
                                 'ramp minus taxi fuel = take-off mass; take-off minus trip fuel = planned '
                                 'landing mass. Nothing else is added or removed between these stages.\n'
                                 '\n'
                                 '**Cross-check using remaining fuel:** 10,000 − 200 − 6,000 = 3,800 kg. ZFM '
                                 '38,000 + remaining 3,800 = **41,800 kg**, matching sequential subtraction. '
                                 'Subtracting another 200 kg at landing would count taxi fuel twice.\n'
                                 '\n'
                                 'This balance does not say whether the remaining 3,800 kg is enough for the '
                                 'regulatory reserves: that is the role of fuel planning.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 031',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_031_001_C02',
                   'title': 'Vérifier chaque limitation',
                   'title_en': 'Check every limit',
                   'content': 'Limites de l’exemple : ZFM maximale 39 000 kg, décollage 49 000 kg, atterrissage '
                              '42 000 kg. Le bilan initial respecte ces trois plafonds de masse, sans prouver la '
                              'conformité des performances ou du centrage. À carburant inchangé, la charge '
                              'ajoutée ne peut pas dépasser la plus petite marge restante : 1 000, 1 200 et 200 '
                              'kg respectivement. La limite d’atterrissage restreint donc l’ajout à 200 kg. Des '
                              'limites opérationnelles peuvent être plus restrictives que les maxima '
                              'structuraux.\n'
                              '\n'
                              '### Trouver la contrainte qui commande la décision\n'
                              '\n'
                              'Écrire les trois inégalités plutôt que d’additionner les marges. Une charge '
                              'supplémentaire p, à carburant bloc, roulage et trajet inchangés, impose p ≤ 1 000 '
                              'kg, p ≤ 1 200 kg et p ≤ 200 kg. Il faut satisfaire les trois simultanément, donc '
                              '**p ≤ 200 kg**. Une moyenne de ces marges n’a pas de sens opérationnel.\n'
                              '\n'
                              '**Sensibilité au carburant :** si l’on ajoute séparément 400 kg de carburant '
                              'bloc, avec mêmes consommations, la ZFM reste 38 000 kg, le décollage passe à 48 '
                              '200 kg et l’atterrissage à 42 200 kg. Le décollage respecte 49 000 kg, mais '
                              'l’arrivée dépasse 42 000 kg de 200 kg. Il ne faut pas pour autant retirer du '
                              'carburant au hasard : gardez les réserves exigées, puis refaites le bilan.\n'
                              '\n'
                              '**Autre exemple :** DOM 30 000 kg, charge 7 500 kg, bloc 10 000 kg, roulage 200 '
                              'kg, trajet 6 000 kg, mêmes plafonds. ZFM 37 500, décollage 47 300, arrivée 41 300 '
                              'kg ; marges 1 500, 1 700 et 700 kg. On peut donc ajouter au plus **700 kg** de '
                              'charge : c’est l’atterrissage qui limite.\n'
                              '\n'
                              '### Ajouter une limite de performance au bilan\n'
                              '\n'
                              'Reprenez l’exemple à 7 500 kg de charge : la masse au décollage est de 47 300 kg. '
                              'Si la piste ou la température du jour limitent le décollage à 47 600 kg, la marge '
                              'tombe à **300 kg**, moins que les 700 kg permis par les maxima structuraux. Au '
                              'décollage, la limite à retenir est la plus faible de deux valeurs : le maximum '
                              'structural et la limite de performance.\n'
                              '\n'
                              'Les questions supposent que la consommation ne change pas. En réalité, un avion '
                              'plus lourd consomme davantage : il faut recalculer le carburant du trajet.',
                   'content_en': 'Limits for the example: maximum ZFM 39,000 kg, take-off 49,000 kg, landing '
                                 '42,000 kg. The initial balance satisfies these three mass ceilings without '
                                 'establishing performance or CG compliance. With unchanged fuel quantities, '
                                 'added traffic load cannot exceed the smallest remaining margin: 1,000, 1,200 '
                                 'and 200 kg respectively. Landing mass therefore limits the addition to 200 kg. '
                                 'Operational limits may be more restrictive than structural maxima.\n'
                                 '\n'
                                 '### Find the constraint that controls the decision\n'
                                 '\n'
                                 'Write the three inequalities instead of adding margins. Additional traffic '
                                 'load p, with unchanged block, taxi and trip fuel, requires p ≤ 1,000 kg, p ≤ '
                                 '1,200 kg and p ≤ 200 kg. All must hold together, so **p ≤ 200 kg**. Averaging '
                                 'the margins has no operational meaning.\n'
                                 '\n'
                                 '**Fuel sensitivity:** separately adding 400 kg of block fuel with unchanged '
                                 'consumption keeps ZFM at 38,000 kg, raises take-off to 48,200 kg and landing '
                                 'to 42,200 kg. Take-off meets 49,000 kg, but arrival exceeds 42,000 kg by 200 '
                                 'kg. That does not mean taking off fuel at random: keep the required reserves, '
                                 'then redo the balance.\n'
                                 '\n'
                                 '**Another example:** DOM 30,000 kg, traffic load 7,500 kg, block 10,000 kg, '
                                 'taxi 200 kg, trip 6,000 kg, same ceilings. ZFM 37,500, take-off 47,300, '
                                 'arrival 41,300 kg; margins 1,500, 1,700 and 700 kg. At most **700 kg** of load '
                                 'can therefore be added: landing is the limiting stage.\n'
                                 '\n'
                                 '### Add a performance limit to the balance\n'
                                 '\n'
                                 'Return to the example with 7,500 kg of load: the take-off mass is 47,300 kg. '
                                 'If the runway or the temperature of the day limits take-off to 47,600 kg, the '
                                 'margin drops to **300 kg**, less than the 700 kg allowed by the structural '
                                 'maxima. At take-off, the limit to use is the lower of two values: the '
                                 'structural maximum and the performance limit.\n'
                                 '\n'
                                 'The questions assume that consumption does not change. In reality, a heavier '
                                 'aircraft burns more: the trip fuel must be recalculated.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 031',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_031_001_C03',
                   'title': 'Recalculer le centrage après consommation',
                   'title_en': 'Recalculate CG after fuel burn',
                   'content': 'Exemple : masse 10 000 kg, centrage à 5,00 m du datum ; moment total 50 000 kg·m. '
                              'Consommer 1 000 kg de carburant au bras constant 6,00 m retire 6 000 kg·m. Le '
                              'nouveau centrage est 44 000 / 9 000 = 4,889 m : il avance, car la masse retirée '
                              'était derrière le centrage initial. Le sens du déplacement dépend du bras du '
                              'réservoir et de l’ordre dans lequel on vide les réservoirs.\n'
                              '\n'
                              '### Prévoir le sens avant de calculer\n'
                              '\n'
                              'Ici, les bras augmentent vers l’arrière. Au départ, 10 000 × 5 = 50 000 kg·m. '
                              'Retirer 1 000 kg à 6 m laisse 44 000 kg·m et 9 000 kg. Le nouveau CG 4,8889… m '
                              'est inférieur à 5 m, ce qui confirme le déplacement vers l’avant attendu.\n'
                              '\n'
                              '**Contre-exemple :** repartir du même état initial mais retirer les 1 000 kg au '
                              'bras 4 m. Le nouveau CG est (50 000 − 4 000)/9 000 = **5,1111 m** : il recule. La '
                              'consommation ne fait donc pas toujours avancer le CG. Il faut connaître le '
                              'réservoir, son bras et la séquence de consommation.\n'
                              '\n'
                              'Sur un avion réel, le bras d’un réservoir peut changer avec la quantité restante '
                              ': utilisez la table du manuel. Vérifiez aussi le centrage en cours de vol : un '
                              'départ et une arrivée dans les limites ne prouvent pas que tout le vol y reste.\n'
                              '\n'
                              '### Combiner chargement et consommation\n'
                              '\n'
                              '**Exemple :** état initial 12 000 kg au CG 5 m, soit 60 000 kg·m. Déplacer 300 kg '
                              'du bras 7 m au bras 4 m enlève 900 kg·m sans changer la masse. Consommer ensuite '
                              '1 000 kg au bras constant 6 m enlève 1 000 kg et 6 000 kg·m. Totaux finaux : 11 '
                              '000 kg et 53 100 kg·m ; CG = **4,827 m** arrondi.\n'
                              '\n'
                              'Une ligne par modification évite de soustraire la charge déplacée de la masse '
                              'totale ou d’oublier son ancien moment. Pour plusieurs réservoirs, sommer '
                              'séparément les masses et les moments consommés ; le bras moyen du carburant '
                              'retiré peut être en avant, en arrière ou exactement au CG initial. Un centrage '
                              'final correct ne dispense pas de contrôler les étapes intermédiaires.',
                   'content_en': 'Example: mass 10,000 kg, CG 5.00 m from datum; total moment 50,000 kg·m. '
                                 'Burning 1,000 kg fuel at constant arm 6.00 m removes 6,000 kg·m. New CG is '
                                 '44,000 / 9,000 = 4.889 m: it moves forward because the removed mass was aft of '
                                 'the initial CG. The direction of the shift depends on the arm of the tank and '
                                 'on the order in which the tanks are used.\n'
                                 '\n'
                                 '### Predict direction before calculating\n'
                                 '\n'
                                 'Here, arms increase aft. Initially, 10,000 × 5 = 50,000 kg·m. Removing 1,000 '
                                 'kg at 6 m leaves 44,000 kg·m and 9,000 kg. New CG 4.8889… m is below 5 m, '
                                 'confirming the expected forward movement.\n'
                                 '\n'
                                 '**Counterexample:** start from the same initial condition but remove 1,000 kg '
                                 'at arm 4 m. New CG is (50,000 − 4,000)/9,000 = **5.1111 m**: it moves aft. '
                                 'Fuel burn therefore does not always move CG forward. Tank, arm and consumption '
                                 'sequence must be known.\n'
                                 '\n'
                                 'On a real aircraft, the arm of a tank may change with the quantity remaining: '
                                 'use the table in the manual. Also check the CG during the flight: a departure '
                                 'and an arrival within limits do not prove that the whole flight stays within '
                                 'them.\n'
                                 '\n'
                                 '### Combine loading and consumption\n'
                                 '\n'
                                 '**Example:** initial state 12,000 kg at CG 5 m, giving 60,000 kg·m. Moving 300 '
                                 'kg from arm 7 m to 4 m removes 900 kg·m without changing mass. Then burning '
                                 '1,000 kg at constant arm 6 m removes 1,000 kg and 6,000 kg·m. Final totals: '
                                 '11,000 kg and 53,100 kg·m; CG = **4.827 m** rounded.\n'
                                 '\n'
                                 'One entry per change prevents subtracting moved load from total mass or '
                                 'forgetting its old moment. For multiple tanks, add consumed masses and moments '
                                 'separately; average arm of removed fuel may be forward of, aft of or exactly '
                                 'at initial CG. A correct final CG does not remove the need to check the '
                                 'intermediate stages.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 031',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_031_001_C04',
                   'title': 'Exprimer le centrage en pourcentage de corde',
                   'title_en': 'Express CG as percentage MAC',
                   'content': 'La position en pourcentage de corde aérodynamique moyenne (MAC) vaut 100 × (bras '
                              'du CG − LEMAC) / longueur de la MAC. LEMAC est le bras du bord d’attaque de cette '
                              'corde. Exemple : CG 5,00 m, bord d’attaque 4,00 m, MAC 4,00 m : 25 %. Un centrage '
                              'à 4,80 m donne 20 %. Comparer masse et centrage à l’enveloppe applicable à chaque '
                              'phase, pas uniquement au départ. Vérifiez aussi que les limites lues sont celles '
                              'de la configuration de l’avion.\n'
                              '\n'
                              '### Vérifier une conversion dans les deux sens\n'
                              '\n'
                              'À 25 %MAC, retrouver le bras : 4,00 + 0,25 × 4,00 = **5,00 m**. Le pourcentage '
                              'décrit une position à l’intérieur d’une corde de référence ; il ne représente pas '
                              'une fraction de la longueur totale de l’avion. Une valeur de 20 signifie 20 %, '
                              'soit 0,20 dans la formule inverse.\n'
                              '\n'
                              '**Autre exemple :** bord d’attaque à 3,20 m, MAC de 2 m, CG à 3,70 m. Le résultat '
                              'vaut 100 × 0,50/2 = **25 %**, mais le bras n’est pas 5 m. Un même pourcentage sur '
                              'deux avions ou deux références ne prouve donc pas une même position en mètres.\n'
                              '\n'
                              'Avant de conclure, contrôlez les unités, le datum et la masse à laquelle vous '
                              'lisez l’enveloppe.\n'
                              '\n'
                              '### Lire une enveloppe et vérifier la séquence\n'
                              'L’enveloppe des questions autorise une masse de 8 000 à 12 000 kg. La limite '
                              'arrière est de 35 %MAC ; la limite avant est une droite, de 15 % à 8 000 kg '
                              'jusqu’à 25 % à 12 000 kg. Un point situé sur une limite est admis.\n'
                              '\n'
                              'Pour une masse intermédiaire M, limite avant = 15 + (M − 8 000)/4 000 × 10, '
                              'exprimée en points de pourcentage. À 9 500 kg, elle vaut 18,75 %MAC. Un CG à 22 % '
                              'est dans les limites ; un CG à 18 % est trop avant. Lire la limite à la masse du '
                              'point, pas à la masse initiale ni à la seule valeur minimale 15 %.\n'
                              '\n'
                              "Tracer les états successifs dans le même repère. Si une séquence consomme d'abord "
                              'du carburant situé en avant du CG puis du carburant arrière, un déplacement '
                              "temporaire vers l'arrière peut être suivi d'un retour. Deux extrémités à "
                              "l'intérieur ne prouvent donc pas l'acceptabilité de l'état intermédiaire. À "
                              'chaque étape, recalculez la masse, le moment, le bras, le %MAC, puis les limites '
                              'à cette masse.\n'
                              '\n'
                              '**À vous :** à 11 000 kg, quelle est la limite avant ? 22,5 %MAC. Un point à 21 % '
                              'est hors limites, même si la masse est permise. N’arrondissez qu’à la fin : un '
                              'arrondi trop tôt peut faire entrer dans l’enveloppe un point qui n’y est pas.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 031 comporte 25 questions en 75 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'CG as a percentage of mean aerodynamic chord (MAC) is 100 × (CG arm − LEMAC) / '
                                 'MAC length. LEMAC is the arm of the leading edge of this chord. Example: CG '
                                 '5.00 m, leading edge 4.00 m, MAC 4.00 m: 25%. A CG at 4.80 m gives 20%. Check '
                                 'mass and CG against the envelope applicable to every phase, not just '
                                 'departure. Also check that the limits you read are those for the aircraft’s '
                                 'configuration.\n'
                                 '\n'
                                 '### Check a conversion in both directions\n'
                                 '\n'
                                 'At 25% MAC, recover the arm: 4.00 + 0.25 × 4.00 = **5.00 m**. The percentage '
                                 'describes position along a reference chord; it is not a fraction of total '
                                 'aircraft length. A value of 20 means 20%, or 0.20 in the inverse formula.\n'
                                 '\n'
                                 '**Another example:** leading edge 3.20 m, MAC length 2 m, CG 3.70 m. The '
                                 'result is 100 × 0.50/2 = **25%**, but the arm is not 5 m. The same percentage '
                                 'on different aircraft or references therefore does not establish the same '
                                 'position in metres.\n'
                                 '\n'
                                 'Before concluding, check the units, the datum and the mass at which you read '
                                 'the envelope.\n'
                                 '\n'
                                 '### Read an envelope and check the sequence\n'
                                 'The envelope used in the questions permits a mass from 8,000 to 12,000 kg. The '
                                 'aft limit is 35% MAC; the forward limit is a straight line, from 15% at 8,000 '
                                 'kg to 25% at 12,000 kg. A point lying on a limit is allowed.\n'
                                 '\n'
                                 'At intermediate mass M, forward limit = 15 + (M − 8,000)/4,000 × 10 in '
                                 'percentage points. At 9,500 kg it is 18.75% MAC. A CG at 22% is within limits; '
                                 "a CG at 18% is too far forward. Read the limit at the point's actual mass, not "
                                 'the initial mass or only the minimum value of 15%.\n'
                                 '\n'
                                 'Plot successive states on the same axes. Burning fuel forward of CG and then '
                                 'aft fuel can produce a temporary aft movement followed by return. Two '
                                 'endpoints inside therefore do not prove an acceptable intermediate state. At '
                                 'each stage, recalculate the mass, the moment, the arm, the %MAC, then the '
                                 'limits at that mass.\n'
                                 '\n'
                                 '**Your turn:** at 11,000 kg, what is the forward limit? 22.5% MAC. A point at '
                                 '21% is outside the limits, even though the mass is permitted. Round only at '
                                 'the end: rounding too early may bring into the envelope a point that is not '
                                 'inside it.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 031 has 25 questions in 75 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 031',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_031_001_C01',
                    'concept_title': 'Distinguer les étapes du bilan',
                    'level': 3,
                    'question': 'La masse à vide en ordre d’exploitation (DOM) d’un avion est de 28 000 kg. Vous '
                                'embarquez 6 500 kg de charge marchande et 9 000 kg de carburant. Quelle est la '
                                'masse sans carburant (ZFM) ?',
                    'question_en': 'The dry operating mass (DOM) of an aircraft is 28,000 kg. You load 6,500 kg '
                                   'of traffic load and 9,000 kg of fuel. What is the zero fuel mass (ZFM)?',
                    'options': ['34 500 kg', '43 500 kg', '28 000 kg', '37 000 kg'],
                    'options_en': ['34,500 kg', '43,500 kg', '28,000 kg', '37,000 kg'],
                    'correct_answer': '34 500 kg',
                    'explanation': 'ZFM = DOM + charge marchande = 28 000 + 6 500 = 34 500 kg. Trouver 43 500 '
                                   'kg, c’est ajouter aussi le carburant ; 37 000 kg, c’est ajouter le carburant '
                                   'à la place de la charge. 28 000 kg est la DOM, sans passagers ni fret.',
                    'explanation_en': 'ZFM = DOM + traffic load = 28,000 + 6,500 = 34,500 kg. Finding 43,500 kg '
                                      'means adding the fuel as well; 37,000 kg means adding the fuel instead of '
                                      'the load. 28,000 kg is the DOM, without passengers or cargo.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C01',
                    'concept_title': 'Distinguer les étapes du bilan',
                    'level': 3,
                    'question': 'DOM 28 000 kg, charge marchande 6 500 kg, carburant bloc 9 000 kg, dont 150 kg '
                                'pour le roulage. Quelle est la masse au parking, avant le roulage ?',
                    'question_en': 'DOM 28,000 kg, traffic load 6,500 kg, block fuel 9,000 kg, including 150 kg '
                                   'for taxi. What is the ramp mass, before taxi?',
                    'options': ['43 350 kg', '43 650 kg', '34 500 kg', '43 500 kg'],
                    'options_en': ['43,350 kg', '43,650 kg', '34,500 kg', '43,500 kg'],
                    'correct_answer': '43 500 kg',
                    'explanation': 'Le carburant bloc est tout le carburant utilisable à bord au parking, '
                                   'roulage compris : 28 000 + 6 500 + 9 000 = 43 500 kg. Retirer déjà les 150 '
                                   'kg du roulage donne 43 350 kg, la masse au décollage ; les ajouter une '
                                   'seconde fois donne 43 650 kg. 34 500 kg est la ZFM.',
                    'explanation_en': 'Block fuel is all the usable fuel on board at the stand, taxi included: '
                                      '28,000 + 6,500 + 9,000 = 43,500 kg. Subtracting the 150 kg of taxi fuel '
                                      'already gives 43,350 kg, the take-off mass; adding it a second time gives '
                                      '43,650 kg. 34,500 kg is the ZFM.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C01',
                    'concept_title': 'Distinguer les étapes du bilan',
                    'level': 3,
                    'question': 'DOM 28 000 kg, charge marchande 6 500 kg, carburant bloc 9 000 kg. Le roulage '
                                'consomme 150 kg. Quelle est la masse au décollage ?',
                    'question_en': 'DOM 28,000 kg, traffic load 6,500 kg, block fuel 9,000 kg. Taxi burns 150 '
                                   'kg. What is the take-off mass?',
                    'options': ['43 200 kg', '43 650 kg', '43 350 kg', '43 500 kg'],
                    'options_en': ['43,200 kg', '43,650 kg', '43,350 kg', '43,500 kg'],
                    'correct_answer': '43 350 kg',
                    'explanation': 'Masse au parking : 28 000 + 6 500 + 9 000 = 43 500 kg. Le roulage brûle 150 '
                                   'kg : 43 500 − 150 = 43 350 kg au décollage. Retirer le roulage deux fois '
                                   'donne 43 200 kg ; l’ajouter au lieu de le retirer, 43 650 kg. 43 500 kg est '
                                   'encore la masse au parking.',
                    'explanation_en': 'Ramp mass: 28,000 + 6,500 + 9,000 = 43,500 kg. Taxi burns 150 kg: 43,500 '
                                      '− 150 = 43,350 kg at take-off. Subtracting taxi twice gives 43,200 kg; '
                                      'adding it instead of subtracting it, 43,650 kg. 43,500 kg is still the '
                                      'ramp mass.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C01',
                    'concept_title': 'Distinguer les étapes du bilan',
                    'level': 3,
                    'question': 'Un avion a brûlé 150 kg de carburant au roulage et décolle à 43 350 kg. Il '
                                'consommera 5 500 kg pendant le trajet. Quelle sera sa masse à l’atterrissage ?',
                    'question_en': 'An aircraft has burned 150 kg of fuel during taxi and takes off at 43,350 '
                                   'kg. It will burn 5,500 kg during the trip. What will its landing mass be?',
                    'options': ['43 200 kg', '37 850 kg', '37 700 kg', '38 000 kg'],
                    'options_en': ['43,200 kg', '37,850 kg', '37,700 kg', '38,000 kg'],
                    'correct_answer': '37 850 kg',
                    'explanation': '43 350 − 5 500 = 37 850 kg. Le roulage a eu lieu avant le décollage : il '
                                   'n’est déjà plus compté dans les 43 350 kg. Le retirer encore donne 37 700 kg '
                                   '; le rajouter, 38 000 kg. 43 200 kg ne retire que le roulage et oublie le '
                                   'trajet.',
                    'explanation_en': '43,350 − 5,500 = 37,850 kg. Taxi took place before take-off: it is no '
                                      'longer counted in the 43,350 kg. Subtracting it again gives 37,700 kg; '
                                      'adding it back, 38,000 kg. 43,200 kg subtracts just the taxi fuel and '
                                      'forgets the trip.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C02',
                    'concept_title': 'Vérifier chaque limitation',
                    'level': 3,
                    'question': 'Masses prévues : ZFM 34 500 kg, décollage 43 350 kg, atterrissage 37 850 kg. '
                                'Maxima : ZFM 36 000 kg, décollage 45 000 kg, atterrissage 39 000 kg. On ajoute '
                                '1 400 kg de fret sans changer le carburant. Quelle limite est dépassée ?',
                    'question_en': 'Planned masses: ZFM 34,500 kg, take-off 43,350 kg, landing 37,850 kg. '
                                   'Maxima: ZFM 36,000 kg, take-off 45,000 kg, landing 39,000 kg. 1,400 kg of '
                                   'cargo is added without changing the fuel. Which limit is exceeded?',
                    'options': ['Atterrissage de 250 kg',
                                'ZFM de 100 kg',
                                'Décollage de 250 kg',
                                'Aucun dépassement'],
                    'options_en': ['Landing by 250 kg', 'ZFM by 100 kg', 'Take-off by 250 kg', 'No exceedance'],
                    'correct_answer': 'Atterrissage de 250 kg',
                    'explanation': 'Le fret alourdit l’avion à toutes les étapes : ZFM 35 900 kg, décollage 44 '
                                   '750 kg, atterrissage 39 250 kg. Seul l’atterrissage dépasse son maximum : 39 '
                                   '250 − 39 000 = 250 kg. Pour la ZFM et le décollage, 100 et 250 kg sont au '
                                   'contraire les marges qui restent. Une marge au décollage ne compense pas un '
                                   'dépassement à l’atterrissage.',
                    'explanation_en': 'The cargo makes the aircraft heavier at every stage: ZFM 35,900 kg, '
                                      'take-off 44,750 kg, landing 39,250 kg. Landing alone exceeds its maximum: '
                                      '39,250 − 39,000 = 250 kg. For the ZFM and take-off, 100 and 250 kg are on '
                                      'the contrary the margins that remain. A margin at take-off does not make '
                                      'up for an exceedance at landing.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C02',
                    'concept_title': 'Vérifier chaque limitation',
                    'level': 3,
                    'question': 'DOM 28 000 kg, charge marchande 6 500 kg, carburant bloc 9 000 kg, roulage 150 '
                                'kg, trajet 5 500 kg. Maxima structuraux : ZFM 36 000 kg, décollage 45 000 kg, '
                                'atterrissage 39 000 kg. Aujourd’hui, les performances limitent le décollage à '
                                '43 800 kg. Combien de fret pouvez-vous ajouter au plus, sans changer le '
                                'carburant ?',
                    'question_en': 'DOM 28,000 kg, traffic load 6,500 kg, block fuel 9,000 kg, taxi 150 kg, trip '
                                   '5,500 kg. Structural maxima: ZFM 36,000 kg, take-off 45,000 kg, landing '
                                   '39,000 kg. Today, performance limits take-off to 43,800 kg. How much cargo '
                                   'can you add at most, without changing the fuel?',
                    'options': ['1 150 kg', '1 500 kg', '1 650 kg', '450 kg'],
                    'options_en': ['1,150 kg', '1,500 kg', '1,650 kg', '450 kg'],
                    'correct_answer': '450 kg',
                    'explanation': 'Masses prévues : ZFM 34 500 kg, décollage 43 350 kg, atterrissage 37 850 kg. '
                                   'Marges : 1 500 kg sur la ZFM, 1 650 kg sur le maximum structural au '
                                   'décollage, 1 150 kg à l’atterrissage et 43 800 − 43 350 = 450 kg sur les '
                                   'performances. La plus petite commande : 450 kg. Répondre 1 150 kg, c’est '
                                   'oublier la limite de performance.',
                    'explanation_en': 'Planned masses: ZFM 34,500 kg, take-off 43,350 kg, landing 37,850 kg. '
                                      'Margins: 1,500 kg on the ZFM, 1,650 kg on the structural take-off '
                                      'maximum, 1,150 kg at landing and 43,800 − 43,350 = 450 kg on performance. '
                                      'The smallest one governs: 450 kg. Answering 1,150 kg means forgetting the '
                                      'performance limit.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C02',
                    'concept_title': 'Vérifier chaque limitation',
                    'level': 3,
                    'question': 'ZFM 34 500 kg, carburant bloc 9 000 kg, roulage 150 kg, trajet 5 500 kg. Vous '
                                'demandez 1 600 kg de carburant en plus ; les consommations ne changent pas. '
                                'Maxima : ZFM 36 000 kg, décollage 45 000 kg, atterrissage 39 000 kg. Combien de '
                                'charge faut-il débarquer au minimum ?',
                    'question_en': 'ZFM 34,500 kg, block fuel 9,000 kg, taxi 150 kg, trip 5,500 kg. You ask for '
                                   '1,600 kg of extra fuel; consumption does not change. Maxima: ZFM 36,000 kg, '
                                   'take-off 45,000 kg, landing 39,000 kg. What is the minimum load to be taken '
                                   'off?',
                    'options': ['1 150 kg', '1 600 kg', '450 kg', '50 kg'],
                    'options_en': ['1,150 kg', '1,600 kg', '450 kg', '50 kg'],
                    'correct_answer': '450 kg',
                    'explanation': 'Avec le supplément, le décollage passe à 44 950 kg, encore sous 45 000, et '
                                   'l’atterrissage à 44 950 − 5 500 = 39 450 kg, soit 450 kg de trop. Il faut '
                                   'donc débarquer 450 kg. 50 kg est la marge qui reste au décollage ; 1 150 kg '
                                   'était la marge à l’atterrissage avant le supplément. Débarquer 1 600 kg, '
                                   'autant que le carburant ajouté, serait excessif.',
                    'explanation_en': 'With the extra fuel, take-off goes to 44,950 kg, still below 45,000, and '
                                      'landing to 44,950 − 5,500 = 39,450 kg, i.e. 450 kg too much. So 450 kg '
                                      'must be taken off. 50 kg is the margin that remains at take-off; 1,150 kg '
                                      'was the landing margin before the extra fuel. Taking off 1,600 kg, as '
                                      'much as the fuel added, would be excessive.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C02',
                    'concept_title': 'Vérifier chaque limitation',
                    'level': 3,
                    'question': 'Il reste 1 500 kg de marge sur la ZFM, 1 650 kg au décollage et 1 150 kg à '
                                'l’atterrissage. Combien de charge peut-on ajouter au plus, sans changer le '
                                'carburant ?',
                    'question_en': 'There is a margin of 1,500 kg on the ZFM, 1,650 kg at take-off and 1,150 kg '
                                   'at landing. How much load can be added at most, without changing the fuel?',
                    'options': ['4 300 kg', '1 150 kg', '1 500 kg', '1 650 kg'],
                    'options_en': ['4,300 kg', '1,150 kg', '1,500 kg', '1,650 kg'],
                    'correct_answer': '1 150 kg',
                    'explanation': 'Chaque kilogramme ajouté augmente les trois masses à la fois : c’est la plus '
                                   'petite marge qui commande, 1 150 kg. Avec 1 500 ou 1 650 kg, l’atterrissage '
                                   'dépasserait son maximum. Additionner les marges pour trouver 4 300 kg n’a '
                                   'pas de sens : la même charge les utilise toutes les trois.',
                    'explanation_en': 'Every kilogram added increases all three masses at once: the smallest '
                                      'margin governs, 1,150 kg. With 1,500 or 1,650 kg, landing would exceed '
                                      'its maximum. Adding the margins to find 4,300 kg makes no sense: the same '
                                      'load uses all three.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C02',
                    'concept_title': 'Vérifier chaque limitation',
                    'level': 3,
                    'question': 'La masse prévue au décollage est de 47 800 kg. Le maximum structural est de 49 '
                                '000 kg et la limite de performance du jour de 46 500 kg. Que faut-il faire ?',
                    'question_en': 'The planned take-off mass is 47,800 kg. The structural maximum is 49,000 kg '
                                   'and today’s performance limit 46,500 kg. What should be done?',
                    'options': ['Alléger l’avion d’au moins 1 300 kg',
                                'Rien : la masse est sous le maximum structural',
                                'Alléger l’avion d’au moins 2 500 kg',
                                'Alléger l’avion d’au moins 1 200 kg'],
                    'options_en': ['Lighten the aircraft by at least 1,300 kg',
                                   'Nothing: the mass is below the structural maximum',
                                   'Lighten the aircraft by at least 2,500 kg',
                                   'Lighten the aircraft by at least 1,200 kg'],
                    'correct_answer': 'Alléger l’avion d’au moins 1 300 kg',
                    'explanation': 'Au décollage, la plus faible des deux limites s’applique, ici celle de '
                                   'performance : 47 800 − 46 500 = 1 300 kg à retirer. Le maximum structural '
                                   'est respecté, mais il ne garantit ni la distance de piste ni la pente de '
                                   'montée. 1 200 kg est la marge sous ce maximum, 2 500 kg l’écart entre les '
                                   'deux limites : ni l’un ni l’autre n’est le dépassement.',
                    'explanation_en': 'At take-off, the lower of the two limits applies, here the performance '
                                      'one: 47,800 − 46,500 = 1,300 kg to be removed. The structural maximum is '
                                      'met, but it guarantees neither the runway distance nor the climb '
                                      'gradient. 1,200 kg is the margin below this maximum, 2,500 kg the '
                                      'difference between the two limits: neither is the exceedance.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C03',
                    'concept_title': 'Recalculer le centrage après consommation',
                    'level': 3,
                    'question': 'Un avion de 10 000 kg a son centre de gravité à 5,00 m du datum. On déplace 200 '
                                'kg du bras 7,00 m au bras 3,00 m, puis le vol consomme 1 000 kg de carburant au '
                                'bras 6,00 m. Où se trouve le centre de gravité à la fin ?',
                    'question_en': 'An aircraft of 10,000 kg has its centre of gravity 5.00 m from the datum. '
                                   '200 kg is moved from arm 7.00 m to arm 3.00 m, then the flight burns 1,000 '
                                   'kg of fuel at arm 6.00 m. Where is the centre of gravity at the end?',
                    'options': ['4,889 m', '4,320 m', '4,978 m', '4,800 m'],
                    'options_en': ['4.889 m', '4.320 m', '4.978 m', '4.800 m'],
                    'correct_answer': '4,800 m',
                    'explanation': 'Moment au départ : 10 000 × 5,00 = 50 000 kg·m. Déplacement : 200 × (3 − 7) '
                                   '= −800 kg·m ; carburant : −1 000 × 6 = −6 000 kg·m. Il reste 43 200 kg·m '
                                   'pour 9 000 kg : 4,800 m. Oublier le déplacement donne 4,889 m ; garder 10 '
                                   '000 kg, 4,320 m ; inverser le sens du déplacement, 4,978 m.',
                    'explanation_en': 'Initial moment: 10,000 × 5.00 = 50,000 kg·m. Shift: 200 × (3 − 7) = −800 '
                                      'kg·m; fuel: −1,000 × 6 = −6,000 kg·m. That leaves 43,200 kg·m for 9,000 '
                                      'kg: 4.800 m. Forgetting the shift gives 4.889 m; keeping 10,000 kg, 4.320 '
                                      'm; reversing the direction of the shift, 4.978 m.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/mass-balance-method.svg',
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C03',
                    'concept_title': 'Recalculer le centrage après consommation',
                    'level': 3,
                    'question': 'Un avion de 10 000 kg a son centre de gravité à 4,90 m du datum. Le vol '
                                'consomme 500 kg de carburant au bras 5,00 m et 500 kg au bras 3,00 m. Où se '
                                'trouve le centre de gravité à la fin ?',
                    'question_en': 'An aircraft of 10,000 kg has its centre of gravity 4.90 m from the datum. '
                                   'The flight burns 500 kg of fuel at arm 5.00 m and 500 kg at arm 3.00 m. '
                                   'Where is the centre of gravity at the end?',
                    'options': ['5,111 m', '4,500 m', '5,000 m', '4,900 m'],
                    'options_en': ['5.111 m', '4.500 m', '5.000 m', '4.900 m'],
                    'correct_answer': '5,000 m',
                    'explanation': 'Moment au départ : 10 000 × 4,90 = 49 000 kg·m. Carburant : 500 × 5,00 + 500 '
                                   '× 3,00 = 4 000 kg·m. Il reste 45 000 kg·m pour 9 000 kg : 5,000 m. Le '
                                   'carburant brûlé était en moyenne à 4,00 m, devant le centre de gravité, qui '
                                   'recule donc. Croire que les deux réservoirs se compensent donne 4,900 m ; '
                                   'garder 10 000 kg, 4,500 m ; compter tout le carburant au bras 3,00 m, 5,111 '
                                   'm.',
                    'explanation_en': 'Initial moment: 10,000 × 4.90 = 49,000 kg·m. Fuel: 500 × 5.00 + 500 × '
                                      '3.00 = 4,000 kg·m. That leaves 45,000 kg·m for 9,000 kg: 5.000 m. The '
                                      'fuel burned was on average at 4.00 m, forward of the centre of gravity, '
                                      'which therefore moves aft. Believing that the two tanks cancel out gives '
                                      '4.900 m; keeping 10,000 kg, 4.500 m; counting all the fuel at arm 3.00 m, '
                                      '5.111 m.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/mass-balance-method.svg',
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C03',
                    'concept_title': 'Recalculer le centrage après consommation',
                    'level': 3,
                    'question': 'D’après l’enveloppe jointe, que dire d’un avion de 10 000 kg centré à 19 %MAC ?',
                    'question_en': 'According to the attached envelope, what can be said of an aircraft of '
                                   '10,000 kg with its CG at 19% MAC?',
                    'options': ['Masse admise, CG six points de pourcentage trop avant',
                                'Masse admise, CG un point de pourcentage trop avant',
                                'Masse admise, CG dans les limites',
                                'Masse admise, CG un point de pourcentage trop arrière'],
                    'options_en': ['Mass permitted, CG six percentage points too far forward',
                                   'Mass permitted, CG one percentage point too far forward',
                                   'Mass permitted, CG within limits',
                                   'Mass permitted, CG one percentage point too far aft'],
                    'correct_answer': 'Masse admise, CG un point de pourcentage trop avant',
                    'explanation': '10 000 kg est à mi-chemin entre 8 000 et 12 000 kg : la limite avant y vaut '
                                   '15 + 0,5 × 10 = 20 %. À 19 %, le centre de gravité est un point trop avant. '
                                   'Lire 15 %, la limite à 8 000 kg, ferait croire qu’il est dans les limites ; '
                                   'lire 25 %, celle de 12 000 kg, donnerait six points d’écart. La limite '
                                   'arrière, 35 %, est loin.',
                    'explanation_en': '10,000 kg is halfway between 8,000 and 12,000 kg: the forward limit there '
                                      'is 15 + 0.5 × 10 = 20%. At 19%, the centre of gravity is one point too '
                                      'far forward. Reading 15%, the limit at 8,000 kg, would suggest that it is '
                                      'within limits; reading 25%, that of 12,000 kg, would give a difference of '
                                      'six points. The aft limit, 35%, is far away.',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/atpl-031-001-envelope.svg',
                    'explanation_illustration': '/illustrations/atpl-031-001-envelope.svg',
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C03',
                    'concept_title': 'Recalculer le centrage après consommation',
                    'level': 3,
                    'question': 'Un avion de 10 000 kg a son centre de gravité à 4,60 m (LEMAC 4 m, MAC 2 m). Il '
                                'consomme d’abord 1 000 kg au bras 2 m, puis 1 000 kg au bras 7 m. D’après '
                                'l’enveloppe jointe, quand est-il hors limites ?',
                    'question_en': 'An aircraft of 10,000 kg has its centre of gravity at 4.60 m (LEMAC 4 m, MAC '
                                   '2 m). It first burns 1,000 kg at arm 2 m, then 1,000 kg at arm 7 m. '
                                   'According to the attached envelope, when is it outside the limits?',
                    'options': ['Seulement après le premier réservoir',
                                'Seulement au départ',
                                'Seulement à la fin',
                                'À aucun moment'],
                    'options_en': ['Only after the first tank',
                                   'Only at the start',
                                   'Only at the end',
                                   'At no time'],
                    'correct_answer': 'Seulement après le premier réservoir',
                    'explanation': 'Au départ : (4,60 − 4)/2 = 30 %, dans les limites. Après le premier '
                                   'réservoir : (46 000 − 2 000)/9 000 = 4,889 m, soit 44,4 %, au-delà de la '
                                   'limite arrière de 35 %. À la fin : (44 000 − 7 000)/8 000 = 4,625 m, soit '
                                   '31,25 %, dans les limites. Ne contrôler que le départ et la fin aurait caché '
                                   'ce dépassement.',
                    'explanation_en': 'At the start: (4.60 − 4)/2 = 30%, within limits. After the first tank: '
                                      '(46,000 − 2,000)/9,000 = 4.889 m, i.e. 44.4%, beyond the aft limit of '
                                      '35%. At the end: (44,000 − 7,000)/8,000 = 4.625 m, i.e. 31.25%, within '
                                      'limits. Checking just the start and the end would have hidden this '
                                      'exceedance.',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/atpl-031-001-envelope.svg',
                    'explanation_illustration': '/illustrations/atpl-031-001-envelope.svg',
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C04',
                    'concept_title': 'Exprimer le centrage en pourcentage de corde',
                    'level': 3,
                    'question': 'Le centre de gravité est à 3,65 m du datum. Le bord d’attaque de la corde '
                                'aérodynamique moyenne (LEMAC) est à 3,00 m et cette corde (MAC) mesure 2,60 m. '
                                'Quel est le centrage en %MAC ?',
                    'question_en': 'The centre of gravity is 3.65 m from the datum. The leading edge of the mean '
                                   'aerodynamic chord (LEMAC) is at 3.00 m and this chord (MAC) is 2.60 m long. '
                                   'What is the CG in %MAC?',
                    'options': ['17,8 %', '65 %', '21,7 %', '25 %'],
                    'options_en': ['17.8%', '65%', '21.7%', '25%'],
                    'correct_answer': '25 %',
                    'explanation': 'Le centre de gravité est à 3,65 − 3,00 = 0,65 m derrière le bord d’attaque. '
                                   'Rapporté à la longueur de la corde : 0,65/2,60 = 25 %. Diviser par le bras '
                                   'du bord d’attaque donne 21,7 %, par celui du centre de gravité 17,8 %. '
                                   'Répondre 65 %, c’est oublier de diviser par la corde.',
                    'explanation_en': 'The centre of gravity is 3.65 − 3.00 = 0.65 m behind the leading edge. '
                                      'Related to the length of the chord: 0.65/2.60 = 25%. Dividing by the arm '
                                      'of the leading edge gives 21.7%, by that of the centre of gravity 17.8%. '
                                      'Answering 65% means forgetting to divide by the chord.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'},
                   {'concept_id': 'ATPL_031_001_C04',
                    'concept_title': 'Exprimer le centrage en pourcentage de corde',
                    'level': 3,
                    'question': 'Un avion de 9 000 kg a un moment total de 41 400 kg·m (LEMAC 4 m, MAC 2 m). Où '
                                'se situe-t-il dans l’enveloppe jointe ?',
                    'question_en': 'An aircraft of 9,000 kg has a total moment of 41,400 kg·m (LEMAC 4 m, MAC 2 '
                                   'm). Where does it lie in the attached envelope?',
                    'options': ['CG 30 %MAC, trop avant pour une limite avant à 35 %',
                                'CG 15 %MAC, trop avant pour une limite avant à 17,5 %',
                                'CG 30 %MAC, dans les limites 17,5–35 % de cette masse',
                                'CG 60 %MAC, trop arrière pour une limite arrière à 35 %'],
                    'options_en': ['CG 30% MAC, too far forward for a 35% forward limit',
                                   'CG 15% MAC, too far forward for a 17.5% forward limit',
                                   "CG 30% MAC, within this mass's 17.5–35% limits",
                                   'CG 60% MAC, too far aft for a 35% aft limit'],
                    'correct_answer': 'CG 30 %MAC, dans les limites 17,5–35 % de cette masse',
                    'explanation': 'Bras : 41 400/9 000 = 4,60 m ; centrage : (4,60 − 4)/2 = 30 %MAC. À 9 000 '
                                   'kg, la limite avant vaut 15 + (1 000/4 000) × 10 = 17,5 % et la limite '
                                   'arrière 35 % : le point est dans l’enveloppe. Diviser 0,60 par LEMAC donne '
                                   '15 % ; oublier de diviser par la corde, 60 %. Les 35 % sont une limite '
                                   'arrière : un centrage de 30 % est du bon côté.',
                    'explanation_en': 'Arm: 41,400/9,000 = 4.60 m; CG: (4.60 − 4)/2 = 30% MAC. At 9,000 kg, the '
                                      'forward limit is 15 + (1,000/4,000) × 10 = 17.5% and the aft limit 35%: '
                                      'the point is inside the envelope. Dividing 0.60 by LEMAC gives 15%; '
                                      'forgetting to divide by the chord, 60%. The 35% value is an aft limit: a '
                                      'CG at 30% is on the right side of it.',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/atpl-031-001-envelope.svg',
                    'explanation_illustration': '/illustrations/atpl-031-001-envelope.svg',
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:031'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 031'}]}
    save(data)
