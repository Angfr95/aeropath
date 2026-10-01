"""IR ILS: guidance interpretation and a separate geometric dossier."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'IR_062_002',
                  'program': 'IR',
                  'subject': 'navigation',
                  'chapter_title': 'ILS : guidage et profil de descente',
                  'chapter_title_en': 'ILS: guidance and descent profile',
                  'reference_checked_on': '2026-09-26',
                  'learning_objective': "L'élève peut relier indications ILS, références de hauteur et taux de "
                                        'descente, interpréter un profil nouveau et distinguer calcul '
                                        'géométrique, guidage valide et autorisation.',
                  'learning_objective_en': 'The learner can connect ILS indications, height references and '
                                           'descent rate, interpret a new profile and distinguish geometric '
                                           'calculation, valid guidance and clearance.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Altitude/hauteur ; distance horizontale/oblique / Altitude/height; '
                                    'horizontal/slant distance',
                                    'Vitesse sol et conversion heures/minutes / Groundspeed and hours/minutes '
                                    'conversion'],
                  'exam_subject': '062',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062',
                  'official_subject_format': {'questions': 44,
                                              'minutes': 60,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA AIM — principes techniques ILS uniquement',
                               'url': 'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'IR(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['IR', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/ir-062-002.svg',
                                   'alt': 'ILS : guidage et profil de descente'}},
     'concepts': [{'concept_id': 'IR_062_002_C01',
                   'title': 'Distinguer les guidages',
                   'title_en': 'Distinguish guidance axes',
                   'content': '![IR_062_002](/illustrations/ir-062-002.svg)\n'
                              '\n'
                              'Le localizer fournit un guidage latéral vers l’axe publié ; le glide path fournit '
                              'le guidage vertical. Leur réception n’est ni une clairance ni une preuve que '
                              'toutes les conditions de l’approche sont remplies. Vérifier carte en vigueur, '
                              'identification, source sélectionnée, disponibilité des équipements et minima '
                              'applicables. Le DME donne une distance à son installation, pas nécessairement au '
                              'seuil. Les indications et modes de l’avion doivent correspondre à la procédure '
                              'préparée.\n'
                              '\n'
                              '### Séparer information, mode et autorisation\n'
                              "Le localizer renseigne l'écart latéral ; le glide path renseigne l'écart "
                              'vertical. Un calcul barométrique donne une altitude, un DME une distance : ni '
                              "l'un ni l'autre ne constitue à lui seul le guidage vertical ILS. Une aiguille "
                              'centrée décrit une indication à cet instant ; elle ne prouve pas que le mode de '
                              "suivi est engagé, que l'installation est identifiée ou que l'approche est "
                              'autorisée.\n'
                              '\n'
                              "Avant d'interpréter une capture, vérifier source sélectionnée, validité, mode "
                              'armé/actif et trajectoire. « Armé » attend les conditions de capture ; « actif » '
                              "désigne le mode qui commande selon l'installation. Toujours utiliser les "
                              "indications et procédures propres à l'avion.",
                   'content_en': '![IR_062_002](/illustrations/en/ir-062-002.svg)\n'
                                 '\n'
                                 'The localizer provides lateral guidance towards the published course; the '
                                 'glide path provides vertical guidance. Reception is neither a clearance nor '
                                 'proof that all approach conditions are met. Check current chart, '
                                 'identification, selected source, equipment availability and applicable minima. '
                                 'DME gives distance to its facility, not necessarily the threshold. Aircraft '
                                 'indications and modes must match the briefed procedure.\n'
                                 '\n'
                                 '### Separate information, mode and clearance\n'
                                 'Localizer indicates lateral deviation; glide path indicates vertical '
                                 'deviation. A barometric calculation gives altitude, DME gives range: neither '
                                 'alone constitutes ILS vertical guidance. A centred needle describes an '
                                 'indication at that instant; it does not prove tracking mode is engaged, the '
                                 'facility identified or the approach cleared.\n'
                                 '\n'
                                 'Before interpreting capture, check selected source, validity, armed/active '
                                 'mode and flight path. “Armed” awaits capture conditions; “active” identifies '
                                 'the controlling mode for that installation. Use aircraft-specific indications '
                                 'and procedures.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_002_C02',
                   'title': 'Comprendre la géométrie',
                   'title_en': 'Understand the geometry',
                   'content': 'Exercice de pente constante 3°, sans arrondi, avec 1 NM = 6 076 ft et tan 3° ≈ '
                              '0,0524. Le gain de hauteur par NM horizontal vaut environ 318 ft. À 5 NM du point '
                              'de référence géométrique, la hauteur au-dessus de ce point est environ 1 590 ft. '
                              'Une altitude AMSL exige d’ajouter l’altitude du point ; ce calcul ne remplace pas '
                              'les altitudes de la carte. La hauteur de franchissement du seuil doit être '
                              'traitée explicitement lorsque le seuil est la référence.\n'
                              '\n'
                              "### Identifier l'origine du profil\n"
                              "Le point où un modèle de pente coupe l'horizontale n'est pas nécessairement le "
                              'seuil. Pour un profil fictif dont la hauteur au seuil est donnée, écrire : '
                              'altitude géométrique = altitude du seuil + hauteur du profil au seuil + distance '
                              'horizontale au seuil × gradient. Le gradient est une variation de hauteur par '
                              'distance, pas un taux par minute. Omettre la hauteur au seuil abaisse tout le '
                              "profil ; omettre l'altitude du seuil confond hauteur et altitude.\n"
                              '\n'
                              'Le modèle concerne un point géométrique de référence, pas la hauteur des roues. '
                              'Dans un exercice inverse, retrancher altitude du seuil et hauteur au seuil avant '
                              "de diviser par le gradient. Pour comparer un écart, calculer d'abord l'altitude "
                              'modèle au même point : une altitude plus élevée signifie au-dessus du modèle, pas '
                              'une instruction de rattrapage.\n'
                              '\n'
                              'Ne remplacer une distance horizontale au seuil par une lecture DME que si la '
                              'géométrie et les hypothèses le permettent. La source, la référence et la '
                              'composante oblique restent à vérifier. Un calcul exact sur la mauvaise distance '
                              'reste faux.',
                   'content_en': 'Constant 3° slope exercise, without flare, using 1 NM = 6,076 ft and tan 3° ≈ '
                                 '0.0524. Height change per horizontal NM is approximately 318 ft. At 5 NM from '
                                 'the geometric reference point, height above that point is approximately 1,590 '
                                 'ft. AMSL altitude requires adding reference-point elevation; this calculation '
                                 'does not replace charted altitudes. Threshold crossing height must be treated '
                                 'explicitly when the threshold is the reference.\n'
                                 '\n'
                                 '### Identify the profile origin\n'
                                 'The point where a slope model meets the horizontal is not necessarily the '
                                 'threshold. For a fictional profile with stated height at threshold, write: '
                                 'geometric altitude = threshold elevation + profile height at threshold + '
                                 'horizontal distance to threshold × gradient. Gradient is height change per '
                                 'distance, not a rate per minute. Omitting threshold height lowers the whole '
                                 'profile; omitting elevation confuses height with altitude.\n'
                                 '\n'
                                 'The model concerns a geometric reference point, not wheel height. For an '
                                 'inverse exercise, subtract threshold elevation and threshold height before '
                                 'dividing by gradient. To compare deviation, first calculate model altitude at '
                                 'the same point: higher altitude means above the model, not an instruction to '
                                 'regain it.\n'
                                 '\n'
                                 'Substitute a DME reading for horizontal distance to threshold only where '
                                 'geometry and assumptions permit. Source, reference and slant component still '
                                 'require checking. An exact calculation using the wrong distance remains wrong.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_002_C03',
                   'title': 'Relier vitesse sol et taux de descente',
                   'title_en': 'Relate groundspeed and descent rate',
                   'content': 'Pour conserver cette pente, taux de descente en ft/min = vitesse sol kt / 60 × '
                              '318. À 120 kt sol, il faut environ 636 ft/min ; à 150 kt, 795 ft/min. La règle '
                              'mentale GS × 5 est une approximation plus grossière, pas la valeur exacte de ce '
                              'modèle. Le vent change la vitesse sol et donc le taux requis. Une vitesse '
                              'verticale fixe ne garantit pas le suivi du plan si la vitesse sol varie.\n'
                              '\n'
                              '### Changer de vitesse sans changer de pente\n'
                              'Écrire les unités : kt / minutes par heure donne NM/min ; multiplier par ft/NM '
                              'donne ft/min. À gradient fixé, le taux requis est proportionnel à la GS. Une TAS '
                              'inchangée ne garantit pas une GS inchangée si le vent évolue.\n'
                              '\n'
                              'Pour une durée donnée, perte de hauteur = valeur positive du taux de descente × '
                              "durée en minutes. Si la GS augmente et que le taux reste trop faible, l'avion "
                              'descend moins par NM et se retrouve au-dessus du modèle. Cette comparaison ne '
                              "prescrit ni un taux de rattrapage ni une poursuite d'approche ; les critères de "
                              "stabilité et procédures de l'avion restent applicables.\n"
                              '\n'
                              'Pour plusieurs intervalles de GS constante, calculer chaque distance parcourue et '
                              'chaque perte de hauteur, puis additionner. Une moyenne simple des GS donnerait '
                              'trop de poids à un intervalle court ; une moyenne éventuelle doit être pondérée '
                              'par les durées. Le changement instantané de GS, lorsqu’il est stipulé dans un '
                              'exercice, idéalise la transition : ce calcul n’est pas une consigne de pilotage.',
                   'content_en': 'To maintain this slope, descent rate in ft/min = groundspeed kt / 60 × 318. At '
                                 '120 kt GS, approximately 636 ft/min is required; at 150 kt, 795 ft/min. The '
                                 'mental GS × 5 rule is a coarser approximation, not the exact value in this '
                                 'model. Wind changes groundspeed and thus required rate. Fixed vertical speed '
                                 'does not guarantee slope tracking when groundspeed changes.\n'
                                 '\n'
                                 '### Change speed without changing slope\n'
                                 'Track units: knots divided by minutes per hour gives NM/min; multiplying by '
                                 'ft/NM gives ft/min. At fixed gradient, required descent rate is proportional '
                                 'to GS. Constant TAS does not guarantee constant GS when wind changes.\n'
                                 '\n'
                                 'For a given time, height loss equals positive descent-rate magnitude '
                                 'multiplied by minutes. If GS increases while rate stays too low, the aircraft '
                                 'loses less height per NM and moves above the model. This comparison prescribes '
                                 'neither a recovery rate nor continuation; aircraft stabilisation criteria and '
                                 'procedures still apply.\n'
                                 '\n'
                                 'For successive constant-GS intervals, calculate distance travelled and height '
                                 'loss in each, then add. A simple average of GS values would give too much '
                                 'weight to a short interval; any average must be weighted by time. An '
                                 'instantaneous GS change, when specified in an exercise, idealises the '
                                 'transition: this calculation is not a flying instruction.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_002_C04',
                   'title': 'Surveiller la validité et les limites',
                   'title_en': 'Monitor validity and limits',
                   'content': 'Les indications ILS sont angulaires : une même déviation angulaire correspond à '
                              'une distance latérale plus petite près de la station. Des faux plans existent ; '
                              'respecter la géométrie et l’altitude d’interception publiées, généralement en '
                              'interceptant le plan depuis dessous. Une perturbation, un drapeau de panne ou un '
                              'mauvais mode ne doit pas être ignoré. En cas de perte du guidage vertical, ne pas '
                              'poursuivre automatiquement avec les minima ILS : appliquer les procédures, '
                              'vérifier si une autre approche publiée est autorisée et préparée, sinon '
                              'interrompre l’approche selon le cas.\n'
                              '\n'
                              '### Interpréter les limites sans inventer une procédure\n'
                              "À angle identique, l'écart linéaire est proportionnel à la distance dans un "
                              'modèle local : une demi-distance donne un demi-écart. Une déviation affichée '
                              "n'est donc pas une distance latérale fixe. L'échelle et l'interprétation réelles "
                              "dépendent de l'installation.\n"
                              '\n'
                              '**Exemple de raisonnement guidé :** une indication apparaît alors que la source '
                              "sélectionnée n'est pas celle du briefing. Comparer source, identification et "
                              "procédure avant de conclure à une capture valide ; la présence du signal n'efface "
                              'pas la discordance. Une explication technique plausible ne vaut pas validation '
                              'opérationnelle.\n'
                              '\n'
                              'La perte du guidage vertical ne crée ni une autorisation LOC ni ses conditions '
                              "d'emploi. Distinguer existence d'une procédure publiée, préparation, "
                              'autorisation, équipement et minima. Lorsque les conditions de continuation ne '
                              'sont pas réunies, appliquer la procédure pertinente ; un taux calculé ne recrée '
                              'pas le signal perdu.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 062 comporte 44 questions en 60 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'ILS indications are angular: the same angular deviation corresponds to less '
                                 'lateral distance near the station. False glide paths exist; respect published '
                                 'interception geometry and altitude, normally intercepting from below. Do not '
                                 'ignore disturbance, a failure flag or an incorrect mode. If vertical guidance '
                                 'is lost, do not automatically continue with ILS minima: follow procedures, '
                                 'verify whether another published approach is authorised and briefed, otherwise '
                                 'discontinue as appropriate.\n'
                                 '\n'
                                 '### Interpret limits without inventing procedures\n'
                                 'For identical angles, linear offset is proportional to distance in a local '
                                 'model: half the distance gives half the offset. Displayed deviation is '
                                 'therefore not a fixed lateral distance. Actual scaling and interpretation '
                                 'depend on the installation.\n'
                                 '\n'
                                 '**Guided reasoning example:** an indication appears while the selected source '
                                 'differs from the briefing. Compare source, identification and procedure before '
                                 'concluding valid capture; signal presence does not erase the discrepancy. A '
                                 'plausible technical explanation is not operational validation.\n'
                                 '\n'
                                 'Loss of vertical guidance creates neither a LOC clearance nor its conditions '
                                 'of use. Distinguish a published procedure, preparation, clearance, equipment '
                                 'and minima. When continuation conditions are not met, follow the relevant '
                                 'procedure; a calculated rate does not recreate the lost signal.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 062 has 44 questions in 60 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_062_002_C02',
                    'concept_title': 'Comprendre la géométrie',
                    'level': 3,
                    'question': 'Sur l’annexe, quelle expression donne l’altitude géométrique du profil au point '
                                'P ?',
                    'question_en': 'In the annex, which expression gives geometric profile altitude at P?',
                    'options': ['520 + 55 − 4,6 × 340',
                                '520 + 55 + 4,6 × 340',
                                '520 + 4,6 × 340',
                                '55 + 4,6 × 340'],
                    'options_en': ['520 + 55 − 4.6 × 340',
                                   '520 + 55 + 4.6 × 340',
                                   '520 + 4.6 × 340',
                                   '55 + 4.6 × 340'],
                    'correct_answer': '520 + 55 + 4,6 × 340',
                    'explanation': 'L’altitude additionne altitude seuil, hauteur au seuil et élévation du '
                                   'profil en amont. « 520 + 4,6 × 340 » omet les 55 ft ; « 55 + 4,6 × 340 » '
                                   'donne une hauteur au-dessus du seuil ; soustraire le produit inverse le sens '
                                   'du profil. L’annexe est un modèle géométrique fictif.',
                    'explanation_en': 'Altitude adds threshold elevation, threshold height and upstream profile '
                                      'rise. “520 + 4.6 × 340” omits 55 ft; “55 + 4.6 × 340” gives height above '
                                      'threshold; subtracting the product reverses profile direction. The annex '
                                      'is a fictional geometric model.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C01',
                    'concept_title': 'Distinguer les guidages',
                    'level': 3,
                    'question': 'Quelle association décrit les informations directement fournies par les deux '
                                'composantes ILS ?',
                    'question_en': 'Which pair describes information directly supplied by the two ILS '
                                   'components?',
                    'options': ['Localizer : distance seuil ; glide path : altitude AMSL',
                                'Localizer : cap avion ; glide path : taux en ft/min',
                                'Localizer : écart vertical ; glide path : écart latéral',
                                'Localizer : écart latéral ; glide path : écart vertical'],
                    'options_en': ['Localizer: threshold distance; glide path: AMSL altitude',
                                   'Localizer: aircraft heading; glide path: rate in ft/min',
                                   'Localizer: vertical deviation; glide path: lateral deviation',
                                   'Localizer: lateral deviation; glide path: vertical deviation'],
                    'correct_answer': 'Localizer : écart latéral ; glide path : écart vertical',
                    'explanation': 'Les composantes donnent des écarts par rapport aux axes de guidage. Distance '
                                   'et altitude exigent d’autres références ; cap et taux sont des paramètres de '
                                   'l’avion, pas ces écarts ; attribuer le vertical au localizer échange les '
                                   'deux axes. Une indication ne confirme pas la clairance.',
                    'explanation_en': 'The components give deviations relative to guidance axes. Distance and '
                                      'altitude require other references; heading and rate are aircraft '
                                      'parameters, not these deviations; attributing vertical guidance to '
                                      'localizer exchanges the axes. An indication does not confirm clearance.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C01',
                    'concept_title': 'Distinguer les guidages',
                    'level': 3,
                    'question': 'Installation fictive : LOC actif, GS armé, ALT actif en vertical ; les '
                                'aiguilles sont centrées momentanément. Quel mode vertical est confirmé par '
                                'cette annonce ?',
                    'question_en': 'Fictional installation: LOC active, GS armed, ALT active vertically; needles '
                                   'momentarily centred. Which vertical mode is confirmed by this annunciation?',
                    'options': ['Suivi du glide path ; armé équivaut à actif',
                                'Descente à taux fixe ; LOC commande le vertical',
                                'Maintien d’altitude ; capture GS non confirmée',
                                'Suivi du glide path ; centrage équivaut à capture'],
                    'options_en': ['Glide-path tracking; armed equals active',
                                   'Fixed-rate descent; LOC commands vertical',
                                   'Altitude hold; GS capture not confirmed',
                                   'Glide-path tracking; centring equals capture'],
                    'correct_answer': 'Maintien d’altitude ; capture GS non confirmée',
                    'explanation': 'ALT est déclaré actif ; GS est seulement armé. Centrage instantané et mode '
                                   'actif sont distincts ; armé attend les conditions de capture ; LOC est le '
                                   'guidage latéral. Lire les modes propres à l’installation, puis surveiller la '
                                   'trajectoire réelle.',
                    'explanation_en': 'ALT is stated active; GS is only armed. Momentary centring and active '
                                      'mode differ; armed awaits capture conditions; LOC is lateral guidance. '
                                      'Read installation-specific modes, then monitor actual flight path.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C01',
                    'concept_title': 'Distinguer les guidages',
                    'level': 3,
                    'question': 'Guidage identifié et valide, approche préparée, mais aucune clairance '
                                'd’approche reçue en espace contrôlé. Quelle action traite la condition encore '
                                'manquante ?',
                    'question_en': 'Guidance identified and valid, approach briefed, but no approach clearance '
                                   'received in controlled airspace. Which action addresses the missing '
                                   'condition?',
                    'options': ['Obtenir la clairance en conservant les instructions en vigueur',
                                'Engager la descente dès centrage puis annoncer la capture',
                                'Considérer l’identification comme validation de la procédure',
                                'Armer le mode approche pour remplacer la demande ATC'],
                    'options_en': ['Obtain clearance while retaining current instructions',
                                   'Start descent on centring then report capture',
                                   'Treat identification as validation of the procedure',
                                   'Arm approach mode instead of requesting ATC clearance'],
                    'correct_answer': 'Obtenir la clairance en conservant les instructions en vigueur',
                    'explanation': 'L’autorisation manque malgré les conditions techniques fournies. Descendre '
                                   'puis annoncer inverse l’ordre de la décision ; identification et armement ne '
                                   'sont pas des autorisations. La trajectoire reste régie par les instructions '
                                   'applicables jusqu’à modification autorisée.',
                    'explanation_en': 'Clearance is missing despite the supplied technical conditions. '
                                      'Descending then reporting reverses the decision order; identification and '
                                      'arming are not clearances. Applicable instructions continue to govern the '
                                      'trajectory until authorised change.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C01',
                    'concept_title': 'Distinguer les guidages',
                    'level': 3,
                    'question': 'Un DME publié est au-delà du seuil, hauteur relative non négligeable. Quelle '
                                'méthode peut fournir la distance horizontale avion-seuil pour le modèle ?',
                    'question_en': 'A published DME lies beyond the threshold, with non-negligible relative '
                                   'height. Which method can provide horizontal aircraft-to-threshold distance '
                                   'for the model?',
                    'options': ['Employer la lecture DME comme distance horizontale au seuil',
                                'Retirer directement la hauteur relative à la lecture DME',
                                'Traiter l’oblique puis le décalage selon la géométrie publiée',
                                'Retirer seulement le décalage station-seuil à la lecture DME'],
                    'options_en': ['Use the DME reading as horizontal threshold distance',
                                   'Subtract relative height directly from the DME reading',
                                   'Resolve slant range then offset using published geometry',
                                   'Subtract only station-threshold offset from the DME reading'],
                    'correct_answer': 'Traiter l’oblique puis le décalage selon la géométrie publiée',
                    'explanation': 'Deux différences sont présentes : oblique/horizontale et station/seuil. La '
                                   'lecture brute ignore les deux ; retirer directement la hauteur remplace un '
                                   'triangle par une ligne ; retirer seulement le décalage ignore la hauteur non '
                                   'négligeable. Il faut les positions et références publiées pour effectuer les '
                                   'transformations.',
                    'explanation_en': 'Two distinctions apply: slant/horizontal and station/threshold. Raw range '
                                      'ignores both; directly subtracting height replaces a triangle with a '
                                      'line; subtracting offset alone ignores the non-negligible height. '
                                      'Published positions and references are needed to make the '
                                      'transformations.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C02',
                    'concept_title': 'Comprendre la géométrie',
                    'level': 3,
                    'question': 'Annexe : à P, quelle altitude géométrique donne le modèle, en ft AMSL ?',
                    'question_en': 'Annex: at P, what geometric altitude does the model give, in ft AMSL?',
                    'options': ['1 564 ft', '2 139 ft', '2 084 ft', '1 619 ft'],
                    'options_en': ['1,564 ft', '2,139 ft', '2,084 ft', '1,619 ft'],
                    'correct_answer': '2 139 ft',
                    'explanation': '4,6 × 340 = 1 564 ; ajouter 55 et 520 donne 2 139. 2 084 omet la hauteur au '
                                   'seuil ; 1 619 omet l’altitude seuil ; 1 564 omet les deux. Le résultat '
                                   'concerne le point géométrique défini, pas les roues ni un minimum publié.',
                    'explanation_en': '4.6 × 340 = 1,564; add 55 and 520 to obtain 2,139. 2,084 omits threshold '
                                      'height; 1,619 omits elevation; 1,564 omits both. The result concerns the '
                                      'defined geometric point, not wheels or a published minimum.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C02',
                    'concept_title': 'Comprendre la géométrie',
                    'level': 3,
                    'question': 'Même profil fictif : seuil 520 ft AMSL, hauteur au seuil 55 ft, gradient 340 '
                                'ft/NM. À une altitude géométrique de 1 935 ft, quelle distance horizontale au '
                                'seuil sur le profil ?',
                    'question_en': 'Same fictional profile: threshold 520 ft AMSL, threshold height 55 ft, '
                                   'gradient 340 ft/NM. At geometric altitude 1,935 ft, what horizontal '
                                   'threshold distance lies on the profile?',
                    'options': ['4,16 NM', '5,53 NM', '5,69 NM', '4,00 NM'],
                    'options_en': ['4.16 NM', '5.53 NM', '5.69 NM', '4.00 NM'],
                    'correct_answer': '4,00 NM',
                    'explanation': '(1 935−520−55)/340 = 4. 4,16 omet de retirer 55 ; 5,53 omet 520 ; 5,69 '
                                   'divise directement l’altitude par le gradient. Vérification : 4 × 340+55+520 '
                                   '= 1 935. Cela suppose être sur ce profil fictif.',
                    'explanation_en': '(1,935−520−55)/340 = 4. 4.16 omits subtracting 55; 5.53 omits 520; 5.69 '
                                      'divides altitude directly by gradient. Check: 4 × 340+55+520 = 1,935. '
                                      'This assumes position on the fictional profile.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C03',
                    'concept_title': 'Relier vitesse sol et taux de descente',
                    'level': 3,
                    'question': 'Gradient donné 340 ft/NM, GS 132 kt constante. Valeur positive du taux de '
                                'descente pour suivre ce gradient ?',
                    'question_en': 'Given gradient 340 ft/NM, constant GS 132 kt. Positive descent-rate '
                                   'magnitude to follow this gradient?',
                    'options': ['748 ft/min', '660 ft/min', '44 880 ft/min', '154,5 ft/min'],
                    'options_en': ['748 ft/min', '660 ft/min', '44,880 ft/min', '154.5 ft/min'],
                    'correct_answer': '748 ft/min',
                    'explanation': '132/60 = 2,2 NM/min ; ×340 = 748. 660 applique GS × 5 sans respecter le '
                                   'gradient donné ; 44 880 oublie la conversion horaire ; 154,5 divise par 2,2 '
                                   'au lieu de multiplier. Un taux calculé ne prouve pas une capture.',
                    'explanation_en': '132/60 = 2.2 NM/min; ×340 = 748. 660 applies GS × 5 instead of the '
                                      'supplied gradient; 44,880 omits hourly conversion; 154.5 divides by 2.2 '
                                      'instead of multiplying. A computed rate does not prove capture.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C03',
                    'concept_title': 'Relier vitesse sol et taux de descente',
                    'level': 3,
                    'question': 'Le gradient reste 340 ft/NM, mais la GS passe de 132 à 168 kt. Quel taux '
                                'positif faut-il maintenant pour conserver le profil ?',
                    'question_en': 'Gradient stays 340 ft/NM but GS changes from 132 to 168 kt. Which positive '
                                   'rate is now needed to retain the profile?',
                    'options': ['748 ft/min', '840 ft/min', '588 ft/min', '952 ft/min'],
                    'options_en': ['748 ft/min', '840 ft/min', '588 ft/min', '952 ft/min'],
                    'correct_answer': '952 ft/min',
                    'explanation': '168/60 ×340 = 952. 748 garde l’ancien taux ; 840 applique GS × 5 ; environ '
                                   '588 multiplie l’ancien taux par 132/168 au lieu de 168/132. Ce résultat '
                                   'n’est pas une consigne de rattrapage d’un écart déjà accumulé.',
                    'explanation_en': '168/60 ×340 = 952. 748 retains the old rate; 840 applies GS × 5; about '
                                      '588 multiplies old rate by 132/168 instead of 168/132. This is not a '
                                      'command to recover an already accumulated deviation.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C03',
                    'concept_title': 'Relier vitesse sol et taux de descente',
                    'level': 3,
                    'question': 'Sur le profil fictif, la GS augmente alors que le taux de descente demeure '
                                'celui de la GS précédente. Toutes autres conditions identiques, quelle tendance '
                                'géométrique apparaît ?',
                    'question_en': 'On the fictional profile, GS increases while descent rate stays at its '
                                   'previous-GS value. Other conditions unchanged, which geometric trend '
                                   'appears?',
                    'options': ['Moins de hauteur perdue par NM ; passage au-dessous',
                                'Moins de hauteur perdue par NM ; passage au-dessus',
                                'Plus de hauteur perdue par NM ; passage au-dessous',
                                'Même hauteur perdue par NM ; maintien du profil'],
                    'options_en': ['Less height lost per NM; moving below',
                                   'Less height lost per NM; moving above',
                                   'More height lost per NM; moving below',
                                   'Same height lost per NM; remaining on profile'],
                    'correct_answer': 'Moins de hauteur perdue par NM ; passage au-dessus',
                    'explanation': 'Plus de distance est parcourue pendant la même perte de hauteur : la pente '
                                   'réelle s’aplatit. « Plus de hauteur perdue par NM » inverse l’effet ; « même '
                                   'hauteur » confond taux et pente ; « moins de hauteur / au-dessous » trouve '
                                   'l’effet mais inverse le côté du plan. Les actions restent celles des '
                                   'procédures de l’avion.',
                    'explanation_en': 'More distance is covered during the same height loss: actual slope '
                                      'becomes shallower. “More height lost per NM” reverses the effect; “same '
                                      'height” confuses rate and slope; “less height / below” gets the effect '
                                      'but reverses the side of the path. Actions remain aircraft-procedure '
                                      'dependent.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C03',
                    'concept_title': 'Relier vitesse sol et taux de descente',
                    'level': 3,
                    'question': 'Modèle fictif à 340 ft/NM : suivi exact du profil, GS de 168 kt pendant 15 s '
                                'puis 132 kt pendant 30 s, chacune constante sur son intervalle. Transition '
                                'instantanée idéalisée. Quelle perte totale de hauteur ?',
                    'question_en': 'Fictional 340 ft/NM model: exact profile tracking, GS 168 kt for 15 s then '
                                   '132 kt for 30 s, constant in each interval. Idealised instantaneous '
                                   'transition. What is the total height loss?',
                    'options': ['714 ft', '637,5 ft', '612 ft', '561 ft'],
                    'options_en': ['714 ft', '637.5 ft', '612 ft', '561 ft'],
                    'correct_answer': '612 ft',
                    'explanation': 'Premier intervalle : 168/60 × 340 = 952 ft/min ; perte 952 × 15/60 = 238 ft. '
                                   'Second : 132/60 × 340 = 748 ft/min ; perte 748 × 30/60 = 374 ft. Total = 612 '
                                   'ft. Contrôle par la distance : 168 × 15/3 600 + 132 × 30/3 600 = 1,8 NM ; '
                                   '1,8 × 340 = 612 ft. 714 conserve le taux initial pendant les 45 s ; 561 '
                                   'applique le taux final pendant toute la durée ; 637,5 utilise la moyenne non '
                                   'pondérée des vitesses malgré des durées différentes. Cela ne prescrit ni '
                                   'transition réelle ni rattrapage.',
                    'explanation_en': 'First interval: 168/60 × 340 = 952 ft/min; loss 952 × 15/60 = 238 ft. '
                                      'Second: 132/60 × 340 = 748 ft/min; loss 748 × 30/60 = 374 ft. Total = 612 '
                                      'ft. Distance check: 168 × 15/3,600 + 132 × 30/3,600 = 1.8 NM; 1.8 × 340 = '
                                      '612 ft. 714 retains the initial rate throughout 45 s; 561 applies the '
                                      'final rate throughout; 637.5 uses an unweighted speed average despite '
                                      'unequal durations. This prescribes neither an actual transition nor '
                                      'deviation recovery.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C04',
                    'concept_title': 'Surveiller la validité et les limites',
                    'level': 3,
                    'question': 'Modèle angulaire local : même angle d’écart au localizer. À 8 NM de l’émetteur, '
                                'l’écart latéral vaut 96 m. À 2 NM, quel écart correspond au même angle ?',
                    'question_en': 'Local angular model: same localizer deviation angle. At 8 NM from '
                                   'transmitter, lateral offset is 96 m. At 2 NM, what offset corresponds to the '
                                   'same angle?',
                    'options': ['24 m', '96 m', '384 m', '48 m'],
                    'options_en': ['24 m', '96 m', '384 m', '48 m'],
                    'correct_answer': '24 m',
                    'explanation': '96 ×2/8 = 24. 96 suppose une distance fixe par déviation ; 384 inverse le '
                                   'rapport des distances ; 48 ne réduit que de moitié au lieu d’un facteur '
                                   'quatre. Ce modèle ne définit pas une tolérance opérationnelle en mètres.',
                    'explanation_en': '96 ×2/8 = 24. 96 assumes fixed distance per deviation; 384 reverses the '
                                      'distance ratio; 48 only halves instead of dividing by four. This model '
                                      'defines no operational tolerance in metres.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C04',
                    'concept_title': 'Surveiller la validité et les limites',
                    'level': 3,
                    'question': 'Hors géométrie d’interception publiée, une indication verticale devient '
                                'centrée. Quelle vérification manque pour la considérer comme un guidage '
                                'approprié à la procédure ?',
                    'question_en': 'Outside published interception geometry, a vertical indication becomes '
                                   'centred. Which check is missing before treating it as guidance appropriate '
                                   'to the procedure?',
                    'options': ['Présence simultanée d’un signal localizer seul',
                                'Concordance position/altitude avec la géométrie publiée',
                                'Stabilité du centrage pendant une seconde observation seule',
                                'Accord du calcul GS × 5 avec le variomètre seul'],
                    'options_en': ['Simultaneous presence of a localizer signal alone',
                                   'Position/altitude consistency with published geometry',
                                   'Stable centring during a second observation alone',
                                   'Agreement of GS × 5 with vertical speed alone'],
                    'correct_answer': 'Concordance position/altitude avec la géométrie publiée',
                    'explanation': 'Un centrage hors géométrie peut correspondre à une interception inappropriée '
                                   '; comparer position et altitude aux données publiées. Persistance du '
                                   'centrage ne valide pas le plan ; le calcul cinématique ne valide pas le '
                                   'signal ; le localizer ne confirme pas à lui seul le bon guidage vertical. Ne '
                                   'pas inventer une interception.',
                    'explanation_en': 'Centring outside the geometry can reflect inappropriate interception; '
                                      'compare position and altitude with published data. Persistent centring '
                                      'does not validate the path; a kinematic calculation does not validate '
                                      'signal; localizer alone does not confirm correct vertical guidance. Do '
                                      'not invent an interception.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C04',
                    'concept_title': 'Surveiller la validité et les limites',
                    'level': 3,
                    'question': 'Le guidage vertical devient invalide en approche IMC. Le LOC reste valide ; '
                                'aucune procédure alternative n’est préparée ni autorisée. Quel raisonnement '
                                'respecte ces données ?',
                    'question_en': 'Vertical guidance becomes invalid during an IMC approach. LOC remains valid; '
                                   'no alternative procedure is briefed or cleared. Which reasoning respects '
                                   'these inputs?',
                    'options': ['Adopter les minima LOC trouvés au dernier moment puis poursuivre',
                                'Poursuivre le profil précédent parce que le LOC est valide',
                                'Appliquer la procédure d’interruption pertinente ; pas de bascule improvisée',
                                'Conserver les minima ILS avec un taux géométrique calculé'],
                    'options_en': ['Adopt LOC minima found at the last moment and continue',
                                   'Continue the previous profile because LOC remains valid',
                                   'Follow the relevant discontinuation procedure; no improvised switch',
                                   'Keep ILS minima with a calculated geometric rate'],
                    'correct_answer': 'Appliquer la procédure d’interruption pertinente ; pas de bascule '
                                      'improvisée',
                    'explanation': 'La validité latérale ne rétablit pas le vertical. Un taux calculé ne '
                                   'remplace pas le guidage ; lire des minima ne réunit pas préparation et '
                                   'autorisation ; le profil précédent n’est plus une garantie. Appliquer la '
                                   'procédure de l’avion et de l’approche adaptée, sans imposer ici une manœuvre '
                                   'universelle.',
                    'explanation_en': 'Lateral validity does not restore vertical guidance. A calculated rate '
                                      'does not replace guidance; reading minima does not establish briefing and '
                                      'clearance; the previous profile is no longer a guarantee. Follow '
                                      'applicable aircraft and approach procedures without imposing a universal '
                                      'manoeuvre here.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'},
                   {'concept_id': 'IR_062_002_C02',
                    'concept_title': 'Comprendre la géométrie',
                    'level': 3,
                    'question': 'Au point P de l’annexe, une vérification géométrique donne 2 139 ft AMSL ; une '
                                'contrainte publiée applicable à ce même point impose au moins 2 200 ft. Que '
                                'faire de cette discordance dans la préparation ?',
                    'question_en': 'At annex point P, a geometric check gives 2,139 ft AMSL; an applicable '
                                   'published constraint at that same point requires at least 2,200 ft. How '
                                   'should this discrepancy be handled during planning?',
                    'options': ['Retenir le résultat géométrique car il est calculé précisément',
                                'Retirer les 55 ft de hauteur au seuil de la contrainte publiée',
                                'Limiter la contrainte à la phase précédant la capture du plan',
                                'Conserver la contrainte et vérifier modèle, point et références'],
                    'options_en': ['Use the geometric result because it is calculated precisely',
                                   'Subtract the 55 ft threshold height from the published constraint',
                                   'Limit the constraint to the phase before glide-path capture',
                                   'Retain the constraint and check model, point and references'],
                    'correct_answer': 'Conserver la contrainte et vérifier modèle, point et références',
                    'explanation': 'La contrainte est donnée comme applicable au point P : conserver au moins 2 '
                                   '200 ft et résoudre la discordance avant de valider le projet. La précision '
                                   'du calcul ne lui donne pas priorité ; retrancher 55 ft confond hauteur '
                                   'géométrique du profil et portée d’un minimum AMSL ; supposer la contrainte '
                                   'levée après capture ajoute une exception absente du dossier. Vérifier point, '
                                   'référence et hypothèses ; les données ne désignent pas à elles seules la '
                                   'source de l’erreur.',
                    'explanation_en': 'The constraint is stated to apply at P: retain at least 2,200 ft and '
                                      'resolve the discrepancy before validating the plan. Calculation precision '
                                      'gives it no priority; subtracting 55 ft confuses profile geometry with '
                                      'the applicability of an AMSL minimum; assuming the constraint ends after '
                                      'capture invents an exception absent from the dossier. Check point, '
                                      'reference and assumptions; the inputs alone do not identify the source of '
                                      'error.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:062'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/air_traffic/publications/aim_html/chap1_section_1.html'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 062'}]}
    save(data)
    path = ROOT / 'content/fr/ir/navigation/IR_062_002_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for index in (0, 5, 14):
        for field in ('question', 'question_en'):
            lang = 'en/' if field.endswith('_en') else ''
            result['questions'][index][field] += f'\n\n![IR_062_002](/illustrations/{lang}ir-062-002-profile.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
