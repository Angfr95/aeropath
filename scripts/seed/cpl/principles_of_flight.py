"""CPL 081: retained load/stall progression and combined mass-bank cases."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'CPL_081_001',
                  'program': 'CPL',
                  'subject': 'principles_of_flight',
                  'chapter_title': 'Virage, facteur de charge et décrochage',
                  'chapter_title_en': 'Turning, load factor and stall',
                  'reference_checked_on': '2026-09-26',
                  'learning_objective': "L'élève peut justifier le facteur de charge d'un virage en palier, "
                                        'combiner masse et inclinaison pour prévoir une vitesse de décrochage et '
                                        'reconnaître les limites du modèle.',
                  'learning_objective_en': 'The learner can justify level-turn load factor, combine mass and '
                                           'bank to predict stall speed and recognise model limits.',
                  'estimated_duration_minutes': 35,
                  'difficulty': 'advanced',
                  'prerequisites': ['Portance, poids, incidence et configuration / Lift, weight, angle of attack '
                                    'and configuration',
                                    'Rapports, racines carrées et cosinus fourni / Ratios, square roots and '
                                    'supplied cosine'],
                  'exam_subject': '081',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081',
                  'official_subject_format': {'questions': 37,
                                              'minutes': 75,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — aérodynamique',
                               'url': 'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'CPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['CPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/cpl-081-001.svg',
                                   'alt': 'Virage, facteur de charge et décrochage'}},
     'concepts': [{'concept_id': 'CPL_081_001_C01',
                   'title': 'Équilibrer un virage en palier',
                   'title_en': 'Balance a level turn',
                   'content': '![CPL_081_001](/illustrations/cpl-081-001.svg)\n'
                              '\n'
                              'Dans un virage coordonné stabilisé en palier, la composante verticale de la '
                              'portance équilibre le poids. La portance totale dépasse donc le poids : n = L/W = '
                              '1/cos φ. À 60° d’inclinaison, n = 2 ; à 45°, n ≈ 1,414. Ces relations supposent '
                              'un palier maintenu ; l’inclinaison seule ne suffit pas à déterminer n dans '
                              'n’importe quelle manœuvre. La composante horizontale de portance fournit '
                              'l’accélération centripète.',
                   'content_en': '![CPL_081_001](/illustrations/en/cpl-081-001.svg)\n'
                                 '\n'
                                 'In a steady coordinated level turn, the vertical lift component balances '
                                 'weight. Total lift therefore exceeds weight: n = L/W = 1/cos φ. At 60° bank, n '
                                 '= 2; at 45°, n ≈ 1.414. These relations assume maintained level flight; bank '
                                 'alone does not determine n in every manoeuvre. Horizontal lift provides '
                                 'centripetal acceleration.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_081_001_C02',
                   'title': 'Relier charge et décrochage',
                   'title_en': 'Relate load to stall',
                   'content': 'À masse et configuration fixées, la vitesse de décrochage sous facteur de charge '
                              'positif vaut approximativement Vs,n = Vs,1 × √n. Si Vs,1 = 50 kt, elle devient '
                              '70,7 kt à n = 2 et 59,5 kt à n = 1,414. Le décrochage provient de l’atteinte de '
                              'l’incidence critique, pas d’une vitesse unique valable pour toutes les manœuvres. '
                              'Une ressource peut atteindre cette incidence au-dessus de la vitesse de '
                              'décrochage en palier à 1 g.',
                   'content_en': 'At fixed mass and configuration, stall speed under positive load is '
                                 'approximately Vs,n = Vs,1 × √n. If Vs,1 = 50 kt, it becomes 70.7 kt at n = 2 '
                                 'and 59.5 kt at n = 1.414. Stall results from reaching critical angle of '
                                 'attack, not one speed valid for every manoeuvre. A pull-up may reach that '
                                 'angle above the 1 g level-flight stall speed.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_081_001_C03',
                   'title': 'Masse et limites',
                   'title_en': 'Mass and limits',
                   'content': 'À configuration et densité identiques, Vs varie comme la racine carrée de la '
                              'masse. Passer de 1 000 kg à 1 210 kg multiplie Vs par √1,21 = 1,10. Ne pas '
                              'confondre limite aérodynamique et limite structurale : le domaine de vol doit '
                              'respecter les deux. La vitesse de manœuvre publiée varie avec la masse ; elle ne '
                              'protège pas contre toutes les combinaisons d’actions, inversions rapides ou '
                              'rafales. Utiliser les valeurs et restrictions du manuel.\n'
                              '\n'
                              '### Combiner masse et inclinaison sans compter deux fois la charge\n'
                              'Pour comparer au même avion à la masse de référence Mref et à 1 g, conserver '
                              'configuration, densité et convention de vitesse identiques. Dans le modèle, la '
                              'surface alaire et le coefficient de portance maximal sont inchangés. Au '
                              'décrochage, la portance disponible varie donc comme le carré de la vitesse ; la '
                              'portance demandée vaut n × M × g. Le rapport des portances demandées est n × '
                              'M/Mref, d’où : Vs nouvelle = Vs référence × √[(M/Mref) × n]. En virage coordonné '
                              'stabilisé en palier seulement, remplacer n par 1/cos φ.\n'
                              '\n'
                              '**Démarche guidée :** partir de la vitesse de référence à 1 g ; appliquer le '
                              'rapport de masses sous la racine, puis le facteur de charge sous cette même '
                              'racine. Le produit peut aussi être traité en deux étapes, en conservant les '
                              'valeurs non arrondies. Il ne faut ni multiplier les vitesses directement par les '
                              'facteurs, ni appliquer deux fois la correction de masse à une vitesse déjà '
                              'corrigée.\n'
                              '\n'
                              'Pour décider du sens de variation, comparer (M/Mref)/cos φ à l’unité : supérieur, '
                              'égal ou inférieur donne respectivement une Vs plus haute, inchangée ou plus '
                              'basse. Une masse réduite peut ainsi être plus que compensée par l’inclinaison '
                              'nécessaire au palier. Contrôle inverse : (Vs nouvelle / Vs référence)² doit '
                              'retrouver le produit initial. Arrondir seulement le résultat demandé.\n'
                              '\n'
                              'Une vitesse de décrochage calculée n’est ni une vitesse réelle observée, ni une '
                              'limite structurale, ni la preuve que la puissance disponible suffit à tenir le '
                              'palier. Si le palier, la coordination ou la configuration ne sont plus ceux '
                              'supposés, l’inclinaison seule ne permet plus ce calcul de n.',
                   'content_en': 'At equal configuration and density, Vs varies with the square root of mass. '
                                 'Increasing mass from 1,000 kg to 1,210 kg multiplies Vs by √1.21 = 1.10. '
                                 'Distinguish aerodynamic and structural limits: the flight envelope must '
                                 'respect both. Published manoeuvring speed varies with mass; it does not '
                                 'protect against every combined input, rapid reversal or gust. Use manual '
                                 'values and restrictions.\n'
                                 '\n'
                                 '### Combine mass and bank without counting load twice\n'
                                 'To compare with the same aircraft at reference mass Mref and 1 g, retain the '
                                 'same configuration, density and speed convention. Wing area and maximum lift '
                                 'coefficient remain unchanged in the model. Available lift at stall therefore '
                                 'varies with speed squared; required lift is n × M × g. The required-lift ratio '
                                 'is n × M/Mref, so: new Vs = reference Vs × √[(M/Mref) × n]. Only for a steady '
                                 'coordinated level turn may n be replaced by 1/cos φ.\n'
                                 '\n'
                                 '**Guided method:** start from the 1 g reference speed; apply the mass ratio '
                                 'under the square root, then load factor under that same root. The product can '
                                 'also be handled in two stages, retaining unrounded values. Do not multiply '
                                 'speeds directly by the factors, or apply mass correction twice to an already '
                                 'corrected speed.\n'
                                 '\n'
                                 'To determine the direction of change, compare (M/Mref)/cos φ with unity: '
                                 'greater, equal or smaller means higher, unchanged or lower Vs respectively. '
                                 'Reduced mass may thus be more than offset by the bank needed in level flight. '
                                 'Inverse check: (new Vs / reference Vs)² must recover the original product. '
                                 'Round only the requested result.\n'
                                 '\n'
                                 'A calculated stall speed is neither observed flight speed nor a structural '
                                 'limit, and does not establish sufficient power to maintain level flight. If '
                                 'level flight, coordination or configuration no longer match the assumptions, '
                                 'bank alone no longer determines n this way.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_081_001_C04',
                   'title': 'Gérer la marge en virage',
                   'title_en': 'Manage turning margins',
                   'content': 'Augmenter l’inclinaison tout en maintenant le palier demande plus de portance et '
                              'augmente la traînée induite. Sans adaptation, vitesse ou altitude peuvent '
                              'diminuer. Près du sol, éviter de resserrer un virage avec une forte action de '
                              'lacet : une dissymétrie au décrochage accroît le risque de départ en '
                              'autorotation. Préserver les marges et appliquer les procédures enseignées ; '
                              'réduire l’incidence est fondamental pour sortir du décrochage. Les calculs ne '
                              'remplacent pas l’entraînement pratique.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 081 comporte 37 questions en 75 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Increasing bank while maintaining level flight requires more lift and '
                                 'increases induced drag. Without adjustment, speed or altitude may decrease. '
                                 'Near the ground, avoid tightening a turn using strong yaw input: asymmetry at '
                                 'stall increases spin-entry risk. Preserve margins and follow trained '
                                 'procedures; reducing angle of attack is fundamental to stall recovery. '
                                 'Calculations do not replace practical training.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 081 has 37 questions in 75 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 081',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'Virage coordonné stabilisé en palier à 60°, cos 60° = 0,5. Facteur de charge ?\n'
                                '\n'
                                '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'question_en': 'Steady coordinated level turn at 60°, cos 60° = 0.5. Load factor?\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'options': ['2', '0,5', '1', '4'],
                    'options_en': ['2', '0.5', '1', '4'],
                    'correct_answer': '2',
                    'explanation': 'n = 1/0,5 = 2.\n\n![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'n = 1/0.5 = 2.\n\n![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'En virage en palier, quelle composante équilibre le poids ?',
                    'question_en': 'In a level turn, which component balances weight?',
                    'options': ['La composante horizontale seule',
                                'La traînée seule',
                                'La force centrifuge sans portance',
                                'La composante verticale de portance'],
                    'options_en': ['Horizontal component alone',
                                   'Drag alone',
                                   'Centrifugal force without lift',
                                   'Vertical lift component'],
                    'correct_answer': 'La composante verticale de portance',
                    'explanation': 'L cos φ = W.\n\n![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': 'L cos φ = W.\n\n![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'Virage coordonné stabilisé en palier à 45°, cos 45° ≈ 0,707. Facteur de charge '
                                'n ?',
                    'question_en': 'Steady coordinated level turn at 45°, cos 45° ≈ 0.707. Load factor n?',
                    'options': ['2,000', '1,000', '1,414', '0,707'],
                    'options_en': ['2.000', '1.000', '1.414', '0.707'],
                    'correct_answer': '1,414',
                    'explanation': '1/0,707 ≈ 1,414.\n\n![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': '1/0.707 ≈ 1.414.\n\n![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C01',
                    'concept_title': 'Équilibrer un virage en palier',
                    'level': 3,
                    'question': 'La formule n = 1/cos φ s’applique directement à…',
                    'question_en': 'The formula n = 1/cos φ directly applies to…',
                    'options': ['Un virage en descente dont l’accélération verticale est inconnue',
                                'Un virage coordonné stabilisé en palier',
                                'Un passage incliné pendant une ressource en évolution',
                                'Un virage dérapé sans données sur les forces latérales'],
                    'options_en': ['A descending turn with unknown vertical acceleration',
                                   'A steady coordinated level turn',
                                   'A banked instant during a changing pull-up',
                                   'A skidding turn without lateral-force data'],
                    'correct_answer': 'Un virage coordonné stabilisé en palier',
                    'explanation': 'En palier coordonné stabilisé, L cos φ = W conduit à n = 1/cos φ. Le dossier '
                                   'de descente ne fournit pas l’équilibre nécessaire ; la ressource en '
                                   'évolution comporte une accélération verticale ; le dérapage modifie les '
                                   'hypothèses de forces. L’angle seul ne détermine donc pas n pour ces autres '
                                   'cas.',
                    'explanation_en': 'In a steady coordinated level turn, L cos φ = W gives n = 1/cos φ. The '
                                      'descent dossier does not supply the required balance; a changing pull-up '
                                      'has vertical acceleration; a skid changes the force assumptions. Angle '
                                      'alone therefore does not determine n in the other cases.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'Vs à 1 g = 50 kt. À n = 2, vitesse de décrochage approximative ?',
                    'question_en': '1 g Vs = 50 kt. At n = 2, approximate stall speed?',
                    'options': ['70,7 kt', '100 kt', '25 kt', '50 kt'],
                    'options_en': ['70.7 kt', '100 kt', '25 kt', '50 kt'],
                    'correct_answer': '70,7 kt',
                    'explanation': '50 × √2 = 70,7 kt.\n\n![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': '50 × √2 = 70.7 kt.\n\n![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'À masse et configuration identiques, Vs à 1 g = 50 kt. À n = 1,414, vitesse de '
                                'décrochage approximative ?',
                    'question_en': 'At unchanged mass and configuration, 1 g Vs = 50 kt. At n = 1.414, '
                                   'approximate stall speed?',
                    'options': ['70,7 kt', '35,4 kt', '100 kt', '59,5 kt'],
                    'options_en': ['70.7 kt', '35.4 kt', '100 kt', '59.5 kt'],
                    'correct_answer': '59,5 kt',
                    'explanation': '50 × √1,414 ≈ 59,5 kt. Multiplier directement par n donnerait 70,7 kt : la '
                                   'relation utilise sa racine. Elle ne donne pas la vitesse réelle de l’avion.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': '50 × √1.414 ≈ 59.5 kt. Multiplying directly by n gives 70.7 kt: the '
                                      'relation uses its square root. It does not determine actual aircraft '
                                      'speed.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'Le déclencheur aérodynamique du décrochage est…',
                    'question_en': 'The aerodynamic trigger for stall is…',
                    'options': ['La vitesse de référence publiée pour le seul vol à 1 g',
                                'Un facteur de charge fixé indépendamment de la manœuvre',
                                'L’incidence critique atteinte',
                                'Une portance totale égale au poids dans chaque manœuvre'],
                    'options_en': ['The reference speed published for 1 g flight alone',
                                   'A fixed load factor independent of manoeuvre',
                                   'Reaching critical angle of attack',
                                   'Total lift equal to weight in every manoeuvre'],
                    'correct_answer': 'L’incidence critique atteinte',
                    'explanation': 'L’incidence critique correspond à la limite aérodynamique considérée. La '
                                   'vitesse publiée à 1 g suppose masse/configuration et charge particulières ; '
                                   'n dépend de la manœuvre ; L = W décrit le cas à 1 g, pas le déclencheur '
                                   'commun. Les vitesses auxquelles cette incidence est atteinte peuvent donc '
                                   'différer.',
                    'explanation_en': 'Critical angle of attack is the aerodynamic limit considered. Published 1 '
                                      'g speed assumes particular mass/configuration and load; n depends on '
                                      'manoeuvre; L = W describes 1 g, not the common trigger. Speeds at which '
                                      'that angle is reached can therefore differ.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C02',
                    'concept_title': 'Relier charge et décrochage',
                    'level': 3,
                    'question': 'Une ressource augmente le facteur de charge positif, à masse et configuration '
                                'fixées. Quelle relation explique le décrochage possible au-dessus de Vs à 1 g ?',
                    'question_en': 'A pull-up increases positive load factor at fixed mass and configuration. '
                                   'Which relation explains possible stall above 1 g Vs?',
                    'options': ['Vs évolue comme n, sans racine carrée',
                                'Vs évolue comme √n, car la portance requise augmente',
                                'Vs reste celle à 1 g tant que la masse reste constante',
                                'Vs évolue comme 1/√n, car la charge augmente'],
                    'options_en': ['Vs varies with n, without a square root',
                                   'Vs varies with √n because required lift increases',
                                   'Vs remains at its 1 g value while mass stays constant',
                                   'Vs varies with 1/√n because load increases'],
                    'correct_answer': 'Vs évolue comme √n, car la portance requise augmente',
                    'explanation': 'À coefficient de portance maximal inchangé, la portance disponible varie '
                                   'comme V² ; il faut donc multiplier la vitesse par √n pour fournir n fois le '
                                   'poids. Employer n oublie le carré de la vitesse ; garder Vs à 1 g omet la '
                                   'charge ; utiliser 1/√n inverse l’effet. L’inclinaison seule ne chiffre pas n '
                                   'pendant cette ressource.',
                    'explanation_en': 'With maximum lift coefficient unchanged, available lift varies with V²; '
                                      'speed must therefore be multiplied by √n to support n times weight. Using '
                                      'n ignores speed squared; retaining 1 g Vs omits load; using 1/√n reverses '
                                      'the effect. Bank alone does not quantify n during this pull-up.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'Vs = 50 kt à 1 000 kg. À 1 210 kg, configuration identique, Vs approximative ?',
                    'question_en': 'Vs = 50 kt at 1,000 kg. At 1,210 kg, same configuration, approximate Vs?',
                    'options': ['55 kt', '60,5 kt', '45,5 kt', '50 kt'],
                    'options_en': ['55 kt', '60.5 kt', '45.5 kt', '50 kt'],
                    'correct_answer': '55 kt',
                    'explanation': '50 × √(1 210/1 000) = 55 kt.\n'
                                   '\n'
                                   '![CPL_081_001](/illustrations/cpl-081-001.svg)',
                    'explanation_en': '50 × √(1,210/1,000) = 55 kt.\n'
                                      '\n'
                                      '![CPL_081_001](/illustrations/en/cpl-081-001.svg)',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'Le pilote vole sous la vitesse de manœuvre publiée pour sa masse et envisage '
                                'des inversions rapides de commandes sur plusieurs axes. Quelle vérification '
                                'reste nécessaire ?',
                    'question_en': 'The pilot is below the manoeuvring speed published for the current mass and '
                                   'considers rapid control reversals on several axes. Which check remains '
                                   'necessary?',
                    'options': ['Confirmer la masse puis assimiler toutes les sollicitations à un seul braquage',
                                'Comparer uniquement la vitesse à Vs pour valider les inversions',
                                'Appliquer la marge sous Va à chaque axe indépendamment',
                                'Vérifier les hypothèses de protection et restrictions du manuel'],
                    'options_en': ['Confirm mass then equate all inputs with one control deflection',
                                   'Compare only with Vs to validate reversals',
                                   'Apply the margin below Va to each axis independently',
                                   'Check protection assumptions and manual restrictions'],
                    'correct_answer': 'Vérifier les hypothèses de protection et restrictions du manuel',
                    'explanation': 'La valeur de Va ne garantit pas la protection pour toutes les combinaisons '
                                   'ou inversions. Une masse correcte choisit la référence mais ne valide pas '
                                   'toute sollicitation ; Vs décrit une limite aérodynamique distincte ; '
                                   'additionner des protections supposées axe par axe n’établit pas la '
                                   'résistance à leur combinaison. Le manuel doit préciser les restrictions ; ce '
                                   'dossier ne les remplace pas.',
                    'explanation_en': 'Va does not guarantee protection for all combinations or reversals. '
                                      'Correct mass selects the reference but does not validate every input; Vs '
                                      'describes a distinct aerodynamic limit; combining assumed single-axis '
                                      'protections does not establish strength under combined inputs. Manual '
                                      'restrictions are required; this dossier does not replace them.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'Annexe : même avion, configuration et densité inchangées, même convention de '
                                'vitesse. Le nouvel état est un virage coordonné stabilisé en palier ; utiliser '
                                'le cosinus fourni. Quelle Vs nouvelle, arrondie à 0,1 kt ?',
                    'question_en': 'Annex: same aircraft, unchanged configuration and density, same speed '
                                   'convention. The new state is a steady coordinated level turn; use the '
                                   'supplied cosine. What is the new Vs, rounded to 0.1 kt?',
                    'options': ['59,2 kt', '60,4 kt', '66,1 kt', '81,0 kt'],
                    'options_en': ['59.2 kt', '60.4 kt', '66.1 kt', '81.0 kt'],
                    'correct_answer': '66,1 kt',
                    'explanation': 'Rapport des masses = 1 380/1 150 = 1,20. Palier coordonné stabilisé : n = '
                                   '1/0,80 = 1,25. Vs = 54 × √(1,20 × 1,25) = 54 × √1,50 = 66,136… kt, soit 66,1 '
                                   'kt. 59,2 ne corrige que la masse ; 60,4 ne corrige que l’inclinaison ; 81,0 '
                                   'applique le produit sans racine. Contrôle avec la valeur non arrondie : '
                                   '(Vs/54)² = 1,50. La vitesse réelle et les limites structurales ne sont pas '
                                   'fournies.',
                    'explanation_en': 'Mass ratio = 1,380/1,150 = 1.20. Steady coordinated level flight: n = '
                                      '1/0.80 = 1.25. Vs = 54 × √(1.20 × 1.25) = 54 × √1.50 = 66.136… kt, hence '
                                      '66.1 kt. 59.2 corrects only mass; 60.4 corrects only bank; 81.0 applies '
                                      'the product without a square root. Check with the unrounded value: '
                                      '(Vs/54)² = 1.50. Actual speed and structural limits are not supplied.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C04',
                    'concept_title': 'Gérer la marge en virage',
                    'level': 3,
                    'question': 'Autre cas, même avion et configuration : Vs à 1 g = 62 kt à 1 600 kg. À 1 296 '
                                'kg, virage coordonné stabilisé en palier à 41,4° ; prendre cos φ = 0,75. '
                                'Densité et convention de vitesse inchangées. Quel résultat à 0,1 kt et quelle '
                                'interprétation ?',
                    'question_en': 'Another case, same aircraft and configuration: 1 g Vs = 62 kt at 1,600 kg. '
                                   'At 1,296 kg, a steady coordinated level turn at 41.4°; use cos φ = 0.75. '
                                   'Density and speed convention unchanged. Which result to 0.1 kt and '
                                   'interpretation?',
                    'options': ['55,8 kt : la baisse de masse suffit à fixer la variation',
                                '64,4 kt : la charge en palier compense plus que l’allègement',
                                '71,6 kt : seule l’inclinaison modifie la vitesse de référence',
                                '67,0 kt : le produit des facteurs agit directement sur la vitesse'],
                    'options_en': ['55.8 kt: reduced mass alone determines the change',
                                   '64.4 kt: level-turn load more than offsets reduced mass',
                                   '71.6 kt: only bank changes the reference speed',
                                   '67.0 kt: the factor product acts directly on speed'],
                    'correct_answer': '64,4 kt : la charge en palier compense plus que l’allègement',
                    'explanation': 'M/Mref = 1 296/1 600 = 0,81 ; n = 1/0,75 = 1,333… ; produit = 1,08. Vs = 62 '
                                   '× √1,08 = 64,432… kt, soit 64,4 kt, environ 3,9 % de plus que 62 kt. 55,8 '
                                   'omet la charge de virage ; 71,6 omet l’allègement ; 67,0 utilise 62 × 1,08 '
                                   'sans racine. Autre calcul : Vs à 1 g à la nouvelle masse = 62 × √0,81 = 55,8 '
                                   'kt, puis 55,8/√0,75 = 64,432… kt. Ce résultat suppose le palier tenu ; il ne '
                                   'donne pas n pendant une descente ou une ressource quelconque.',
                    'explanation_en': 'M/Mref = 1,296/1,600 = 0.81; n = 1/0.75 = 1.333…; product = 1.08. Vs = 62 '
                                      '× √1.08 = 64.432… kt, hence 64.4 kt, about 3.9% above 62 kt. 55.8 omits '
                                      'turn load; 71.6 omits mass reduction; 67.0 uses 62 × 1.08 without a '
                                      'square root. Alternative calculation: 1 g Vs at new mass = 62 × √0.81 = '
                                      '55.8 kt, then 55.8/√0.75 = 64.432… kt. This assumes maintained level '
                                      'flight; it does not give n in an arbitrary descent or pull-up.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C04',
                    'concept_title': 'Gérer la marge en virage',
                    'level': 3,
                    'question': 'Un fort lacet dissymétrique près du décrochage augmente notamment le risque de…',
                    'question_en': 'Strong asymmetric yaw near stall particularly increases the risk of…',
                    'options': ['Départ en autorotation',
                                'Virage coordonné à portance symétrique',
                                'Spirale avec ailes restant non décrochées',
                                'Glissade stabilisée sans évolution de roulis'],
                    'options_en': ['Spin entry',
                                   'Coordinated turn with symmetric lift',
                                   'Spiral with wings remaining unstalled',
                                   'Steady sideslip with no developing roll'],
                    'correct_answer': 'Départ en autorotation',
                    'explanation': 'Au décrochage, une dissymétrie peut entraîner un mouvement d’autorotation. '
                                   'Un virage coordonné exclut la dissymétrie décrite ; une spirale avec ailes '
                                   'non décrochées est un mécanisme différent ; une glissade stabilisée '
                                   'n’établit pas l’absence de départ en roulis quand la limite d’incidence est '
                                   'atteinte. Le scénario décrit un risque, pas une certitude de comportement.',
                    'explanation_en': 'At stall, asymmetry may lead to autorotation. A coordinated turn excludes '
                                      'the described asymmetry; an unstalled spiral is a different mechanism; a '
                                      'steady sideslip does not establish absence of roll departure when '
                                      'critical angle is reached. The scenario describes a risk, not certain '
                                      'behaviour.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C04',
                    'concept_title': 'Gérer la marge en virage',
                    'level': 3,
                    'question': 'Quelle action aérodynamique est fondamentale pour sortir du décrochage ?',
                    'question_en': 'Which aerodynamic action is fundamental to stall recovery?',
                    'options': ['Maintenir l’assiette et attendre la récupération de vitesse',
                                'Augmenter la puissance en conservant l’incidence excessive',
                                'Rétablir le cap avant de traiter l’incidence',
                                'Réduire l’incidence'],
                    'options_en': ['Hold pitch and wait for airspeed recovery',
                                   'Increase power while retaining excessive angle of attack',
                                   'Restore heading before addressing angle of attack',
                                   'Reduce angle of attack'],
                    'correct_answer': 'Réduire l’incidence',
                    'explanation': 'La condition fondamentale est de repasser sous l’incidence critique suivant '
                                   'la procédure de l’avion. Attendre une vitesse ou ajouter de la puissance '
                                   'sans réduire l’incidence ne supprime pas cette condition ; privilégier le '
                                   'cap peut retarder la réduction nécessaire. Les autres actions et leur '
                                   'coordination dépendent de la procédure, de la configuration et de la '
                                   'situation.',
                    'explanation_en': 'The fundamental requirement is to reduce angle of attack below critical '
                                      'using aircraft procedure. Waiting for speed or adding power without '
                                      'reducing angle of attack does not remove that condition; prioritising '
                                      'heading may delay the necessary reduction. Other actions and their '
                                      'coordination depend on procedure, configuration and situation.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'},
                   {'concept_id': 'CPL_081_001_C03',
                    'concept_title': 'Masse et limites',
                    'level': 3,
                    'question': 'L’enveloppe de vol doit respecter…',
                    'question_en': 'The flight envelope must respect…',
                    'options': ['La seule limite de décrochage une fois la masse corrigée',
                                'La seule limite structurale tant que la vitesse est connue',
                                'Les limites aérodynamiques et structurales',
                                'La seule vitesse de manœuvre pour toutes les conditions'],
                    'options_en': ['Only the stall boundary once mass is corrected',
                                   'Only the structural boundary while speed is known',
                                   'Aerodynamic and structural limits',
                                   'Only manoeuvring speed for all conditions'],
                    'correct_answer': 'Les limites aérodynamiques et structurales',
                    'explanation': 'Les limites se cumulent : une marge au décrochage ne prouve pas une marge '
                                   'structurale et inversement. La masse intervient dans les calculs mais ne '
                                   'supprime aucune famille de limites ; connaître la vitesse ne suffit pas à '
                                   'connaître la charge ; Va ne résume pas toutes les restrictions. L’enveloppe '
                                   'et les conditions du manuel restent nécessaires.',
                    'explanation_en': 'Both limits apply: stall margin does not establish structural margin, or '
                                      'vice versa. Mass enters the calculations but removes neither family of '
                                      'limits; speed alone does not determine load; Va does not summarise every '
                                      'restriction. The manual envelope and its conditions remain necessary.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:081'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-5-aerodynamics-flight'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 081'}]}
    save(data)
    path = ROOT / 'content/fr/cpl/principles_of_flight/CPL_081_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for field in ('question', 'question_en'):
        lang = 'en/' if field.endswith('_en') else ''
        result['questions'][10][field] += f'\n\n![CPL_081_001](/illustrations/{lang}cpl-081-001-mass-bank.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
