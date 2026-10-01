"""CPL 040: transferable TEM decisions and competing interventions."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'CPL_040_001',
                  'program': 'CPL',
                  'subject': 'human_performance',
                  'chapter_title': 'Menaces, erreurs et décisions',
                  'chapter_title_en': 'Threats, errors and decisions',
                  'reference_checked_on': '2026-09-26',
                  'learning_objective': "L'élève peut reconstruire une séquence menace–erreur–état indésirable, "
                                        "choisir une barrière adaptée à l'instant de décision et expliquer les "
                                        "limites d'une stratégie concurrente sans inventer de diagnostic.",
                  'learning_objective_en': 'The learner can reconstruct a threat–error–undesired-state sequence, '
                                           'select a defence suited to the decision point and explain the limits '
                                           'of a competing strategy without inventing a diagnosis.',
                  'estimated_duration_minutes': 50,
                  'difficulty': 'advanced',
                  'prerequisites': ['Trajectoire, configuration et critères de stabilisation du briefing / '
                                    'Flight path, configuration and briefed stabilisation criteria',
                                    'Rôle du briefing, des checklists et de la surveillance / Role of briefing, '
                                    'checklists and monitoring'],
                  'exam_subject': '040',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040',
                  'official_subject_format': {'questions': 35,
                                              'minutes': 60,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA Risk Management Handbook',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'},
                              {'title': 'FAA AIM 8-1-1 — fatigue et stress : mécanismes, sans import de règles '
                                        'américaines',
                               'url': 'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap8_section_1.html'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'CPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['CPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/cpl-040-001.svg',
                                   'alt': 'Menaces, erreurs et décisions'}},
     'concepts': [{'concept_id': 'CPL_040_001_C01',
                   'title': 'Distinguer menace et erreur',
                   'title_en': 'Distinguish threat from error',
                   'content': '![CPL_040_001](/illustrations/cpl-040-001.svg)\n'
                              '\n'
                              'Une menace est une circonstance extérieure à l’action de l’équipage qui augmente '
                              'la complexité : météo dégradée, piste contaminée ou clairance tardive. Une erreur '
                              'est une action ou omission de l’équipage qui s’écarte de l’intention ou du '
                              'résultat attendu : mauvais calage, oubli ou confusion de piste. Un état '
                              'indésirable de l’avion peut en résulter, par exemple une approche non stabilisée. '
                              'L’objectif du TEM est d’anticiper les menaces, détecter et corriger les erreurs, '
                              'puis récupérer les marges lorsque nécessaire.\n'
                              '\n'
                              '### Reconstituer la chaîne sans confondre ses éléments\n'
                              'Une menace crée une difficulté ; elle ne démontre pas qu’une erreur aura lieu. '
                              'Une erreur décrit ce que fait ou omet l’équipage. L’état indésirable décrit la '
                              'situation physique de l’avion, pas la personne. Une interruption est un événement '
                              'qui peut rompre une séquence ; elle ne prouve pas, à elle seule, une omission.\n'
                              '\n'
                              '**Exemple guidé au sol :** pendant une préparation fictive, une modification de '
                              'chargement arrive après le devis. Recalculer depuis ce devis inchangé '
                              'reproduirait une donnée dépassée. Retrouver la feuille de chargement actualisée '
                              'et la confronter aux personnes et charges réellement embarquées traite la source '
                              '; faire refaire la même addition ne suffit pas. Hypothèses : avion au sol, temps '
                              'disponible, documents identifiés. On ne déduit ni le centrage réel ni l’aptitude '
                              'au départ sans les données de masse et de bras.\n'
                              '\n'
                              'Une chronologie permet de proposer un mécanisme ; elle ne prouve pas une cause '
                              'unique. Séparer faits observés, hypothèses et informations manquantes avant '
                              'd’attribuer une panne, une intention ou un état médical.',
                   'content_en': '![CPL_040_001](/illustrations/en/cpl-040-001.svg)\n'
                                 '\n'
                                 'A threat is a circumstance outside crew action that increases complexity: '
                                 'deteriorating weather, a contaminated runway or a late clearance. An error is '
                                 'a crew action or omission that deviates from intention or the expected '
                                 'outcome: an incorrect setting, omission or runway confusion. An undesired '
                                 'aircraft state, such as an unstable approach, may result. TEM aims to '
                                 'anticipate threats, detect and correct errors, and recover margins when '
                                 'necessary.\n'
                                 '\n'
                                 '### Reconstruct the chain without conflating its elements\n'
                                 'A threat creates difficulty; it does not establish that an error will occur. '
                                 'An error describes what the crew does or omits. An undesired state describes '
                                 "the aircraft's physical situation, not the person. An interruption may break a "
                                 'sequence; by itself it does not prove an omission.\n'
                                 '\n'
                                 '**Worked ground example:** during fictional preparation, a loading change '
                                 'arrives after the load sheet. Recalculating from the unchanged sheet would '
                                 'repeat outdated input. Retrieve the updated loading record and compare it with '
                                 'people and loads actually aboard to check the source; repeating the same '
                                 'addition is insufficient. Assumptions: aircraft on the ground, time available, '
                                 'documents identified. Actual CG and departure suitability remain unknown '
                                 'without masses and arms.\n'
                                 '\n'
                                 'A timeline supports a proposed mechanism, not a unique cause. Separate '
                                 'observed facts, hypotheses and missing information before attributing a '
                                 'failure, an intention or a medical condition.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_040_001_C02',
                   'title': 'Installer des barrières',
                   'title_en': 'Build defences',
                   'content': 'Le briefing associe chaque menace pertinente à une réponse concrète : limites, '
                              'terrain de dégagement, répartition des tâches et critères d’interruption. Une '
                              'checklist vérifie les actions selon la procédure ; réciter de mémoire sans '
                              'contrôle de l’état réel peut laisser passer une erreur. Une vérification '
                              'indépendante apporte davantage qu’une répétition du même raisonnement avec les '
                              'mêmes données erronées. Après une interruption, reprendre au point prévu par la '
                              'procédure, en vérifiant les éléments dont l’état est incertain.\n'
                              '\n'
                              '### Choisir une barrière qui agit au bon moment\n'
                              'Une barrière préventive prépare une réponse avant la menace ; un contrôle détecte '
                              'l’écart ; une correction rétablit l’état voulu ; une récupération traite un état '
                              'déjà devenu indésirable. Une bonne idée appliquée trop tard peut ne plus protéger '
                              'la trajectoire.\n'
                              '\n'
                              'Après interruption, nommer le dernier point confirmé et l’état resté incertain. '
                              'La reprise suit la procédure propre à la checklist ; repartir arbitrairement au '
                              'début peut refaire des actions ou accroître la charge. Une indication physique '
                              'recoupée apporte autre chose que le souvenir d’avoir prononcé l’item.\n'
                              '\n'
                              'Comparer les interventions par quatre questions : quel danger traite-t-elle, '
                              'quelle ressource demande-t-elle, quel résultat vérifier, que laisse-t-elle sans '
                              'réponse ? Demander du temps peut permettre une reprise, mais ne rétablit pas une '
                              'configuration. Une remise de gaz peut récupérer une marge d’approche ; elle ne '
                              'résout pas à elle seule la météo, le carburant ou la suite du vol.',
                   'content_en': 'The briefing links each relevant threat to a concrete response: limits, '
                                 'alternate aerodrome, task allocation and discontinuation criteria. A checklist '
                                 'verifies actions according to procedure; reciting from memory without checking '
                                 'actual state can miss an error. Independent verification adds more than '
                                 'repeating the same reasoning with the same wrong inputs. After interruption, '
                                 'resume at the point specified by procedure and verify items whose state is '
                                 'uncertain.\n'
                                 '\n'
                                 '### Select a defence that acts at the right time\n'
                                 'A preventive defence prepares for a threat; a check detects a discrepancy; a '
                                 'correction restores the intended state; recovery addresses an already '
                                 'undesired state. A useful idea applied too late may no longer protect the '
                                 'flight path.\n'
                                 '\n'
                                 'After interruption, identify the last confirmed point and the state left '
                                 'uncertain. Resume using the checklist-specific procedure; arbitrarily '
                                 'restarting from the beginning may repeat actions or add workload. A '
                                 'cross-checked physical indication adds information that remembering the spoken '
                                 'item cannot supply.\n'
                                 '\n'
                                 'Compare interventions through four questions: which hazard does it address, '
                                 'what resource does it require, what outcome must be checked, and what remains '
                                 'unresolved? Requesting time may allow resumption but does not restore '
                                 'configuration. A go-around may recover approach margin; it does not by itself '
                                 'resolve weather, fuel or the onward plan.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_040_001_C03',
                   'title': 'Reconnaître les biais',
                   'title_en': 'Recognise biases',
                   'content': 'Le biais de confirmation pousse à retenir les indices favorables à l’hypothèse '
                              'initiale et à minimiser les contradictions. Le biais de poursuite du plan conduit '
                              'à continuer malgré des conditions qui justifieraient une modification. Une '
                              'décision déjà coûteuse ne rend pas la poursuite plus sûre. Définir des seuils '
                              'avant le vol et rechercher volontairement des indices contraires aide à réévaluer '
                              'la situation. L’automatisation doit être surveillée : vérifier le mode actif et '
                              'le résultat réel.\n'
                              '\n'
                              '### Tester une décision avec les données disponibles à cet instant\n'
                              'Avant qu’un critère de décision soit atteint, rechercher les informations '
                              'contradictoires pertinentes : date, terrain, validité et évolution. Des '
                              'observations d’âges ou de lieux différents ne deviennent pas équivalentes par une '
                              'moyenne. Quand le critère briefé d’interruption est atteint, recueillir encore '
                              'des informations ne doit pas retarder l’action qu’il impose dans le scénario.\n'
                              '\n'
                              'Un résultat finalement favorable ne valide pas rétrospectivement une décision '
                              'prise sans marge. Examiner ce qui était connu au moment du choix, les '
                              'alternatives réalisables et les contraintes. De même, un mauvais résultat ne '
                              'démontre pas que tout le raisonnement était erroné.\n'
                              '\n'
                              'L’automatisation fournit un autre exemple de différence entre intention et état '
                              'réel : bouton pressé, mode armé, mode actif et trajectoire sont des observations '
                              'distinctes. Recouper l’annonce du mode et l’effet obtenu ; répéter la sélection '
                              'ne vérifie pas cet effet.',
                   'content_en': 'Confirmation bias favours evidence supporting the initial hypothesis and '
                                 'discounts contradictions. Plan continuation bias encourages continuing despite '
                                 'conditions that warrant a change. A decision that has already cost time or '
                                 'money does not make continuation safer. Setting thresholds before flight and '
                                 'deliberately seeking contrary evidence helps reassessment. Monitor automation: '
                                 'verify the active mode and actual result.\n'
                                 '\n'
                                 '### Test a decision against information available at the time\n'
                                 'Before a decision criterion is reached, seek relevant contradictory evidence: '
                                 'date, aerodrome, validity and trend. Observations from different times or '
                                 'places do not become equivalent through averaging. Once a briefed '
                                 'discontinuation criterion is reached, further information gathering must not '
                                 'delay the action required by that scenario.\n'
                                 '\n'
                                 'A favourable eventual outcome does not retrospectively validate a decision '
                                 'made without margin. Examine what was known when choosing, feasible '
                                 'alternatives and constraints. Conversely, a poor outcome does not establish '
                                 'that every part of the reasoning was wrong.\n'
                                 '\n'
                                 'Automation provides another distinction between intention and actual state: a '
                                 'pressed button, an armed mode, an active mode and flight path are different '
                                 'observations. Cross-check mode annunciation and achieved effect; repeating the '
                                 'selection does not verify that effect.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']},
                  {'concept_id': 'CPL_040_001_C04',
                   'title': 'Gérer les ressources disponibles',
                   'title_en': 'Manage available resources',
                   'content': 'La fatigue peut altérer vigilance, mémoire de travail et jugement, même si le '
                              'pilote se sent motivé. La caféine ne remplace pas un repos approprié. Sous forte '
                              'charge, prioriser la maîtrise de la trajectoire, différer les tâches secondaires '
                              'et demander de l’aide ou du temps à l’ATC. Une communication assertive décrit le '
                              'problème et propose une action ; elle n’exige pas d’attendre l’accord silencieux '
                              'de tous. Reconsidérer l’aptitude au vol avant le départ et réévaluer les risques '
                              'pendant le vol.\n'
                              '\n'
                              '### Réduire l’exposition sans prétendre établir une cause médicale\n'
                              'Sommeil réduit, erreurs répétées et difficulté de concentration appellent une '
                              'réévaluation opérationnelle. Ils ne suffisent pas à identifier une maladie. La '
                              'motivation, une sensation d’éveil améliorée ou une aide automatique ne démontrent '
                              'pas à eux seuls que les ressources nécessaires sont disponibles.\n'
                              '\n'
                              'Avant départ, comparer report, relève appropriée ou modification du projet en '
                              'fonction des moyens réels ; si l’aptitude demeure incertaine, ne pas transformer '
                              'le respect de l’horaire en justification de départ. En vol, réduire les tâches '
                              'différables et chercher une solution compatible avec la sécurité immédiate ; un '
                              'examen de la cause viendra sans retarder la conduite du vol.\n'
                              '\n'
                              'Une intervention assertive associe un fait vérifiable, son effet sur la marge et '
                              'une action précise. Elle doit être entendue et suivie d’une réponse vérifiée. Les '
                              'seuils d’approche des dossiers sont ceux d’un briefing fictif fourni ; aucune '
                              'hauteur universelle de stabilisation n’est inventée ici.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 040 comporte 35 questions en 60 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Fatigue can impair vigilance, working memory and judgement even when the pilot '
                                 'feels motivated. Caffeine does not replace appropriate rest. Under high '
                                 'workload, prioritise aircraft control, defer secondary tasks and request '
                                 'assistance or time from ATC. Assertive communication states the problem and '
                                 'proposes an action; it does not require waiting for everyone’s silent '
                                 'agreement. Reconsider fitness before departure and reassess risks during '
                                 'flight.\n'
                                 '\n'
                                 '### Reduce exposure without claiming a medical cause\n'
                                 'Reduced sleep, repeated errors and difficulty concentrating call for '
                                 'operational reassessment. They do not identify a medical condition. '
                                 'Motivation, feeling more awake or automatic assistance alone does not '
                                 'establish that the required resources are available.\n'
                                 '\n'
                                 'Before departure, compare delay, suitable replacement or a changed plan using '
                                 'actual available resources; if fitness remains uncertain, schedule pressure is '
                                 'not a justification for departure. In flight, defer non-essential tasks and '
                                 'seek an option compatible with immediate safety; investigating the cause must '
                                 'not delay aircraft control.\n'
                                 '\n'
                                 'An assertive intervention connects an observable fact, its effect on margin '
                                 'and a specific action. It must be heard and followed by a verified response. '
                                 'Approach criteria in the dossiers come from a supplied fictional briefing; no '
                                 'universal stabilisation height is invented here.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 040 has 35 questions in 60 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 040',
                   'tags': ['CPL']}],
     'questions': [{'concept_id': 'CPL_040_001_C01',
                    'concept_title': 'Distinguer menace et erreur',
                    'level': 3,
                    'question': 'Une piste contaminée annoncée avant le vol est principalement…',
                    'question_en': 'A contaminated runway reported before flight is primarily…',
                    'options': ['Une menace extérieure à anticiper',
                                'Une erreur de sélection commise par l’équipage',
                                'Un état de trajectoire déjà constaté sur l’avion',
                                'Une barrière de détection déjà mise en œuvre'],
                    'options_en': ['An external threat to anticipate',
                                   'A selection error made by the crew',
                                   'An aircraft flight-path state already observed',
                                   'A detection defence already implemented'],
                    'correct_answer': 'Une menace extérieure à anticiper',
                    'explanation': 'La contamination est une condition extérieure qui complique l’opération. Une '
                                   'erreur de sélection serait une action de l’équipage ; un état indésirable '
                                   'décrirait l’avion ; une barrière serait une mesure de protection. Le '
                                   'signalement ne prouve ni erreur commise ni perte de contrôle.',
                    'explanation_en': 'Contamination is an external condition that increases operational '
                                      'complexity. A selection error would be a crew action; an undesired state '
                                      'would describe the aircraft; a defence would be a protective measure. The '
                                      'report proves neither a crew error nor loss of control.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C01',
                    'concept_title': 'Distinguer menace et erreur',
                    'level': 3,
                    'question': 'Annexe chronologique : quel fait décrit directement une omission de l’équipage, '
                                'plutôt que la difficulté initiale ou son effet ?',
                    'question_en': 'Timeline annex: which fact directly describes a crew omission rather than '
                                   'the initial difficulty or its effect?',
                    'options': ['Le changement tardif de piste annoncé',
                                'La vitesse hors plage au point de décision',
                                'L’appel ATC pendant la checklist',
                                'La reprise sans vérification de l’item interrompu'],
                    'options_en': ['The late announced runway change',
                                   'Speed outside the band at the decision point',
                                   'The ATC call during the checklist',
                                   'Resuming without checking the interrupted item'],
                    'correct_answer': 'La reprise sans vérification de l’item interrompu',
                    'explanation': 'Reprendre sans le contrôle prescrit est l’omission observée. Le changement '
                                   'de piste et l’appel sont des événements à gérer, pas en eux-mêmes des '
                                   'erreurs du pilote ; la vitesse hors plage est un état de l’avion. La '
                                   'chronologie ne prouve pas que cette omission explique seule cet état.',
                    'explanation_en': 'Resuming without the prescribed check is the observed omission. Runway '
                                      'change and radio call are events to manage, not themselves pilot errors; '
                                      'speed outside the band is an aircraft state. The timeline does not '
                                      'establish that the omission alone caused that state.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C01',
                    'concept_title': 'Distinguer menace et erreur',
                    'level': 3,
                    'question': 'Annexe : au dernier instant, quel élément constitue l’état indésirable à '
                                'traiter ?',
                    'question_en': 'Annex: at the final time, which element is the undesired state to address?',
                    'options': ['Reprise de checklist sans contrôle de l’item incertain',
                                'Souvenir de l’intention de terminer la configuration',
                                'Vitesse hors plage et configuration incomplète au point briefé',
                                'Annonce tardive de piste différente par le contrôle'],
                    'options_en': ['Checklist resumption without checking the uncertain item',
                                   'Memory of intending to finish configuration',
                                   'Speed outside the band and incomplete configuration at the briefed point',
                                   'Late ATC announcement of a different runway'],
                    'correct_answer': 'Vitesse hors plage et configuration incomplète au point briefé',
                    'explanation': 'L’état concerne vitesse et configuration de l’avion à cet instant. L’annonce '
                                   'est une menace ; la reprise incorrecte est une action/omission ; le souvenir '
                                   'décrit une intention. Il faut traiter l’état réel sans attendre de connaître '
                                   'toute la chaîne causale.',
                    'explanation_en': 'The state concerns aircraft speed and configuration at that instant. The '
                                      'announcement is a threat; incorrect resumption is an action/omission; '
                                      'memory describes intention. Address the actual state without waiting to '
                                      'establish the entire causal chain.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'Avant une arrivée où un changement de piste est plausible, quelle préparation '
                                'réduit directement la charge d’une reconfiguration tardive ?',
                    'question_en': 'Before an arrival where a runway change is plausible, which preparation '
                                   'directly reduces late reconfiguration workload?',
                    'options': ['Préparer plusieurs cartes sans attribuer les vérifications',
                                'Préparer les options utilisables, tâches et critères de décision',
                                'Relire plus longtemps la seule approche initialement envisagée',
                                'Détailler l’horaire pour chiffrer le coût d’une remise de gaz'],
                    'options_en': ['Prepare several charts without assigning verification tasks',
                                   'Prepare usable options, tasks and decision criteria',
                                   'Spend longer rereading only the initially planned approach',
                                   'Detail the schedule to quantify the cost of a go-around'],
                    'correct_answer': 'Préparer les options utilisables, tâches et critères de décision',
                    'explanation': 'Options, tâches et critères rendent la réponse disponible au bon moment. '
                                   'Approfondir seulement le plan initial ne prépare pas le changement ; '
                                   'chiffrer le retard ne rétablit aucune marge ; des cartes disponibles sans '
                                   'méthode de vérification laissent la charge non organisée. Le briefing ne '
                                   'remplace pas la vérification des conditions réelles.',
                    'explanation_en': 'Options, tasks and criteria make a response available at the relevant '
                                      'time. Studying only the original plan does not prepare a change; costing '
                                      'delay restores no margin; charts without verification responsibilities '
                                      'leave workload unorganised. Briefing does not replace checks of actual '
                                      'conditions.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'Deux membres d’équipage ont confirmé la même fréquence erronée copiée d’une '
                                'note. Quel contrôle vise la dépendance commune ?',
                    'question_en': 'Two crew members confirmed the same incorrect frequency copied from one '
                                   'note. Which check addresses the shared dependency?',
                    'options': ['Comparer la note à la source publiée actuelle correctement identifiée',
                                'Refaire chacun la lecture de la même note à voix haute',
                                'Faire confirmer la note par un troisième lecteur de cette note',
                                'Comparer les deux affichages réglés à partir de cette note'],
                    'options_en': ['Compare the note with the correctly identified current published source',
                                   'Have each person reread the same note aloud',
                                   'Have a third person confirm the same note',
                                   'Compare both displays tuned from that note'],
                    'correct_answer': 'Comparer la note à la source publiée actuelle correctement identifiée',
                    'explanation': 'Il faut remonter à une source pertinente indépendante de la copie. Une '
                                   'nouvelle lecture peut détecter une faute de lecture, mais pas une valeur '
                                   'source déjà fausse ; un troisième lecteur partage ce défaut ; deux '
                                   'affichages concordants peuvent reproduire la même saisie. L’identification '
                                   'et l’actualité de la publication restent à vérifier.',
                    'explanation_en': 'Trace back to an applicable source independent of the copy. Rereading may '
                                      'catch a reading error, but not a wrong source value; a third reader '
                                      'shares that limitation; agreeing displays may repeat the same entry. '
                                      'Publication identity and currency still need checking.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'À l’instant de reprise de l’annexe, trajectoire maîtrisée et temps de '
                                'vérification disponible. La procédure demande de reprendre au dernier bloc '
                                'confirmé. Quelle intervention respecte cette logique ?',
                    'question_en': 'At the annex resumption time, flight path is controlled and time is '
                                   'available to check. Procedure requires resuming at the last confirmed block. '
                                   'Which intervention follows that logic?',
                    'options': ['Repartir de l’item suivant en se fiant à sa familiarité',
                                'Recommencer toute la séquence sans vérifier ses effets',
                                'Demander de répéter l’appel puis considérer la checklist achevée',
                                'Reprendre ce bloc et vérifier l’état des éléments incertains'],
                    'options_en': ['Start with the next item, relying on its familiarity',
                                   'Restart the entire sequence without checking its effects',
                                   'Ask for the call again then treat the checklist as complete',
                                   'Resume that block and verify uncertain item states'],
                    'correct_answer': 'Reprendre ce bloc et vérifier l’état des éléments incertains',
                    'explanation': 'Le point de reprise et le contrôle de l’état répondent à la procédure '
                                   'donnée. La familiarité ne prouve pas l’exécution ; un redémarrage intégral '
                                   'arbitraire peut répéter des actions et charger inutilement ; répéter la '
                                   'radio résout le message, pas l’état de la checklist. Si la maîtrise de '
                                   'trajectoire ou le temps manque, cette hypothèse de reprise n’est plus '
                                   'acquise.',
                    'explanation_en': 'The resumption point and state check meet the supplied procedure. '
                                      'Familiarity does not establish execution; an arbitrary full restart may '
                                      'repeat actions and add workload; repeating the call resolves a message, '
                                      'not checklist state. If flight-path control or time is unavailable, the '
                                      'premise allowing resumption no longer holds.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C02',
                    'concept_title': 'Installer des barrières',
                    'level': 3,
                    'question': 'Dernier instant de l’annexe : le briefing impose d’interrompre si vitesse ou '
                                'configuration ne satisfait pas le critère à ce point. Remise de gaz préparée et '
                                'réalisable. Quelle intervention traite d’abord l’état actuel ?',
                    'question_en': 'Final annex time: briefing requires discontinuation if speed or '
                                   'configuration fails its criterion at this point. Go-around is briefed and '
                                   'feasible. Which intervention addresses the current state first?',
                    'options': ['Demander une nouvelle météo en poursuivant la descente',
                                'Réduire la vitesse puis attendre le prochain contrôle pour décider',
                                'Appliquer la remise de gaz prévue puis réévaluer la suite',
                                'Achever la checklist en poursuivant pour récupérer la configuration'],
                    'options_en': ['Request new weather while continuing descent',
                                   'Reduce speed then wait for the next check to decide',
                                   'Apply the briefed go-around then reassess the onward plan',
                                   'Finish the checklist while continuing to recover configuration'],
                    'correct_answer': 'Appliquer la remise de gaz prévue puis réévaluer la suite',
                    'explanation': 'Le critère donné est atteint : la récupération prévue traite l’exposition '
                                   'immédiate. Finir la checklist ou réduire la vitesse peut agir sur une '
                                   'composante, mais retarde l’action requise ; une météo plus récente ne '
                                   'rétablit pas vitesse et configuration. La remise de gaz n’établit pas à elle '
                                   'seule le choix du terrain suivant : carburant, météo et disponibilité '
                                   'restent à réévaluer.',
                    'explanation_en': 'The supplied criterion is met: briefed recovery addresses immediate '
                                      'exposure. Finishing the checklist or reducing speed may address one '
                                      'component but delays the required action; newer weather does not restore '
                                      'speed and configuration. A go-around alone does not determine the next '
                                      'aerodrome: fuel, weather and availability still need reassessment.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Un pilote privilégie un ancien bulletin favorable et écarte un bulletin récent '
                                'défavorable pourtant applicable. Quel contrôle met réellement à l’épreuve son '
                                'hypothèse de poursuite ?',
                    'question_en': 'A pilot favours an older favourable report and dismisses an applicable '
                                   'recent unfavourable report. Which check actually tests the continuation '
                                   'hypothesis?',
                    'options': ['Retenir le bulletin qui ressemble le plus à l’expérience précédente',
                                'Comparer validité et évolution aux critères de décision préparés',
                                'Faire la moyenne des deux bulletins sans pondérer leur validité',
                                'Faire confirmer seulement l’ancien bulletin par une seconde lecture'],
                    'options_en': ['Choose the report most similar to previous experience',
                                   'Compare validity and trend against prepared decision criteria',
                                   'Average the reports without accounting for validity',
                                   'Confirm only the older report by reading it again'],
                    'correct_answer': 'Comparer validité et évolution aux critères de décision préparés',
                    'explanation': 'Une recherche contradictoire examine l’indice qui pourrait invalider le '
                                   'plan. La moyenne efface des différences de validité ; relire uniquement '
                                   'l’ancien ne teste pas le nouveau ; ressemblance avec un autre vol n’établit '
                                   'pas les conditions présentes. Un bulletin défavorable doit lui aussi être '
                                   'interprété pour le lieu, la période et la procédure concernés.',
                    'explanation_en': 'Seeking contrary evidence examines information that could invalidate the '
                                      'plan. Averaging hides differences in validity; rereading only the old '
                                      'report does not test the new one; similarity to another flight does not '
                                      'establish present conditions. An unfavourable report must also be '
                                      'interpreted for the relevant location, period and procedure.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Après une poursuite contraire au critère briefé, l’atterrissage s’est '
                                'finalement bien passé. Quel examen de décision reste pertinent ?',
                    'question_en': 'After continuation contrary to the briefed criterion, landing was ultimately '
                                   'uneventful. Which decision review remains relevant?',
                    'options': ['Examiner les marges et options connues au moment du choix',
                                'Utiliser l’absence de dommage pour valider le seuil dépassé',
                                'Renforcer la même stratégie puisque son résultat a été favorable',
                                'Comparer le temps gagné au temps qu’aurait pris l’interruption'],
                    'options_en': ['Examine margins and options known when the choice was made',
                                   'Use absence of damage to validate exceeding the criterion',
                                   'Reinforce the same strategy because its outcome was favourable',
                                   'Compare time saved with the time discontinuation would have taken'],
                    'correct_answer': 'Examiner les marges et options connues au moment du choix',
                    'explanation': 'L’issue ne modifie pas les informations disponibles lors de la décision. '
                                   'Absence de dommage et répétition d’un succès peuvent masquer l’exposition ; '
                                   'le gain de temps n’évalue pas la marge de sécurité. Reconstituer les '
                                   'alternatives réalisables permet de discuter la décision sans inventer ce que '
                                   'le pilote savait.',
                    'explanation_en': 'Outcome does not change information available when deciding. Absence of '
                                      'damage and repeated success can hide exposure; time saved does not '
                                      'measure safety margin. Reconstructing feasible alternatives supports '
                                      'review without inventing what the pilot knew.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Annexe : pour tester si un mode automatique a contribué à l’écart, quel '
                                'complément documente directement ce qui s’est produit pendant la séquence ?',
                    'question_en': 'Annex: to test whether an automatic mode contributed to the deviation, which '
                                   'additional evidence directly documents what happened during the sequence?',
                    'options': ['Photo des indications après retour à un vol stabilisé',
                                'Liste des boutons pressés, sans chronologie ni modes confirmés',
                                'Historique des alertes sans évolution des paramètres de vol',
                                'Modes actifs et évolution des paramètres pendant la séquence'],
                    'options_en': ['A display photograph after returning to stable flight',
                                   'List of buttons pressed, without timing or confirmed modes',
                                   'Warning history without flight-parameter evolution',
                                   'Active modes and parameter evolution during the sequence'],
                    'correct_answer': 'Modes actifs et évolution des paramètres pendant la séquence',
                    'explanation': 'Il faut des observations correspondant à la période de l’écart pour '
                                   'confronter mode actif et effet obtenu. La photo après récupération décrit un '
                                   'autre instant ; les boutons documentent une intention sans confirmer '
                                   'l’engagement ; les alertes seules ne décrivent pas toute la trajectoire ni '
                                   'les modes. Même ce complément doit être recoupé avec les actions : l’annexe '
                                   'actuelle ne prouve ni panne unique ni cause médicale.',
                    'explanation_en': 'Observations from the deviation period are needed to compare active mode '
                                      'with achieved effect. A photograph after recovery describes another '
                                      'instant; button presses document intention without confirming engagement; '
                                      'warnings alone describe neither the full flight path nor its modes. Even '
                                      'these additional records need comparison with actions: the current annex '
                                      'proves neither a unique failure nor a medical cause.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C03',
                    'concept_title': 'Reconnaître les biais',
                    'level': 3,
                    'question': 'Un mode de descente a été sélectionné, mais l’annonce conserve le maintien '
                                'd’altitude actif et la trajectoire reste en palier. Quel contrôle traite '
                                'l’écart intention/résultat ?',
                    'question_en': 'A descent mode has been selected, but altitude hold remains annunciated '
                                   'active and the aircraft stays level. Which check addresses the '
                                   'intention/result discrepancy?',
                    'options': ['Modifier l’estimée d’arrivée pour intégrer le retard de descente',
                                'Répéter la sélection sans observer l’annonce ni la trajectoire',
                                'Recouper mode actif, conditions d’engagement et trajectoire',
                                'Confirmer le bouton pressé puis considérer la sélection aboutie'],
                    'options_en': ['Update arrival estimate to account for delayed descent',
                                   'Repeat selection without observing annunciation or flight path',
                                   'Cross-check active mode, engagement conditions and flight path',
                                   'Confirm the pressed button then treat selection as completed'],
                    'correct_answer': 'Recouper mode actif, conditions d’engagement et trajectoire',
                    'explanation': 'Le mode annoncé et le résultat réel doivent être confrontés à l’intention et '
                                   'aux conditions propres à l’installation. Vérifier le bouton confirme '
                                   'seulement une action ; recalculer l’heure traite une conséquence ; répéter '
                                   'sans observer peut reproduire l’erreur. Les données ne permettent pas de '
                                   'désigner une panne.',
                    'explanation_en': 'Annunciated mode and actual result must be compared with intention and '
                                      'installation-specific engagement conditions. Checking the button confirms '
                                      'only an action; revising time addresses a consequence; repeating without '
                                      'observing may repeat the error. The inputs do not identify a fault.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Avant départ, sommeil réduit et erreurs répétées pendant la préparation ; le '
                                'pilote se sent motivé. Report et relève qualifiée sont possibles. Quelle '
                                'stratégie traite le mieux l’incertitude sur les ressources disponibles ?',
                    'question_en': 'Before departure, sleep was reduced and preparation errors recur; the pilot '
                                   'feels motivated. Delay and qualified replacement are possible. Which '
                                   'strategy best addresses uncertainty about available resources?',
                    'options': ['Prendre du café et fonder le départ sur la sensation d’éveil',
                                'Suspendre le départ, réévaluer et organiser report ou relève',
                                'Partir avec davantage d’automatisation et un contrôle en croisière',
                                'Raccourcir l’étape et partir après un briefing plus détaillé'],
                    'options_en': ['Use coffee and base departure on feeling more awake',
                                   'Hold departure, reassess and arrange delay or replacement',
                                   'Depart using more automation and check again in cruise',
                                   'Shorten the leg and depart after a more detailed briefing'],
                    'correct_answer': 'Suspendre le départ, réévaluer et organiser report ou relève',
                    'explanation': 'La réévaluation avant exposition utilise les solutions réellement '
                                   'disponibles. Automatisation et étape courte peuvent réduire certaines '
                                   'tâches, mais ne démontrent pas la vigilance nécessaire ; un briefing plus '
                                   'long peut aussi augmenter la charge ; la sensation après café ne suffit pas '
                                   'à valider l’aptitude. Ces observations justifient une décision prudente, pas '
                                   'un diagnostic médical ni une durée universelle de repos.',
                    'explanation_en': 'Reassessment before exposure uses genuinely available options. Automation '
                                      'and a shorter leg may reduce some tasks but do not establish required '
                                      'alertness; a longer briefing may also add workload; feeling awake after '
                                      'coffee is insufficient to validate fitness. These observations support a '
                                      'cautious decision, not a medical diagnosis or universal rest duration.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Après une pause et une boisson caféinée, le pilote se sent plus éveillé mais '
                                'répète des omissions lors d’une nouvelle vérification au sol. Quel poids donner '
                                'à cette amélioration ressentie ?',
                    'question_en': 'After a break and a caffeinated drink, the pilot feels more awake but '
                                   'repeats omissions during another ground check. How should the perceived '
                                   'improvement be weighted?',
                    'options': ['Un indice subjectif à confronter aux omissions encore présentes',
                                'Une validation suffisante si le pilote connaît bien la route',
                                'Une raison de partir en confiant les contrôles à l’automatisation',
                                'Une validation du départ si la prochaine étape est plus courte'],
                    'options_en': ['A subjective indication to compare with continuing omissions',
                                   'Sufficient validation if the pilot knows the route well',
                                   'A reason to depart relying on automation for the checks',
                                   'Validation for departure if the next leg is shorter'],
                    'correct_answer': 'Un indice subjectif à confronter aux omissions encore présentes',
                    'explanation': 'Le ressenti s’est amélioré, mais l’erreur observable persiste : il faut '
                                   'poursuivre la réévaluation avant décision. Familiarité et durée courte '
                                   'réduisent certains besoins, pas la preuve manquante ; l’automatisation ne '
                                   'vérifie pas toute la préparation. Aucune quantité de café ni cause médicale '
                                   'n’est déduite du dossier.',
                    'explanation_en': 'Perceived alertness improved, but observable error persists: continue '
                                      'reassessment before deciding. Familiarity and a short leg reduce some '
                                      'demands, not the missing evidence; automation does not verify the entire '
                                      'preparation. The dossier determines neither a caffeine quantity nor a '
                                      'medical cause.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Pilote seul en croisière : trajectoire stable, message ATC à clarifier, appel '
                                'commercial différable. La charge augmente. Quelle répartition traite les '
                                'priorités données ?',
                    'question_en': 'Single pilot in cruise: stable flight path, ATC message needing '
                                   'clarification, deferrable business call. Workload is rising. Which '
                                   'allocation addresses the supplied priorities?',
                    'options': ['Finir l’appel pour libérer l’esprit puis clarifier le message',
                                'Clarifier tout en terminant l’appel pour écourter les deux tâches',
                                'Prolonger la consultation du dossier pour éviter de redemander',
                                'Préserver la trajectoire, différer l’appel et clarifier le message'],
                    'options_en': ['Finish the call to clear the mind then clarify the message',
                                   'Clarify while finishing the call to shorten both tasks',
                                   'Extend dossier consultation to avoid asking again',
                                   'Protect the flight path, defer the call and clarify the message'],
                    'correct_answer': 'Préserver la trajectoire, différer l’appel et clarifier le message',
                    'explanation': 'Différer la tâche sans urgence libère de l’attention pour le pilotage et '
                                   'l’information nécessaire. Terminer d’abord l’appel garde la priorité '
                                   'inversée ; mener les deux tâches ensemble entretient la concurrence ; '
                                   'chercher longtemps dans le dossier ne reconstitue pas un message incomplet. '
                                   'La clarification reste à conduire en préservant la surveillance.',
                    'explanation_en': 'Deferring a non-urgent task releases attention for control and necessary '
                                      'information. Finishing the call first retains the wrong priority; doing '
                                      'both together maintains competition; prolonged document search does not '
                                      'reconstruct an incomplete message. Clarification must still preserve '
                                      'monitoring.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'},
                   {'concept_id': 'CPL_040_001_C04',
                    'concept_title': 'Gérer les ressources disponibles',
                    'level': 3,
                    'question': 'Dans l’annexe, le critère d’interruption est atteint et la remise de gaz est '
                                'réalisable. Quelle intervention verbale relie fait observé, limite et action ?',
                    'question_en': 'In the annex, the discontinuation criterion is met and go-around is '
                                   'feasible. Which verbal intervention links observed fact, limit and action?',
                    'options': ['Configuration incomplète ; terminons les items pour garder l’horaire',
                                'Écart visible ; annonçons une arrivée retardée puis poursuivons',
                                'Vitesse hors plage au point prévu ; critère atteint ; remise de gaz',
                                'Vitesse hors plage ; vérifions encore la météo avant de décider'],
                    'options_en': ['Configuration incomplete; finish items to preserve the schedule',
                                   'Deviation visible; report a late arrival then continue',
                                   'Speed outside the band at the briefed point; criterion met; go around',
                                   'Speed outside the band; check weather again before deciding'],
                    'correct_answer': 'Vitesse hors plage au point prévu ; critère atteint ; remise de gaz',
                    'explanation': 'L’intervention nomme l’écart, le relie au critère fourni et demande l’action '
                                   'prévue. Actualiser la météo peut être utile ensuite mais retarde ici la '
                                   'récupération ; finir pour tenir l’horaire privilégie l’objectif commercial ; '
                                   'annoncer un retard informe sans traiter la trajectoire. Vérifier ensuite '
                                   'compréhension, exécution et suite du vol.',
                    'explanation_en': 'The intervention names the discrepancy, links it to the supplied '
                                      'criterion and calls for the briefed action. Updating weather may help '
                                      'later but delays recovery here; finishing to preserve schedule '
                                      'prioritises the business goal; reporting delay informs without addressing '
                                      'flight path. Then verify understanding, execution and the onward plan.',
                    'use_exercise_svg': False,
                    'tags': ['CPL', 'exam-mcq', 'exam-subject:040'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/sites/faa.gov/files/2022-06/risk_management_handbook_2A.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 040'}]}
    save(data)
    path = ROOT / 'content/fr/cpl/human_performance/CPL_040_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for index in (1, 2, 5, 6, 9, 14):
        for field in ('question', 'question_en'):
            lang = 'en/' if field.endswith('_en') else ''
            result['questions'][index][field] += f'\n\n![CPL_040_001](/illustrations/{lang}cpl-040-001-timeline.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
