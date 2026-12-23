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
                                   'title': 'ILS : deux guidages, une pente de 3°',
                                   'title_en': 'ILS: two guidance signals, one 3° path',
                                   'subtitle': 'Le même écart d’aiguille vaut moins de mètres quand on approche.',
                                   'subtitle_en': 'The same needle deflection means fewer metres as you get '
                                                  'closer.',
                                   'alt': 'En haut, le faisceau du localizer se resserre vers l’antenne. En bas, '
                                          'le plan de descente gagne 318 ft par NM : 1 590 ft à 5 NM ; un faux '
                                          'plan plus raide est dessiné en pointillé.',
                                   'alt_en': 'Top, the localizer beam narrows towards the antenna. Bottom, the '
                                             'glide path gains 318 ft per NM: 1,590 ft at 5 NM; a steeper false '
                                             'path is dashed.'}},
     'concepts': [{'concept_id': 'IR_062_002_C01',
                   'title': 'Distinguer les guidages',
                   'title_en': 'Distinguish guidance axes',
                   'content': 'L’ILS (système d’atterrissage aux instruments) associe deux guidages : le '
                              'localizer (LOC) guide latéralement vers l’axe publié ; le glide path (glide, ou '
                              'G/S) guide dans le plan vertical. Leur réception n’est ni une clairance ni une '
                              'preuve que toutes les conditions de l’approche sont remplies. Vérifier carte en '
                              'vigueur, identification, source sélectionnée, disponibilité des équipements et '
                              'minima applicables. Le DME donne une distance à son installation, pas '
                              'nécessairement au seuil. Les indications et modes de l’avion doivent correspondre '
                              'à la procédure préparée.\n'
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
                              "désigne le mode qui commande selon l'installation. Tant que G/S est seulement "
                              'armé, le mode vertical actif, par exemple ALT (tenue d’altitude), garde l’avion '
                              "en palier. Toujours utiliser les indications et procédures propres à l'avion.",
                   'content_en': 'The ILS (instrument landing system) combines two forms of guidance: the '
                                 'localizer (LOC) guides laterally towards the published course; the glide path '
                                 '(also glide slope, G/S) guides vertically. Reception is neither a clearance '
                                 'nor proof that all approach conditions are met. Check current chart, '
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
                                 'the controlling mode for that installation. While G/S is only armed, the '
                                 'active vertical mode, for example ALT (altitude hold), keeps the aircraft '
                                 'level. Use aircraft-specific indications and procedures.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_002_C02',
                   'title': 'Comprendre la géométrie',
                   'title_en': 'Understand the geometry',
                   'content': 'Prenons une pente constante de 3°, sans compter l’arrondi juste avant '
                              'l’atterrissage, avec 1 NM = 6 076 ft et tan 3° ≈ 0,0524. Le gain de hauteur par '
                              'NM horizontal vaut environ 318 ft. À 5 NM du point de référence géométrique, la '
                              'hauteur au-dessus de ce point est environ 1 590 ft. Une altitude AMSL exige '
                              'd’ajouter l’altitude du point ; ce calcul ne remplace pas les altitudes de la '
                              'carte. La hauteur de franchissement du seuil doit être traitée explicitement '
                              'lorsque le seuil est la référence.\n'
                              '\n'
                              "### Identifier l'origine du profil\n"
                              "Le point où un modèle de pente coupe l'horizontale n'est pas nécessairement le "
                              'seuil. Quand la hauteur du plan au seuil est donnée, écrire : altitude '
                              'géométrique = altitude du seuil + hauteur du profil au seuil + distance '
                              'horizontale au seuil × gradient. Le gradient est une variation de hauteur par '
                              'distance, pas un taux par minute. Omettre la hauteur au seuil abaisse tout le '
                              "profil ; omettre l'altitude du seuil confond hauteur et altitude.\n"
                              '\n'
                              'Le modèle concerne un point géométrique de référence, pas la hauteur des roues. '
                              'Pour le calcul inverse, retrancher altitude du seuil et hauteur au seuil avant de '
                              "diviser par le gradient. Pour comparer un écart, calculer d'abord l'altitude "
                              'modèle au même point : une altitude plus élevée signifie au-dessus du modèle, pas '
                              'une instruction de rattrapage.\n'
                              '\n'
                              'Ne remplacer une distance horizontale au seuil par une lecture DME que si la '
                              'géométrie et les hypothèses le permettent. La source, la référence et la '
                              'composante oblique restent à vérifier. Un calcul exact sur la mauvaise distance '
                              'reste faux.',
                   'content_en': 'Take a constant 3° slope, leaving out the flare, with 1 NM = 6,076 ft and tan '
                                 '3° ≈ 0.0524. Height change per horizontal NM is approximately 318 ft. At 5 NM '
                                 'from the geometric reference point, height above that point is approximately '
                                 '1,590 ft. AMSL altitude requires adding reference-point elevation; this '
                                 'calculation does not replace charted altitudes. Threshold crossing height must '
                                 'be treated explicitly when the threshold is the reference.\n'
                                 '\n'
                                 '### Identify the profile origin\n'
                                 'The point where a slope model meets the horizontal is not necessarily the '
                                 'threshold. When the height of the path at the threshold is given, write: '
                                 'geometric altitude = threshold elevation + profile height at threshold + '
                                 'horizontal distance to threshold × gradient. Gradient is height change per '
                                 'distance, not a rate per minute. Omitting threshold height lowers the whole '
                                 'profile; omitting elevation confuses height with altitude.\n'
                                 '\n'
                                 'The model concerns a geometric reference point, not wheel height. For the '
                                 'inverse calculation, subtract threshold elevation and threshold height before '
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
                              'par les durées.',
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
                                 'weight to a short interval; any average must be weighted by time.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']},
                  {'concept_id': 'IR_062_002_C04',
                   'title': 'Surveiller la validité et les limites',
                   'title_en': 'Monitor validity and limits',
                   'content': 'Les indications ILS sont angulaires : une même déviation angulaire correspond à '
                              'une distance latérale plus petite près de la station. Des faux plans existent, '
                              'plus raides que le vrai : l’aiguille s’y centre aussi, mais à une altitude bien '
                              'trop élevée pour la distance. Respecter la géométrie et l’altitude d’interception '
                              'publiées, généralement en interceptant le plan depuis dessous. Une perturbation, '
                              'un drapeau de panne ou un mauvais mode ne doit pas être ignoré. En cas de perte '
                              'du guidage vertical, ne pas poursuivre automatiquement avec les minima ILS : '
                              'appliquer les procédures, vérifier si une autre approche publiée est autorisée et '
                              'préparée, sinon interrompre l’approche. Si vous l’interrompez avant le point '
                              'd’approche interrompue, gardez le guidage latéral jusqu’à ce point, puis suivez '
                              'la procédure publiée (OACI, Doc 8168).\n'
                              '\n'
                              '### Interpréter les limites sans inventer une procédure\n'
                              "À angle identique, l'écart linéaire est proportionnel à la distance dans un "
                              'modèle local : une demi-distance donne un demi-écart. Une déviation affichée '
                              "n'est donc pas une distance latérale fixe. À l'examen, retenez l'ordre de "
                              "grandeur : aiguille en butée, l'écart est d'environ 2,5° pour le localizer et "
                              '0,7° pour le glide path.\n'
                              '\n'
                              "On ne commence à descendre sur le glide qu'une fois établi sur le localizer, à "
                              "moins d'une demi-échelle de l'axe. Au-delà de la demi-échelle sur l'un ou "
                              "l'autre, la marge au-dessus des obstacles n'est plus garantie : remise des gaz "
                              'immédiate.\n'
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
                              'pas le signal perdu.',
                   'content_en': 'ILS indications are angular: the same angular deviation corresponds to less '
                                 'lateral distance near the station. False glide paths exist, steeper than the '
                                 'real one: the needle also centres on them, but at an altitude far too high for '
                                 'the distance. Respect published interception geometry and altitude, normally '
                                 'intercepting from below. Do not ignore disturbance, a failure flag or an '
                                 'incorrect mode. If vertical guidance is lost, do not automatically continue '
                                 'with ILS minima: follow procedures, verify whether another published approach '
                                 'is authorised and briefed, otherwise discontinue the approach. If you do so '
                                 'before the missed approach point, keep the lateral guidance to that point, '
                                 'then follow the published procedure (ICAO Doc 8168).\n'
                                 '\n'
                                 '### Interpret limits without inventing procedures\n'
                                 'For identical angles, linear offset is proportional to distance in a local '
                                 'model: half the distance gives half the offset. Displayed deviation is '
                                 'therefore not a fixed lateral distance. For the exam, remember the order of '
                                 'magnitude: at full-scale deflection, the deviation is about 2.5° for the '
                                 'localizer and 0.7° for the glide path.\n'
                                 '\n'
                                 'Start descending on the glide path only once established on the localizer, '
                                 'within half-scale deflection of the centre line. Beyond half-scale on either '
                                 'one, obstacle clearance is no longer guaranteed: go around immediately.\n'
                                 '\n'
                                 '**Guided reasoning example:** an indication appears while the selected source '
                                 'differs from the briefing. Compare source, identification and procedure before '
                                 'concluding valid capture; signal presence does not erase the discrepancy. A '
                                 'plausible technical explanation is not operational validation.\n'
                                 '\n'
                                 'Loss of vertical guidance creates neither a LOC clearance nor its conditions '
                                 'of use. Distinguish a published procedure, preparation, clearance, equipment '
                                 'and minima. When continuation conditions are not met, follow the relevant '
                                 'procedure; a calculated rate does not recreate the lost signal.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 062',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_062_002_C02',
                    'concept_title': 'Comprendre la géométrie',
                    'level': 3,
                    'question': 'L’annexe montre un plan de descente. Quel calcul donne l’altitude du plan au '
                                'point P ?',
                    'question_en': 'The appendix shows a descent path. Which calculation gives the altitude of '
                                   'the path at point P?',
                    'options': ['520 + 55 − 4,6 × 340',
                                '520 + 55 + 4,6 × 340',
                                '520 − 55 + 4,6 × 340',
                                '520 − 55 − 4,6 × 340'],
                    'options_en': ['520 + 55 − 4.6 × 340',
                                   '520 + 55 + 4.6 × 340',
                                   '520 − 55 + 4.6 × 340',
                                   '520 − 55 − 4.6 × 340'],
                    'correct_answer': '520 + 55 + 4,6 × 340',
                    'explanation': 'On part de l’altitude du seuil (520 ft), on ajoute la hauteur du plan au '
                                   'seuil (55 ft), puis ce qu’il monte en s’éloignant de la piste (4,6 × 340). '
                                   'Soustraire 55 ft ferait passer le plan sous le seuil ; soustraire le produit '
                                   'le ferait descendre en s’éloignant de la piste. Le plan est plus haut que le '
                                   'seuil, puis de plus en plus haut avec la distance : tout s’ajoute.',
                    'explanation_en': 'Start from the threshold elevation (520 ft), add the height of the path '
                                      'at the threshold (55 ft), then what it rises going away from the runway '
                                      '(4.6 × 340). Subtracting 55 ft would put the path below the threshold; '
                                      'subtracting the product would make it descend away from the runway. The '
                                      'path is above the threshold, then higher and higher with distance: '
                                      'everything is added.',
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
                    'question': 'Que donnent le localizer et le glide path d’un ILS ?',
                    'question_en': 'What do the localizer and the glide path of an ILS provide?',
                    'options': ['Localizer : écart latéral ; glide path : hauteur au-dessus du sol',
                                'Localizer : cap vers la piste ; glide path : écart vertical',
                                'Localizer : cap vers la piste ; glide path : hauteur au-dessus du sol',
                                'Localizer : écart latéral ; glide path : écart vertical'],
                    'options_en': ['Localizer: lateral deviation; glide path: height above ground',
                                   'Localizer: heading to the runway; glide path: vertical deviation',
                                   'Localizer: heading to the runway; glide path: height above ground',
                                   'Localizer: lateral deviation; glide path: vertical deviation'],
                    'correct_answer': 'Localizer : écart latéral ; glide path : écart vertical',
                    'explanation': 'Le localizer montre si vous êtes à gauche ou à droite de l’axe, le glide '
                                   'path si vous êtes au-dessus ou au-dessous du plan : ce sont deux écarts. Le '
                                   'localizer ne donne pas de cap : avec du vent de travers, le cap qui tient '
                                   'l’axe n’est pas celui de la piste. Le glide path ne donne pas de hauteur : '
                                   'elle vient de l’altimètre, comparée à la carte.',
                    'explanation_en': 'The localizer shows whether you are left or right of the centre line, the '
                                      'glide path whether you are above or below the path: both are deviations. '
                                      'The localizer gives no heading: in a crosswind, the heading that holds '
                                      'the centre line is not that of the runway. The glide path gives no '
                                      'height: that comes from the altimeter, compared with the chart.',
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
                    'question': 'Le pilote automatique affiche LOC actif, G/S (glide) armé et ALT actif ; les '
                                'deux aiguilles sont centrées à cet instant. Que fait l’avion dans le plan '
                                'vertical ?',
                    'question_en': 'The autopilot shows LOC active, G/S (glide slope) armed and ALT active; both '
                                   'needles are centred at this moment. What is the aircraft doing vertically?',
                    'options': ['Il suit le glide, car le mode G/S est armé',
                                'Il tient l’altitude, car LOC a priorité sur G/S',
                                'Il tient l’altitude, car le mode ALT est actif',
                                'Il suit le glide, car l’aiguille est centrée'],
                    'options_en': ['It follows the glide slope, because G/S mode is armed',
                                   'It holds altitude, because LOC takes priority over G/S',
                                   'It holds altitude, because ALT mode is active',
                                   'It follows the glide slope, because the needle is centred'],
                    'correct_answer': 'Il tient l’altitude, car le mode ALT est actif',
                    'explanation': 'Un mode armé attend ses conditions de capture : tant que G/S n’est pas '
                                   'actif, c’est ALT qui commande dans le plan vertical et l’avion reste en '
                                   'palier. Une aiguille centrée à un instant ne prouve pas la capture. LOC ne '
                                   'guide que latéralement : il n’a aucune priorité sur G/S, et les deux peuvent '
                                   'être actifs ensemble. Vérifiez que G/S passe actif et que l’avion se met à '
                                   'descendre.',
                    'explanation_en': 'An armed mode waits for its capture conditions: until G/S is active, ALT '
                                      'controls the vertical plane and the aircraft stays level. A needle '
                                      'centred for a moment does not prove capture. LOC guides only laterally: '
                                      'it has no priority over G/S, and both can be active together. Check that '
                                      'G/S becomes active and that the aircraft starts to descend.',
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
                    'question': 'En espace contrôlé, le contrôleur vous guide : « cap 250, maintenez 3 000 ft ». '
                                'L’ILS est identifié et l’aiguille du glide se centre, mais vous n’avez pas reçu '
                                'de clairance d’approche. Que faites-vous ?',
                    'question_en': 'In controlled airspace, ATC is vectoring you: “heading 250, maintain 3,000 '
                                   'ft”. The ILS is identified and the glide-path needle centres, but you have '
                                   'not received an approach clearance. What do you do?',
                    'options': ['Vous gardez 3 000 ft et le cap 250, puis demandez l’approche',
                                'Vous gardez 3 000 ft, mais tournez pour rejoindre le localizer',
                                'Vous descendez sur le glide, mais gardez le cap 250',
                                'Vous descendez sur le glide, puis annoncez l’avion établi'],
                    'options_en': ['You keep 3,000 ft and heading 250, then request the approach',
                                   'You keep 3,000 ft, but turn to join the localizer',
                                   'You descend on the glide path, but keep heading 250',
                                   'You descend on the glide path, then report established'],
                    'correct_answer': 'Vous gardez 3 000 ft et le cap 250, puis demandez l’approche',
                    'explanation': 'Recevoir l’ILS n’est pas être autorisé : sans clairance d’approche, le cap '
                                   'et l’altitude assignés restent en vigueur tous les deux. Rejoindre le '
                                   'localizer de vous-même quitte le cap donné, qui assure peut-être '
                                   'l’espacement avec un autre avion. Descendre sur le glide quitte l’altitude '
                                   'assignée, même si l’aiguille est centrée. Demandez la clairance avant de '
                                   'dépasser l’axe.',
                    'explanation_en': 'Receiving the ILS is not being cleared: without an approach clearance, '
                                      'both the assigned heading and the assigned altitude remain in force. '
                                      'Joining the localizer on your own leaves the heading given, which may be '
                                      'providing separation from another aircraft. Descending on the glide path '
                                      'leaves the assigned altitude, even if the needle is centred. Request the '
                                      'clearance before passing through the centre line.',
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
                    'question': 'Le DME de l’approche, installé après le seuil, donne la distance à sa propre '
                                'antenne. Vous êtes haut et proche de la piste : comment obtenir votre distance '
                                'horizontale au seuil ?',
                    'question_en': 'The approach DME, installed beyond the threshold, gives the distance to its '
                                   'own antenna. You are high and close to the runway: how do you obtain your '
                                   'horizontal distance from the threshold?',
                    'options': ['Corriger l’oblique, puis ajouter la distance seuil-antenne',
                                'Garder l’oblique, puis ajouter la distance seuil-antenne',
                                'Corriger l’oblique, puis retirer la distance seuil-antenne',
                                'Garder l’oblique, puis retirer la distance seuil-antenne'],
                    'options_en': ['Correct for slant range, then add the threshold-antenna distance',
                                   'Keep slant range, then add the threshold-antenna distance',
                                   'Correct for slant range, then subtract the threshold-antenna distance',
                                   'Keep slant range, then subtract the threshold-antenna distance'],
                    'correct_answer': 'Corriger l’oblique, puis retirer la distance seuil-antenne',
                    'explanation': 'Il faut deux corrections. D’abord passer de la distance oblique à la '
                                   'distance horizontale, avec le triangle : haut et près, l’écart est sensible. '
                                   'Ensuite retirer la distance entre le seuil et l’antenne, donnée par la carte '
                                   ': l’antenne est plus loin que le seuil. L’ajouter vaudrait pour une antenne '
                                   'placée avant le seuil ; garder l’oblique ne convient que loin de la station.',
                    'explanation_en': 'Two corrections are needed. First go from slant range to horizontal '
                                      'distance, with the triangle: high and close in, the difference is '
                                      'significant. Then subtract the distance between the threshold and the '
                                      'antenna, given by the chart: the antenna is farther away than the '
                                      'threshold. Adding it would suit an antenna placed before the threshold; '
                                      'keeping slant range is suitable only far from the station.',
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
                    'question': 'D’après l’annexe, à quelle altitude (AMSL) le plan de descente passe-t-il au '
                                'point P ?',
                    'question_en': 'According to the appendix, at what altitude (AMSL) does the descent path '
                                   'pass point P?',
                    'options': ['1 564 ft', '2 139 ft', '2 084 ft', '1 619 ft'],
                    'options_en': ['1,564 ft', '2,139 ft', '2,084 ft', '1,619 ft'],
                    'correct_answer': '2 139 ft',
                    'explanation': '4,6 × 340 = 1 564 ft de montée depuis le seuil ; on ajoute la hauteur au '
                                   'seuil (55 ft) et l’altitude du seuil (520 ft) : 2 139 ft. 2 084 oublie les '
                                   '55 ft, 1 619 oublie les 520 ft, 1 564 oublie les deux. Ce résultat n’est pas '
                                   'un minimum publié.',
                    'explanation_en': '4.6 × 340 = 1,564 ft of rise from the threshold; add the height at the '
                                      'threshold (55 ft) and the threshold elevation (520 ft): 2,139 ft. 2,084 '
                                      'forgets the 55 ft, 1,619 forgets the 520 ft, 1,564 forgets both. This '
                                      'result is not a published minimum.',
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
                    'question': 'Un plan de descente passe au seuil (520 ft AMSL) à une hauteur de 55 ft et '
                                'monte de 340 ft par NM en s’éloignant de la piste. À quelle distance du seuil '
                                'passe-t-il à 1 935 ft AMSL ?',
                    'question_en': 'A descent path crosses the threshold (520 ft AMSL) at a height of 55 ft and '
                                   'rises 340 ft per NM going away from the runway. How far from the threshold '
                                   'does it pass 1,935 ft AMSL?',
                    'options': ['4,16 NM', '5,53 NM', '5,69 NM', '4,00 NM'],
                    'options_en': ['4.16 NM', '5.53 NM', '5.69 NM', '4.00 NM'],
                    'correct_answer': '4,00 NM',
                    'explanation': '(1 935 − 520 − 55) / 340 = 4,00 NM. 4,16 oublie les 55 ft ; 5,53 oublie '
                                   'l’altitude du seuil ; 5,69 divise l’altitude entière. Contrôle : 4 × 340 + '
                                   '55 + 520 = 1 935 ft.',
                    'explanation_en': '(1,935 − 520 − 55) / 340 = 4.00 NM. 4.16 forgets the 55 ft; 5.53 forgets '
                                      'the threshold elevation; 5.69 divides the whole altitude. Check: 4 × 340 '
                                      '+ 55 + 520 = 1,935 ft.',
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
                    'question': 'Vous suivez un plan de 340 ft/NM à 132 kt de vitesse sol. Quel taux de descente '
                                'faut-il ?',
                    'question_en': 'You are following a 340 ft/NM path at a groundspeed of 132 kt. What rate of '
                                   'descent is needed?',
                    'options': ['748 ft/min', '660 ft/min', '700 ft/min', '154,5 ft/min'],
                    'options_en': ['748 ft/min', '660 ft/min', '700 ft/min', '154.5 ft/min'],
                    'correct_answer': '748 ft/min',
                    'explanation': '132/60 = 2,2 NM par minute ; 2,2 × 340 = 748 ft/min. 660 vient de la règle « '
                                   'vitesse sol × 5 », valable à peu près pour un plan de 3° ; 700 applique 318 '
                                   'ft/NM, le gradient de 3°, à un plan plus raide ; 154,5 divise 340 par 2,2 au '
                                   'lieu de multiplier.',
                    'explanation_en': '132/60 = 2.2 NM per minute; 2.2 × 340 = 748 ft/min. 660 comes from the '
                                      '“groundspeed × 5” rule, roughly valid for a 3° path; 700 applies 318 '
                                      'ft/NM, the 3° gradient, to a steeper path; 154.5 divides 340 by 2.2 '
                                      'instead of multiplying.',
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
                    'question': 'Sur un plan de 340 ft/NM, votre vitesse sol passe de 132 à 168 kt. Quel taux de '
                                'descente faut-il maintenant pour rester sur le plan ?',
                    'question_en': 'On a 340 ft/NM path, your groundspeed goes from 132 to 168 kt. What rate of '
                                   'descent is now needed to stay on the path?',
                    'options': ['748 ft/min', '840 ft/min', '588 ft/min', '952 ft/min'],
                    'options_en': ['748 ft/min', '840 ft/min', '588 ft/min', '952 ft/min'],
                    'correct_answer': '952 ft/min',
                    'explanation': '168/60 × 340 = 952 ft/min : plus la vitesse sol est grande, plus il faut '
                                   'descendre vite pour rester sur le plan. 748 garde l’ancien taux ; 840 '
                                   'applique « vitesse sol × 5 » ; 588 réduit le taux au lieu de l’augmenter.',
                    'explanation_en': '168/60 × 340 = 952 ft/min: the higher the groundspeed, the faster you '
                                      'must descend to stay on the path. 748 keeps the old rate; 840 applies '
                                      '“groundspeed × 5”; 588 reduces the rate instead of increasing it.',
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
                    'question': 'Vous êtes sur le plan de descente. Votre vitesse sol augmente, mais vous gardez '
                                'le même taux de descente. Que se passe-t-il ?',
                    'question_en': 'You are on the descent path. Your groundspeed increases, but you keep the '
                                   'same rate of descent. What happens?',
                    'options': ['Vous perdez moins de hauteur par NM et passez sous le plan',
                                'Vous perdez moins de hauteur par NM et passez au-dessus du plan',
                                'Vous perdez plus de hauteur par NM et passez sous le plan',
                                'Vous perdez plus de hauteur par NM et passez au-dessus du plan'],
                    'options_en': ['You lose less height per NM and go below the path',
                                   'You lose less height per NM and go above the path',
                                   'You lose more height per NM and go below the path',
                                   'You lose more height per NM and go above the path'],
                    'correct_answer': 'Vous perdez moins de hauteur par NM et passez au-dessus du plan',
                    'explanation': 'Vous parcourez plus de distance pour la même perte de hauteur : votre pente '
                                   'devient plus faible que celle du plan, et vous passez au-dessus. « Plus de '
                                   'hauteur par NM » est l’effet d’une vitesse sol qui diminue, qui vous ferait '
                                   'passer sous le plan. Les deux autres réponses associent une pente et une '
                                   'position qui se contredisent. Pour rester sur le plan, il faut augmenter le '
                                   'taux de descente.',
                    'explanation_en': 'You cover more distance for the same height loss: your slope becomes '
                                      'shallower than the path, and you go above it. “More height per NM” is the '
                                      'effect of a decreasing groundspeed, which would take you below the path. '
                                      'The other two answers pair a slope with a position that contradicts it. '
                                      'To stay on the path, the rate of descent must be increased.',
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
                    'question': 'Vous suivez exactement un plan de 340 ft/NM, à 168 kt de vitesse sol pendant 15 '
                                's, puis à 132 kt pendant 30 s. Combien de hauteur perdez-vous en tout ?',
                    'question_en': 'You follow a 340 ft/NM path exactly, at a groundspeed of 168 kt for 15 s, '
                                   'then 132 kt for 30 s. How much height do you lose in total?',
                    'options': ['714 ft', '637,5 ft', '612 ft', '561 ft'],
                    'options_en': ['714 ft', '637.5 ft', '612 ft', '561 ft'],
                    'correct_answer': '612 ft',
                    'explanation': 'À 168 kt, 952 ft/min pendant 15 s : 238 ft. À 132 kt, 748 ft/min pendant 30 '
                                   's : 374 ft. Total : 612 ft. Contrôle par la distance : 0,7 + 1,1 = 1,8 NM, '
                                   'et 1,8 × 340 = 612 ft. 714 garde le premier taux jusqu’au bout, 561 prend le '
                                   'second dès le début ; 637,5 fait la moyenne des deux vitesses alors que les '
                                   'durées diffèrent.',
                    'explanation_en': 'At 168 kt, 952 ft/min for 15 s: 238 ft. At 132 kt, 748 ft/min for 30 s: '
                                      '374 ft. Total: 612 ft. Distance check: 0.7 + 1.1 = 1.8 NM, and 1.8 × 340 '
                                      '= 612 ft. 714 keeps the first rate to the end, 561 uses the second from '
                                      'the start; 637.5 averages the two speeds although the times differ.',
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
                    'question': 'À 8 NM de l’antenne du localizer, un certain écart de l’aiguille correspond à '
                                '96 m à côté de l’axe. À 2 NM, à combien de mètres correspond le même écart '
                                'd’aiguille ?',
                    'question_en': 'At 8 NM from the localizer antenna, a given needle deflection corresponds to '
                                   '96 m off the centre line. At 2 NM, how many metres does the same needle '
                                   'deflection correspond to?',
                    'options': ['24 m', '96 m', '384 m', '48 m'],
                    'options_en': ['24 m', '96 m', '384 m', '48 m'],
                    'correct_answer': '24 m',
                    'explanation': 'L’écart de l’aiguille mesure un angle : quatre fois plus près, il représente '
                                   'quatre fois moins de mètres, 96 × 2/8 = 24 m. 96 suppose un écart fixe en '
                                   'mètres ; 384 inverse le rapport ; 48 divise par deux au lieu de quatre. '
                                   'C’est pourquoi l’aiguille devient plus sensible près de la piste.',
                    'explanation_en': 'Needle deflection measures an angle: four times closer, it represents '
                                      'four times fewer metres, 96 × 2/8 = 24 m. 96 assumes a fixed offset in '
                                      'metres; 384 inverts the ratio; 48 divides by two instead of four. This is '
                                      'why the needle becomes more sensitive near the runway.',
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
                    'question': 'À 5 NM du seuil, l’aiguille du glide se centre alors que vous êtes à 5 260 ft '
                                'AMSL. Le seuil est à 400 ft AMSL ; le plan publié, de 3°, le franchit à 50 ft '
                                'et monte de 318 ft par NM. Que suivez-vous ?',
                    'question_en': 'At 5 NM from the threshold, the glide-path needle centres while you are at '
                                   '5,260 ft AMSL. The threshold is at 400 ft AMSL; the published 3° path '
                                   'crosses it at 50 ft and rises 318 ft per NM. What are you following?',
                    'options': ['Un faux plan : le vrai passe ici vers 1 640 ft AMSL',
                                'Un faux plan : le vrai passe ici vers 2 040 ft AMSL',
                                'Le vrai plan : l’altimètre surestime votre altitude',
                                'Le vrai plan : une aiguille centrée suffit à l’identifier'],
                    'options_en': ['A false path: the real one passes here at about 1,640 ft AMSL',
                                   'A false path: the real one passes here at about 2,040 ft AMSL',
                                   'The real path: the altimeter is overreading your altitude',
                                   'The real path: a centred needle is enough to identify it'],
                    'correct_answer': 'Un faux plan : le vrai passe ici vers 2 040 ft AMSL',
                    'explanation': 'Altitude du vrai plan à 5 NM : 400 + 50 + 5 × 318 = 2 040 ft AMSL. Vous êtes '
                                   'à plus de 3 000 ft au-dessus : c’est un faux plan, plus raide que le vrai, '
                                   'sur lequel l’aiguille se centre aussi. 1 640 ft est la hauteur au-dessus du '
                                   'seuil, sans les 400 ft d’altitude. Une erreur d’altimètre de 3 000 ft n’est '
                                   'pas plausible. Intercepter le plan par-dessous, à l’altitude de la carte, '
                                   'évite ce piège.',
                    'explanation_en': 'Altitude of the real path at 5 NM: 400 + 50 + 5 × 318 = 2,040 ft AMSL. '
                                      'You are more than 3,000 ft above it: this is a false path, steeper than '
                                      'the real one, on which the needle also centres. 1,640 ft is the height '
                                      'above the threshold, without the 400 ft elevation. An altimeter error of '
                                      '3,000 ft is not plausible. Intercepting the path from below, at the '
                                      'charted altitude, avoids this trap.',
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
                    'question': 'En approche ILS dans les nuages, avant le point d’approche interrompue, le '
                                'glide tombe en panne ; le localizer reste valide. L’approche au localizer seul '
                                'n’a été ni préparée ni autorisée. Que faites-vous ?',
                    'question_en': 'On an ILS approach in cloud, before the missed approach point, the glide '
                                   'path fails; the localizer remains valid. The localizer-only approach has '
                                   'been neither briefed nor cleared. What do you do?',
                    'options': ['Vous descendez dans l’axe jusqu’aux minima du localizer',
                                'Vous descendez dans l’axe jusqu’aux minima de l’ILS',
                                'Vous montez dans l’axe, puis suivez la procédure publiée',
                                'Vous montez en virant aussitôt vers le point d’attente'],
                    'options_en': ['You descend on the centre line to the localizer minima',
                                   'You descend on the centre line to the ILS minima',
                                   'You climb on the centre line, then follow the published procedure',
                                   'You climb while turning at once towards the holding point'],
                    'correct_answer': 'Vous montez dans l’axe, puis suivez la procédure publiée',
                    'explanation': 'Sans glide, l’ILS n’est plus complet et ses minima ne s’appliquent plus. '
                                   'L’approche au localizer seul a ses propres minima ; elle doit être préparée '
                                   'et autorisée, ce qui n’est pas le cas. Vous interrompez donc l’approche. '
                                   'Avant le point d’approche interrompue, on garde le guidage latéral jusqu’à '
                                   'ce point, puis on suit la procédure publiée (OACI, Doc 8168) : virer '
                                   'aussitôt fait sortir de l’espace protégé.',
                    'explanation_en': 'Without the glide path, the ILS is no longer complete and its minima no '
                                      'longer apply. The localizer-only approach has its own minima; it must be '
                                      'briefed and cleared, which is not the case. You therefore discontinue the '
                                      'approach. Before the missed approach point, keep the lateral guidance to '
                                      'that point, then follow the published procedure (ICAO Doc 8168): turning '
                                      'at once takes you out of the protected airspace.',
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
                    'question': 'La carte impose au moins 2 200 ft AMSL au point P de l’annexe. Calculez '
                                'l’altitude du plan de descente en P : où passe-t-il par rapport à ce minimum ?',
                    'question_en': 'The chart requires at least 2,200 ft AMSL at point P of the appendix. '
                                   'Calculate the altitude of the descent path at P: where does it pass relative '
                                   'to this minimum?',
                    'options': ['61 ft au-dessus du minimum',
                                '116 ft au-dessous du minimum',
                                '116 ft au-dessus du minimum',
                                '61 ft au-dessous du minimum'],
                    'options_en': ['61 ft above the minimum',
                                   '116 ft below the minimum',
                                   '116 ft above the minimum',
                                   '61 ft below the minimum'],
                    'correct_answer': '61 ft au-dessous du minimum',
                    'explanation': 'Altitude du plan en P : 520 + 55 + 4,6 × 340 = 2 139 ft, soit 2 200 − 2 139 '
                                   '= 61 ft sous le minimum. 116 ft oublie les 55 ft de hauteur au seuil ; « '
                                   'au-dessus » inverse la soustraction. Le minimum publié l’emporte sur votre '
                                   'calcul : vous passez P à 2 200 ft ou plus, puis vous cherchez d’où vient '
                                   'l’écart (point, altitude de référence ou données).',
                    'explanation_en': 'Altitude of the path at P: 520 + 55 + 4.6 × 340 = 2,139 ft, i.e. 2,200 − '
                                      '2,139 = 61 ft below the minimum. 116 ft forgets the 55 ft threshold '
                                      'height; “above” reverses the subtraction. The published minimum overrides '
                                      'your calculation: you pass P at 2,200 ft or higher, then look for the '
                                      'source of the difference (point, altitude reference or data).',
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
