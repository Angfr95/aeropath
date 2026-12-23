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
                                   'alt': 'Deux profils d’aile à −6 °C : propre dans l’air sec, couvert de '
                                          'glace au bord d’attaque dans un nuage de gouttes liquides.',
                                   'alt_en': 'Two wing sections at −6 °C: clean in dry air, iced at the '
                                             'leading edge in a cloud of liquid drops.'}},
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
                              'givrage.\n'
                              '\n'
                              '**Exemple guidé :** à −6 °C, l’avion traverse de l’air sec, puis une couche '
                              'contenant des gouttes liquides. La température reste identique mais l’exposition '
                              'change. Comparer uniquement les températures ferait manquer l’apparition d’un '
                              'ingrédient du dépôt.\n'
                              '\n'
                              '### Lire un profil vertical\n'
                              '\n'
                              'Une couche positive peut faire fondre des précipitations qui entrent ensuite dans '
                              'une couche froide en restant liquides. Une température positive au sol ne décrit '
                              'pas toute la trajectoire. L’isotherme 0 °C est un repère : une inversion peut '
                              'produire plusieurs franchissements. Croiser le profil, les nuages, les '
                              'précipitations et la validité des observations.\n'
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
                                 'concerns impact icing on the airframe, not every icing mechanism.\n'
                                 '\n'
                                 '**Worked example:** at −6 °C, an aircraft crosses dry air, then a layer '
                                 'containing liquid droplets. Temperature remains unchanged but exposure '
                                 'changes. Comparing temperature alone misses the appearance of an ingredient '
                                 'for accumulation.\n'
                                 '\n'
                                 '### Read a vertical profile\n'
                                 '\n'
                                 'A warm layer can melt precipitation, which then enters a cold layer while '
                                 'remaining liquid. Positive surface temperature does not describe the entire '
                                 'flight path. The freezing level is a reference: an inversion may produce '
                                 'several crossings. Cross-check the profile, clouds, precipitation and '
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
                              'Le givre blanc (« rime ice ») est généralement opaque et rugueux : une '
                              'congélation rapide emprisonne de l’air. Un dépôt plus transparent se forme quand '
                              'l’eau s’étale avant de geler : c’est le givre transparent, ou verglas (« clear '
                              'ice » en anglais). Le dépôt mixte combine des caractéristiques des deux. Ces '
                              'descriptions expliquent un mécanisme ; elles ne constituent pas un classement '
                              'universel de dangerosité.\n'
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
                                 'Rime ice is generally opaque and rough: rapid freezing traps air. A more '
                                 'transparent deposit forms when water spreads before freezing: this is clear '
                                 'ice. Mixed ice combines characteristics of both. These descriptions explain a '
                                 'mechanism; they are not a universal ranking of danger.\n'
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
                              'augmenter et la portance maximale diminuer ; les caractéristiques de décrochage '
                              'peuvent changer. La masse de glace ne décrit donc pas à elle seule le problème. '
                              'Une faible épaisseur visible ne permet pas de calculer une marge de sécurité.\n'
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
                              'Le pilote automatique peut maintenir l’altitude alors que les marges se '
                              'dégradent. L’altitude stable ne mesure ni l’état de surface ni la marge de '
                              'vitesse. Surveiller les paramètres et respecter les limitations d’utilisation du '
                              'pilote automatique propres à l’avion ; ce chapitre ne prescrit pas de procédure '
                              'universelle de déconnexion ou de récupération.\n'
                              '\n'
                              'Sondes, hélices, entrées d’air et empennages peuvent aussi être affectés. Un '
                              'pitot chauffé ne démontre pas la protection de l’aile. Une IAS cohérente peut '
                              'coexister avec une aérodynamique dégradée. Ne pas transposer indistinctement une '
                              'procédure de décrochage d’aile à une anomalie d’empennage : les actions viennent '
                              'de la procédure adaptée à l’avion et aux symptômes.',
                   'content_en': '### A change in shape, not just mass\n'
                                 '\n'
                                 'Roughness and altered aerofoil shape disturb airflow. Drag may increase and '
                                 'maximum lift decrease; stall characteristics may change. Ice mass alone '
                                 'therefore does not describe the problem. A thin visible deposit cannot '
                                 'quantify a safety margin.\n'
                                 '\n'
                                 '**Worked case:** at unchanged altitude, configuration and power, speed '
                                 'decreases during observed accumulation. Increased drag is a consistent '
                                 'explanation to check. The trend does not supply a new stall speed: aircraft '
                                 'data are missing. Cross-check indications and apply procedures rather than '
                                 'inventing a universal increment in knots.\n'
                                 '\n'
                                 '### One stable parameter can hide the trend\n'
                                 '\n'
                                 'Autopilot may maintain altitude while margins deteriorate. Stable altitude '
                                 'measures neither surface condition nor airspeed margin. Monitor parameters and '
                                 'respect aircraft-specific autopilot limitations; this chapter prescribes no '
                                 'universal disconnection or recovery procedure.\n'
                                 '\n'
                                 'Probes, propellers, intakes and tail surfaces may also be affected. A heated '
                                 'pitot does not establish wing protection. Consistent IAS may coexist with '
                                 'degraded aerodynamics. Do not indiscriminately transfer a wing-stall procedure '
                                 'to a tailplane anomaly: use procedures appropriate to the aircraft and '
                                 'symptoms.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 050',
                   'tags': ['IR']},
                  {'concept_id': 'IR_050_001_C04',
                   'title': 'Préparer une sortie',
                   'title_en': 'Plan an exit',
                   'content': '### Comparer des options sous contraintes\n'
                              '\n'
                              'L’antigivrage vise à prévenir l’accumulation ; le dégivrage à retirer le dépôt. '
                              'Leur emploi dépend du système. Attendre arbitrairement une épaisseur ou '
                              'transposer le cycle d’un autre avion n’est pas une méthode générale.\n'
                              '\n'
                              'Commencer par éliminer les issues incompatibles avec relief, performances, '
                              'limitations, météo ou carburant. Comparer ensuite le temps d’exposition des '
                              'options restantes. Une clairance disponible ne démontre pas la faisabilité ; une '
                              'trajectoire calculée ne constitue pas une clairance.\n'
                              '\n'
                              '**Exemple guidé, profils fixes :** A conduit en air clair à 6 NM, à 6 500 ft, '
                              'alors que le minimum applicable est 7 000 ft. B conduit en air clair à 18 NM, à 8 '
                              '000 ft, avec le même minimum. GS 120 kt pour les deux ; toutes les autres '
                              'contraintes sont vérifiées pour B. A demanderait 60 × 6/120 = 3 minutes mais '
                              'viole le minimum. B demande 9 minutes et satisfait les données. Choisir d’abord '
                              'le temps le plus court ferait retenir une route interdite.\n'
                              '\n'
                              '### Réévaluer avec les observations\n'
                              '\n'
                              'Si le dépôt contredit la prévision, actualiser la décision avec position, niveau, '
                              'heure, évolution et effets observés. Un compte rendu ancien, à un autre niveau ou '
                              'd’un autre avion ne garantit pas vos conditions. L’absence de compte rendu ne '
                              'prouve pas l’absence de glace. À votre tour, signalez au contrôle tout givrage '
                              'modéré ou fort : c’est obligatoire (SERA.12005).\n'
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
                              'mesure pas à lui seul la gravité du dépôt.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 050 comporte 63 questions en 90 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': '### Compare options against constraints\n'
                                 '\n'
                                 'Anti-icing aims to prevent accumulation; de-icing removes deposits. Operation '
                                 'depends on system design. Arbitrarily waiting for a thickness or copying '
                                 'another aircraft’s cycle is not a general method.\n'
                                 '\n'
                                 'First reject exits incompatible with terrain, performance, limitations, '
                                 'weather or fuel. Then compare exposure time for the remaining options. An '
                                 'available clearance does not establish feasibility; a calculated path is not a '
                                 'clearance.\n'
                                 '\n'
                                 '**Worked example, fixed profiles:** A reaches clear air 6 NM away at 6,500 ft, '
                                 'but the applicable minimum is 7,000 ft. B reaches clear air 18 NM away at '
                                 '8,000 ft with the same minimum. GS is 120 kt for both; all other constraints '
                                 'are verified for B. A would take 60 × 6/120 = 3 minutes but violates the '
                                 'minimum. B takes 9 minutes and meets the inputs. Selecting the shortest time '
                                 'first would favour a prohibited route.\n'
                                 '\n'
                                 '### Reassess using observations\n'
                                 '\n'
                                 'If accumulation contradicts the forecast, update the decision using position, '
                                 'level, time, trend and observed effects. An old report, another level or '
                                 'another aircraft cannot guarantee your conditions. The absence of reports does '
                                 'not prove the absence of ice. In turn, report any moderate or severe icing to '
                                 'ATC: this is mandatory (SERA.12005).\n'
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
                                 'limits exposure; but time alone does not measure how serious the deposit is.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 050 has 63 questions in 90 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 050',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_050_001_C01',
                    'concept_title': 'Identifier les conditions',
                    'level': 3,
                    'question': 'Votre route traverse deux zones à −6 °C : A en air sec, sans précipitations ; B '
                                'dans un nuage de gouttes liquides. Où la cellule risque-t-elle de givrer, et '
                                'pourquoi ?',
                    'question_en': 'Your route crosses two areas at −6 °C: A in dry air without precipitation; B '
                                   'in a cloud of liquid droplets. Where is the airframe likely to ice up, and '
                                   'why?',
                    'options': ['En B : il y a de l’eau liquide, la température seule ne suffit pas',
                                'Autant en A qu’en B, puisque la température est la même',
                                'Surtout en A, car l’air sec refroidit davantage',
                                'En B, mais seulement quand les gouttes sont devenues des cristaux'],
                    'options_en': ['In B: there is liquid water; temperature alone is not enough',
                                   'As much in A as in B, since the temperature is the same',
                                   'Mainly in A, because dry air cools more',
                                   'In B, but only once the droplets have turned into crystals'],
                    'correct_answer': 'En B : il y a de l’eau liquide, la température seule ne suffit pas',
                    'explanation': 'En B, les gouttes sont en surfusion : liquides sous 0 °C, elles gèlent en '
                                   'touchant l’avion. En A, il n’y a pas d’eau à geler, même à la même '
                                   'température. Des gouttes déjà transformées en cristaux adhèrent peu à la '
                                   'cellule : c’est l’eau encore liquide qui la givre.',
                    'explanation_en': 'In B, the droplets are supercooled: liquid below 0 °C, they freeze on '
                                      'contact with the aircraft. In A there is no water to freeze, even at the '
                                      'same temperature. Droplets that have already turned into crystals adhere '
                                      'little to the airframe: it is the water still liquid that ices it.',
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
                    'question': 'L’isotherme 0 °C est prévue à 5 000 ft, mais un sondage montre une inversion. '
                                'Que regardez-vous pour évaluer le risque de givrage à 7 000 ft ?',
                    'question_en': 'The freezing level is forecast at 5,000 ft, but a sounding shows an '
                                   'inversion. What do you look at to assess the icing risk at 7,000 ft?',
                    'options': ['Le gradient standard, appliqué aux 2 000 ft d’écart',
                                'La température au sol, extrapolée jusqu’à 7 000 ft',
                                'La première altitude où il fait 0 °C',
                                'La température et l’eau liquide à 7 000 ft'],
                    'options_en': ['The standard lapse rate, applied to the 2,000 ft difference',
                                   'The surface temperature, extrapolated up to 7,000 ft',
                                   'The first altitude where it is 0 °C',
                                   'The temperature and the liquid water at 7,000 ft'],
                    'correct_answer': 'La température et l’eau liquide à 7 000 ft',
                    'explanation': 'Avec une inversion, la température peut repasser plusieurs fois par 0 °C : '
                                   'ni le gradient standard, ni la température au sol, ni la première altitude '
                                   'de 0 °C ne disent ce qu’il en est à 7 000 ft. Il faut la température à ce '
                                   'niveau et savoir si l’on y trouve de l’eau liquide.',
                    'explanation_en': 'With an inversion, the temperature may cross 0 °C several times: neither '
                                      'the standard lapse rate, nor the surface temperature, nor the first 0 °C '
                                      'altitude tells you what happens at 7,000 ft. You need the temperature at '
                                      'that level and whether liquid water is present there.',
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
                    'options': ['Rien : la température est la même',
                                'L’altitude-pression de chaque vol',
                                'L’eau liquide et la taille des gouttes',
                                'Rien : A est resté deux fois plus longtemps'],
                    'options_en': ['Nothing: the temperature is the same',
                                   'The pressure altitude of each flight',
                                   'The liquid water and the droplet size',
                                   'Nothing: A stayed twice as long'],
                    'correct_answer': 'L’eau liquide et la taille des gouttes',
                    'explanation': 'A est resté plus longtemps, mais son nuage contenait peut-être moins d’eau. '
                                   'Le dépôt dépend de la quantité d’eau surfondue, de la taille des gouttes, de '
                                   'la vitesse de l’avion et de la durée : ni la température, ni la durée seule, '
                                   'ni l’altitude ne permettent de comparer.',
                    'explanation_en': 'A stayed longer, but its cloud may have contained less water. The deposit '
                                      'depends on the amount of supercooled water, droplet size, aircraft speed '
                                      'and time: neither temperature, nor time alone, nor altitude allows a '
                                      'comparison.',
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
                    'question': 'De la pluie tombe d’une couche à température positive dans une couche d’air '
                                'sous 0 °C, sans geler. Quel danger présente-t-elle pour un avion qui vole dans '
                                'la couche froide ?',
                    'question_en': 'Rain falls from an above-freezing layer into air below 0 °C without '
                                   'freezing. What danger does it present to an aircraft flying in the cold '
                                   'layer?',
                    'options': ['Aucun, si la température est positive à l’aérodrome',
                                'Ses gouttes surfondues gèlent en touchant l’avion',
                                'Aucun, car elle s’est réchauffée dans la couche positive',
                                'Elle devient de la neige, qui réduit seulement la visibilité'],
                    'options_en': ['None, if the temperature at the aerodrome is above freezing',
                                   'Its supercooled drops freeze on contact with the aircraft',
                                   'None, because it warmed up in the above-freezing layer',
                                   'It turns into snow, which only reduces visibility'],
                    'correct_answer': 'Ses gouttes surfondues gèlent en touchant l’avion',
                    'explanation': 'Restée liquide sous 0 °C, cette pluie est surfondue : c’est la pluie '
                                   'verglaçante, qui peut couvrir très vite l’avion de glace. Son passage dans '
                                   'l’air positif ne protège pas : c’est lui qui l’a fait fondre. La température '
                                   'au sol ne dit rien de la couche froide en altitude, et la pluie n’a pas gelé '
                                   'en neige.',
                    'explanation_en': 'Still liquid below 0 °C, this rain is supercooled: it is freezing rain, '
                                      'which can cover the aircraft with ice very quickly. Passing through the '
                                      'warm air gives no protection: that is what melted it. Surface temperature '
                                      'says nothing about the cold layer aloft, and the rain has not frozen into '
                                      'snow.',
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
                    'options': ['Par congélation rapide, en emprisonnant de l’air',
                                'Par étalement de l’eau, puis congélation lente',
                                'Par fonte de la neige, puis évaporation',
                                'Par condensation d’air humide au-dessus de 0 °C'],
                    'options_en': ['By rapid freezing, trapping air',
                                   'By water spreading, then freezing slowly',
                                   'By snow melting, then evaporating',
                                   'By condensation of moist air above 0 °C'],
                    'correct_answer': 'Par congélation rapide, en emprisonnant de l’air',
                    'explanation': 'C’est du givre blanc (« rime ice ») : de petites gouttes gèlent au contact '
                                   'et emprisonnent de l’air. Quand l’eau s’étale avant de geler lentement, la '
                                   'glace est au contraire transparente (« clear ice »). Savoir comment il s’est '
                                   'formé ne le rend pas inoffensif : son emplacement, sa forme et ses effets '
                                   'comptent.',
                    'explanation_en': 'This is rime ice: small droplets freeze on contact and trap air. When '
                                      'water spreads before freezing slowly, the ice is transparent instead '
                                      '(clear ice). Knowing how it formed does not make it harmless: its '
                                      'location, shape and effects matter.',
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
                    'question': 'De nuit, vous distinguez mal un dépôt de glace transparent sur l’aile. Que '
                                'devez-vous en penser ?',
                    'question_en': 'At night you can hardly make out a deposit of clear ice on the wing. What '
                                   'should you conclude?',
                    'options': ['Il est mince, puisqu’il se voit mal',
                                'Il est moins dangereux que du givre blanc',
                                'Il ne déforme pas l’aile, puisqu’il paraît lisse',
                                'Il peut être épais et dangereux, même s’il se voit mal'],
                    'options_en': ['It is thin, since it is hard to see',
                                   'It is less dangerous than rime',
                                   'It does not alter the wing shape, since it looks smooth',
                                   'It may be thick and dangerous, even though it is hard to see'],
                    'correct_answer': 'Il peut être épais et dangereux, même s’il se voit mal',
                    'explanation': 'Mal voir un dépôt ne dit rien de son épaisseur, de sa forme ni de ses '
                                   'effets. La glace transparente est dense, adhère bien et peut déformer l’aile '
                                   'sans paraître rugueuse. Surveillez la vitesse et le comportement de l’avion, '
                                   'appliquez la procédure et sortez de la zone givrante.',
                    'explanation_en': 'Not seeing a deposit well says nothing about its thickness, shape or '
                                      'effects. Clear ice is dense, sticks firmly and can alter the wing without '
                                      'looking rough. Watch the airspeed and the aircraft’s behaviour, apply the '
                                      'procedure and leave the icing area.',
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
                                'juste derrière la zone protégée. Que devez-vous en conclure ?',
                    'question_en': 'De-icing clears the leading edge well, but a band of ice is forming just '
                                   'behind the protected area. What should you conclude?',
                    'options': ['Le dégivrage est en panne : il faut le couper',
                                'Rien de grave, tant que les sondes sont chauffées',
                                'Le système est dépassé : il faut sortir de la zone',
                                'Rien de grave : un bord d’attaque propre suffit'],
                    'options_en': ['The de-icing system has failed: switch it off',
                                   'Nothing serious, as long as the probes are heated',
                                   'The system is overwhelmed: leave the icing area',
                                   'Nothing serious: a clear leading edge is enough'],
                    'correct_answer': 'Le système est dépassé : il faut sortir de la zone',
                    'explanation': 'Le système marche, mais de grosses gouttes surfondues peuvent geler derrière '
                                   'la zone qu’il protège. C’est un signe classique de conditions trop sévères : '
                                   'appliquez le manuel et sortez de la zone. Un bord d’attaque propre ou des '
                                   'sondes chauffées ne protègent pas le reste de l’aile, et cette bande ne '
                                   'prouve pas une panne.',
                    'explanation_en': 'The system works, but supercooled large droplets can freeze behind the '
                                      'area it protects. This is a classic sign of conditions that are too '
                                      'severe: apply the manual and leave the area. A clear leading edge or '
                                      'heated probes do not protect the rest of the wing, and this band does not '
                                      'prove a failure.',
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
                    'question': 'Le manuel de vol interdit la pluie verglaçante. Elle est prévue sur votre '
                                'route, mais tous les équipements de l’avion fonctionnent. Que décidez-vous '
                                'avant le départ ?',
                    'question_en': 'The flight manual prohibits freezing rain. It is forecast on your route, but '
                                   'all the aircraft’s equipment works. What do you decide before departure?',
                    'options': ['Vous fier au compte rendu favorable d’un autre avion',
                                'Changer de route ou d’heure pour l’éviter',
                                'Mettre tous les équipements en marche plus tôt',
                                'La traverser en moins de cinq minutes'],
                    'options_en': ['Rely on a favourable report from another aircraft',
                                   'Change the route or the time to avoid it',
                                   'Switch on all the equipment earlier',
                                   'Fly through it in less than five minutes'],
                    'correct_answer': 'Changer de route ou d’heure pour l’éviter',
                    'explanation': 'L’interdiction s’applique même si tout fonctionne : l’équipement ne couvre '
                                   'que les conditions pour lesquelles l’avion est certifié. Ni une traversée '
                                   'courte, ni une mise en marche plus tôt, ni le passage d’un autre avion ne la '
                                   'lèvent. La décision se prend au sol, avant d’y être exposé.',
                    'explanation_en': 'The prohibition applies even if everything works: equipment covers only '
                                      'the conditions for which the aircraft is certified. Neither a short '
                                      'crossing, nor switching on earlier, nor another aircraft’s passage lifts '
                                      'it. The decision is made on the ground, before being exposed.',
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
                    'question': 'De la glace se dépose sur l’avion. L’altitude, la configuration et la puissance '
                                'ne changent pas, mais l’IAS diminue. Qu’en concluez-vous ?',
                    'question_en': 'Ice is building up on the aircraft. Altitude, configuration and power do not '
                                   'change, but IAS is falling. What do you conclude?',
                    'options': ['La traînée a sans doute augmenté, mais l’IAS est à recouper',
                                'L’IAS affichée est la nouvelle vitesse de décrochage',
                                'La baisse d’IAS donne la masse de glace déposée',
                                'La portance maximale n’a pas changé, puisque l’altitude est tenue'],
                    'options_en': ['Drag has probably increased, but the IAS needs cross-checking',
                                   'The IAS shown is the new stall speed',
                                   'The fall in IAS gives the mass of ice deposited',
                                   'Maximum lift has not changed, since altitude is maintained'],
                    'correct_answer': 'La traînée a sans doute augmenté, mais l’IAS est à recouper',
                    'explanation': 'La glace augmente la traînée : à puissance égale, la vitesse baisse. Une '
                                   'sonde givrée peut aussi fausser l’IAS, d’où le recoupement. Cette baisse ne '
                                   'donne ni la masse de glace, ni la vitesse de décrochage, qui augmente sans '
                                   'que rien ne l’affiche ; tenir l’altitude ne dit rien de la portance maximale '
                                   'encore disponible.',
                    'explanation_en': 'Ice increases drag: at the same power, speed falls. An iced probe can '
                                      'also falsify IAS, hence the cross-check. This fall gives neither the mass '
                                      'of ice nor the stall speed, which rises without anything showing it; '
                                      'holding altitude says nothing about the maximum lift still available.',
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
                                's’accumule et que l’IAS baisse. Que prouve cette altitude stable ?',
                    'question_en': 'With the autopilot engaged, altitude stays stable while ice builds up and '
                                   'IAS falls. What does this stable altitude prove?',
                    'options': ['Que la marge au décrochage est conservée',
                                'Que la glace n’a pas d’effet aérodynamique',
                                'Que les protections contre le givre sont efficaces',
                                'Que le pilote automatique tient l’altitude'],
                    'options_en': ['That the stall margin is preserved',
                                   'That the ice has no aerodynamic effect',
                                   'That the ice protection systems are effective',
                                   'That the autopilot is holding altitude'],
                    'correct_answer': 'Que le pilote automatique tient l’altitude',
                    'explanation': 'Pour tenir l’altitude, le pilote automatique cabre peu à peu : l’incidence '
                                   'augmente, la vitesse baisse et l’avion se rapproche du décrochage sans que '
                                   'la trajectoire le montre. Surveillez l’IAS, appliquez la procédure givrage '
                                   'et respectez les limites d’emploi du pilote automatique du manuel de vol.',
                    'explanation_en': 'To hold altitude, the autopilot gradually pitches up: the angle of attack '
                                      'increases, speed falls and the aircraft gets closer to the stall without '
                                      'the flight path showing it. Watch the IAS, apply the icing procedure and '
                                      'respect the autopilot limitations in the flight manual.',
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
                    'options': ['La confirmation qu’il y a de la glace',
                                'La valeur affichée par chaque anémomètre',
                                'La vitesse de décrochage de l’aile givrée',
                                'L’accord entre les deux anémomètres'],
                    'options_en': ['Confirmation that there is ice',
                                   'The value shown by each indicator',
                                   'The stall speed of the iced wing',
                                   'Agreement between the two indicators'],
                    'correct_answer': 'La vitesse de décrochage de l’aile givrée',
                    'explanation': 'Deux anémomètres d’accord montrent que la vitesse affichée est crédible, pas '
                                   'que l’aile porte comme avant. La glace réduit la portance maximale et '
                                   'augmente la vitesse de décrochage d’une valeur que vous ne connaissez pas. '
                                   'Les trois autres points sont déjà acquis. Suivez les vitesses que le manuel '
                                   'donne pour le givrage et sortez de la zone.',
                    'explanation_en': 'Two indicators in agreement show that the displayed speed is credible, '
                                      'not that the wing lifts as before. Ice reduces maximum lift and raises '
                                      'the stall speed by an amount you do not know. The other three points are '
                                      'already established. Use the icing speeds given in the manual and leave '
                                      'the area.',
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
                    'question': 'Votre avion a un système d’antigivrage, et non de dégivrage. Quand le '
                                'mettez-vous en marche ?',
                    'question_en': 'Your aircraft has an anti-icing system, not a de-icing system. When do you '
                                   'switch it on?',
                    'options': ['Dès que la vitesse commence à baisser',
                                'Avant d’entrer dans la zone givrante',
                                'Dès qu’une couche de glace est visible',
                                'Au même moment que sur un avion à boudins'],
                    'options_en': ['As soon as the airspeed starts to fall',
                                   'Before entering the icing area',
                                   'As soon as a layer of ice is visible',
                                   'At the same time as on an aircraft with boots'],
                    'correct_answer': 'Avant d’entrer dans la zone givrante',
                    'explanation': 'Un antigivrage empêche la glace de se former : il doit être en marche avant '
                                   'l’exposition, au moment fixé par le manuel. Attendre une baisse de vitesse '
                                   'ou une couche visible, c’est agir trop tard. Les boudins pneumatiques sont '
                                   'un dégivrage : ils cassent la glace déjà formée, avec leur propre procédure.',
                    'explanation_en': 'Anti-icing prevents ice from forming: it must be on before exposure, at '
                                      'the time set by the manual. Waiting for a speed loss or a visible layer '
                                      'is acting too late. Pneumatic boots are a de-icing system: they break ice '
                                      'that has already formed, with their own procedure.',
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
                    'question': 'La prévision annonçait peu de givrage, mais de la glace s’étend au-delà des '
                                'zones protégées. Sur quoi fondez-vous votre décision ?',
                    'question_en': 'The forecast announced little icing, but ice is spreading beyond the '
                                   'protected areas. What do you base your decision on?',
                    'options': ['Sur ce que vous observez maintenant et son évolution',
                                'Sur l’absence de compte rendu depuis une heure',
                                'Sur le risque faible annoncé au briefing',
                                'Sur le bon fonctionnement du dégivrage dans sa zone'],
                    'options_en': ['On what you observe now and how it develops',
                                   'On the absence of any report for an hour',
                                   'On the low risk announced at the briefing',
                                   'On the de-icing system working well in its own area'],
                    'correct_answer': 'Sur ce que vous observez maintenant et son évolution',
                    'explanation': 'Ce que vous voyez sur l’avion passe avant la prévision : appliquez la '
                                   'procédure et sortez de la zone sans attendre un nouveau bulletin. L’absence '
                                   'de compte rendu ne prouve pas l’absence de givrage, et un système efficace '
                                   'dans sa zone n’empêche pas la glace ailleurs. Signalez aussi au contrôle '
                                   'tout givrage modéré ou fort (SERA.12005).',
                    'explanation_en': 'What you see on the aircraft comes before the forecast: apply the '
                                      'procedure and leave the area without waiting for a new bulletin. The '
                                      'absence of reports does not prove the absence of icing, and a system that '
                                      'works in its own area does not prevent ice elsewhere. Also report any '
                                      'moderate or severe icing to ATC (SERA.12005).',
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
                    'question_en': 'Three routes lead out of the icing area (annex). The minimum altitude is '
                                   '7,000 ft and you may burn at most 8 kg on them. A: 12 NM at a groundspeed of '
                                   '120 kt, at 6,500 ft. B: 21 NM at 140 kt, at 8,000 ft, 7 kg. C: 16 NM at 120 '
                                   'kt, at 8,000 ft, 10 kg. Which one respects both limits, and how long does it '
                                   'take to get out?',
                    'options': ['Route A, 6 minutes', 'Route C, 8 minutes', 'Route B, 21 minutes', 'Route B, 9 minutes'],
                    'options_en': ['Route A, 6 minutes', 'Route C, 8 minutes', 'Route B, 21 minutes', 'Route B, 9 minutes'],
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
                    'question': 'La route A sort du nuage en 5 minutes, mais il faut monter en conditions '
                                'givrantes. La route B en sort en 10 minutes, et tout y est vérifié. Que '
                                'devez-vous savoir avant de choisir A ?',
                    'question_en': 'Route A leaves the cloud in 5 minutes, but requires a climb in icing '
                                   'conditions. Route B leaves it in 10 minutes, and everything on it has been '
                                   'checked. What must you know before choosing A?',
                    'options': ['Si un autre avion a évité le givrage à un autre niveau',
                                'Si A est vraiment plus courte que B',
                                'Si votre avion peut monter dans ces conditions',
                                'Si les 5 minutes sont exactes à une minute près'],
                    'options_en': ['Whether another aircraft avoided icing at another level',
                                   'Whether A is really shorter than B',
                                   'Whether your aircraft can climb in these conditions',
                                   'Whether the 5 minutes are accurate to within a minute'],
                    'correct_answer': 'Si votre avion peut monter dans ces conditions',
                    'explanation': 'Le point inconnu est la montée : la glace augmente la traînée et réduit la '
                                   'portance, l’avion peut ne plus monter. Une durée plus courte ne sert à rien '
                                   'si la route est impossible, et un avion passé à un autre niveau ne renseigne '
                                   'pas sur le vôtre. Tant que la montée n’est pas assurée, B reste le bon choix.',
                    'explanation_en': 'The unknown is the climb: ice increases drag and reduces lift, and the '
                                      'aircraft may no longer climb. A shorter time is useless if the route is '
                                      'impossible, and an aircraft at another level tells you nothing about '
                                      'yours. Until the climb is assured, B remains the right choice.',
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
