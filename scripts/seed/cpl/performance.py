"""Authored FR/EN teaching content: worked method and independent applications."""
from shared.authoring import save

def build():
    data = {'metadata': {'module_id': 'CPL_032_001',
                  'program': 'CPL',
                  'subject': 'performance',
                  'chapter_title': 'Performances : tableaux et marges',
                  'chapter_title_en': 'Performance: tables and margins',
                  'reference_checked_on': '2026-09-29',
                  'learning_objective': 'Interpoler dans un tableau à deux entrées, appliquer chaque correction une '
                                        'seule fois et comparer la distance obtenue à la bonne distance disponible.',
                  'learning_objective_en': 'Interpolate in a two-way table, apply each correction only once and '
                                           'compare the result with the right distance available.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Proportions et pourcentages',
                                    'Altitude-pression et température',
                                    'Roulement au sol et hauteur écran'],
                  'exam_subject': '032',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                  'official_subject_format': {'questions': 28,
                                              'minutes': 75,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — performances, principes techniques',
                               'url': 'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'CPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['CPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/cpl-032-001.svg',
                                   'title': 'Interpoler deux fois',
                                   'title_en': 'Interpolate twice',
                                   'subtitle': 'D’abord la température sur chaque ligne, puis l’altitude entre les '
                                               'deux résultats.',
                                   'subtitle_en': 'First the temperature on each line, then the altitude between the '
                                                  'two results.',
                                   'alt': 'Quatre distances aux coins d’un tableau : 500 et 600 m à 0 ft, 650 et 780 '
                                          'm à 2 000 ft, pour 10 et 30 °C. À 25 °C on trouve 575 m et 747,5 m ; à '
                                          '500 ft, environ 618 m.',
                                   'alt_en': 'Four distances at the corners of a table: 500 and 600 m at 0 ft, 650 '
                                             'and 780 m at 2,000 ft, for 10 and 30 °C. At 25 °C they give 575 m and '
                                             '747.5 m; at 500 ft, about 618 m.'}},
     'concepts': [{'concept_id': 'CPL_032_001_C01',
                   'title': 'Lire les conditions',
                   'title_en': 'Read the conditions',
                   'content': 'Une distance lue dans le manuel n’est valable que pour les conditions du tableau : '
                              'masse, configuration, altitude-pression, température, vent et piste. Distinguer le '
                              'roulement au sol et la distance de décollage jusqu’à 50 ft, la hauteur de passage de '
                              'l’écran. Les exemples de ce cours utilisent un même tableau, valable sur piste sèche, '
                              'horizontale, sans vent, à masse et configuration fixées. La distance jusqu’à 50 ft y '
                              'est de 500 m à 0 ft et 10 °C, 600 m à 0 ft et 30 °C, 650 m à 2 000 ft et 10 °C, 780 m '
                              'à 2 000 ft et 30 °C. Ce n’est pas le tableau d’un avion réel.\n'
                              '\n'
                              '### Lecture guidée des données\n'
                              '\n'
                              'Pour 0 ft et 25 °C, restez sur la ligne 0 ft et encadrez 25 °C par les colonnes 10 et '
                              '30 °C : les cases utiles sont 500 et 600 m. La ligne 2 000 ft donnerait aussi un '
                              'résultat, mais pour une autre altitude.\n'
                              '\n'
                              'Avant tout calcul, noter : type de distance, masse/configuration supposées, '
                              'altitude-pression, température et corrections déjà incluses. Le roulement s’arrête à '
                              'l’envol ; la distance jusqu’à 50 ft comprend également une phase en vol. Deux valeurs '
                              'en mètres ne mesurent donc pas forcément la même chose. S’il manque une donnée, '
                              'cherchez-la : ne supposez pas qu’elle est standard.\n'
                              '\n'
                              '**Altitude-pression :** c’est l’altitude lue avec un calage de 1 013 hPa. Elle vaut '
                              'l’altitude du terrain + (1 013 − QNH) × 30 ft environ. À 1 200 ft avec un QNH de 1 '
                              '003 hPa : 1 200 + 300 = 1 500 ft. Un QNH bas l’augmente, un QNH haut la réduit.\n'
                              '\n'
                              'Le schéma en tête de page montre l’exemple d’interpolation résolu plus loin : 500 ft '
                              'et 25 °C.',
                   'content_en': 'A distance read in the manual applies only to the table conditions: mass, '
                                 'configuration, pressure altitude, temperature, wind and runway. Distinguish the '
                                 'ground roll from the take-off distance to 50 ft, the screen height. The examples '
                                 'in this course use one table, valid for a dry, level runway, no wind, and fixed '
                                 'mass and configuration. The distance to 50 ft is 500 m at 0 ft and 10 °C, 600 m at '
                                 '0 ft and 30 °C, 650 m at 2,000 ft and 10 °C, 780 m at 2,000 ft and 30 °C. It is '
                                 'not the table of a real aircraft.\n'
                                 '\n'
                                 '### Guided reading of the inputs\n'
                                 '\n'
                                 'For 0 ft and 25 °C, stay on the 0 ft row and bracket 25 °C with the 10 and 30 °C '
                                 'columns: the relevant cells are 500 and 600 m. The 2,000 ft row would also give a '
                                 'result, but for another altitude.\n'
                                 '\n'
                                 'Before calculating, record distance type, assumed mass/configuration, pressure '
                                 'altitude, temperature and corrections already included. Ground roll ends at '
                                 'lift-off; distance to 50 ft also includes an airborne segment. Two values in '
                                 'metres therefore do not necessarily measure the same thing. If a value is missing, '
                                 'look for it: do not assume it is standard.\n'
                                 '\n'
                                 '**Pressure altitude:** this is the altitude read with a 1,013 hPa setting. It '
                                 'equals aerodrome elevation + (1,013 − QNH) × about 30 ft. At 1,200 ft with a QNH '
                                 'of 1,003 hPa: 1,200 + 300 = 1,500 ft. A low QNH increases it, a high QNH reduces '
                                 'it.\n'
                                 '\n'
                                 'The diagram at the top of the page shows the interpolation example solved further '
                                 'on: 500 ft and 25 °C.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 032',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_032_001_C02',
                   'title': 'Interpoler dans deux directions',
                   'title_en': 'Interpolate in two directions',
                   'content': 'Interpoler, c’est estimer une valeur entre deux cases du tableau, en proportion de la '
                              'position entre les deux. On interpole la température sur chaque ligne, puis '
                              'l’altitude entre les deux résultats, ou l’inverse. On reste toujours à l’intérieur du '
                              'tableau : après la dernière colonne ou la dernière ligne, n’extrapolez pas, sauf si '
                              'le manuel donne une méthode. Et si le manuel demande autre chose, par exemple de '
                              'prendre la case la plus défavorable, suivez-le.\n'
                              '\n'
                              '### Méthode détaillée et contrôle indépendant\n'
                              '\n'
                              'Entre y0 et y1 associés à x0 et x1, calculer f = (x − x0)/(x1 − x0), puis y = y0 + f '
                              '× (y1 − y0). La fraction f n’a pas d’unité et reste entre 0 et 1 pour une '
                              'interpolation.\n'
                              '\n'
                              'Pour 500 ft et 25 °C :\n'
                              '\n'
                              '1. Fraction de température : (25 − 10)/(30 − 10) = 0,75.\n'
                              '2. À 0 ft : 500 + 0,75 × 100 = 575 m.\n'
                              '3. À 2 000 ft : 650 + 0,75 × 130 = 747,5 m.\n'
                              '4. Fraction d’altitude : 500/2 000 = 0,25.\n'
                              '5. Distance : 575 + 0,25 × (747,5 − 575) = 618,125 m.\n'
                              '\n'
                              'Pour contrôler, interpoler d’abord l’altitude : à 500 ft, 537,5 m par 10 °C et 645 m '
                              'par 30 °C. Puis 537,5 + 0,75 × (645 − 537,5) = 618,125 m : même résultat. Il doit '
                              'toujours rester entre les valeurs qui l’encadrent.\n'
                              '\n'
                              '**Application autonome :** déterminer la distance à 500 ft / 15 °C avant de lire la '
                              'solution. Les deux fractions valent 0,25 : 525 m à 0 ft et 682,5 m à 2 000 ft donnent '
                              '**564,375 m**. Une moyenne simple serait fausse : elle n’est valable qu’à '
                              'mi-intervalle.\n'
                              '\n'
                              '### Passer à un autre tableau\n'
                              'Devant un nouveau tableau, calculez les deux fractions et appliquez chacune à son '
                              'axe. La moyenne des quatre cases n’est juste qu’au milieu des deux intervalles.\n'
                              '\n'
                              '**Autre tableau :** à 0 ft, 400 m par 0 °C et 480 m par 20 °C ; à 2 000 ft, 560 m et '
                              '680 m. À 500 ft et 10 °C, les valeurs intermédiaires sont 440 et 620 m ; la fraction '
                              'd’altitude, 0,25, donne 485 m. La moyenne des quatre cases, 530 m, serait la distance '
                              'à 1 000 ft, pas à 500 ft.',
                   'content_en': 'Interpolating means estimating a value between two cells of the table, in '
                                 'proportion to the position between them. Interpolate temperature on each row, then '
                                 'altitude between the two results, or the other way round. Always stay inside the '
                                 'table: beyond the last column or row, do not extrapolate unless the manual gives a '
                                 'method. And if the manual asks for something else, such as using the most '
                                 'unfavourable cell, follow it.\n'
                                 '\n'
                                 '### Detailed method and independent cross-check\n'
                                 '\n'
                                 'Between y0 and y1 associated with x0 and x1, calculate f = (x − x0)/(x1 − x0), '
                                 'then y = y0 + f × (y1 − y0). Fraction f is dimensionless and stays between 0 and 1 '
                                 'for interpolation.\n'
                                 '\n'
                                 'For 500 ft and 25 °C:\n'
                                 '\n'
                                 '1. Temperature fraction: (25 − 10)/(30 − 10) = 0.75.\n'
                                 '2. At 0 ft: 500 + 0.75 × 100 = 575 m.\n'
                                 '3. At 2,000 ft: 650 + 0.75 × 130 = 747.5 m.\n'
                                 '4. Altitude fraction: 500/2,000 = 0.25.\n'
                                 '5. Distance: 575 + 0.25 × (747.5 − 575) = 618.125 m.\n'
                                 '\n'
                                 'Cross-check by interpolating altitude first: at 500 ft, 537.5 m at 10 °C and 645 m '
                                 'at 30 °C. Then 537.5 + 0.75 × (645 − 537.5) = 618.125 m: same result. It must '
                                 'always stay between the values that bracket it.\n'
                                 '\n'
                                 '**Independent application:** find distance at 500 ft / 15 °C before reading the '
                                 'solution. Both fractions are 0.25: 525 m at 0 ft and 682.5 m at 2,000 ft give '
                                 '**564.375 m**. A simple average would be wrong: it only works at halfway points.\n'
                                 '\n'
                                 '### Transfer to another table\n'
                                 'With a new table, calculate both fractions and apply each one to its own axis. The '
                                 'average of the four cells is right only at the middle of both intervals.\n'
                                 '\n'
                                 '**Another table:** at 0 ft, 400 m at 0 °C and 480 m at 20 °C; at 2,000 ft, 560 m '
                                 'and 680 m. At 500 ft and 10 °C, the intermediate values are 440 and 620 m; the '
                                 'altitude fraction, 0.25, gives 485 m. The average of the four cells, 530 m, would '
                                 'be the distance at 1,000 ft, not at 500 ft.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 032',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_032_001_C03',
                   'title': 'Appliquer les corrections',
                   'title_en': 'Apply corrections',
                   'content': 'N’appliquez que les corrections demandées, dans l’ordre du manuel. Exemple : 564,375 '
                              'm × 1,15 = 649,03 m, soit 650 m au mètre supérieur. En transport commercial, certains '
                              'facteurs sont imposés : pour un avion de classe B (à hélices, 5 700 kg et 9 sièges '
                              'passagers au plus), 1,25 fois la distance de décollage doit tenir dans la TORA '
                              '(distance de roulement utilisable au décollage). Si la piste a un prolongement '
                              'd’arrêt ou un prolongement dégagé, on compare la distance elle-même à la TORA, 1,15 '
                              'fois à la TODA (distance utilisable au décollage) et 1,3 fois à l’ASDA (distance '
                              'utilisable pour l’accélération-arrêt), selon CAT.POL.A.305. Deux facteurs successifs '
                              'se multiplient : 1,10 × 1,20 = 1,32, et non 1,30. Ne comptez pas deux fois une '
                              'correction déjà incluse.\n'
                              '\n'
                              '### Identifier l’origine d’une erreur\n'
                              '\n'
                              'Gardez les décimales jusqu’à la fin. 649,03 arrondi au plus proche donne 649 m ; « au '
                              'mètre supérieur » donne 650 m. Une distance nécessaire s’arrondit vers le haut, une '
                              'distance disponible vers le bas.\n'
                              '\n'
                              'Sur une distance de 600 m, appliquer 1,10 puis 1,20 donne 660 m puis 792 m. '
                              'Additionner les pourcentages donnerait 780 m : cette erreur oublie que la seconde '
                              'correction agit sur une base déjà augmentée. Vérifier également que le tableau '
                              'n’inclut pas déjà le facteur considéré. Une donnée de piste sèche ne devient pas une '
                              'donnée de piste mouillée avec un facteur inventé.\n'
                              '\n'
                              '### Savoir ce qui est déjà inclus\n'
                              'Une distance peut déjà contenir une correction alors qu’une autre reste à appliquer. '
                              'Exemple : 610 m incluent déjà le facteur de surface 1,10 ; il reste 1,05 pour une '
                              'pente montante de 1 % : 640,5 m, soit 641 m au mètre supérieur. Multiplier encore par '
                              '1,10 compterait deux fois la surface. Notez toujours « valeur du tableau → '
                              'corrections incluses → correction restante → arrondi ».\n'
                              '\n'
                              'Multiplier et ajouter ne sont pas la même opération : « multiplier par 1,10 puis '
                              'ajouter 30 m » sur 500 m donne 580 m ; ajouter avant multiplier donnerait 583 m. On '
                              'suit l’ordre donné par le manuel.',
                   'content_en': 'Apply only the corrections required, in the manual’s order. Example: 564.375 m × '
                                 '1.15 = 649.03 m, i.e. 650 m rounded up. In commercial air transport, some factors '
                                 'are mandatory: for a class B aeroplane (propeller-driven, at most 5,700 kg and 9 '
                                 'passenger seats), 1.25 times the take-off distance must fit within TORA (take-off '
                                 'run available). If the runway has a stopway or a clearway, the distance itself is '
                                 'compared with TORA, 1.15 times with TODA (take-off distance available) and 1.3 '
                                 'times with ASDA (accelerate-stop distance available), under CAT.POL.A.305. Two '
                                 'successive factors multiply: 1.10 × 1.20 = 1.32, not 1.30. Do not count a '
                                 'correction already included a second time.\n'
                                 '\n'
                                 '### Identify the source of an error\n'
                                 '\n'
                                 'Keep the decimals until the end. 649.03 rounded to nearest gives 649 m; “rounded '
                                 'up” gives 650 m. A required distance is rounded up, an available distance is '
                                 'rounded down.\n'
                                 '\n'
                                 'For a 600 m distance, applying 1.10 then 1.20 gives 660 m then 792 m. Adding the '
                                 'percentages gives 780 m: this error ignores that the second correction acts on an '
                                 'already increased base. Also check whether the table already includes the factor. '
                                 'Dry-runway data does not become wet-runway data through an invented factor.\n'
                                 '\n'
                                 '### Know what is already included\n'
                                 'A distance may already contain one correction while another still has to be '
                                 'applied. Example: 610 m already includes the 1.10 surface factor; 1.05 remains for '
                                 'a 1% upslope: 640.5 m, i.e. 641 m rounded up. Multiplying by 1.10 again would '
                                 'count the surface twice. Always note “table value → corrections included → '
                                 'remaining correction → rounding”.\n'
                                 '\n'
                                 'Multiplying and adding are not the same operation: “multiply by 1.10 then add 30 '
                                 'm” applied to 500 m gives 580 m; adding before multiplying gives 583 m. Follow the '
                                 'order given in the manual.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 032',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_032_001_C04',
                   'title': 'Comparer et décider',
                   'title_en': 'Compare and decide',
                   'content': 'Comparez des distances de même nature : le roulement au décollage avec la TORA '
                              '(distance de roulement utilisable au décollage), la distance de décollage jusqu’à 50 '
                              'ft avec la TODA (distance utilisable au décollage), la distance d’atterrissage avec '
                              'la LDA (distance utilisable à l’atterrissage). Exemple : 650 m nécessaires pour 800 m '
                              'de TODA laissent 150 m de marge ; cela ne dit rien des obstacles. Quand '
                              'l’altitude-densité augmente, l’avion roule plus longtemps et monte moins bien ; un '
                              'vent de face raccourcit le roulement, et le manuel chiffre son effet. Refaites le '
                              'calcul après un changement de masse, de vent ou de piste.\n'
                              '\n'
                              '### Conclure clairement\n'
                              '\n'
                              'Une marge de 150 m représente 18,75 % des 800 m disponibles, mais environ 23,1 % des '
                              '650 m nécessaires : dites toujours de quoi vous prenez le pourcentage. Avec 820 m '
                              'nécessaires, il manque 20 m : le décollage est impossible dans ces conditions, même '
                              'si le déficit paraît petit.\n'
                              '\n'
                              'Une autre piste, même aussi longue, peut avoir une pente, un vent ou des obstacles '
                              'différents : refaites le calcul. Si votre distance contient déjà une correction qui '
                              'ne vaut plus, divisez d’abord par l’ancien facteur, puis multipliez par le nouveau. '
                              'Exemple : 570 m avec × 0,95 pour le vent de face font 570/0,95 = 600 m sans vent ; '
                              'avec × 1,10 pour un vent arrière, 660 m.\n'
                              '\n'
                              '**Relief dans l’axe :** la pente nécessaire est la hauteur restant à gagner divisée '
                              'par la distance horizontale. Un sommet à 415 ft au-dessus de la piste, à 1,5 NM du '
                              'passage des 50 ft, demande (415 − 50)/(1,5 × 6 080) = 4,0 %, sans aucune marge. '
                              'Comparez-la à la pente de montée du manuel.\n'
                              '\n'
                              'Avant le quiz, expliquez avec vos mots pourquoi une distance à 0 ft ne dépend pas de '
                              'la ligne 2 000 ft, pourquoi les facteurs se multiplient et pourquoi une marge sur la '
                              'TODA ne suffit pas à autoriser le décollage. Pour un vrai vol, n’utilisez que le '
                              'manuel de votre avion.',
                   'content_en': 'Compare like with like: the take-off run with TORA (take-off run available), the '
                                 'take-off distance to 50 ft with TODA (take-off distance available), the landing '
                                 'distance with LDA (landing distance available). Example: 650 m required for a TODA '
                                 'of 800 m leaves a 150 m margin; this says nothing about obstacles. When density '
                                 'altitude increases, the aircraft rolls for longer and climbs less well; a headwind '
                                 'shortens the ground roll, and the manual quantifies its effect. Redo the '
                                 'calculation after a change of mass, wind or runway.\n'
                                 '\n'
                                 '### Conclude clearly\n'
                                 '\n'
                                 'A 150 m margin is 18.75% of the 800 m available, but about 23.1% of the 650 m '
                                 'required: always say what the percentage is taken from. With 820 m required, you '
                                 'are 20 m short: the take-off is not possible in these conditions, even if the '
                                 'shortfall looks small.\n'
                                 '\n'
                                 'Another runway, even if just as long, may have a different slope, wind or '
                                 'obstacles: redo the calculation. If your distance already includes a correction '
                                 'that no longer applies, first divide by the old factor, then multiply by the new '
                                 'one. Example: 570 m with × 0.95 for the headwind is 570/0.95 = 600 m in still air; '
                                 'with × 1.10 for a tailwind, 660 m.\n'
                                 '\n'
                                 '**High ground on the centreline:** the gradient needed is the height still to be '
                                 'gained divided by the horizontal distance. A summit 415 ft above the runway, 1.5 '
                                 'NM from the point where 50 ft is passed, requires (415 − 50)/(1.5 × 6,080) = 4.0%, '
                                 'with no margin at all. Compare it with the climb gradient in the manual.\n'
                                 '\n'
                                 'Before the quiz, explain in your own words why a distance at 0 ft does not depend '
                                 'on the 2,000 ft row, why factors multiply and why a margin on TODA is not enough '
                                 'to authorise take-off. For a real flight, use only your aircraft’s manual.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 032',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_032_001_C01',
                    'concept_title': 'Lire les conditions',
                    'level': 3,
                    'question': 'À 0 ft d’altitude-pression, le manuel donne une distance de décollage jusqu’à 50 ft '
                                'de 500 m par 10 °C et de 600 m par 30 °C. Quelle distance prévoyez-vous par 14 °C, '
                                'en interpolant ?',
                    'question_en': 'At a pressure altitude of 0 ft, the manual gives a take-off distance to 50 ft of '
                                   '500 m at 10 °C and 600 m at 30 °C. What distance do you predict at 14 °C, by '
                                   'interpolation?',
                    'options': ['520 m', '504 m', '550 m', '580 m'],
                    'options_en': ['520 m', '504 m', '550 m', '580 m'],
                    'correct_answer': '520 m',
                    'explanation': 'Fraction de température : (14 − 10)/(30 − 10) = 0,2 ; 500 + 0,2 × 100 = 520 m. '
                                   '550 est la moyenne des deux cases, juste seulement à 20 °C ; 580 part de la '
                                   'mauvaise extrémité (0,8 au lieu de 0,2) ; 504 ajoute 1 m par degré.',
                    'explanation_en': 'Temperature fraction: (14 − 10)/(30 − 10) = 0.2; 500 + 0.2 × 100 = 520 m. 550 '
                                      'is the average of the two cells, right only at 20 °C; 580 starts from the '
                                      'wrong end (0.8 instead of 0.2); 504 adds 1 m per degree.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C02',
                    'concept_title': 'Interpoler dans deux directions',
                    'level': 3,
                    'question': 'À 2 000 ft d’altitude-pression, le manuel donne une distance de décollage jusqu’à '
                                '50 ft de 650 m par 10 °C et de 780 m par 30 °C. Quelle distance prévoyez-vous par '
                                '26 °C, en interpolant ?',
                    'question_en': 'At a pressure altitude of 2,000 ft, the manual gives a take-off distance to 50 '
                                   'ft of 650 m at 10 °C and 780 m at 30 °C. What distance do you predict at 26 °C, '
                                   'by interpolation?',
                    'options': ['676 m', '715 m', '730 m', '754 m'],
                    'options_en': ['676 m', '715 m', '730 m', '754 m'],
                    'correct_answer': '754 m',
                    'explanation': 'Fraction de température : (26 − 10)/(30 − 10) = 0,8 ; 650 + 0,8 × 130 = 754 m. '
                                   '715 est la moyenne des deux cases, juste seulement à 20 °C ; 676 part de la '
                                   'mauvaise extrémité (0,2 au lieu de 0,8) ; 730 prend l’écart de la ligne 0 ft, '
                                   '100 m, au lieu de 130 m.',
                    'explanation_en': 'Temperature fraction: (26 − 10)/(30 − 10) = 0.8; 650 + 0.8 × 130 = 754 m. 715 '
                                      'is the average of the two cells, right only at 20 °C; 676 starts from the '
                                      'wrong end (0.2 instead of 0.8); 730 uses the difference of the 0 ft row, 100 '
                                      'm, instead of 130 m.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C02',
                    'concept_title': 'Interpoler dans deux directions',
                    'level': 3,
                    'question': 'Distance de décollage jusqu’à 50 ft : à 0 ft d’altitude-pression, 500 m par 10 °C '
                                'et 600 m par 30 °C ; à 2 000 ft, 650 m par 10 °C et 780 m par 30 °C. Quelle '
                                'distance prévoyez-vous à 1 500 ft et 15 °C, en interpolant, au mètre le plus proche '
                                '?',
                    'question_en': 'Take-off distance to 50 ft: at a pressure altitude of 0 ft, 500 m at 10 °C and '
                                   '600 m at 30 °C; at 2,000 ft, 650 m at 10 °C and 780 m at 30 °C. What distance do '
                                   'you predict at 1,500 ft and 15 °C, by interpolation, to the nearest metre?',
                    'options': ['683 m', '618 m', '643 m', '633 m'],
                    'options_en': ['683 m', '618 m', '643 m', '633 m'],
                    'correct_answer': '643 m',
                    'explanation': 'Par 15 °C (fraction 0,25) : 525 m à 0 ft et 682,5 m à 2 000 ft. À 1 500 ft '
                                   '(fraction 0,75) : 525 + 0,75 × 157,5 = 643 m. 683 s’arrête à la ligne 2 000 ft, '
                                   '633 est la moyenne des quatre cases et 618 échange les deux fractions.',
                    'explanation_en': 'At 15 °C (fraction 0.25): 525 m at 0 ft and 682.5 m at 2,000 ft. At 1,500 ft '
                                      '(fraction 0.75): 525 + 0.75 × 157.5 = 643 m. 683 stops at the 2,000 ft row, '
                                      '633 is the average of the four cells and 618 swaps the two fractions.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C02',
                    'concept_title': 'Interpoler dans deux directions',
                    'level': 3,
                    'question': 'Le tableau de décollage du manuel va de 0 à 2 000 ft d’altitude-pression et de 10 à '
                                '30 °C, sans autre méthode. Dans quel cas pouvez-vous y interpoler votre distance ? '
                                'Prenez 30 ft par hPa.',
                    'question_en': 'The manual’s take-off table runs from 0 to 2,000 ft of pressure altitude and '
                                   'from 10 to 30 °C, with no other method. In which case can you interpolate your '
                                   'distance from it? Use 30 ft per hPa.',
                    'options': ['Terrain à 1 800 ft, QNH 1 003 hPa, 35 °C',
                                'Terrain à 1 900 ft, QNH 1 023 hPa, 25 °C',
                                'Terrain à 1 900 ft, QNH 1 003 hPa, 25 °C',
                                'Terrain à 1 800 ft, QNH 1 023 hPa, 35 °C'],
                    'options_en': ['Aerodrome at 1,800 ft, QNH 1,003 hPa, 35 °C',
                                   'Aerodrome at 1,900 ft, QNH 1,023 hPa, 25 °C',
                                   'Aerodrome at 1,900 ft, QNH 1,003 hPa, 25 °C',
                                   'Aerodrome at 1,800 ft, QNH 1,023 hPa, 35 °C'],
                    'correct_answer': 'Terrain à 1 900 ft, QNH 1 023 hPa, 25 °C',
                    'explanation': 'Avec un QNH de 1 023 hPa, l’altitude-pression est de 1 900 − 10 × 30 = 1 600 ft '
                                   ': ce point est dans le tableau, et 25 °C aussi. Avec 1 003 hPa, elle monte à 1 '
                                   '900 + 300 = 2 200 ft, hors du tableau : c’est l’erreur de celui qui lit '
                                   'l’altitude du terrain ou inverse la correction. À 35 °C, on sort par la '
                                   'température, quelle que soit l’altitude : rien ne garantit que la distance '
                                   'augmente au même rythme au-delà de 30 °C.',
                    'explanation_en': 'With a QNH of 1,023 hPa, pressure altitude is 1,900 − 10 × 30 = 1,600 ft: '
                                      'this point is inside the table, and so is 25 °C. With 1,003 hPa, it rises to '
                                      '1,900 + 300 = 2,200 ft, outside the table: this is the error of reading the '
                                      'aerodrome elevation or reversing the correction. At 35 °C, the temperature is '
                                      'outside the table, whatever the altitude: nothing guarantees that the '
                                      'distance keeps increasing at the same rate beyond 30 °C.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C01',
                    'concept_title': 'Lire les conditions',
                    'level': 3,
                    'question': 'Le manuel donne 620 m de roulement au décollage et 930 m de distance jusqu’à 50 ft. '
                                'À quoi correspondent les 310 m d’écart ?',
                    'question_en': 'The manual gives a take-off ground roll of 620 m and a distance to 50 ft of 930 '
                                   'm. What do the 310 m in between correspond to?',
                    'options': ['Au trajet en l’air, de l’envol au passage des 50 ft',
                                'À l’accélération, du lâcher des freins à la rotation',
                                'À l’arrêt de l’avion, après une panne avant l’envol',
                                'À la marge réglementaire, ajoutée par le manuel'],
                    'options_en': ['To the airborne segment, from lift-off to 50 ft',
                                   'To the acceleration, from brake release to rotation',
                                   'To stopping the aircraft, after a failure before lift-off',
                                   'To the regulatory margin, added by the manual'],
                    'correct_answer': 'Au trajet en l’air, de l’envol au passage des 50 ft',
                    'explanation': 'Le roulement s’arrête à l’envol ; la distance jusqu’à 50 ft comprend en plus le '
                                   'trajet en l’air. L’accélération au sol fait déjà partie des 620 m. L’arrêt après '
                                   'une panne relève de l’accélération-arrêt, une autre distance. Les facteurs '
                                   'réglementaires s’appliquent ensuite, au résultat du tableau.',
                    'explanation_en': 'The ground roll ends at lift-off; the distance to 50 ft also includes the '
                                      'airborne segment. Acceleration on the ground is already part of the 620 m. '
                                      'Stopping after a failure belongs to the accelerate-stop distance, which is '
                                      'another one. Regulatory factors are applied afterwards, to the table result.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C03',
                    'concept_title': 'Appliquer les corrections',
                    'level': 3,
                    'question': 'Votre calcul donne 606 m sur piste en dur. Sur herbe sèche, le manuel demande de '
                                'multiplier par 1,20, puis d’arrondir au mètre supérieur. Quelle distance '
                                'retenez-vous sur herbe ?',
                    'question_en': 'Your calculation gives 606 m on a paved runway. On dry grass, the manual '
                                   'requires multiplying by 1.20, then rounding up to the next metre. What distance '
                                   'do you use on grass?',
                    'options': ['727 m', '757 m', '758 m', '728 m'],
                    'options_en': ['727 m', '757 m', '758 m', '728 m'],
                    'correct_answer': '728 m',
                    'explanation': '606 × 1,20 = 727,2 m, soit 728 m au mètre supérieur. 727 arrondit au plus proche '
                                   ': la distance serait trop courte de 0,2 m. 757 et 758 viennent de 606/0,80 = '
                                   '757,5 : diviser par 0,80 n’est pas ajouter 20 %. Gardez les décimales jusqu’à la '
                                   'fin.',
                    'explanation_en': '606 × 1.20 = 727.2 m, i.e. 728 m rounded up. 727 rounds to nearest: the '
                                      'distance would be 0.2 m too short. 757 and 758 come from 606/0.80 = 757.5: '
                                      'dividing by 0.80 is not adding 20%. Keep the decimals until the end.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C03',
                    'concept_title': 'Appliquer les corrections',
                    'level': 3,
                    'question': 'Vous devez multiplier une distance par 1,15, puis par 1,20. Quel facteur unique '
                                'donne le même résultat ?',
                    'question_en': 'You must multiply a distance by 1.15, then by 1.20. Which single factor gives '
                                   'the same result?',
                    'options': ['1,05', '1,18', '1,38', '1,35'],
                    'options_en': ['1.05', '1.18', '1.38', '1.35'],
                    'correct_answer': '1,38',
                    'explanation': '1,15 × 1,20 = 1,38. 1,35 additionne les majorations (15 % + 20 %) et oublie que '
                                   'la seconde s’applique à une distance déjà augmentée ; 1,05 les soustrait (20 % − '
                                   '15 %) ; 1,18 est à peu près la moyenne des deux facteurs.',
                    'explanation_en': '1.15 × 1.20 = 1.38. 1.35 adds the increases (15% + 20%) and forgets that the '
                                      'second applies to a distance already increased; 1.05 subtracts them (20% − '
                                      '15%); 1.18 is roughly the average of the two factors.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C03',
                    'concept_title': 'Appliquer les corrections',
                    'level': 3,
                    'question': 'Votre distance de 810 m comprend déjà la correction de surface (× 1,12). Il reste à '
                                'la multiplier par 1,08, puis à arrondir au mètre supérieur. Quelle distance '
                                'obtenez-vous ?',
                    'question_en': 'Your distance of 810 m already includes the surface correction (× 1.12). It '
                                   'still has to be multiplied by 1.08, then rounded up to the next metre. What '
                                   'distance do you get?',
                    'options': ['874 m', '875 m', '980 m', '979 m'],
                    'options_en': ['874 m', '875 m', '980 m', '979 m'],
                    'correct_answer': '875 m',
                    'explanation': '810 × 1,08 = 874,8, soit 875 m au mètre supérieur. 874 coupe les décimales, ce '
                                   'qui raccourcit la distance nécessaire. 979 et 980 viennent de 810 × 1,12 × 1,08 '
                                   '= 979,8 : la correction de surface est alors comptée deux fois, puisque les 810 '
                                   'm la comprennent déjà.',
                    'explanation_en': '810 × 1.08 = 874.8, i.e. 875 m rounded up. 874 drops the decimals, which '
                                      'shortens the distance required. 979 and 980 come from 810 × 1.12 × 1.08 = '
                                      '979.8: the surface correction is then counted twice, since the 810 m already '
                                      'includes it.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C04',
                    'concept_title': 'Comparer et décider',
                    'level': 3,
                    'question': 'Distance de décollage jusqu’à 50 ft : à 0 ft d’altitude-pression, 600 m par 5 °C et '
                                '720 m par 25 °C ; à 2 000 ft, 800 m et 960 m. Vous partez à 1 500 ft par 10 °C : '
                                'interpolez, multipliez par 1,12, puis arrondissez au mètre supérieur. La distance '
                                'utilisable au décollage (TODA) est de 900 m. Quelle est votre marge ?',
                    'question_en': 'Take-off distance to 50 ft: at a pressure altitude of 0 ft, 600 m at 5 °C and '
                                   '720 m at 25 °C; at 2,000 ft, 800 m and 960 m. You depart at 1,500 ft and 10 °C: '
                                   'interpolate, multiply by 1.12, then round up to the next metre. The take-off '
                                   'distance available (TODA) is 900 m. What is your margin?',
                    'options': ['18 m', '37 m', '112 m', '62 m'],
                    'options_en': ['18 m', '37 m', '112 m', '62 m'],
                    'correct_answer': '18 m',
                    'explanation': 'À 10 °C, on est au quart de l’intervalle de température : 630 m à 0 ft et 840 m '
                                   'à 2 000 ft. À 1 500 ft, aux trois quarts de l’intervalle d’altitude : 787,5 m. × '
                                   '1,12 = 882 m, donc 900 − 882 = 18 m de marge. 37 vient de la moyenne des quatre '
                                   'cases, 112 oublie le facteur 1,12 et 62 échange les deux fractions (747,5 × 1,12 '
                                   '= 837,2, soit 838 m).',
                    'explanation_en': '10 °C is a quarter of the way through the temperature interval: 630 m at 0 ft '
                                      'and 840 m at 2,000 ft. 1,500 ft is three quarters of the way through the '
                                      'altitude interval: 787.5 m. × 1.12 = 882 m, so 900 − 882 = 18 m margin. 37 '
                                      'comes from averaging the four cells, 112 omits the 1.12 factor and 62 swaps '
                                      'the two fractions (747.5 × 1.12 = 837.2, i.e. 838 m).',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/cpl-032-001-table.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032'},
                   {'concept_id': 'CPL_032_001_C04',
                    'concept_title': 'Comparer et décider',
                    'level': 3,
                    'question': 'Avec ce tableau, interpolez la distance de décollage jusqu’à 50 ft à 1 500 ft '
                                'd’altitude-pression et 10 °C. Multipliez-la par 1,12, puis par 1,08, et arrondissez '
                                'au mètre supérieur. La TODA est de 950 m. Quel est le résultat ?',
                    'question_en': 'Using this table, interpolate the take-off distance to 50 ft at a pressure '
                                   'altitude of 1,500 ft and 10 °C. Multiply it by 1.12, then by 1.08, and round up '
                                   'to the next metre. TODA is 950 m. What is the result?',
                    'options': ['Marge de 5 m', 'Déficit de 2 m', 'Marge de 68 m', 'Déficit de 3 m'],
                    'options_en': ['5 m margin', '2 m shortfall', '68 m margin', '3 m shortfall'],
                    'correct_answer': 'Déficit de 3 m',
                    'explanation': 'L’interpolation donne 787,5 m (630 m à 0 ft, 840 m à 2 000 ft). 787,5 × 1,12 × '
                                   '1,08 = 952,56, soit 953 m : il manque 3 m. Une marge de 5 m vient de × 1,20 (8 % '
                                   '+ 12 %), un déficit de 2 m d’un arrondi vers le bas, une marge de 68 m de '
                                   'l’oubli de × 1,08. Même de 3 m, un déficit interdit le décollage dans ces '
                                   'conditions.',
                    'explanation_en': 'Interpolation gives 787.5 m (630 m at 0 ft, 840 m at 2,000 ft). 787.5 × 1.12 '
                                      '× 1.08 = 952.56, i.e. 953 m: 3 m short. A 5 m margin comes from × 1.20 (8% + '
                                      '12%), a 2 m shortfall from rounding down, a 68 m margin from omitting × 1.08. '
                                      'Even a 3 m shortfall rules out the take-off in these conditions.',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/cpl-032-001-table.svg',
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032'},
                   {'concept_id': 'CPL_032_001_C04',
                    'concept_title': 'Comparer et décider',
                    'level': 3,
                    'question': 'Un relief se trouve dans l’axe de la piste, à 2 NM du point où l’avion passe 50 ft. '
                                'Son sommet est à 658 ft au-dessus de la piste. Quelle pente de montée faut-il pour '
                                'arriver juste à cette hauteur, sans marge (1 NM = 6 080 ft) ?',
                    'question_en': 'High ground lies on the extended centreline, 2 NM from the point where the '
                                   'aircraft passes 50 ft. Its top is 658 ft above the runway. What climb gradient '
                                   'is needed to just reach that height, with no margin (1 NM = 6,080 ft)?',
                    'options': ['5,4 %', '5,8 %', '5,0 %', '10,0 %'],
                    'options_en': ['5.4%', '5.8%', '5.0%', '10.0%'],
                    'correct_answer': '5,0 %',
                    'explanation': 'Il reste 658 − 50 = 608 ft à gagner sur 2 × 6 080 = 12 160 ft : 608/12 160 = 5,0 '
                                   '%. 5,4 % oublie les 50 ft déjà gagnés, 5,8 % les ajoute au lieu de les '
                                   'retrancher et 10,0 % ne compte qu’un seul mille. Passer 50 ft dans la TODA ne '
                                   'dit rien de cette pente : il faut la comparer à celle du manuel, puis garder une '
                                   'marge.',
                    'explanation_en': '658 − 50 = 608 ft remains to be gained over 2 × 6,080 = 12,160 ft: 608/12,160 '
                                      '= 5.0%. 5.4% forgets the 50 ft already gained, 5.8% adds it instead of '
                                      'subtracting it and 10.0% counts a single mile. Passing 50 ft within TODA says '
                                      'nothing about this gradient: compare it with the one in the manual, then keep '
                                      'a margin.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C01',
                    'concept_title': 'Lire les conditions',
                    'level': 3,
                    'question': 'Vous cherchez la distance de décollage du jour dans le tableau du manuel. Avec '
                                'quelle masse et quelle altitude y entrez-vous ?',
                    'question_en': 'You are looking up today’s take-off distance in the manual’s table. Which mass '
                                   'and which altitude do you use to enter it?',
                    'options': ['Masse maximale certifiée et altitude-pression',
                                'Masse prévue au décollage et altitude-pression',
                                'Masse prévue au décollage et altitude AMSL',
                                'Masse maximale certifiée et altitude AMSL'],
                    'options_en': ['Maximum certificated mass and pressure altitude',
                                   'Planned take-off mass and pressure altitude',
                                   'Planned take-off mass and AMSL altitude',
                                   'Maximum certificated mass and AMSL altitude'],
                    'correct_answer': 'Masse prévue au décollage et altitude-pression',
                    'explanation': 'Le tableau donne la distance pour une masse et une altitude-pression. On prend '
                                   'la masse réelle du jour : la masse maximale donnerait une autre distance, plus '
                                   'longue. L’altitude AMSL, au-dessus du niveau de la mer, diffère de '
                                   'l’altitude-pression dès que le QNH n’est pas de 1 013 hPa. Il faut encore la '
                                   'température, le vent, la configuration et l’état de la piste.',
                    'explanation_en': 'The table gives the distance for a mass and a pressure altitude. Use the '
                                      'actual mass of the day: the maximum mass would give another, longer distance. '
                                      'AMSL altitude, above mean sea level, differs from pressure altitude whenever '
                                      'QNH is not 1,013 hPa. You also need the temperature, the wind, the '
                                      'configuration and the runway condition.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C04',
                    'concept_title': 'Comparer et décider',
                    'level': 3,
                    'question': 'L’altitude-densité augmente. À masse égale, que deviennent les performances de '
                                'décollage ?',
                    'question_en': 'Density altitude increases. At the same mass, what happens to take-off '
                                   'performance?',
                    'options': ['La distance augmente et la pente de montée diminue',
                                'La distance diminue et la pente de montée augmente',
                                'La distance et la pente de montée diminuent',
                                'La distance et la pente de montée augmentent'],
                    'options_en': ['The distance increases and the climb gradient decreases',
                                   'The distance decreases and the climb gradient increases',
                                   'The distance and the climb gradient both decrease',
                                   'The distance and the climb gradient both increase'],
                    'correct_answer': 'La distance augmente et la pente de montée diminue',
                    'explanation': 'L’air est moins dense : pour la même vitesse indiquée, la vitesse vraie est plus '
                                   'élevée, et le moteur comme l’hélice donnent moins de traction. L’avion roule '
                                   'donc plus longtemps et monte moins bien. Le manuel chiffre l’effet.',
                    'explanation_en': 'The air is less dense: for the same indicated airspeed, true airspeed is '
                                      'higher, and both the engine and the propeller give less thrust. The aircraft '
                                      'therefore rolls for longer and climbs less well. The manual quantifies the '
                                      'effect.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C03',
                    'concept_title': 'Appliquer les corrections',
                    'level': 3,
                    'question': 'Le tableau donne 700 m. Le manuel demande de multiplier par 1,10, puis d’ajouter 25 '
                                'm. Quelle distance comparez-vous à la distance disponible ?',
                    'question_en': 'The table gives 700 m. The manual requires multiplying by 1.10, then adding 25 '
                                   'm. What distance do you compare with the distance available?',
                    'options': ['797,5 m', '770 m', '725 m', '795 m'],
                    'options_en': ['797.5 m', '770 m', '725 m', '795 m'],
                    'correct_answer': '795 m',
                    'explanation': '700 × 1,10 + 25 = 795 m. 797,5 ajoute les 25 m avant de multiplier, 770 les '
                                   'oublie et 725 oublie le facteur 1,10. On suit l’ordre donné par le manuel.',
                    'explanation_en': '700 × 1.10 + 25 = 795 m. 797.5 adds the 25 m before multiplying, 770 forgets '
                                      'them and 725 forgets the 1.10 factor. Follow the order given in the manual.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'},
                   {'concept_id': 'CPL_032_001_C04',
                    'concept_title': 'Comparer et décider',
                    'level': 3,
                    'question': 'Votre distance de 630 m comprend déjà la correction du manuel pour 10 kt de vent de '
                                'face (× 0,90). Au roulage, vous recevez une autre piste, identique, mais avec 4 kt '
                                'de vent arrière (× 1,20 selon le manuel). Quelle est la nouvelle distance ?',
                    'question_en': 'Your distance of 630 m already includes the manual’s correction for a 10 kt '
                                   'headwind (× 0.90). While taxiing, you are given another runway, identical but '
                                   'with a 4 kt tailwind (× 1.20 according to the manual). What is the new distance?',
                    'options': ['756 m', '700 m', '840 m', '819 m'],
                    'options_en': ['756 m', '700 m', '840 m', '819 m'],
                    'correct_answer': '840 m',
                    'explanation': 'Il faut d’abord retirer l’ancienne correction : 630/0,90 = 700 m sans vent. Puis '
                                   'on applique la nouvelle : 700 × 1,20 = 840 m. 756 multiplie les 630 m par 1,20 '
                                   'et garde donc le vent de face, 700 s’arrête à la distance sans vent et 819 '
                                   'ajoute 30 % aux 630 m. À longueur de piste égale, il manque peut-être déjà de la '
                                   'place.',
                    'explanation_en': 'First remove the old correction: 630/0.90 = 700 m in still air. Then apply '
                                      'the new one: 700 × 1.20 = 840 m. 756 multiplies the 630 m by 1.20 and so '
                                      'keeps the headwind, 700 stops at the still-air distance and 819 adds 30% to '
                                      'the 630 m. With the same runway length, you may already be short of space.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'}]}
    save(data)
