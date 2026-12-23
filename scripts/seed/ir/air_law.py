"""IR 010: retained SERA rules applied to new contextual dossiers."""
import json
from shared.authoring import save
from shared.content import ROOT

def build():
    data = {'metadata': {'module_id': 'IR_010_001',
                  'program': 'IR',
                  'subject': 'air_law',
                  'chapter_title': 'Règles IFR : minima, clairance et changement de régime',
                  'chapter_title_en': 'IFR rules: minima, clearance and changing flight rules',
                  'reference_checked_on': '2026-09-27',
                  'learning_objective': 'L’élève sait choisir la règle IFR qui s’applique à un vol, calculer une '
                                        'altitude minimale et distinguer météo, minimum, équipement, clairance '
                                        'et changement de régime.',
                  'learning_objective_en': 'The learner can select the IFR rule that applies to a flight, '
                                           'calculate a minimum altitude and distinguish weather, minimum level, '
                                           'equipment, clearance and a change of flight rules.',
                  'estimated_duration_minutes': 45,
                  'difficulty': 'advanced',
                  'prerequisites': ['Altitude AMSL et hauteur au-dessus d’un obstacle / AMSL altitude and height '
                                    'above an obstacle',
                                    'IFR/VFR, IMC/VMC et espace contrôlé / IFR/VFR, IMC/VMC and controlled '
                                    'airspace'],
                  'exam_subject': '010',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010',
                  'official_subject_format': {'questions': 30,
                                              'minutes': 45,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'EASA SERA.2005, 2010 et 5015',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807'},
                              {'title': 'EASA SERA.8015 — clairances',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'IR(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['IR', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/ir-010-001.svg',
                                   'title': 'Minima IFR : l’État d’abord, le calcul ensuite',
                                   'title_en': 'IFR minima: the State first, then the sum',
                                   'subtitle': 'Sans minimum établi : l’obstacle le plus élevé à moins de 8 '
                                               'km, plus une marge.',
                                   'subtitle_en': 'With no established minimum: the highest obstacle within 8 '
                                                  'km, plus a margin.',
                                   'alt': 'Vue de côté : au-dessus d’un pylône de 2 400 ft, le minimum est 3 '
                                          '400 ft ; au-dessus d’une montagne de 6 200 ft, il est 8 200 ft. '
                                          'L’obstacle retenu est le plus élevé dans un rayon de 8 km.',
                                   'alt_en': 'Side view: above a 2,400 ft mast the minimum is 3,400 ft; above '
                                             'a 6,200 ft mountain it is 8,200 ft. The obstacle used is the '
                                             'highest within 8 km.'}},
     'concepts': [{'concept_id': 'IR_010_001_C01',
                   'title': 'Séparer régime et conditions',
                   'title_en': 'Separate rules from conditions',
                   'content': '![IR_010_001](/illustrations/ir-010-001.svg)\n'
                              '\n'
                              'IFR désigne les règles suivies ; IMC décrit les conditions météorologiques. Un '
                              'vol IFR peut donc rester IFR en VMC. Avant tout vol IFR, SERA.2010 impose de '
                              'prendre connaissance des renseignements utiles, d’étudier les bulletins et '
                              'prévisions météo les plus récents, et de prévoir le carburant ou l’énergie '
                              'nécessaire ainsi qu’un plan de diversion. SERA.5015(a) exige aussi un équipement '
                              'de navigation adapté à la route suivie. Une clairance ATC ne remplace ni cette '
                              'préparation ni la vérification de l’équipement et des qualifications.\n'
                              '\n'
                              '### Ne pas confondre les vérifications\n'
                              'Préparer un tableau avec une ligne pour les conditions météo, une pour les règles '
                              "suivies, une pour l'équipement et une pour l'autorisation. Une ligne favorable ne "
                              'remplit pas les autres. Un vol local IFR reste concerné par la préparation ; une '
                              "visibilité favorable n'atteste pas l'équipement de navigation requis sur toute la "
                              'route.\n'
                              '\n'
                              '**Exemple :** la météo est favorable, mais vous n’avez pas vérifié qu’une aide de '
                              'navigation nécessaire fonctionne. Relire la visibilité n’y change rien : '
                              'consultez les NOTAM et changez de route si cette aide est hors service.',
                   'content_en': '![IR_010_001](/illustrations/en/ir-010-001.svg)\n'
                                 '\n'
                                 'IFR identifies the rules followed; IMC describes meteorological conditions. An '
                                 'IFR flight may therefore remain IFR in VMC. Before every IFR flight, SERA.2010 '
                                 'requires the pilot to become familiar with all relevant information, to study '
                                 'current weather reports and forecasts, and to plan the fuel or energy needed '
                                 'and an alternative course of action. SERA.5015(a) also requires navigation '
                                 'equipment appropriate to the route to be flown. An ATC clearance replaces '
                                 'neither that preparation nor checks of equipment and qualifications.\n'
                                 '\n'
                                 '### Keep checks distinct\n'
                                 'Use separate rows for weather, flight rules, equipment and clearance. A '
                                 'favourable row does not satisfy the others. Local IFR still requires '
                                 'preparation; favourable visibility does not establish required navigation '
                                 'equipment throughout the route.\n'
                                 '\n'
                                 '**Example:** the weather is favourable, but you have not checked that a '
                                 'required navigation aid is working. Rereading the visibility changes nothing: '
                                 'check the NOTAMs and change route if that aid is out of service.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']},
                  {'concept_id': 'IR_010_001_C02',
                   'title': 'Appliquer le minimum pertinent',
                   'title_en': 'Apply the relevant minimum',
                   'content': 'Hors besoins du décollage ou de l’atterrissage et autorisation spécifique de '
                              'l’autorité, SERA.5015(b) impose le minimum établi par l’État survolé. Là où aucun '
                              'tel minimum n’existe, la règle prévoit 2 000 ft au-dessus de l’obstacle le plus '
                              'élevé situé à moins de 8 km de la position estimée en région montagneuse ou '
                              'au-dessus d’un relief élevé, et 1 000 ft ailleurs. Tenir compte de la précision '
                              'de navigation. Ce calcul n’est ni une altitude minimale d’approche ni un niveau '
                              'de vol automatiquement autorisé. En France, hors espace contrôlé, FRA.5025 a) '
                              'impose en plus de voler au moins à 3 000 ft AMSL et à 1 000 ft au-dessus de la '
                              'surface : on retient le plus haut de tous ces minima.\n'
                              '\n'
                              "### Choisir avant d'additionner\n"
                              "Identifier d'abord phase de vol, éventuelle exception, minimum établi et nature "
                              'du terrain. Le calcul « obstacle + marge » ne permet jamais de voler sous un '
                              'minimum établi. Il part de l’altitude AMSL du sommet : pour un pylône donné en '
                              'hauteur, ajoutez l’altitude de sa base.\n'
                              '\n'
                              'Le rayon est une distance horizontale en kilomètres. Ne pas le remplacer par des '
                              'NM ou par une distance le long de la route. La position estimée peut être fausse, '
                              'même si le symbole à l’écran est fin. Si l’erreur possible peut placer un '
                              'obstacle à moins de 8 km, gardez-le dans le calcul.',
                   'content_en': 'Except as necessary for take-off or landing or specifically authorised by the '
                                 'authority, SERA.5015(b) requires the minimum established by the State '
                                 'overflown. Where no such minimum exists, the rule specifies 2,000 ft above the '
                                 'highest obstacle within 8 km of estimated position over high terrain or in '
                                 'mountainous areas, and 1,000 ft elsewhere. Consider navigation accuracy. This '
                                 'calculation is neither an approach minimum nor an automatically cleared flight '
                                 'level. In France, outside controlled airspace, FRA.5025(a) additionally '
                                 'requires at least 3,000 ft AMSL and 1,000 ft above the surface: the highest of '
                                 'all these minima applies.\n'
                                 '\n'
                                 '### Select before adding\n'
                                 'First identify flight phase, any exception, an established minimum and terrain '
                                 'type. The “obstacle plus margin” calculation never allows flight below an '
                                 'established minimum. It starts from the elevation of the top (AMSL): for a '
                                 'mast given by its height, add the elevation of its base.\n'
                                 '\n'
                                 'Radius is horizontal distance in kilometres. Do not replace it with NM or '
                                 'along-route distance. The estimated position may be wrong, even when the '
                                 'symbol on the display is thin. If the possible error can bring an obstacle '
                                 'within 8 km, keep it in the calculation.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']},
                  {'concept_id': 'IR_010_001_C03',
                   'title': 'Traiter un scénario complet',
                   'title_en': 'Work through a complete scenario',
                   'content': 'Exemple : en région non montagneuse, sans minimum établi par l’État ni exception, '
                              'le plus haut obstacle dans le rayon prescrit culmine à 2 400 ft AMSL. L’altitude '
                              'minimale est alors 3 400 ft AMSL. Avec un obstacle à 6 200 ft en montagne, elle '
                              'devient 8 200 ft AMSL. Ensuite seulement, vérifier les autres contraintes : '
                              'niveau utilisable, calage, route, espace et clairance. Une altitude ainsi '
                              'calculée ne garantit pas réception radio ou franchissement d’obstacles hors de la '
                              'zone considérée.\n'
                              '\n'
                              '### Calculer, puis savoir ce que le résultat ne couvre pas\n'
                              'Vérifiez les unités, retenez l’obstacle le plus élevé dans le rayon, ajoutez la '
                              'marge qui correspond au relief, puis donnez le résultat avec sa référence (AMSL). '
                              'Un obstacle hors du rayon ne compte pas à cet endroit, mais il comptera plus loin '
                              'si la route s’en approche.\n'
                              '\n'
                              'Dans les questions, l’annexe montre tous les obstacles et la position est '
                              'supposée exacte. En vol, une carte ne garantit ni l’un ni l’autre.\n'
                              '\n'
                              'Cette altitude minimale ne donne ni le niveau de croisière, ni le calage, ni une '
                              'clairance. Si le niveau prévu est trop bas, changez de niveau ou de route et '
                              'obtenez la clairance avant ce segment. Un calcul fait en un point ne vaut ni pour '
                              'toute la route ni pour une approche.',
                   'content_en': 'Example: in a non-mountainous area with no State-established minimum or '
                                 'exception, the highest obstacle in the required radius is 2,400 ft AMSL. The '
                                 'minimum altitude is then 3,400 ft AMSL. With a 6,200 ft obstacle in '
                                 'mountainous terrain, it is 8,200 ft AMSL. Then check other constraints: usable '
                                 'level, pressure setting, route, airspace and clearance. This calculated '
                                 'altitude does not guarantee radio reception or obstacle clearance outside the '
                                 'area considered.\n'
                                 '\n'
                                 '### Calculate, then know what the result does not cover\n'
                                 'Check units, select the highest obstacle within the radius, add the margin '
                                 'that matches the terrain, then state the result with its reference (AMSL). An '
                                 'obstacle outside the radius does not count at this point, but it will farther '
                                 'on if the route comes close to it.\n'
                                 '\n'
                                 'In the questions, the annex shows every obstacle and the position is assumed '
                                 'exact. In flight, a chart guarantees neither.\n'
                                 '\n'
                                 'This minimum altitude gives neither the cruising level, nor the pressure '
                                 'setting, nor a clearance. If the planned level is too low, change level or '
                                 'route and obtain the clearance before that segment. A calculation made at one '
                                 'point holds neither for the whole route nor for an approach.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']},
                  {'concept_id': 'IR_010_001_C04',
                   'title': 'Changer de régime explicitement',
                   'title_en': 'Change rules explicitly',
                   'content': 'L’entrée en espace contrôlé en IFR exige la clairance appropriée avant l’entrée. '
                              'Le dépôt d’un plan de vol ne vaut pas clairance. L’annulation IFR est initiée par '
                              'le commandant de bord, notifiée à l’organisme ATS avec les modifications du plan '
                              'de vol. Un bref passage en VMC ne suffit pas : le pilote doit prévoir et vouloir '
                              'poursuivre pendant une période raisonnable en VMC ininterrompues. Une annulation '
                              'IFR ne dispense pas des règles VFR ni des autorisations propres à l’espace.\n'
                              '\n'
                              '### Une décision explicite, avec les conditions de la suite\n'
                              "Une observation VMC renseigne le présent ; l'annulation exige aussi l'intention "
                              'et la prévision de poursuivre dans ces conditions pendant une période '
                              'raisonnable. La règle ne fixe aucun nombre de minutes. Une trouée que l’on sait '
                              'passagère ne suffit pas.\n'
                              '\n'
                              'SERA.5015(c)(3) exige un message du commandant de bord contenant l’expression « '
                              'ANNULONS IFR » (en anglais « CANCELLING MY IFR FLIGHT »), avec les modifications '
                              'éventuelles du plan de vol. L’ATS n’invite jamais à ce changement, ni directement '
                              'ni implicitement ; il répond seulement « VOL IFR ANNULÉ À (heure) ». Dire « sol '
                              'en vue » ou demander la météo n’annule donc pas l’IFR.\n'
                              '\n'
                              'Après le changement, vérifiez les règles VFR, l’accès aux espaces et la route. '
                              'Annuler l’IFR n’autorise pas à entrer partout et ne clôture pas le plan de vol.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 010 comporte 30 questions en 45 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Entering controlled airspace under IFR requires the appropriate clearance '
                                 'before entry. Filing a flight plan is not a clearance. IFR cancellation is '
                                 'initiated by the pilot-in-command and notified to ATS with flight-plan '
                                 'changes. A brief period in VMC is insufficient: the pilot must anticipate and '
                                 'intend continued uninterrupted VMC for a reasonable period. IFR cancellation '
                                 'does not remove VFR requirements or airspace-specific clearances.\n'
                                 '\n'
                                 '### An explicit decision, with conditions for the remainder\n'
                                 'A VMC observation describes the present; cancellation also requires intent and '
                                 'expectation of continuing in those conditions for a reasonable period. The '
                                 'rule sets no number of minutes. A clear patch known to be temporary is not '
                                 'enough.\n'
                                 '\n'
                                 'SERA.5015(c)(3) requires a message from the pilot-in-command containing '
                                 '“CANCELLING MY IFR FLIGHT” (in French “ANNULONS IFR”), with any flight-plan '
                                 'changes. ATS never invites that change, directly or by inference; it merely '
                                 'replies “IFR FLIGHT CANCELLED AT (time)”. Saying “ground in sight” or asking '
                                 'for the weather therefore does not cancel IFR.\n'
                                 '\n'
                                 'After the change, check VFR requirements, airspace access and the route. '
                                 'Cancelling IFR does not authorise entry everywhere and does not close the '
                                 'flight plan.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 010 has 30 questions in 45 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']}],
     'questions': [{'concept_id': 'IR_010_001_C01',
                    'concept_title': 'Séparer régime et conditions',
                    'level': 3,
                    'question': 'Vous volez en IFR avec une clairance. Vous sortez de la couche et volez '
                                'maintenant en VMC, sans avoir annulé l’IFR. Quel est le statut du vol ?',
                    'question_en': 'You are flying IFR with a clearance. You leave cloud and are now in VMC, '
                                   'without having cancelled IFR. What is the status of the flight?',
                    'options': ['VFR, avec une clairance IFR encore valable',
                                'IFR, mais le plan de vol est clôturé',
                                'VFR, puisque la visibilité est suffisante',
                                'IFR, en conditions VMC'],
                    'options_en': ['VFR, with an IFR clearance still valid',
                                   'IFR, but the flight plan is closed',
                                   'VFR, since visibility is sufficient',
                                   'IFR, in VMC'],
                    'correct_answer': 'IFR, en conditions VMC',
                    'explanation': 'IFR désigne les règles suivies, VMC les conditions rencontrées. Sortir de la '
                                   'couche ne change pas les règles : tant que le commandant de bord n’a pas '
                                   'annulé l’IFR, le vol reste IFR. Les deux réponses VFR déduisent le '
                                   'changement de régime de la seule météo ; la clôture du plan de vol est une '
                                   'autre formalité.',
                    'explanation_en': 'IFR refers to the rules being followed, VMC to the conditions '
                                      'encountered. Leaving cloud does not change the rules: until the '
                                      'pilot-in-command cancels IFR, the flight remains IFR. Both VFR options '
                                      'infer the change from weather alone; closing the flight plan is a '
                                      'separate formality.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C01',
                    'concept_title': 'Séparer régime et conditions',
                    'level': 3,
                    'question': 'Vous préparez un vol IFR local de courte durée. Que doit comprendre cette '
                                'préparation selon SERA.2010(b) ?',
                    'question_en': 'You are planning a short local IFR flight. What must this preparation '
                                   'include under SERA.2010(b)?',
                    'options': ['Le dépôt du plan de vol ; le contrôle vérifie la météo et l’équipement',
                                'Les renseignements utiles, la météo récente, le carburant et une solution de '
                                'repli',
                                'La météo du départ et la clairance ; un vol local se passe de solution de repli',
                                'Le carburant et la route ; un vol court se passe d’étude météo'],
                    'options_en': ['Filing the flight plan; ATC checks the weather and the equipment',
                                   'Relevant information, current weather, fuel and an alternative course of '
                                   'action',
                                   'Departure weather and the clearance; a local flight needs no alternative',
                                   'Fuel and route; a short flight needs no weather study'],
                    'correct_answer': 'Les renseignements utiles, la météo récente, le carburant et une solution '
                                      'de repli',
                    'explanation': 'SERA.2010(b) impose cette préparation à tous les vols IFR, même locaux : '
                                   'étude des bulletins et prévisions météo les plus récents, besoins en '
                                   'carburant et plan de diversion si le vol ne peut pas se dérouler comme '
                                   'prévu. Un vol court ne dispense donc ni de la météo ni du repli. '
                                   'L’acceptation du plan de vol ne transfère pas non plus les vérifications du '
                                   'pilote au contrôle.',
                    'explanation_en': 'SERA.2010(b) requires this preparation for every IFR flight, even a local '
                                      'one: a careful study of current weather reports and forecasts, fuel '
                                      'requirements and an alternative course of action if the flight cannot be '
                                      'completed as planned. A short flight therefore removes neither the '
                                      'weather study nor the alternative. Nor does flight-plan acceptance '
                                      'transfer the pilot’s checks to ATC.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C01',
                    'concept_title': 'Séparer régime et conditions',
                    'level': 3,
                    'question': 'Avant le départ, un équipement de navigation exigé sur votre route IFR tombe en '
                                'panne, et rien à bord n’est approuvé pour le remplacer. Vous avez déjà la '
                                'clairance ; des VMC sont prévues. Que faites-vous ?',
                    'question_en': 'Before departure, navigation equipment required on your IFR route fails, and '
                                   'nothing on board is approved to replace it. You already have the clearance; '
                                   'VMC are forecast. What do you do?',
                    'options': ['Choisir une route compatible et faire modifier la clairance',
                                'Garder la route, puisque la clairance est déjà délivrée',
                                'Garder la route et naviguer à vue, puisque les VMC sont prévues',
                                'Suivre la même route avec une autre source de navigation du bord'],
                    'options_en': ['Choose a compatible route and have the clearance amended',
                                   'Keep the route, since the clearance has already been issued',
                                   'Keep the route and navigate visually, since VMC are forecast',
                                   'Fly the same route using another navigation source on board'],
                    'correct_answer': 'Choisir une route compatible et faire modifier la clairance',
                    'explanation': 'SERA.5015(a) : en IFR, l’avion doit avoir l’équipement de navigation adapté '
                                   'à la route suivie. Sans lui, il faut une autre route et la clairance '
                                   'correspondante avant de partir. La clairance déjà reçue ne remplace pas '
                                   'l’équipement ; des VMC prévues ne dispensent pas un vol IFR des exigences de '
                                   'sa route ; une autre source du bord ne convient que si cette substitution '
                                   'est approuvée.',
                    'explanation_en': 'SERA.5015(a): under IFR, the aircraft must carry navigation equipment '
                                      'appropriate to the route to be flown. Without it, another route and the '
                                      'corresponding clearance are needed before departure. The clearance '
                                      'already received does not replace the equipment; forecast VMC do not '
                                      'release an IFR flight from the requirements of its route; another source '
                                      'on board is acceptable only if that substitution is approved.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Vous êtes en croisière IFR, sans autorisation particulière. L’État a établi '
                                'pour ce secteur un minimum de 4 900 ft AMSL. L’obstacle le plus élevé plus 1 '
                                '000 ft donnerait seulement 3 100 ft. Quel minimum respectez-vous ?',
                    'question_en': 'You are cruising IFR with no special permission. The State has established a '
                                   'minimum of 4,900 ft AMSL for this sector. The highest obstacle plus 1,000 ft '
                                   'would give only 3,100 ft. Which minimum applies?',
                    'options': ['3 900 ft, minimum établi moins 1 000 ft',
                                '5 900 ft, minimum établi plus 1 000 ft',
                                '4 900 ft, minimum établi',
                                '3 100 ft, résultat local plus précis'],
                    'options_en': ['3,900 ft, established minimum minus 1,000 ft',
                                   '5,900 ft, established minimum plus 1,000 ft',
                                   '4,900 ft, established minimum',
                                   '3,100 ft, more precise local result'],
                    'correct_answer': '4 900 ft, minimum établi',
                    'explanation': 'Le calcul « obstacle + marge » ne sert que si l’État n’a établi aucun '
                                   'minimum. Ici il en existe un : 4 900 ft AMSL. 3 100 ft le remplace par un '
                                   'calcul local ; 3 900 = 4 900 − 1 000 et 5 900 = 4 900 + 1 000 lui retirent '
                                   'ou lui ajoutent une marge que la règle ne prévoit pas. Le niveau utilisable '
                                   'et la clairance restent à vérifier.',
                    'explanation_en': 'The “obstacle plus margin” calculation is used only where the State has '
                                      'established no minimum. Here there is one: 4,900 ft AMSL. 3,100 ft '
                                      'replaces it with a local calculation; 3,900 = 4,900 − 1,000 and 5,900 = '
                                      '4,900 + 1,000 remove or add a margin the rule does not provide for. The '
                                      'usable level and the clearance still have to be checked.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Vous êtes en croisière IFR, hors montagne et relief élevé, là où l’État n’a '
                                'établi aucun minimum. Selon SERA.5015(b), quelle marge gardez-vous au-dessus de '
                                'l’obstacle le plus élevé, et dans quel rayon autour de votre position estimée ?',
                    'question_en': 'You are cruising IFR, outside mountainous areas and high terrain, where the '
                                   'State has established no minimum. Under SERA.5015(b), what margin do you '
                                   'keep above the highest obstacle, and within what radius of your estimated '
                                   'position?',
                    'options': ['1 000 ft / 8 km',
                                '1 000 ft / 8 NM',
                                '2 000 ft / 8 km',
                                '2 000 ft / 8 NM'],
                    'options_en': ['1,000 ft / 8 km',
                                   '1,000 ft / 8 NM',
                                   '2,000 ft / 8 km',
                                   '2,000 ft / 8 NM'],
                    'correct_answer': '1 000 ft / 8 km',
                    'explanation': 'Hors montagne et relief élevé : 1 000 ft au-dessus de l’obstacle le plus '
                                   'élevé dans un rayon de 8 km autour de la position estimée. En montagne ou '
                                   'sur relief élevé, la marge passe à 2 000 ft, pour le même rayon. Le rayon '
                                   'est bien en kilomètres : 8 NM feraient près de 15 km. En France, hors espace '
                                   'contrôlé, FRA.5025 a) impose en plus au moins 3 000 ft AMSL et 1 000 ft '
                                   'au-dessus de la surface.',
                    'explanation_en': 'Outside mountainous areas and high terrain: 1,000 ft above the highest '
                                      'obstacle within 8 km of the estimated position. In mountainous areas or '
                                      'over high terrain the margin becomes 2,000 ft, for the same radius. The '
                                      'radius is in kilometres: 8 NM would be nearly 15 km. In France, outside '
                                      'controlled airspace, FRA.5025(a) additionally requires at least 3,000 ft '
                                      'AMSL and 1,000 ft above the surface.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Vous êtes en croisière IFR en région montagneuse, là où l’État n’a établi aucun '
                                'minimum. Dans le rayon prescrit, l’obstacle le plus élevé est un mât de 640 ft '
                                'dont la base est à 6 710 ft AMSL. Quelle altitude minimale impose SERA.5015(b) ?',
                    'question_en': 'You are cruising IFR in a mountainous area where the State has established '
                                   'no minimum. Within the prescribed radius, the highest obstacle is a 640 ft '
                                   'mast whose base is at 6,710 ft AMSL. What minimum altitude does SERA.5015(b) '
                                   'require?',
                    'options': ['8 350 ft AMSL', '8 710 ft AMSL', '2 640 ft AMSL', '9 350 ft AMSL'],
                    'options_en': ['8,350 ft AMSL', '8,710 ft AMSL', '2,640 ft AMSL', '9,350 ft AMSL'],
                    'correct_answer': '9 350 ft AMSL',
                    'explanation': 'Sommet : 6 710 + 640 = 7 350 ft AMSL ; minimum : 7 350 + 2 000 = 9 350 ft '
                                   'AMSL. 8 350 utilise la marge non montagneuse ; 8 710 = 6 710 + 2 000 omet le '
                                   'mât ; 2 640 = 640 + 2 000 omet l’altitude de sa base. Vérification : 9 350 − '
                                   '7 350 = 2 000 ft de marge. Le résultat ne constitue pas une clairance de '
                                   'croisière.',
                    'explanation_en': 'Top elevation: 6,710 + 640 = 7,350 ft AMSL; minimum: 7,350 + 2,000 = '
                                      '9,350 ft AMSL. 8,350 uses the non-mountainous margin; 8,710 = 6,710 + '
                                      '2,000 omits the mast; 2,640 = 640 + 2,000 omits base elevation. Check: '
                                      '9,350 − 7,350 = 2,000 ft obstacle clearance. The result is not a cruising '
                                      'clearance.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C02',
                    'concept_title': 'Appliquer le minimum pertinent',
                    'level': 3,
                    'question': 'Vous cherchez l’obstacle le plus élevé dans le rayon prescrit autour de votre '
                                'position. Un obstacle est à 8,4 km de la position affichée, mais celle-ci peut '
                                'être fausse de 0,7 km. Pouvez-vous l’écarter du calcul ?',
                    'question_en': 'You are looking for the highest obstacle within the prescribed radius of '
                                   'your position. One obstacle is 8.4 km from the displayed position, but that '
                                   'position may be wrong by 0.7 km. Can you leave it out of the calculation?',
                    'options': ['Non : le rayon devient 8 NM quand la position est incertaine',
                                'Non : il peut être en réalité à 7,7 km',
                                'Oui : 8,4 km dépasse le rayon prescrit',
                                'Oui : l’erreur le place en réalité à 9,1 km'],
                    'options_en': ['No: the radius becomes 8 NM when the position is uncertain',
                                   'No: it may actually be 7.7 km away',
                                   'Yes: 8.4 km is beyond the prescribed radius',
                                   'Yes: the error actually puts it 9.1 km away'],
                    'correct_answer': 'Non : il peut être en réalité à 7,7 km',
                    'explanation': 'La règle part de la position estimée et demande de tenir compte de la '
                                   'précision de navigation. Avec 0,7 km d’erreur, l’obstacle peut être à 8,4 − '
                                   '0,7 = 7,7 km, donc dans les 8 km : gardez-le. 9,1 km ne retient que l’erreur '
                                   'favorable ; s’en tenir à 8,4 km ignore l’erreur ; le rayon reste de 8 km, '
                                   'jamais 8 NM.',
                    'explanation_en': 'The rule uses the estimated position and requires navigation accuracy to '
                                      'be considered. With a 0.7 km error, the obstacle may be 8.4 − 0.7 = 7.7 '
                                      'km away, hence within 8 km: keep it. 9.1 km uses only the favourable '
                                      'error; relying on 8.4 km ignores the error; the radius remains 8 km, '
                                      'never 8 NM.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Vous êtes en croisière IFR au point E, hors montagne et relief élevé ; l’État '
                                'n’a établi aucun minimum. L’annexe montre tous les obstacles voisins et votre '
                                'position est exacte. Quelle altitude minimale impose SERA.5015(b) à cet endroit '
                                '?',
                    'question_en': 'You are cruising IFR at point E, outside mountainous areas and high terrain; '
                                   'the State has established no minimum. The annex shows every nearby obstacle '
                                   'and your position is exact. What minimum altitude does SERA.5015(b) require '
                                   'at this point?',
                    'options': ['5 680 ft', '5 150 ft', '4 150 ft', '3 670 ft'],
                    'options_en': ['5,680 ft', '5,150 ft', '4,150 ft', '3,670 ft'],
                    'correct_answer': '4 150 ft',
                    'explanation': 'A et B sont dans 8 km ; B est le plus haut : 3 150 + 1 000 = 4 150 ft AMSL. '
                                   '3 670 = 2 670 + 1 000 retient A ; 5 680 = 4 680 + 1 000 retient C hors du '
                                   'rayon à ce point ; 5 150 = 3 150 + 2 000 applique la marge montagne. '
                                   'Vérification : 4 150 − 3 150 = 1 000 ft. C ne compte pas ici, mais il '
                                   'comptera plus loin si la route passe à moins de 8 km de lui.',
                    'explanation_en': 'A and B are within 8 km; B is highest: 3,150 + 1,000 = 4,150 ft AMSL. '
                                      '3,670 = 2,670 + 1,000 selects A; 5,680 = 4,680 + 1,000 selects C outside '
                                      'the radius at this point; 5,150 = 3,150 + 2,000 uses the mountainous '
                                      'margin. Check: 4,150 − 3,150 = 1,000 ft. C does not count here, but it '
                                      'will farther on if the route passes within 8 km of it.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Vous êtes en croisière IFR au point E (annexe), près des obstacles indiqués. '
                                'Pour ce secteur, l’État a établi un minimum de 6 300 ft AMSL. Qu’est-ce que ce '
                                'minimum change ?',
                    'question_en': 'You are cruising IFR at point E (annex), near the obstacles shown. For this '
                                   'sector, the State has established a minimum of 6,300 ft AMSL. What does this '
                                   'minimum change?',
                    'options': ['Rien : le calcul à partir des obstacles reste prioritaire',
                                'Il faut ajouter 1 000 ft à ce minimum',
                                'Le minimum établi vaut aussi clairance de voler à cette altitude',
                                'Le minimum établi devient la référence de cette vérification'],
                    'options_en': ['Nothing: the calculation from the obstacles takes priority',
                                   '1,000 ft must be added to this minimum',
                                   'The established minimum also clears flight at that altitude',
                                   'The established minimum becomes the reference for this check'],
                    'correct_answer': 'Le minimum établi devient la référence de cette vérification',
                    'explanation': 'Dès que l’État a établi un minimum, c’est lui qui s’applique : 6 300 ft '
                                   'AMSL. Le calcul « obstacle + marge » ne sert qu’en son absence, et on '
                                   'n’ajoute pas cette marge à un minimum établi. Un minimum publié n’est pas '
                                   'non plus une clairance : le niveau et la clairance restent à vérifier.',
                    'explanation_en': 'As soon as the State has established a minimum, that minimum applies: '
                                      '6,300 ft AMSL. The “obstacle plus margin” calculation is used only in its '
                                      'absence, and its margin is not added to an established minimum. Nor is a '
                                      'published minimum a clearance: level and clearance still have to be '
                                      'checked.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Vous préparez un vol IFR. Sur un segment en espace contrôlé, vous aviez prévu 5 '
                                '500 ft, mais le minimum applicable est 6 100 ft. Vous avez demandé 6 500 ft ; '
                                'le contrôle n’a pas encore répondu. Que décidez-vous pour ce segment ?',
                    'question_en': 'You are planning an IFR flight. On a segment in controlled airspace you had '
                                   'planned 5,500 ft, but the applicable minimum is 6,100 ft. You have requested '
                                   '6,500 ft; ATC has not yet replied. What do you decide for this segment?',
                    'options': ['Ne pas s’y engager sans un niveau autorisé d’au moins 6 100 ft',
                                'Y voler à 6 500 ft, puisque la demande est envoyée',
                                'Y voler à 6 500 ft, puisque ce niveau dépasse le minimum',
                                'Y voler à 5 500 ft en attendant la réponse du contrôle'],
                    'options_en': ['Do not enter it without a cleared level of at least 6,100 ft',
                                   'Fly it at 6,500 ft, since the request has been sent',
                                   'Fly it at 6,500 ft, since that level is above the minimum',
                                   'Fly it at 5,500 ft while waiting for ATC to reply'],
                    'correct_answer': 'Ne pas s’y engager sans un niveau autorisé d’au moins 6 100 ft',
                    'explanation': '5 500 ft est sous le minimum de 6 100 ft : ce niveau est exclu, même en '
                                   'attendant. 6 500 ft conviendrait, mais une demande n’est pas une clairance, '
                                   'même si le niveau demandé dépasse le minimum. Il faut un niveau à la fois '
                                   'autorisé et au moins égal au minimum avant ce segment ; sinon, changez de '
                                   'route ou retardez le départ.',
                    'explanation_en': '5,500 ft is below the 6,100 ft minimum: that level is ruled out, even '
                                      'while waiting. 6,500 ft would be suitable, but a request is not a '
                                      'clearance, even if the level requested is above the minimum. Before this '
                                      'segment you need a level that is both cleared and at least equal to the '
                                      'minimum; otherwise change the route or delay departure.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C03',
                    'concept_title': 'Traiter un scénario complet',
                    'level': 3,
                    'question': 'Vous volez en IFR entre T et R, en espace contrôlé (annexe). L’approche est '
                                'préparée, mais la clairance d’approche n’est pas encore reçue. Quelle altitude '
                                'tenez-vous ?',
                    'question_en': 'You are flying IFR between T and R in controlled airspace (annex). The '
                                   'approach has been briefed, but the approach clearance has not yet been '
                                   'received. Which altitude do you fly?',
                    'options': ['5 700 ft, minimum établi de la route',
                                '3 100 ft dès maintenant, puisque l’approche est préparée',
                                '6 000 ft, même après R, jusqu’à une nouvelle clairance',
                                '6 000 ft jusqu’à R, puis 3 100 ft'],
                    'options_en': ['5,700 ft, the established route minimum',
                                   '3,100 ft from now on, since the approach has been briefed',
                                   '6,000 ft, even after R, until a new clearance',
                                   '6,000 ft as far as R, then 3,100 ft'],
                    'correct_answer': '6 000 ft, même après R, jusqu’à une nouvelle clairance',
                    'explanation': 'La seule clairance reçue est « maintenez 6 000 ft ». Le minimum de la route '
                                   '(5 700 ft) et l’altitude publiée du segment d’approche R–F (3 100 ft) '
                                   'n’autorisent pas à descendre. Préparer l’approche ou passer R ne l’autorise '
                                   'pas non plus : attendez la clairance d’approche ou une nouvelle instruction, '
                                   'puis respectez l’altitude publiée du segment.',
                    'explanation_en': 'The only clearance received is “maintain 6,000 ft”. The route minimum '
                                      '(5,700 ft) and the published altitude of approach segment R–F (3,100 ft) '
                                      'do not authorise descent. Nor does briefing the approach or passing R: '
                                      'wait for the approach clearance or a new instruction, then respect the '
                                      'published altitude of the segment.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'Votre plan de vol IFR est accepté et le contact radio avec le contrôle est '
                                'établi. Que devez-vous encore faire pour pouvoir entrer dans l’espace contrôlé ?',
                    'question_en': 'Your IFR flight plan is accepted and you are in radio contact with ATC. What '
                                   'must you still do before you may enter controlled airspace?',
                    'options': ['Actualiser l’heure estimée au point d’entrée',
                                'Obtenir la clairance appropriée avant l’entrée',
                                'Confirmer la fréquence active et l’indicatif',
                                'Confirmer que le plan accepté contient cette route'],
                    'options_en': ['Update estimated time at the entry point',
                                   'Obtain the appropriate clearance before entry',
                                   'Confirm active frequency and callsign',
                                   'Confirm that the accepted plan contains this route'],
                    'correct_answer': 'Obtenir la clairance appropriée avant l’entrée',
                    'explanation': 'La clairance doit être obtenue avant d’entrer (SERA.8015). Un plan de vol '
                                   'accepté et un contact radio n’en tiennent pas lieu ; l’heure estimée, la '
                                   'fréquence et la route sont des informations utiles, pas une autorisation.',
                    'explanation_en': 'The clearance must be obtained before entry (SERA.8015). An accepted '
                                      'flight plan and radio contact do not stand in for it; estimated time, '
                                      'frequency and route are useful information, not permission.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'En vol IFR, vous décidez de poursuivre en VFR, et les conditions le permettent '
                                'durablement. Quel message met fin au régime IFR ?',
                    'question_en': 'On an IFR flight, you decide to continue under VFR, and conditions will '
                                   'allow it for some time. Which message ends the IFR flight?',
                    'options': ['« Annulons IFR », avec les modifications éventuelles du plan de vol',
                                '« Sol en vue », avec votre position et votre altitude',
                                '« Vol IFR annulé », envoyé de lui-même par le contrôleur',
                                '« Clôturez le plan de vol », avec l’heure d’arrivée prévue'],
                    'options_en': ['“Cancelling my IFR flight”, with any changes to the flight plan',
                                   '“Ground in sight”, with your position and altitude',
                                   '“IFR flight cancelled”, sent by the controller unprompted',
                                   '“Close the flight plan”, with the expected arrival time'],
                    'correct_answer': '« Annulons IFR », avec les modifications éventuelles du plan de vol',
                    'explanation': 'SERA.5015(c)(3) : le changement n’est accepté que si le commandant de bord '
                                   'envoie l’expression « ANNULONS IFR » (en anglais « CANCELLING MY IFR FLIGHT '
                                   '»), avec les modifications éventuelles du plan de vol. Le contrôle répond « '
                                   'VOL IFR ANNULÉ À (heure) », mais il n’invite jamais le pilote à annuler. « '
                                   'Sol en vue » est une observation ; clôturer le plan de vol est une autre '
                                   'formalité.',
                    'explanation_en': 'SERA.5015(c)(3): the change is accepted only if the pilot-in-command '
                                      'sends the expression “CANCELLING MY IFR FLIGHT” (in French “ANNULONS '
                                      'IFR”), with any changes to the flight plan. ATC replies “IFR FLIGHT '
                                      'CANCELLED AT (time)”, but never invites the pilot to cancel. “Ground in '
                                      'sight” is an observation; closing the flight plan is a separate formality.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'En vol IFR, vous traversez une trouée : vous êtes en VMC, mais vous prévoyez de '
                                'rentrer dans la couche dans quelques minutes. Pourquoi ne devez-vous pas '
                                'annuler l’IFR ?',
                    'question_en': 'On an IFR flight, you cross a clear patch: you are in VMC, but you expect to '
                                   're-enter cloud in a few minutes. Why should you not cancel IFR?',
                    'options': ['L’annulation n’est possible qu’en dehors de l’espace contrôlé',
                                'Vous ne prévoyez pas de rester en VMC pendant un temps raisonnable',
                                'Il faut d’abord avoir volé dix minutes en VMC',
                                'Le contrôle ne vous a pas invité à annuler'],
                    'options_en': ['Cancellation is possible only outside controlled airspace',
                                   'You do not expect to remain in VMC for a reasonable period',
                                   'You must first have flown ten minutes in VMC',
                                   'ATC has not invited you to cancel'],
                    'correct_answer': 'Vous ne prévoyez pas de rester en VMC pendant un temps raisonnable',
                    'explanation': 'SERA.5015(c)(2) : on n’annule que si l’on prévoit, et si l’on a l’intention, '
                                   'de poursuivre pendant un temps raisonnable en VMC ininterrompues. Ici la '
                                   'couche revient dans quelques minutes. La règle ne fixe aucune durée en '
                                   'minutes ; l’annulation est aussi possible dans un espace contrôlé ouvert au '
                                   'VFR ; le contrôle ne doit jamais inviter un pilote à annuler.',
                    'explanation_en': 'SERA.5015(c)(2): cancel only if you expect, and intend, to continue for a '
                                      'reasonable period in uninterrupted VMC. Here cloud returns in a few '
                                      'minutes. The rule sets no number of minutes; cancellation is also '
                                      'possible in controlled airspace open to VFR; ATC must never invite a '
                                      'pilot to cancel.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'},
                   {'concept_id': 'IR_010_001_C04',
                    'concept_title': 'Changer de régime explicitement',
                    'level': 3,
                    'question': 'Vous avez annulé l’IFR et continuez en VFR. Votre route traverse un espace où '
                                'le VFR doit avoir une clairance ; vous ne l’avez pas encore. Que faites-vous ?',
                    'question_en': 'You have cancelled IFR and are continuing under VFR. Your route crosses '
                                   'airspace where VFR flights need a clearance; you do not have it yet. What do '
                                   'you do?',
                    'options': ['Continuer tout droit : l’annulation IFR vaut autorisation en VFR',
                                'Rester en contact avec le même contrôleur : cela suffit pour entrer',
                                'Faire modifier le plan de vol, ce qui vaut autorisation d’entrer',
                                'Obtenir la clairance avant d’entrer, ou contourner cet espace'],
                    'options_en': ['Continue straight ahead: cancelling IFR counts as VFR permission',
                                   'Stay in contact with the same controller: that is enough to enter',
                                   'Have the flight plan amended, which counts as permission to enter',
                                   'Obtain the clearance before entering, or avoid this airspace'],
                    'correct_answer': 'Obtenir la clairance avant d’entrer, ou contourner cet espace',
                    'explanation': 'L’annulation change les règles suivies, pas les conditions d’accès à '
                                   'l’espace : il faut la clairance VFR avant d’entrer, sinon contourner. Ni le '
                                   'contact maintenu avec le contrôleur, ni le plan de vol modifié ne valent '
                                   'clairance. Vérifiez aussi les minima VMC de cet espace.',
                    'explanation_en': 'Cancelling changes the rules followed, not the conditions for entering '
                                      'the airspace: obtain the VFR clearance before entering, otherwise avoid '
                                      'it. Neither continued contact with the controller nor an amended flight '
                                      'plan is a clearance. Also check the VMC minima for this airspace.',
                    'use_exercise_svg': False,
                    'tags': ['IR', 'exam-mcq', 'exam-subject:010'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9807',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 010'}]}
    save(data)
    path = ROOT / 'content/fr/ir/air_law/IR_010_001_application.json'
    result = json.loads(path.read_text(encoding='utf-8'))
    for index, annex in ((7, 'obstacles'), (8, 'obstacles'), (10, 'route')):
        for field in ('question', 'question_en'):
            lang = 'en/' if field.endswith('_en') else ''
            result['questions'][index][field] += f'\n\n![IR_010_001](/illustrations/{lang}ir-010-001-{annex}.svg)'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
