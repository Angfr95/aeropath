"""Bilingual teaching content, revised after individual pedagogical review."""
from shared.authoring import save


def build():
    data = {'metadata': {'module_id': 'IR_050_001',
                  'program': 'IR',
                  'subject': 'meteo',
                  'chapter_title': 'Givrage : reconnaître et décider',
                  'chapter_title_en': 'Icing: recognition and decisions',
                  'reference_checked_on': '2026-09-29',
                  'learning_objective': 'Expliquer les mécanismes et limites de protection, distinguer '
                                        'observation et conclusion, puis comparer des sorties sous contraintes '
                                        'd’altitude, de carburant et de performances.',
                  'learning_objective_en': 'Explain mechanisms and protection limits, distinguish observation '
                                           'from inference, and compare exits under altitude, fuel and '
                                           'performance constraints.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Température, nuages et profil vertical',
                                    'Portance, traînée et décrochage',
                                    'Lecture des limitations et calcul distance/vitesse/temps'],
                  'exam_subject': '050',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050',
                  'official_subject_format': {'questions': 63,
                                              'minutes': 90,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA AC 91-74B — mécanismes et effets du givrage, référence technique',
                               'url': 'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf'},
                              {'title': 'FAA AIM 7 — dépôts et observations, référence technique',
                               'url': 'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html'},
                              {'title': 'EASA Air Operations — conditions givrantes',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'IR(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['IR', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/ir-050-001.svg',
                                   'title': 'Même température, une seule aile givre',
                                   'title_en': 'Same temperature, only one wing ices up',
                                   'subtitle': 'Il faut du froid et de l’eau liquide ; la durée d’exposition '
                                               'fait l’épaisseur.',
                                   'subtitle_en': 'It takes cold and liquid water; exposure time builds the '
                                                  'thickness.',
                                   'alt': 'Deux profils d’aile à −6 °C : propre dans l’air sec, couvert de glace '
                                          'au bord d’attaque dans un nuage de gouttes liquides.',
                                   'alt_en': 'Two wing sections at −6 °C: clean in dry air, iced at the leading '
                                             'edge in a cloud of liquid drops.'}},
     'concepts': [{'concept_id': 'IR_050_001_C01',
                   'title': 'Identifier les conditions',
                   'title_en': 'Identify conditions',
                   'content': '### Objectifs et méthode\n'
                              '\n'
                              'Expliquer le mécanisme avant de choisir une action : quelles données '
                              'observez-vous, que permettent-elles de conclure et que manque-t-il ? À la fin du '
                              'chapitre, vous devez pouvoir relier les conditions au dépôt, distinguer '
                              'protection et domaine approuvé, puis comparer des issues. Les actions propres à '
                              'un avion viennent de son manuel de vol.\n'
                              '\n'
                              '### Relier eau, température et exposition\n'
                              '\n'
                              'Une goutte en surfusion reste liquide sous 0 °C et peut geler à l’impact. Pour '
                              'raisonner sur l’accumulation, examiner ensemble eau liquide disponible, '
                              'température, taille des gouttes et durée d’exposition. Deux zones à −5 °C ne '
                              'présentent donc pas nécessairement le même risque. Cette comparaison concerne le '
                              'givrage de cellule par impact ; elle ne décrit pas tous les mécanismes de '
                              'givrage. Des cristaux de glace, déjà gelés, adhèrent peu à une cellule froide : '
                              'c’est l’eau encore liquide qui la givre.\n'
                              '\n'
                              '**Exemple guidé :** à −6 °C, l’avion traverse de l’air sec, puis une couche '
                              'contenant des gouttes liquides. La température reste identique mais l’exposition '
                              'change. Comparer uniquement les températures ferait manquer l’apparition d’un '
                              'ingrédient du dépôt.\n'
                              '\n'
                              '### Lire un profil vertical\n'
                              '\n'
                              'Une couche positive en altitude peut faire fondre des précipitations qui entrent '
                              'ensuite dans une couche froide en restant liquides : c’est la pluie verglaçante. '
                              'La rencontrer révèle, en règle générale, de l’air positif plus haut. Une '
                              'température positive au sol ne décrit pas toute la trajectoire. L’isotherme 0 °C '
                              'est un repère : une inversion peut produire plusieurs franchissements. Croiser le '
                              'profil, les nuages, les précipitations et la validité des observations.\n'
                              '\n'
                              '**Auto-évaluation :** « −8 °C à 7 000 ft » suffit-il à quantifier le dépôt ? Non '
                              ': il manque notamment l’eau liquide, les gouttes, l’exposition et les '
                              'caractéristiques de l’avion. Une température favorable au mécanisme n’est pas une '
                              'mesure de l’accumulation.',
                   'content_en': '### Objectives and method\n'
                                 '\n'
                                 'Explain the mechanism before choosing an action: what do you observe, what can '
                                 'you conclude and what is missing? By the end, relate conditions to '
                                 'accumulation, distinguish protection from the approved envelope, and compare '
                                 'escape options. Aircraft-specific actions come from its flight manual.\n'
                                 '\n'
                                 '### Link water, temperature and exposure\n'
                                 '\n'
                                 'A supercooled droplet remains liquid below 0 °C and may freeze on impact. '
                                 'Consider available liquid water, temperature, droplet size and exposure time '
                                 'together. Two areas at −5 °C need not present the same risk. This comparison '
                                 'concerns impact icing on the airframe, not every icing mechanism. Ice '
                                 'crystals, already frozen, adhere little to a cold airframe: it is the water '
                                 'still liquid that ices it.\n'
                                 '\n'
                                 '**Worked example:** at −6 °C, an aircraft crosses dry air, then a layer '
                                 'containing liquid droplets. Temperature remains unchanged but exposure '
                                 'changes. Comparing temperature alone misses the appearance of an ingredient '
                                 'for accumulation.\n'
                                 '\n'
                                 '### Read a vertical profile\n'
                                 '\n'
                                 'A warm layer aloft can melt precipitation, which then enters a cold layer '
                                 'while remaining liquid: this is freezing rain. Meeting it generally reveals '
                                 'above-freezing air higher up. Positive surface temperature does not describe '
                                 'the entire flight path. The freezing level is a reference: an inversion may '
                                 'produce several crossings. Cross-check the profile, clouds, precipitation and '
                                 'observation validity.\n'
                                 '\n'
                                 '**Self-check:** is “−8 °C at 7,000 ft” enough to quantify a deposit? No: '
                                 'liquid water, droplets, exposure and aircraft characteristics are among the '
                                 'missing inputs. A temperature favourable to the mechanism is not a measurement '
                                 'of accumulation.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 050',
                   'tags': ['IR']},
                  {'concept_id': 'IR_050_001_C02',
                   'title': 'Distinguer les dépôts',
                   'title_en': 'Distinguish deposits',
                   'content': '### Décrire avant d’interpréter\n'
                              '\n'
                              'Le givre blanc (« rime ice ») est généralement opaque et rugueux : de petites '
                              'gouttes gèlent très vite et emprisonnent de l’air, surtout au-dessous de −15 °C '
                              'environ. Un dépôt plus transparent se forme quand l’eau s’étale avant de geler '
                              'lentement : c’est le givre transparent, ou verglas (« clear ice » en anglais), '
                              'favorisé par de grosses gouttes et une température comprise entre 0 et −10 °C '
                              'environ. Le dépôt mixte combine des caractéristiques des deux. Ces descriptions '
                              'expliquent un mécanisme ; elles ne constituent pas un classement universel de '
                              'dangerosité.\n'
                              '\n'
                              'Noter le lieu du dépôt, son évolution et les changements de comportement. Blanc '
                              'ne signifie pas bénin ; peu visible ne signifie pas absent. Une observation '
                              'partielle ne permet pas de déduire l’état de toutes les surfaces.\n'
                              '\n'
                              '### Grosses gouttes et zones protégées\n'
                              '\n'
                              'Les grosses gouttes surfondues peuvent atteindre des zones derrière les surfaces '
                              'protégées. Pluie ou bruine verglaçante demandent donc une attention particulière '
                              'au domaine approuvé. Distinguer système installé, système fonctionnel et '
                              'conditions comprises dans les limitations : aucune de ces informations ne '
                              'remplace les deux autres.\n'
                              '\n'
                              '**Cas guidé :** le dégivrage nettoie sa zone, mais une bande de glace apparaît '
                              'plus en arrière. L’observation est une accumulation hors de la zone protégée. '
                              'Elle ne prouve pas, à elle seule, une panne électrique : le système peut '
                              'fonctionner sans maîtriser cette exposition. Appliquer les procédures associées '
                              'et organiser la sortie selon le manuel, sans attendre une identification parfaite '
                              'des gouttes.\n'
                              '\n'
                              '**Vérification personnelle :** pouvez-vous expliquer pourquoi « le bord d’attaque '
                              'est propre » ne prouve pas « l’avion est protégé partout » ? Le premier constat '
                              'ne porte que sur une zone ; la conclusion étend abusivement son périmètre.',
                   'content_en': '### Describe before interpreting\n'
                                 '\n'
                                 'Rime ice is generally opaque and rough: small droplets freeze very quickly and '
                                 'trap air, mostly below about −15 °C. A more transparent deposit forms when '
                                 'water spreads before freezing slowly: this is clear ice, favoured by large '
                                 'droplets and a temperature between about 0 and −10 °C. Mixed ice combines '
                                 'characteristics of both. These descriptions explain a mechanism; they are not '
                                 'a universal ranking of danger.\n'
                                 '\n'
                                 'Note deposit location, development and changes in aircraft behaviour. White '
                                 'does not mean harmless; hard to see does not mean absent. Partial observation '
                                 'cannot establish the condition of every surface.\n'
                                 '\n'
                                 '### Large droplets and protected areas\n'
                                 '\n'
                                 'Supercooled large droplets can reach areas aft of protected surfaces. Freezing '
                                 'rain or drizzle therefore requires particular attention to the approved '
                                 'envelope. Distinguish installed equipment, functioning equipment and '
                                 'conditions within limitations: none substitutes for the other two.\n'
                                 '\n'
                                 '**Worked case:** de-icing clears its own area, but a band of ice appears '
                                 'farther aft. The observation is accumulation outside the protected area. '
                                 'Alone, it does not prove electrical failure: the system may function without '
                                 'controlling this exposure. Apply the relevant procedures and arrange an exit '
                                 'according to the manual without waiting for perfect droplet identification.\n'
                                 '\n'
                                 '**Self-check:** why does “the leading edge is clear” not prove “the aircraft '
                                 'is protected everywhere”? The first observation covers one area; the '
                                 'conclusion unjustifiably extends its scope.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 050',
                   'tags': ['IR']},
                  {'concept_id': 'IR_050_001_C03',
                   'title': 'Comprendre les effets',
                   'title_en': 'Understand effects',
                   'content': '### Une dégradation de forme, pas seulement de masse\n'
                              '\n'
                              'Rugosité et déformation du profil perturbent l’écoulement. La traînée peut '
                              'augmenter et la portance maximale diminuer : l’aile décroche alors à une vitesse '
                              'plus élevée, d’une valeur inconnue du pilote. La masse de glace ne décrit donc '
                              'pas à elle seule le problème. Une faible épaisseur visible ne permet pas de '
                              'calculer une marge de sécurité.\n'
                              '\n'
                              '**Cas guidé :** à altitude, configuration et puissance inchangées, la vitesse '
                              'diminue pendant une accumulation observée. Une augmentation de traînée est une '
                              'explication cohérente à vérifier. Cette tendance ne donne pas une nouvelle '
                              'vitesse de décrochage : il manque les données de l’avion. Recouper les '
                              'indications et appliquer les procédures, sans inventer une majoration universelle '
                              'en nœuds.\n'
                              '\n'
                              '### Un paramètre stable peut masquer la tendance\n'
                              '\n'
                              'Le pilote automatique peut maintenir l’altitude alors que les marges se dégradent '
                              ': à mesure que la vitesse baisse, il cabre pour garder la portance, et l’avion se '
                              'rapproche du décrochage. L’altitude stable ne mesure ni l’état de surface ni la '
                              'marge de vitesse. Surveiller les paramètres et respecter les limitations '
                              'd’utilisation du pilote automatique propres à l’avion ; ce chapitre ne prescrit '
                              'pas de procédure universelle de déconnexion ou de récupération.\n'
                              '\n'
                              'Sondes, hélices, entrées d’air et empennages peuvent aussi être affectés. Un '
                              'pitot chauffé ne démontre pas la protection de l’aile. Une IAS (vitesse indiquée) '
                              'cohérente peut coexister avec une aérodynamique dégradée. Ne pas transposer '
                              'indistinctement une procédure de décrochage d’aile à une anomalie d’empennage : '
                              'les actions viennent de la procédure adaptée à l’avion et aux symptômes.',
                   'content_en': '### A change in shape, not just mass\n'
                                 '\n'
                                 'Roughness and altered aerofoil shape disturb airflow. Drag may increase and '
                                 'maximum lift decrease: the wing then stalls at a higher speed, by an amount '
                                 'unknown to the pilot. Ice mass alone therefore does not describe the problem. '
                                 'A thin visible deposit cannot quantify a safety margin.\n'
                                 '\n'
                                 '**Worked case:** at unchanged altitude, configuration and power, speed '
                                 'decreases during observed accumulation. Increased drag is a consistent '
                                 'explanation to check. The trend does not supply a new stall speed: aircraft '
                                 'data are missing. Cross-check indications and apply procedures rather than '
                                 'inventing a universal increment in knots.\n'
                                 '\n'
                                 '### One stable parameter can hide the trend\n'
                                 '\n'
                                 'Autopilot may maintain altitude while margins deteriorate: as speed falls, it '
                                 'pitches up to keep the lift, and the aircraft gets closer to the stall. Stable '
                                 'altitude measures neither surface condition nor airspeed margin. Monitor '
                                 'parameters and respect aircraft-specific autopilot limitations; this chapter '
                                 'prescribes no universal disconnection or recovery procedure.\n'
                                 '\n'
                                 'Probes, propellers, intakes and tail surfaces may also be affected. A heated '
                                 'pitot does not establish wing protection. Consistent IAS (indicated airspeed) '
                                 'may coexist with degraded aerodynamics. Do not indiscriminately transfer a '
                                 'wing-stall procedure to a tailplane anomaly: use procedures appropriate to the '
                                 'aircraft and symptoms.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 050',
                   'tags': ['IR']},
                  {'concept_id': 'IR_050_001_C04',
                   'title': 'Préparer une sortie',
                   'title_en': 'Plan an exit',
                   'content': '### Comparer des options sous contraintes\n'
                              '\n'
                              'L’antigivrage vise à prévenir l’accumulation ; le dégivrage à retirer le dépôt, '
                              'par exemple avec des boudins pneumatiques qui se gonflent pour casser la glace. '
                              'Un antigivrage se met donc en marche avant l’entrée en zone givrante. Leur emploi '
                              'dépend du système. Attendre arbitrairement une épaisseur ou transposer le cycle '
                              'd’un autre avion n’est pas une méthode générale.\n'
                              '\n'
                              'Commencer par éliminer les issues incompatibles avec relief, performances, '
                              'limitations, météo ou carburant. Comparer ensuite le temps d’exposition des '
                              'options restantes. Une clairance disponible ne démontre pas la faisabilité ; une '
                              'trajectoire calculée ne constitue pas une clairance.\n'
                              '\n'
                              '**Exemple guidé, profils fixes :** A conduit en air clair à 6 NM, à 6 500 ft, '
                              'alors que le minimum applicable est 7 000 ft. B conduit en air clair à 18 NM, à 8 '
                              '000 ft, avec le même minimum. Vitesse sol (GS) 120 kt pour les deux ; toutes les '
                              'autres contraintes sont vérifiées pour B. A demanderait 60 × 6/120 = 3 minutes '
                              'mais viole le minimum. B demande 9 minutes et satisfait les données. Choisir '
                              'd’abord le temps le plus court ferait retenir une route interdite.\n'
                              '\n'
                              '### Réévaluer avec les observations\n'
                              '\n'
                              'Si le dépôt contredit la prévision, actualiser la décision avec position, niveau, '
                              'heure, évolution et effets observés. Un compte rendu ancien, à un autre niveau ou '
                              'd’un autre avion ne garantit pas vos conditions. L’absence de compte rendu ne '
                              'prouve pas l’absence de glace. À votre tour, signalez au contrôle tout givrage '
                              'modéré ou fort, même s’il était prévu : c’est obligatoire (SERA.12005).\n'
                              '\n'
                              '**À restituer sans le cours :** séparer observation et interprétation ; expliquer '
                              'pourquoi un système fonctionnel peut ne pas suffire ; éliminer une issue '
                              'incompatible avant de comparer les temps ; préciser les données encore inconnues. '
                              'Une réponse justifiée nomme les informations utilisées et les limites de sa '
                              'conclusion.\n'
                              '\n'
                              '### Ne pas laisser le temps décider seul\n'
                              'Devant un cas nouveau, écrivez une ligne par sortie possible : altitude prévue et '
                              'minimum, limites de l’avion, météo jusqu’à la sortie, distance, vitesse sol, '
                              'carburant nécessaire et disponible. Éliminez ce qui est impossible avant de '
                              'comparer les durées. Si une donnée manque, écrivez « inconnue », pas « favorable '
                              '».\n'
                              '\n'
                              '**Contre-exemple guidé :** C demande 7 minutes, mais ses performances de montée '
                              'dans les conditions prévues ne sont pas établies ; D demande 11 minutes et ses '
                              'contraintes sont vérifiées. Les seules durées ne démontrent pas que C est '
                              'réalisable. La donnée à rechercher concerne précisément sa montée. Quand les deux '
                              'routes sont possibles, la plus courte limite l’exposition ; mais le temps ne '
                              'mesure pas à lui seul la gravité du dépôt.',
                   'content_en': '### Compare options against constraints\n'
                                 '\n'
                                 'Anti-icing aims to prevent accumulation; de-icing removes deposits, for '
                                 'example with pneumatic boots that inflate to break the ice. Anti-icing is '
                                 'therefore switched on before entering the icing area. Operation depends on '
                                 'system design. Arbitrarily waiting for a thickness or copying another '
                                 'aircraft’s cycle is not a general method.\n'
                                 '\n'
                                 'First reject exits incompatible with terrain, performance, limitations, '
                                 'weather or fuel. Then compare exposure time for the remaining options. An '
                                 'available clearance does not establish feasibility; a calculated path is not a '
                                 'clearance.\n'
                                 '\n'
                                 '**Worked example, fixed profiles:** A reaches clear air 6 NM away at 6,500 ft, '
                                 'but the applicable minimum is 7,000 ft. B reaches clear air 18 NM away at '
                                 '8,000 ft with the same minimum. Groundspeed (GS) is 120 kt for both; all other '
                                 'constraints are verified for B. A would take 60 × 6/120 = 3 minutes but '
                                 'violates the minimum. B takes 9 minutes and meets the inputs. Selecting the '
                                 'shortest time first would favour a prohibited route.\n'
                                 '\n'
                                 '### Reassess using observations\n'
                                 '\n'
                                 'If accumulation contradicts the forecast, update the decision using position, '
                                 'level, time, trend and observed effects. An old report, another level or '
                                 'another aircraft cannot guarantee your conditions. The absence of reports does '
                                 'not prove the absence of ice. In turn, report any moderate or severe icing to '
                                 'ATC, even if it was forecast: this is mandatory (SERA.12005).\n'
                                 '\n'
                                 '**Recall without the lesson:** separate observation and interpretation; '
                                 'explain why functioning equipment may not suffice; reject an incompatible exit '
                                 'before comparing times; identify missing information. A justified answer names '
                                 'the inputs used and the limits of its conclusion.\n'
                                 '\n'
                                 '### Time alone must not decide\n'
                                 'For a new case, write one line per possible exit: planned altitude and '
                                 'minimum, aircraft limitations, weather up to the exit, distance, groundspeed, '
                                 'fuel required and available. Eliminate what is impossible before comparing '
                                 'times. If information is missing, write “unknown”, not “favourable”.\n'
                                 '\n'
                                 '**Worked counterexample:** C takes seven minutes but climb performance in the '
                                 'expected conditions is unestablished; D takes eleven minutes with verified '
                                 "constraints. Durations alone do not establish C's feasibility. The missing "
                                 'evidence concerns its climb. When both routes are possible, the shorter one '
                                 'limits exposure; but time alone does not measure how serious the deposit is.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 050',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_050_001_C01',
                    'concept_title': 'Identifier les conditions',
                    'level': 3,
                    'question': 'Votre route traverse trois zones à −6 °C : A en air sec et clair ; B dans un '
                                'nuage de gouttes liquides ; C dans un nuage formé seulement de cristaux de '
                                'glace. Où la cellule risque-t-elle surtout de givrer, et pourquoi ?',
                    'question_en': 'Your route crosses three areas at −6 °C: A in clear, dry air; B in a cloud '
                                   'of liquid droplets; C in a cloud made only of ice crystals. Where is the '
                                   'airframe most likely to ice up, and why?',
                    'options': ['En B : les gouttes liquides gèlent à l’impact',
                                'En C : les cristaux collent à la surface froide',
                                'En A : l’air sec refroidit davantage la cellule',
                                'En B et en C : tout nuage givre à cette température'],
                    'options_en': ['In B: the liquid droplets freeze on impact',
                                   'In C: the crystals stick to the cold surface',
                                   'In A: dry air cools the airframe more',
                                   'In B and C: any cloud causes icing at this temperature'],
                    'correct_answer': 'En B : les gouttes liquides gèlent à l’impact',
                    'explanation': 'En B, les gouttes sont en surfusion : liquides sous 0 °C, elles gèlent en '
                                   'touchant l’avion. En C, l’eau est déjà gelée : les cristaux rebondissent et '
                                   'adhèrent peu à une cellule froide. En A, il n’y a pas d’eau à geler, même à '
                                   'la même température. Une température négative et un nuage ne suffisent donc '
                                   'pas : il faut de l’eau encore liquide.',
                    'explanation_en': 'In B, the droplets are supercooled: liquid below 0 °C, they freeze on '
                                      'contact with the aircraft. In C, the water is already frozen: the '
                                      'crystals bounce off and adhere little to a cold airframe. In A there is '
                                      'no water to freeze, even at the same temperature. A temperature below '
                                      'zero and a cloud are therefore not enough: the water must still be '
                                      'liquid.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C01',
                    'concept_title': 'Identifier les conditions',
                    'level': 3,
                    'question': 'Un sondage donne : 0 °C à 5 000 ft, −2 °C à 6 000 ft, +1 °C à 7 000 ft et −3 °C '
                                'à 9 000 ft. Les nuages contiennent de l’eau liquide à tous ces niveaux. À quels '
                                'niveaux des gouttes surfondues peuvent-elles givrer la cellule ?',
                    'question_en': 'A sounding gives: 0 °C at 5,000 ft, −2 °C at 6,000 ft, +1 °C at 7,000 ft and '
                                   '−3 °C at 9,000 ft. The clouds contain liquid water at all these levels. At '
                                   'which levels can supercooled droplets cause airframe icing?',
                    'options': ['À 6 000, 7 000 et 9 000 ft', 'À 9 000 ft', 'À 6 000 ft', 'À 6 000 et 9 000 ft'],
                    'options_en': ['At 6,000, 7,000 and 9,000 ft',
                                   'At 9,000 ft',
                                   'At 6,000 ft',
                                   'At 6,000 and 9,000 ft'],
                    'correct_answer': 'À 6 000 et 9 000 ft',
                    'explanation': 'Une goutte surfondue est liquide sous 0 °C : c’est le cas à 6 000 ft (−2 °C) '
                                   'et à 9 000 ft (−3 °C). À 7 000 ft, l’inversion ramène l’air au-dessus de 0 '
                                   '°C. Compter les trois niveaux suppose qu’il gèle partout au-dessus de la '
                                   'première isotherme 0 °C ; ne garder que 6 000 ft ou que 9 000 ft oublie que '
                                   'l’isotherme est franchie plusieurs fois.',
                    'explanation_en': 'A supercooled droplet is liquid below 0 °C: this is the case at 6,000 ft '
                                      '(−2 °C) and at 9,000 ft (−3 °C). At 7,000 ft, the inversion brings the '
                                      'air back above 0 °C. Counting all three levels assumes that it is '
                                      'freezing everywhere above the first 0 °C level; keeping only 6,000 ft or '
                                      'only 9,000 ft forgets that the freezing level is crossed several times.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C01',
                    'concept_title': 'Identifier les conditions',
                    'level': 3,
                    'question': 'À −5 °C, l’avion A a passé dix minutes dans un nuage et l’avion B, du même '
                                'type, cinq minutes dans un autre nuage. Que faut-il savoir de plus pour '
                                'comparer la glace déposée ?',
                    'question_en': 'At −5 °C, aircraft A spent ten minutes in a cloud and aircraft B, of the '
                                   'same type, five minutes in another cloud. What else must be known to compare '
                                   'the ice deposited?',
                    'options': ['La pression et l’humidité de l’air entre les nuages',
                                'L’altitude-pression et la température de l’air au sol',
                                'La quantité d’eau liquide et la taille des gouttes',
                                'La quantité de cristaux et l’épaisseur des nuages'],
                    'options_en': ['The pressure and the humidity of the air between the clouds',
                                   'The pressure altitude and the surface air temperature',
                                   'The amount of liquid water and the size of the droplets',
                                   'The amount of ice crystals and the thickness of the clouds'],
                    'correct_answer': 'La quantité d’eau liquide et la taille des gouttes',
                    'explanation': 'A est resté plus longtemps, mais son nuage contenait peut-être moins d’eau. '
                                   'À température et type d’avion égaux, le dépôt dépend de la quantité d’eau '
                                   'surfondue, de la taille des gouttes et de la durée. Les cristaux adhèrent '
                                   'peu ; l’épaisseur du nuage ne dit pas combien d’eau l’avion a rencontrée ; '
                                   'l’air hors du nuage et les conditions au sol n’agissent pas sur l’impact.',
                    'explanation_en': 'A stayed longer, but its cloud may have contained less water. For the '
                                      'same temperature and aircraft type, the deposit depends on the amount of '
                                      'supercooled water, the droplet size and the time. Crystals adhere little; '
                                      'cloud thickness does not say how much water the aircraft met; the air '
                                      'outside the cloud and surface conditions do not affect the impact.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C01',
                    'concept_title': 'Identifier les conditions',
                    'level': 3,
                    'question': 'En vol à −3 °C, une pluie de grosses gouttes gèle au contact de votre avion. En '
                                'règle générale, que révèle cette pluie sur l’air situé au-dessus de vous ?',
                    'question_en': 'In flight at −3 °C, rain made of large drops freezes on contact with your '
                                   'aircraft. As a general rule, what does this rain reveal about the air above '
                                   'you?',
                    'options': ['Il est plus froid qu’à votre niveau, jusqu’au sommet',
                                'Une couche y est à température positive',
                                'Une couche y est sèche et sans nuage',
                                'Il est à la même température, sans inversion'],
                    'options_en': ['It is colder than at your level, all the way up',
                                   'A layer there is above freezing',
                                   'A layer there is dry and free of cloud',
                                   'It is at the same temperature, without an inversion'],
                    'correct_answer': 'Une couche y est à température positive',
                    'explanation': 'C’est la pluie verglaçante : la neige a fondu dans une couche positive '
                                   'située plus haut, puis la pluie est tombée dans l’air froid en restant '
                                   'liquide. Il y a donc une inversion au-dessus de vous. De l’air froid '
                                   'jusqu’au sommet, ou sans inversion, aurait laissé tomber de la neige ; une '
                                   'couche sèche évaporerait la pluie au lieu de la produire. Ce givrage peut '
                                   'couvrir très vite l’avion de glace.',
                    'explanation_en': 'This is freezing rain: snow melted in an above-freezing layer higher up, '
                                      'then the rain fell into the cold air while remaining liquid. There is '
                                      'therefore an inversion above you. Air that is cold all the way up, or '
                                      'without an inversion, would have let snow fall; a dry layer would '
                                      'evaporate the rain rather than produce it. This icing can cover the '
                                      'aircraft with ice very quickly.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C02',
                    'concept_title': 'Distinguer les dépôts',
                    'level': 3,
                    'question': 'La glace qui se dépose sur l’aile est blanche, opaque et rugueuse. Comment '
                                's’est-elle formée ?',
                    'question_en': 'The ice building up on the wing is white, opaque and rough. How did it form?',
                    'options': ['Par congélation rapide de petites gouttes, qui emprisonne de l’air',
                                'Par congélation lente de grosses gouttes, qui s’étalent sur l’aile',
                                'Par congélation rapide de grosses gouttes, qui s’étalent sur l’aile',
                                'Par congélation lente de petites gouttes, qui emprisonne de l’air'],
                    'options_en': ['By rapid freezing of small droplets, trapping air',
                                   'By slow freezing of large droplets, spreading over the wing',
                                   'By rapid freezing of large droplets, spreading over the wing',
                                   'By slow freezing of small droplets, trapping air'],
                    'correct_answer': 'Par congélation rapide de petites gouttes, qui emprisonne de l’air',
                    'explanation': 'C’est du givre blanc (« rime ice ») : de petites gouttes gèlent dès le '
                                   'contact et emprisonnent de l’air, d’où l’aspect opaque et rugueux. De '
                                   'grosses gouttes, qui s’étalent avant de geler lentement, donnent au '
                                   'contraire une glace transparente (« clear ice »). Les deux autres réponses '
                                   'se contredisent dans leur mécanisme : l’air reste piégé parce que la '
                                   'congélation est rapide, et l’eau s’étale parce qu’elle est lente.',
                    'explanation_en': 'This is rime ice: small droplets freeze on contact and trap air, hence '
                                      'the opaque, rough appearance. Large droplets, which spread before '
                                      'freezing slowly, give transparent ice instead (clear ice). The other two '
                                      'answers have an inconsistent mechanism: air stays trapped because '
                                      'freezing is rapid, and water spreads because it is slow.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C02',
                    'concept_title': 'Distinguer les dépôts',
                    'level': 3,
                    'question': 'Quelles conditions favorisent le plus un dépôt de givre transparent (« clear '
                                'ice ») ?',
                    'question_en': 'Which conditions most favour a deposit of clear ice?',
                    'options': ['De petites gouttes, vers −20 °C',
                                'De petites gouttes, vers −3 °C',
                                'De grosses gouttes, vers −20 °C',
                                'De grosses gouttes, vers −3 °C'],
                    'options_en': ['Small droplets, around −20 °C',
                                   'Small droplets, around −3 °C',
                                   'Large droplets, around −20 °C',
                                   'Large droplets, around −3 °C'],
                    'correct_answer': 'De grosses gouttes, vers −3 °C',
                    'explanation': 'Pour que l’eau s’étale avant de geler, il faut beaucoup d’eau par goutte et '
                                   'une congélation lente, donc une température peu inférieure à 0 °C : de '
                                   'grosses gouttes, vers −3 °C. Vers −20 °C ou avec de petites gouttes, la '
                                   'congélation est rapide et donne plutôt du givre blanc. Se voir mal ne rend '
                                   'pas ce dépôt mince ni bénin : il est dense, adhère bien et peut déformer '
                                   'l’aile.',
                    'explanation_en': 'For water to spread before freezing, each drop must hold plenty of water '
                                      'and freezing must be slow, so the temperature must be only slightly below '
                                      '0 °C: large droplets, around −3 °C. Around −20 °C or with small droplets, '
                                      'freezing is rapid and tends to give rime instead. Being hard to see does '
                                      'not make this deposit thin or harmless: it is dense, sticks firmly and '
                                      'can alter the wing shape.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C02',
                    'concept_title': 'Distinguer les dépôts',
                    'level': 3,
                    'question': 'Le dégivrage nettoie bien le bord d’attaque, mais une bande de glace se forme '
                                'juste derrière la zone protégée. Quelle en est la cause la plus probable ?',
                    'question_en': 'De-icing clears the leading edge well, but a band of ice is forming just '
                                   'behind the protected area. What is the most likely cause?',
                    'options': ['De petites gouttes, qui gèlent dès le bord d’attaque',
                                'Des cristaux de glace, déposés par l’écoulement de l’air',
                                'De grosses gouttes surfondues, qui gèlent plus en arrière',
                                'Une panne partielle, qui laisse le bord d’attaque froid'],
                    'options_en': ['Small droplets, freezing as soon as they hit the leading edge',
                                   'Ice crystals, deposited there by the airflow',
                                   'Supercooled large droplets, freezing farther aft',
                                   'A partial failure, leaving the leading edge cold'],
                    'correct_answer': 'De grosses gouttes surfondues, qui gèlent plus en arrière',
                    'explanation': 'Les grosses gouttes surfondues frappent plus en arrière ou ruissellent avant '
                                   'de geler, au-delà de la zone que le système nettoie. C’est un signe '
                                   'classique de conditions trop sévères : appliquez le manuel et sortez de la '
                                   'zone. De petites gouttes gèleraient sur le bord d’attaque, où le système les '
                                   'retire ; les cristaux adhèrent peu ; un bord d’attaque propre montre que le '
                                   'système marche.',
                    'explanation_en': 'Supercooled large droplets strike farther aft or run back before '
                                      'freezing, beyond the area cleared by the system. This is a classic sign '
                                      'of conditions that are too severe: apply the manual and leave the area. '
                                      'Small droplets would freeze on the leading edge, where the system removes '
                                      'them; crystals adhere little; a clear leading edge shows that the system '
                                      'works.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C02',
                    'concept_title': 'Distinguer les dépôts',
                    'level': 3,
                    'question': 'Avant le départ, de la pluie verglaçante est prévue sur votre route. '
                                'L’équipement de protection contre le givre est installé et il fonctionne. Que '
                                'devez-vous encore vérifier pour savoir si cette route est permise ?',
                    'question_en': 'Before departure, freezing rain is forecast on your route. The ice '
                                   'protection equipment is installed and working. What must you still check to '
                                   'know whether this route is permitted?',
                    'options': ['L’épaisseur de glace que l’équipement peut retirer',
                                'Les conditions givrantes admises par le manuel de vol',
                                'Le compte rendu du dernier avion passé sur la route',
                                'La durée de la traversée à la vitesse de croisière'],
                    'options_en': ['The thickness of ice the equipment can remove',
                                   'The icing conditions allowed by the flight manual',
                                   'The report from the last aircraft to fly the route',
                                   'The time needed to cross at cruising speed'],
                    'correct_answer': 'Les conditions givrantes admises par le manuel de vol',
                    'explanation': 'Installé, en état de marche et approuvé pour ces conditions sont trois '
                                   'choses différentes : seules les limitations du manuel de vol disent quelles '
                                   'conditions givrantes l’avion peut affronter, et la pluie verglaçante en est '
                                   'souvent exclue. Ni une traversée courte, ni le passage d’un autre avion, ni '
                                   'une épaisseur retirée ne lèvent une limitation. Si elle s’applique, changez '
                                   'de route ou d’heure.',
                    'explanation_en': 'Installed, working and approved for these conditions are three different '
                                      'things: only the limitations in the flight manual say which icing '
                                      'conditions the aircraft may face, and freezing rain is often excluded. '
                                      'Neither a short crossing, nor another aircraft’s passage, nor a thickness '
                                      'removed lifts a limitation. If it applies, change the route or the time.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C03',
                    'concept_title': 'Comprendre les effets',
                    'level': 3,
                    'question': 'De la glace se dépose sur l’aile. L’altitude, la configuration et la puissance '
                                'ne changent pas, mais la vitesse diminue. Que deviennent la traînée et la '
                                'vitesse de décrochage ?',
                    'question_en': 'Ice is building up on the wing. Altitude, configuration and power do not '
                                   'change, but airspeed is falling. What happens to drag and stall speed?',
                    'options': ['La traînée augmente, la vitesse de décrochage aussi',
                                'La traînée augmente, la vitesse de décrochage diminue',
                                'La traînée diminue, la vitesse de décrochage augmente',
                                'La traînée diminue, la vitesse de décrochage aussi'],
                    'options_en': ['Drag increases, and so does the stall speed',
                                   'Drag increases, while the stall speed decreases',
                                   'Drag decreases, while the stall speed increases',
                                   'Drag decreases, and so does the stall speed'],
                    'correct_answer': 'La traînée augmente, la vitesse de décrochage aussi',
                    'explanation': 'La glace augmente la traînée : à puissance égale, la vitesse baisse. Elle '
                                   'réduit aussi la portance maximale : l’aile décroche à une vitesse plus '
                                   'élevée. La marge se réduit donc des deux côtés. Une traînée plus faible '
                                   'ferait accélérer l’avion ; une vitesse de décrochage plus basse supposerait '
                                   'une aile qui porte mieux. Recoupez aussi l’IAS (vitesse indiquée) : une '
                                   'sonde givrée peut la fausser.',
                    'explanation_en': 'Ice increases drag: at the same power, speed falls. It also reduces '
                                      'maximum lift: the wing stalls at a higher speed. The margin therefore '
                                      'shrinks from both sides. Lower drag would make the aircraft accelerate; a '
                                      'lower stall speed would require a wing that lifts better. Also '
                                      'cross-check the IAS (indicated airspeed): an iced probe can falsify it.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/ir-icing-effects.svg',
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C03',
                    'concept_title': 'Comprendre les effets',
                    'level': 3,
                    'question': 'Pilote automatique engagé, l’altitude reste stable pendant que la glace '
                                's’accumule et que la vitesse baisse. Que fait le pilote automatique, et que '
                                'devient la marge au décrochage ?',
                    'question_en': 'With the autopilot engaged, altitude stays stable while ice builds up and '
                                   'airspeed falls. What is the autopilot doing, and what happens to the stall '
                                   'margin?',
                    'options': ['Il cabre peu à peu l’avion, et la marge augmente',
                                'Il pique peu à peu l’avion, et la marge augmente',
                                'Il pique peu à peu l’avion, et la marge diminue',
                                'Il cabre peu à peu l’avion, et la marge diminue'],
                    'options_en': ['It gradually pitches up, and the margin increases',
                                   'It gradually pitches down, and the margin increases',
                                   'It gradually pitches down, and the margin decreases',
                                   'It gradually pitches up, and the margin decreases'],
                    'correct_answer': 'Il cabre peu à peu l’avion, et la marge diminue',
                    'explanation': 'Pour garder la même portance à une vitesse plus faible, le pilote '
                                   'automatique cabre peu à peu : l’incidence augmente et l’avion se rapproche '
                                   'du décrochage, sans que la trajectoire le montre. Piquer ferait perdre '
                                   'l’altitude qu’il doit tenir. Croire que la marge augmente prend une altitude '
                                   'stable pour un signe de sécurité. Surveillez la vitesse et respectez les '
                                   'limites d’emploi du pilote automatique.',
                    'explanation_en': 'To keep the same lift at a lower speed, the autopilot gradually pitches '
                                      'up: the angle of attack increases and the aircraft gets closer to the '
                                      'stall, without the flight path showing it. Pitching down would lose the '
                                      'altitude it has to hold. Believing that the margin increases takes a '
                                      'stable altitude for a sign of safety. Watch the airspeed and respect the '
                                      'autopilot limitations.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/ir-icing-effects.svg',
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C03',
                    'concept_title': 'Comprendre les effets',
                    'level': 3,
                    'question': 'Vos deux anémomètres indépendants indiquent la même vitesse et leurs sondes '
                                'sont chauffées, mais vous voyez de la glace sur une aile. Que vous manque-t-il '
                                'pour connaître votre marge au décrochage ?',
                    'question_en': 'Your two independent airspeed indicators show the same speed and their '
                                   'probes are heated, but you can see ice on one wing. What do you still need '
                                   'to know your stall margin?',
                    'options': ['La masse de glace déposée sur l’aile',
                                'La vitesse de décrochage de l’aile propre',
                                'La vitesse de décrochage de l’aile givrée',
                                'La température de l’air à votre niveau'],
                    'options_en': ['The mass of ice deposited on the wing',
                                   'The stall speed of the clean wing',
                                   'The stall speed of the iced wing',
                                   'The air temperature at your level'],
                    'correct_answer': 'La vitesse de décrochage de l’aile givrée',
                    'explanation': 'La marge est l’écart entre votre vitesse, ici confirmée par deux '
                                   'instruments, et la vitesse de décrochage du moment. La glace réduit la '
                                   'portance maximale et augmente cette vitesse d’une valeur que vous ne '
                                   'connaissez pas. Celle de l’aile propre, donnée par le manuel, est devenue '
                                   'trop optimiste. La masse de glace compte moins que la forme qu’elle donne au '
                                   'profil. Suivez les vitesses prévues pour le givrage et sortez de la zone.',
                    'explanation_en': 'The margin is the difference between your speed, confirmed here by two '
                                      'instruments, and the stall speed at that moment. Ice reduces maximum lift '
                                      'and raises this speed by an amount you do not know. That of the clean '
                                      'wing, given in the manual, has become too optimistic. The mass of ice '
                                      'matters less than the shape it gives the aerofoil. Use the speeds laid '
                                      'down for icing and leave the area.',
                    'use_exercise_svg': False,
                    'explanation_illustration': '/illustrations/ir-icing-effects.svg',
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C04',
                    'concept_title': 'Préparer une sortie',
                    'level': 3,
                    'question': 'Un avion a un antigivrage thermique du bord d’attaque ; un autre a un dégivrage '
                                'par boudins pneumatiques. Que fait chaque système face à la glace ?',
                    'question_en': 'One aircraft has thermal anti-icing on the leading edge; another has '
                                   'de-icing by pneumatic boots. What does each system do about the ice?',
                    'options': ['L’antigivrage retire le dépôt formé, les boudins empêchent sa formation',
                                'L’antigivrage empêche la formation du dépôt, les boudins le retirent',
                                'L’antigivrage et les boudins empêchent tous deux la formation du dépôt',
                                'L’antigivrage et les boudins retirent tous deux un dépôt déjà formé'],
                    'options_en': ['Anti-icing removes the deposit formed, the boots prevent it from forming',
                                   'Anti-icing prevents the deposit from forming, the boots remove it',
                                   'Anti-icing and boots both prevent the deposit from forming',
                                   'Anti-icing and boots both remove a deposit that has already formed'],
                    'correct_answer': 'L’antigivrage empêche la formation du dépôt, les boudins le retirent',
                    'explanation': 'L’antigivrage empêche la glace de se former : il doit donc être en marche '
                                   'avant l’entrée en zone givrante, au moment fixé par le manuel. Les boudins '
                                   'se gonflent pour casser la glace déjà formée : c’est un dégivrage. Inverser '
                                   'les rôles conduit à allumer l’antigivrage trop tard ; les confondre fait '
                                   'appliquer à un avion la procédure d’un autre.',
                    'explanation_en': 'Anti-icing prevents ice from forming: it must therefore be on before '
                                      'entering the icing area, at the time set by the manual. Boots inflate to '
                                      'break ice that has already formed: this is de-icing. Swapping the roles '
                                      'leads to switching anti-icing on too late; confusing them applies one '
                                      'aircraft’s procedure to another.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C04',
                    'concept_title': 'Préparer une sortie',
                    'level': 3,
                    'question': 'Selon SERA.12005 a), quand devez-vous signaler au contrôle, par une observation '
                                'spéciale, un givrage rencontré en vol ?',
                    'question_en': 'Under SERA.12005(a), when must you report icing encountered in flight to ATC '
                                   'as a special observation?',
                    'options': ['Dès qu’il est modéré, qu’il ait été prévu ou non',
                                'Dès qu’il est modéré, s’il n’avait pas été prévu',
                                'Quand il est fort, qu’il ait été prévu ou non',
                                'Quand il est fort, s’il n’avait pas été prévu'],
                    'options_en': ['As soon as it is moderate, whether it was forecast or not',
                                   'As soon as it is moderate, if it had not been forecast',
                                   'When it is severe, whether it was forecast or not',
                                   'When it is severe, if it had not been forecast'],
                    'correct_answer': 'Dès qu’il est modéré, qu’il ait été prévu ou non',
                    'explanation': 'SERA.12005 a) impose une observation spéciale chaque fois qu’un givrage '
                                   'modéré ou fort est rencontré ou observé. La règle ne fait pas d’exception '
                                   'pour un phénomène prévu : votre compte rendu confirme son niveau, son heure '
                                   'et son intensité réelle. Attendre un givrage fort prive les autres équipages '
                                   'de l’alerte. De même, votre propre décision se fonde sur la glace que vous '
                                   'voyez, pas sur la prévision.',
                    'explanation_en': 'SERA.12005(a) requires a special observation whenever moderate or severe '
                                      'icing is encountered or observed. The rule makes no exception for a '
                                      'forecast phenomenon: your report confirms its level, time and actual '
                                      'intensity. Waiting for severe icing deprives other crews of the warning. '
                                      'Likewise, your own decision is based on the ice you see, not on the '
                                      'forecast.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C04',
                    'concept_title': 'Préparer une sortie',
                    'level': 3,
                    'question': 'Trois routes permettent de sortir de la zone givrante (annexe). L’altitude '
                                'minimale est 7 000 ft et vous pouvez y consommer au plus 8 kg. A : 12 NM à 120 '
                                'kt de vitesse sol, à 6 500 ft. B : 21 NM à 140 kt, à 8 000 ft, 7 kg. C : 16 NM '
                                'à 120 kt, à 8 000 ft, 10 kg. Laquelle respecte les deux limites, et en combien '
                                'de temps sortez-vous ?',
                    'question_en': 'Three routes lead out of the icing area (appendix). The minimum altitude is '
                                   '7,000 ft and you may burn at most 8 kg on them. A: 12 NM at a groundspeed of '
                                   '120 kt, at 6,500 ft. B: 21 NM at 140 kt, at 8,000 ft, 7 kg. C: 16 NM at 120 '
                                   'kt, at 8,000 ft, 10 kg. Which one respects both limits, and how long does it '
                                   'take to get out?',
                    'options': ['Route A, 6 minutes',
                                'Route C, 8 minutes',
                                'Route B, 21 minutes',
                                'Route B, 9 minutes'],
                    'options_en': ['Route A, 6 minutes',
                                   'Route C, 8 minutes',
                                   'Route B, 21 minutes',
                                   'Route B, 9 minutes'],
                    'correct_answer': 'Route B, 9 minutes',
                    'explanation': 'A passe à 6 500 ft, sous le minimum de 7 000 ft. C demande 10 kg pour 8 '
                                   'disponibles. B respecte les deux limites et sort en 60 × 21/140 = 9 minutes '
                                   '; 21 minutes confond distance et temps. On élimine d’abord les routes '
                                   'impossibles, puis on compare les durées : A (6 minutes) et C (8 minutes) '
                                   'sont plus courtes, mais exclues.',
                    'explanation_en': 'A is flown at 6,500 ft, below the 7,000 ft minimum. C needs 10 kg with 8 '
                                      'available. B respects both limits and gets out in 60 × 21/140 = 9 '
                                      'minutes; 21 minutes confuses distance with time. First eliminate the '
                                      'impossible routes, then compare the times: A (6 minutes) and C (8 '
                                      'minutes) are shorter, but excluded.',
                    'use_exercise_svg': True,
                    'exercise_illustration': '/illustrations/ir-050-001-exits.svg',
                    'explanation_illustration': '/illustrations/ir-050-001-exits.svg',
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'},
                   {'concept_id': 'IR_050_001_C04',
                    'concept_title': 'Préparer une sortie',
                    'level': 3,
                    'question': 'La route A sort du nuage en 5 minutes, à condition de gagner 1 500 ft pendant '
                                'ce temps. La route B en sort en 10 minutes, en palier, et tout y est vérifié. '
                                'Quel taux de montée moyen votre avion givré doit-il pouvoir tenir pour que A '
                                'soit possible ?',
                    'question_en': 'Route A leaves the cloud in 5 minutes, provided you gain 1,500 ft during '
                                   'that time. Route B leaves it in 10 minutes, in level flight, and everything '
                                   'on it has been checked. What average rate of climb must your iced aircraft '
                                   'be able to hold for A to be possible?',
                    'options': ['150 ft/min', '125 ft/min', '300 ft/min', '100 ft/min'],
                    'options_en': ['150 ft/min', '125 ft/min', '300 ft/min', '100 ft/min'],
                    'correct_answer': '300 ft/min',
                    'explanation': '1 500 ft en 5 minutes demandent 1 500/5 = 300 ft/min. 150 ft/min prend les '
                                   '10 minutes de la route B ; 100 ft/min additionne les deux durées ; 125 '
                                   'ft/min multiplie par 5/60 comme si le taux était donné par heure. Reste à '
                                   'savoir si l’avion en est capable : la glace augmente la traînée et réduit la '
                                   'portance. Tant que cette montée n’est pas établie, B reste le bon choix, '
                                   'même si elle est plus longue.',
                    'explanation_en': '1,500 ft in 5 minutes requires 1,500/5 = 300 ft/min. 150 ft/min uses the '
                                      '10 minutes of route B; 100 ft/min adds the two times; 125 ft/min '
                                      'multiplies by 5/60 as if the rate were given per hour. It remains to be '
                                      'seen whether the aircraft can do it: ice increases drag and reduces lift. '
                                      'Until this climb is established, B remains the right choice, even though '
                                      'it is longer.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:050'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-74B.pdf',
                                          'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-13362'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 050'}]}
    save(data)
