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
                                   'subtitle': 'D’abord la température sur chaque ligne, puis l’altitude entre '
                                               'les deux résultats.',
                                   'subtitle_en': 'First the temperature on each line, then the altitude '
                                                  'between the two results.',
                                   'alt': 'Quatre distances aux coins d’un tableau : 500 et 600 m à 0 ft, 650 '
                                          'et 780 m à 2 000 ft, pour 10 et 30 °C. À 25 °C on trouve 575 m et '
                                          '747,5 m ; à 500 ft, environ 618 m.',
                                   'alt_en': 'Four distances at the corners of a table: 500 and 600 m at 0 ft, '
                                             '650 and 780 m at 2,000 ft, for 10 and 30 °C. At 25 °C they give '
                                             '575 m and 747.5 m; at 500 ft, about 618 m.'}},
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
                              'facteurs sont imposés : pour un avion de classe B, 1,25 fois la distance de décollage '
                              'doit tenir dans la TORA ; si la piste a un prolongement d’arrêt ou un prolongement '
                              'dégagé, on compare la distance elle-même à la TORA, 1,15 fois à la TODA et 1,3 fois à '
                              'l’ASDA (CAT.POL.A.305). Deux facteurs successifs se multiplient : 1,10 × 1,20 = 1,32, '
                              'et non 1,30. Ne comptez pas deux fois une correction déjà incluse.\n'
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
                                 'are mandatory: for a class B aeroplane, 1.25 times the take-off distance must fit '
                                 'within TORA; if the runway has a stopway or a clearway, the distance itself is '
                                 'compared with TORA, 1.15 times with TODA and 1.3 times with ASDA (CAT.POL.A.305). '
                                 'Two successive factors multiply: 1.10 × 1.20 = 1.32, not 1.30. Do not count a '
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
                              'différents : refaites le calcul. Avant le quiz, expliquez avec vos mots pourquoi une '
                              'distance à 0 ft ne dépend pas de la ligne 2 000 ft, pourquoi les facteurs se '
                              'multiplient et pourquoi une marge sur la TODA ne suffit pas à autoriser le décollage. '
                              'Pour un vrai vol, n’utilisez que le manuel de votre avion.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La '
                              'matière 032 comporte 28 questions en 75 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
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
                                 'obstacles: redo the calculation. Before the quiz, explain in your own words why a '
                                 'distance at 0 ft does not depend on the 2,000 ft row, why factors multiply and why '
                                 'a margin on TODA is not enough to authorise take-off. For a real flight, use only '
                                 'your aircraft’s manual.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject '
                                 '032 has 28 questions in 75 minutes in the cited EASA table. This chapter covers '
                                 'only part of the subject and is not a full paper. EASA framework, including with '
                                 'English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 032',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_032_001_C01',
                    'concept_title': 'Lire les conditions',
                    'level': 3,
                    'question': 'À 0 ft d’altitude-pression, le manuel donne une distance de décollage jusqu’à 50 ft '
                                'de 500 m par 10 °C et de 600 m par 30 °C. Quelle distance prévoyez-vous par 20 °C, '
                                'en interpolant ?',
                    'question_en': 'At a pressure altitude of 0 ft, the manual gives a take-off distance to 50 ft of '
                                   '500 m at 10 °C and 600 m at 30 °C. What distance do you predict at 20 °C, by '
                                   'interpolation?',
                    'options': ['550 m', '500 m', '600 m', '650 m'],
                    'options_en': ['550 m', '500 m', '600 m', '650 m'],
                    'correct_answer': '550 m',
                    'explanation': '20 °C est à mi-chemin entre 10 et 30 °C : 500 + 0,5 × (600 − 500) = 550 m. 500 '
                                   'et 600 sont les valeurs du tableau, sans interpolation ; 650 ajoute la '
                                   'demi-différence à 600 au lieu de 500.',
                    'explanation_en': '20 °C is halfway between 10 and 30 °C: 500 + 0.5 × (600 − 500) = 550 m. 500 '
                                      'and 600 are the table values, without interpolation; 650 adds half the '
                                      'difference to 600 instead of 500.',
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
                                '20 °C, en interpolant ?',
                    'question_en': 'At a pressure altitude of 2,000 ft, the manual gives a take-off distance to 50 '
                                   'ft of 650 m at 10 °C and 780 m at 30 °C. What distance do you predict at 20 °C, '
                                   'by interpolation?',
                    'options': ['650 m', '700 m', '780 m', '715 m'],
                    'options_en': ['650 m', '700 m', '780 m', '715 m'],
                    'correct_answer': '715 m',
                    'explanation': '20 °C est à mi-chemin entre 10 et 30 °C : 650 + 0,5 × (780 − 650) = 715 m. 650 '
                                   'et 780 sont les valeurs du tableau, sans interpolation ; 700 ajoute 50 m au lieu '
                                   'de 65 m : à 2 000 ft, l’écart entre 10 et 30 °C est de 130 m, pas de 100 m.',
                    'explanation_en': '20 °C is halfway between 10 and 30 °C: 650 + 0.5 × (780 − 650) = 715 m. 650 '
                                      'and 780 are the table values, without interpolation; 700 adds 50 m instead of '
                                      '65 m: at 2,000 ft, the difference between 10 and 30 °C is 130 m, not 100 m.',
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
                                'distance prévoyez-vous à 1 000 ft et 20 °C, en interpolant ?',
                    'question_en': 'Take-off distance to 50 ft: at a pressure altitude of 0 ft, 500 m at 10 °C and '
                                   '600 m at 30 °C; at 2,000 ft, 650 m at 10 °C and 780 m at 30 °C. What distance do '
                                   'you predict at 1,000 ft and 20 °C, by interpolation?',
                    'options': ['715 m', '1 265 m', '632,5 m', '575 m'],
                    'options_en': ['715 m', '1,265 m', '632.5 m', '575 m'],
                    'correct_answer': '632,5 m',
                    'explanation': 'Par 20 °C : 550 m à 0 ft et 715 m à 2 000 ft. 1 000 ft est à mi-chemin : 550 + '
                                   '0,5 × (715 − 550) = 632,5 m. 715 oublie l’altitude, 575 oublie la température '
                                   '(milieu de 500 et 650) et 1 265 additionne 550 et 715 sans diviser par deux.',
                    'explanation_en': 'At 20 °C: 550 m at 0 ft and 715 m at 2,000 ft. 1,000 ft is halfway: 550 + 0.5 '
                                      '× (715 − 550) = 632.5 m. 715 ignores the altitude, 575 ignores the '
                                      'temperature (halfway between 500 and 650) and 1,265 adds 550 and 715 without '
                                      'dividing by two.',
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
                    'question': 'Le tableau de décollage du manuel s’arrête à 30 °C, sans autre indication. Il fait '
                                '40 °C. Pouvez-vous en tirer votre distance de décollage ?',
                    'question_en': 'The manual’s take-off table stops at 30 °C, with no further guidance. The '
                                   'temperature is 40 °C. Can you work out your take-off distance from it?',
                    'options': ['Oui, en prolongeant le tableau de 10 °C',
                                'Non, car le tableau ne couvre pas 40 °C',
                                'Oui, en ajoutant 10 % à la valeur de 30 °C',
                                'Non, sauf si vous avez du vent de face'],
                    'options_en': ['Yes, by extending the table by 10 °C',
                                   'No, the table does not cover 40 °C',
                                   'Yes, by adding 10% to the 30 °C value',
                                   'No, unless you have a headwind'],
                    'correct_answer': 'Non, car le tableau ne couvre pas 40 °C',
                    'explanation': 'Au-delà de 30 °C, rien ne garantit que la distance augmente au même rythme, et '
                                   'une marge de 10 % choisie au hasard n’est pas une donnée du constructeur. Le '
                                   'vent de face raccourcit le décollage, mais ne dit pas de combien la chaleur '
                                   'l’allonge. On attend une température plus basse, ou on cherche une donnée du '
                                   'constructeur valable pour 40 °C.',
                    'explanation_en': 'Beyond 30 °C, nothing guarantees that the distance keeps increasing at the '
                                      'same rate, and an arbitrary 10% margin is not manufacturer’s data. A headwind '
                                      'shortens the take-off, but does not tell you how much the heat lengthens it. '
                                      'Wait for a lower temperature, or find manufacturer’s data valid for 40 °C.',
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
                    'question': 'Le manuel donne 620 m de roulement au décollage. Vous cherchez la distance jusqu’à '
                                '50 ft. Que vous manque-t-il ?',
                    'question_en': 'The manual gives a take-off ground roll of 620 m. You need the distance to 50 '
                                   'ft. What is missing?',
                    'options': ['La distance parcourue en l’air après l’envol',
                                'La conversion des 620 m en pieds',
                                'La hauteur de 50 ft, à ajouter aux 620 m',
                                'La distance disponible sur la piste'],
                    'options_en': ['The distance covered in the air after lift-off',
                                   'The conversion of the 620 m into feet',
                                   'The 50 ft height, to be added to the 620 m',
                                   'The distance available on the runway'],
                    'correct_answer': 'La distance parcourue en l’air après l’envol',
                    'explanation': 'Le roulement s’arrête à l’envol ; la distance jusqu’à 50 ft comprend aussi le '
                                   'trajet en l’air, que seul le manuel donne. 50 ft est une hauteur, pas une '
                                   'distance à ajouter. Changer d’unité n’apporte rien, et la distance disponible ne '
                                   'sert qu’ensuite, pour comparer.',
                    'explanation_en': 'The ground roll ends at lift-off; the distance to 50 ft also includes the '
                                      'airborne segment, which only the manual gives. 50 ft is a height, not a '
                                      'distance to add. Changing units adds nothing, and the distance available is '
                                      'only needed afterwards, for comparison.',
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
                    'options': ['727 m', '626 m', '505 m', '728 m'],
                    'options_en': ['727 m', '626 m', '505 m', '728 m'],
                    'correct_answer': '728 m',
                    'explanation': '606 × 1,20 = 727,2 m, soit 728 m au mètre supérieur. 727 arrondit au plus '
                                   'proche, 626 ajoute 20 m au lieu de 20 % et 505 divise au lieu de multiplier. '
                                   'Gardez les décimales jusqu’à la fin.',
                    'explanation_en': '606 × 1.20 = 727.2 m, i.e. 728 m rounded up. 727 rounds to nearest, 626 adds '
                                      '20 m instead of 20% and 505 divides instead of multiplying. Keep the decimals '
                                      'until the end.',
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
                    'question': 'Vous devez multiplier une distance par 1,08, puis par 1,12. Quel facteur unique '
                                'donne le même résultat ?',
                    'question_en': 'You must multiply a distance by 1.08, then by 1.12. Which single factor gives '
                                   'the same result?',
                    'options': ['1,04', '2,20', '1,2096', '1,20'],
                    'options_en': ['1.04', '2.20', '1.2096', '1.20'],
                    'correct_answer': '1,2096',
                    'explanation': '1,08 × 1,12 = 1,2096. 1,20 additionne les majorations (8 % + 12 %) et oublie que '
                                   'la seconde s’applique à une distance déjà augmentée ; 1,04 les soustrait (12 % − '
                                   '8 %) ; 2,20 additionne les deux facteurs.',
                    'explanation_en': '1.08 × 1.12 = 1.2096. 1.20 adds the increases (8% + 12%) and forgets that the '
                                      'second applies to a distance already increased; 1.04 subtracts them (12% − '
                                      '8%); 2.20 adds the two factors.',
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
                    'options': ['874 m', '875 m', '980 m', '908 m'],
                    'options_en': ['874 m', '875 m', '980 m', '908 m'],
                    'correct_answer': '875 m',
                    'explanation': '810 × 1,08 = 874,8, soit 875 m. 874 arrondit vers le bas, 980 applique une '
                                   'seconde fois la correction de surface et 908 applique 1,12 au lieu de 1,08.',
                    'explanation_en': '810 × 1.08 = 874.8, i.e. 875 m. 874 rounds down, 980 applies the surface '
                                      'correction a second time and 908 applies 1.12 instead of 1.08.',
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
                    'options': ['18 m', '37 m', '112 m', '−18 m'],
                    'options_en': ['18 m', '37 m', '112 m', '−18 m'],
                    'correct_answer': '18 m',
                    'explanation': 'À 10 °C, on est au quart de l’intervalle de température : 630 m à 0 ft et 840 m '
                                   'à 2 000 ft. À 1 500 ft, aux trois quarts de l’intervalle d’altitude : 787,5 m. × '
                                   '1,12 = 882 m, donc 900 − 882 = 18 m de marge. 37 vient de la moyenne des quatre '
                                   'cases, 112 oublie le facteur 1,12 et −18 inverse la soustraction.',
                    'explanation_en': '10 °C is a quarter of the way through the temperature interval: 630 m at 0 ft '
                                      'and 840 m at 2,000 ft. 1,500 ft is three quarters of the way through the '
                                      'altitude interval: 787.5 m. × 1.12 = 882 m, so 900 − 882 = 18 m margin. 37 '
                                      'comes from averaging the four cells, 112 omits the 1.12 factor and −18 '
                                      'reverses the subtraction.',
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
                    'question': 'Votre distance de décollage jusqu’à 50 ft tient dans la TODA, mais un relief se '
                                'trouve dans l’axe, à 2 km de la piste. Comment savoir si vous le franchirez ?',
                    'question_en': 'Your take-off distance to 50 ft fits within TODA, but there is high ground on '
                                   'the extended centreline, 2 km from the runway. How do you find out whether you '
                                   'will clear it?',
                    'options': ['En vérifiant que la marge sur la TODA est positive',
                                'En vérifiant que vous décollez face au vent',
                                'En calculant la pente de montée après 50 ft',
                                'En atteignant 50 ft avant le bout de la piste'],
                    'options_en': ['By checking that the margin on TODA is positive',
                                   'By checking that you take off into wind',
                                   'By calculating the climb gradient after 50 ft',
                                   'By reaching 50 ft before the end of the runway'],
                    'correct_answer': 'En calculant la pente de montée après 50 ft',
                    'explanation': 'Atteindre 50 ft ne dit rien de la suite : pour passer un relief à 2 km, il faut '
                                   'comparer la pente de montée de l’avion à celle que ce relief impose. Une marge '
                                   'sur la TODA ou un vent de face aident, mais ne remplacent pas ce calcul.',
                    'explanation_en': 'Reaching 50 ft says nothing about what follows: to clear high ground 2 km '
                                      'away, the aircraft’s climb gradient must be compared with the one the terrain '
                                      'requires. A margin on TODA or a headwind helps, but does not replace this '
                                      'calculation.',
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
                    'question': 'Avec quelles données lit-on correctement le tableau de décollage du manuel ?',
                    'question_en': 'Which data let you read the manual’s take-off table correctly?',
                    'options': ['Masse à vide, configuration, altitude-pression, température, vent et piste',
                                'Masse au décollage, configuration, altitude-pression, température, vent et piste',
                                'Masse au décollage, configuration, altitude-pression, température et QNH',
                                'Masse au décollage, configuration, altitude AMSL, température, vent et piste'],
                    'options_en': ['Empty mass, configuration, pressure altitude, temperature, wind and runway',
                                   'Take-off mass, configuration, pressure altitude, temperature, wind and runway',
                                   'Take-off mass, configuration, pressure altitude, temperature and QNH',
                                   'Take-off mass, configuration, AMSL altitude, temperature, wind and runway'],
                    'correct_answer': 'Masse au décollage, configuration, altitude-pression, température, vent et '
                                      'piste',
                    'explanation': 'On utilise la masse au décollage, pas la masse à vide, et l’altitude-pression, '
                                   'qui diffère de l’altitude AMSL dès que le QNH n’est pas 1013 hPa. Sans le vent '
                                   'ni la piste (surface, pente), la distance lue n’est pas celle de votre décollage '
                                   '; le QNH sert seulement à trouver l’altitude-pression.',
                    'explanation_en': 'Use take-off mass, not empty mass, and pressure altitude, which differs from '
                                      'AMSL altitude whenever QNH is not 1013 hPa. Without the wind and the runway '
                                      '(surface, slope), the distance read is not that of your take-off; QNH only '
                                      'serves to find pressure altitude.',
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
                    'question': 'Au roulage, le contrôle vous attribue une autre piste, de même longueur. Que '
                                'faites-vous de votre calcul de décollage ?',
                    'question_en': 'While taxiing, ATC assigns you a different runway of the same length. What do '
                                   'you do with your take-off calculation?',
                    'options': ['Vous le gardez : seul le numéro de piste est à corriger',
                                'Vous le gardez : la longueur et la masse sont les mêmes',
                                'Vous le refaites : vent, pente ou obstacles peuvent différer',
                                'Vous le refaites seulement si la masse a changé au roulage'],
                    'options_en': ['Keep it: only the runway number needs correcting',
                                   'Keep it: the length and the mass are the same',
                                   'Redo it: wind, slope or obstacles may differ',
                                   'Redo it only if the mass has changed while taxiing'],
                    'correct_answer': 'Vous le refaites : vent, pente ou obstacles peuvent différer',
                    'explanation': 'À longueur égale, l’autre piste peut avoir un vent arrière, une pente montante, '
                                   'une autre surface ou un relief dans l’axe : l’ancien résultat ne vaut plus. La '
                                   'masse et la longueur ne sont que deux des données du calcul.',
                    'explanation_en': 'For the same length, the other runway may have a tailwind, an upslope, a '
                                      'different surface or high ground on the centreline: the old result no longer '
                                      'applies. Mass and length are only two of the inputs.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:032'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-11-aircraft-performance'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 032',
                    'explanation_illustration': '/illustrations/cpl-performance-worked.svg'}]}
    save(data)
