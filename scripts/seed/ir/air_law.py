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
                                   'subtitle': 'Sans minimum établi : l’obstacle le plus élevé à moins de 8 km, '
                                               'plus une marge.',
                                   'subtitle_en': 'With no established minimum: the highest obstacle within 8 '
                                                  'km, plus a margin.',
                                   'alt': 'Vue de côté : au-dessus d’un pylône de 2 400 ft, le minimum est 3 400 '
                                          'ft ; au-dessus d’une montagne de 6 200 ft, il est 8 200 ft. '
                                          'L’obstacle retenu est le plus élevé dans un rayon de 8 km.',
                                   'alt_en': 'Side view: above a 2,400 ft mast the minimum is 3,400 ft; above a '
                                             '6,200 ft mountain it is 8,200 ft. The obstacle used is the highest '
                                             'within 8 km.'}},
     'concepts': [{'concept_id': 'IR_010_001_C01',
                   'title': 'Séparer régime et conditions',
                   'title_en': 'Separate rules from conditions',
                   'content': 'IFR (règles de vol aux instruments) désigne les règles suivies ; IMC (conditions '
                              'de vol aux instruments) et VMC (conditions de vol à vue) décrivent la météo '
                              'rencontrée. Un vol IFR peut donc rester IFR en VMC. Les minima VMC ne s’imposent '
                              'qu’aux vols VFR (règles de vol à vue). Avant tout vol IFR, SERA.2010 impose de '
                              'prendre connaissance des renseignements utiles, d’étudier les bulletins et '
                              'prévisions météo les plus récents, et de prévoir le carburant ou l’énergie '
                              'nécessaire ainsi qu’un plan de diversion. Pour un vol VFR, la même étude n’est '
                              'exigée que s’il quitte les abords d’un aérodrome. SERA.5015(a) exige aussi un '
                              'équipement de navigation adapté à la route suivie. Une clairance de l’ATC '
                              '(contrôle de la circulation aérienne) ne remplace ni cette préparation ni la '
                              'vérification de l’équipement et des qualifications.\n'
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
                              'consultez les NOTAM (avis aux navigateurs aériens) et changez de route si cette '
                              'aide est hors service.',
                   'content_en': 'IFR (instrument flight rules) identifies the rules followed; IMC (instrument '
                                 'meteorological conditions) and VMC (visual meteorological conditions) describe '
                                 'the weather encountered. An IFR flight may therefore remain IFR in VMC. VMC '
                                 'minima apply only to VFR flights (visual flight rules). Before every IFR '
                                 'flight, SERA.2010 requires the pilot to become familiar with all relevant '
                                 'information, to study current weather reports and forecasts, and to plan the '
                                 'fuel or energy needed and an alternative course of action. For a VFR flight, '
                                 'the same study is required only if it leaves the vicinity of an aerodrome. '
                                 'SERA.5015(a) also requires navigation equipment appropriate to the route to be '
                                 'flown. An ATC (air traffic control) clearance replaces neither that '
                                 'preparation nor checks of equipment and qualifications.\n'
                                 '\n'
                                 '### Keep checks distinct\n'
                                 'Use separate rows for weather, flight rules, equipment and clearance. A '
                                 'favourable row does not satisfy the others. Local IFR still requires '
                                 'preparation; favourable visibility does not establish required navigation '
                                 'equipment throughout the route.\n'
                                 '\n'
                                 '**Example:** the weather is favourable, but you have not checked that a '
                                 'required navigation aid is working. Rereading the visibility changes nothing: '
                                 'check the NOTAMs (notices to airmen) and change route if that aid is out of '
                                 'service.',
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
                              'impose en plus de voler au moins à 3 000 ft AMSL (au-dessus du niveau moyen de la '
                              'mer) et à 1 000 ft au-dessus de la surface : on retient le plus haut de tous ces '
                              'minima.\n'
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
                              'obstacle à moins de 8 km, gardez-le dans le calcul. Avec une erreur possible de '
                              '0,5 km, par exemple, on garde tout ce qui est à moins de 8,5 km de la position '
                              'affichée.',
                   'content_en': 'Except as necessary for take-off or landing or specifically authorised by the '
                                 'authority, SERA.5015(b) requires the minimum established by the State '
                                 'overflown. Where no such minimum exists, the rule specifies 2,000 ft above the '
                                 'highest obstacle within 8 km of estimated position over high terrain or in '
                                 'mountainous areas, and 1,000 ft elsewhere. Consider navigation accuracy. This '
                                 'calculation is neither an approach minimum nor an automatically cleared flight '
                                 'level. In France, outside controlled airspace, FRA.5025(a) additionally '
                                 'requires at least 3,000 ft AMSL (above mean sea level) and 1,000 ft above the '
                                 'surface: the highest of all these minima applies.\n'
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
                                 'within 8 km, keep it in the calculation. With a possible error of 0.5 km, for '
                                 'example, keep everything within 8.5 km of the displayed position.',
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
                              'obtenez la clairance avant ce segment. Si le contrôle vous assigne un niveau '
                              'inférieur au minimum, dites que cette clairance ne convient pas et demandez-en '
                              'une autre (SERA.8015 b) 4)). Un calcul fait en un point ne vaut ni pour toute la '
                              'route ni pour une approche.',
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
                                 'In the questions, the appendix shows every obstacle and the position is '
                                 'assumed exact. In flight, a chart guarantees neither.\n'
                                 '\n'
                                 'This minimum altitude gives neither the cruising level, nor the pressure '
                                 'setting, nor a clearance. If the planned level is too low, change level or '
                                 'route and obtain the clearance before that segment. If ATC assigns a level '
                                 'below the minimum, say that this clearance is not satisfactory and request '
                                 'another one (SERA.8015(b)(4)). A calculation made at one point holds neither '
                                 'for the whole route nor for an approach.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 010',
                   'tags': ['IR']},
                  {'concept_id': 'IR_010_001_C04',
                   'title': 'Changer de régime explicitement',
                   'title_en': 'Change rules explicitly',
                   'content': 'L’entrée en espace contrôlé en IFR exige la clairance appropriée avant l’entrée, '
                              'même si le début du vol se fait hors espace contrôlé (SERA.8015 b) 2)). Le dépôt '
                              'd’un plan de vol ne vaut pas clairance. L’annulation IFR est initiée par le '
                              'commandant de bord, notifiée à l’organisme ATS (services de la circulation '
                              'aérienne) avec les modifications du plan de vol. Un bref passage en VMC ne suffit '
                              'pas : le pilote doit prévoir et vouloir poursuivre pendant une période '
                              'raisonnable en VMC ininterrompues. Une annulation IFR ne dispense pas des règles '
                              'VFR ni des autorisations propres à l’espace.\n'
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
                              'Annuler l’IFR n’autorise pas à entrer partout et ne clôture pas le plan de vol.',
                   'content_en': 'Entering controlled airspace under IFR requires the appropriate clearance '
                                 'before entry, even if the first part of the flight is outside controlled '
                                 'airspace (SERA.8015(b)(2)). Filing a flight plan is not a clearance. IFR '
                                 'cancellation is initiated by the pilot-in-command and notified to ATS (air '
                                 'traffic services) with flight-plan changes. A brief period in VMC is '
                                 'insufficient: the pilot must anticipate and intend continued uninterrupted VMC '
                                 'for a reasonable period. IFR cancellation does not remove VFR requirements or '
                                 'airspace-specific clearances.\n'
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
                                 'flight plan.',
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
                    'options': ['VFR, avec la clairance IFR toujours valable',
                                'IFR, avec les minima VMC de l’espace à respecter',
                                'VFR, à partir du moment où les VMC sont atteintes',
                                'IFR, avec les mêmes règles et la même clairance'],
                    'options_en': ['VFR, with the IFR clearance still valid',
                                   'IFR, with the VMC minima of the airspace to be met',
                                   'VFR, from the moment VMC are reached',
                                   'IFR, with the same rules and the same clearance'],
                    'correct_answer': 'IFR, avec les mêmes règles et la même clairance',
                    'explanation': 'IFR désigne les règles suivies, VMC les conditions rencontrées. Sortir de la '
                                   'couche ne change pas les règles : tant que le commandant de bord n’a pas '
                                   'annulé l’IFR, le vol reste IFR et sa clairance continue de s’appliquer. Les '
                                   'deux réponses VFR déduisent le changement de régime de la seule météo. Les '
                                   'minima VMC s’imposent aux vols VFR : un vol IFR n’a pas à les respecter, '
                                   'même par beau temps.',
                    'explanation_en': 'IFR refers to the rules being followed, VMC to the conditions '
                                      'encountered. Leaving cloud does not change the rules: until the '
                                      'pilot-in-command cancels IFR, the flight remains IFR and its clearance '
                                      'still applies. Both VFR options infer the change from weather alone. VMC '
                                      'minima apply to VFR flights: an IFR flight does not have to meet them, '
                                      'even in good weather.',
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
                    'question': 'Avant le vol, SERA.2010 b) impose l’étude des bulletins et prévisions météo, '
                                'des besoins en carburant et d’un plan de diversion. À quels vols cette exigence '
                                's’applique-t-elle ?',
                    'question_en': 'Before flight, SERA.2010(b) requires a study of weather reports and '
                                   'forecasts, fuel requirements and an alternative course of action. To which '
                                   'flights does this requirement apply?',
                    'options': ['À tous les vols, IFR ou VFR, même s’ils restent aux abords d’un aérodrome',
                                'À tous les vols IFR, et aux vols VFR qui quittent les abords d’un aérodrome',
                                'Aux vols IFR ou VFR qui quittent les abords d’un aérodrome, pas aux autres',
                                'À tous les vols IFR, et aux vols VFR effectués de nuit ou au-dessus d’une '
                                'couche'],
                    'options_en': ['To all flights, IFR or VFR, even if they stay in the vicinity of an '
                                   'aerodrome',
                                   'To all IFR flights, and to VFR flights away from the vicinity of an '
                                   'aerodrome',
                                   'To IFR or VFR flights away from the vicinity of an aerodrome, not to others',
                                   'To all IFR flights, and to VFR flights made at night or above a cloud layer'],
                    'correct_answer': 'À tous les vols IFR, et aux vols VFR qui quittent les abords d’un '
                                      'aérodrome',
                    'explanation': 'SERA.2010 b) vise les vols au-delà des abords d’un aérodrome et tous les '
                                   'vols IFR. Un vol IFR local est donc concerné, si court soit-il : exiger '
                                   'qu’il s’éloigne est l’oubli classique. Un vol VFR qui reste aux abords de '
                                   'l’aérodrome n’est pas visé par cette phrase, même si son pilote doit prendre '
                                   'connaissance des renseignements utiles au vol. La nuit et le vol au-dessus '
                                   'd’une couche ne sont pas les critères du texte.',
                    'explanation_en': 'SERA.2010(b) covers flights away from the vicinity of an aerodrome and '
                                      'all IFR flights. A local IFR flight is therefore covered, however short: '
                                      'requiring it to leave the area is the classic slip. A VFR flight staying '
                                      'in the vicinity of the aerodrome is not covered by this sentence, '
                                      'although its pilot must still become familiar with the information '
                                      'relevant to the flight. Night and flight above a layer are not the '
                                      'criteria in the text.',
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
                                'clairance. Selon SERA.5015 a), que vous faut-il pour partir en IFR ?',
                    'question_en': 'Before departure, navigation equipment required on your IFR route fails, and '
                                   'nothing on board is approved to replace it. You already have the clearance. '
                                   'Under SERA.5015(a), what do you need in order to depart under IFR?',
                    'options': ['Une autre route, que l’équipement restant permet de suivre',
                                'Une clairance confirmée, où la panne est signalée au contrôle',
                                'Une prévision de VMC sur les segments touchés par la panne',
                                'Un minimum relevé de 1 000 ft sur les segments touchés'],
                    'options_en': ['Another route, which the remaining equipment can follow',
                                   'A confirmed clearance, with the failure reported to ATC',
                                   'A forecast of VMC on the segments affected by the failure',
                                   'A minimum raised by 1,000 ft on the segments affected'],
                    'correct_answer': 'Une autre route, que l’équipement restant permet de suivre',
                    'explanation': 'SERA.5015 a) : en IFR, l’avion doit avoir l’équipement de navigation adapté '
                                   'à la route suivie. Sans lui, il faut une autre route, puis la clairance '
                                   'correspondante. Signaler la panne n’adapte pas l’avion à la route ; des VMC '
                                   'prévues ne dispensent pas un vol IFR de cette exigence ; voler plus haut '
                                   'protège du relief, mais ne remplace pas le moyen de suivre la route.',
                    'explanation_en': 'SERA.5015(a): under IFR, the aircraft must carry navigation equipment '
                                      'appropriate to the route to be flown. Without it, another route is '
                                      'needed, then the corresponding clearance. Reporting the failure does not '
                                      'make the aircraft suitable for the route; forecast VMC do not release an '
                                      'IFR flight from this requirement; flying higher protects from terrain but '
                                      'does not replace the means of following the route.',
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
                    'question': 'Vous êtes en croisière IFR, sans autorisation particulière, hors région '
                                'montagneuse. L’État a établi pour ce secteur un minimum de 4 900 ft AMSL. '
                                'L’obstacle le plus élevé à moins de 8 km culmine à 2 100 ft AMSL. Quelle est '
                                'l’altitude minimale à respecter ?',
                    'question_en': 'You are cruising IFR with no special permission, outside mountainous areas. '
                                   'The State has established a minimum of 4,900 ft AMSL for this sector. The '
                                   'highest obstacle within 8 km reaches 2,100 ft AMSL. What minimum altitude '
                                   'must you respect?',
                    'options': ['4 100 ft AMSL', '5 900 ft AMSL', '4 900 ft AMSL', '3 100 ft AMSL'],
                    'options_en': ['4,100 ft AMSL', '5,900 ft AMSL', '4,900 ft AMSL', '3,100 ft AMSL'],
                    'correct_answer': '4 900 ft AMSL',
                    'explanation': 'Le calcul « obstacle + marge » ne sert que si l’État n’a établi aucun '
                                   'minimum. Ici il en existe un : 4 900 ft AMSL. 3 100 = 2 100 + 1 000 et 4 100 '
                                   '= 2 100 + 2 000 (marge de montagne) le remplacent par un calcul local. 5 900 '
                                   '= 4 900 + 1 000 ajoute une marge déjà comprise dans le minimum établi. Le '
                                   'niveau utilisable et la clairance restent à vérifier.',
                    'explanation_en': 'The “obstacle plus margin” calculation is used only where the State has '
                                      'established no minimum. Here there is one: 4,900 ft AMSL. 3,100 = 2,100 + '
                                      '1,000 and 4,100 = 2,100 + 2,000 (mountain margin) replace it with a local '
                                      'calculation. 5,900 = 4,900 + 1,000 adds a margin already included in the '
                                      'established minimum. The usable level and the clearance still have to be '
                                      'checked.',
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
                    'options': ['1 000 ft / 8 km', '1 000 ft / 8 NM', '2 000 ft / 8 km', '2 000 ft / 8 NM'],
                    'options_en': ['1,000 ft / 8 km', '1,000 ft / 8 NM', '2,000 ft / 8 km', '2,000 ft / 8 NM'],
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
                                'dont la base est à 6 710 ft AMSL. Quelle altitude minimale impose SERA.5015(b) '
                                '?',
                    'question_en': 'You are cruising IFR in a mountainous area where the State has established '
                                   'no minimum. Within the prescribed radius, the highest obstacle is a 640 ft '
                                   'mast whose base is at 6,710 ft AMSL. What minimum altitude does SERA.5015(b) '
                                   'require?',
                    'options': ['8 350 ft AMSL', '8 710 ft AMSL', '7 710 ft AMSL', '9 350 ft AMSL'],
                    'options_en': ['8,350 ft AMSL', '8,710 ft AMSL', '7,710 ft AMSL', '9,350 ft AMSL'],
                    'correct_answer': '9 350 ft AMSL',
                    'explanation': 'Sommet : 6 710 + 640 = 7 350 ft AMSL ; minimum : 7 350 + 2 000 = 9 350 ft '
                                   'AMSL. 8 350 utilise la marge non montagneuse ; 8 710 = 6 710 + 2 000 omet le '
                                   'mât ; 7 710 = 6 710 + 1 000 cumule les deux erreurs. Vérification : 9 350 − '
                                   '7 350 = 2 000 ft de marge. Le résultat ne constitue pas une clairance de '
                                   'croisière.',
                    'explanation_en': 'Top elevation: 6,710 + 640 = 7,350 ft AMSL; minimum: 7,350 + 2,000 = '
                                      '9,350 ft AMSL. 8,350 uses the non-mountainous margin; 8,710 = 6,710 + '
                                      '2,000 omits the mast; 7,710 = 6,710 + 1,000 combines both errors. Check: '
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
                    'question': 'Vous cherchez l’obstacle le plus élevé selon SERA.5015 b). Votre position '
                                'affichée peut être fausse de 0,7 km. Jusqu’à quelle distance de cette position '
                                'affichée faut-il prendre les obstacles en compte ?',
                    'question_en': 'You are looking for the highest obstacle under SERA.5015(b). Your displayed '
                                   'position may be wrong by 0.7 km. Up to what distance from this displayed '
                                   'position must obstacles be taken into account?',
                    'options': ['7,3 km', '8,7 km', '8,0 km', '15,5 km'],
                    'options_en': ['7.3 km', '8.7 km', '8.0 km', '15.5 km'],
                    'correct_answer': '8,7 km',
                    'explanation': 'Le rayon prescrit est de 8 km, et l’estimation doit tenir compte de la '
                                   'précision de navigation. Un obstacle affiché à 8,7 km peut être en réalité à '
                                   '8,7 − 0,7 = 8,0 km : on garde donc tout ce qui est à moins de 8 + 0,7 = 8,7 '
                                   'km. 7,3 km retire l’erreur au lieu de l’ajouter ; 8,0 km suppose une '
                                   'position exacte ; 15,5 km part de 8 NM (14,8 km) au lieu de 8 km.',
                    'explanation_en': 'The prescribed radius is 8 km, and the estimate must take navigation '
                                      'accuracy into account. An obstacle displayed at 8.7 km may really be 8.7 '
                                      '− 0.7 = 8.0 km away: so keep everything within 8 + 0.7 = 8.7 km. 7.3 km '
                                      'subtracts the error instead of adding it; 8.0 km assumes an exact '
                                      'position; 15.5 km starts from 8 NM (14.8 km) instead of 8 km.',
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
                                   'the State has established no minimum. The appendix shows every nearby '
                                   'obstacle and your position is exact. What minimum altitude does SERA.5015(b) '
                                   'require at this point?',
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
                    'question': 'Vous êtes en croisière IFR au point E (annexe). Pour ce secteur, l’État a '
                                'établi un minimum de 6 300 ft AMSL, plus haut que le calcul fait à partir des '
                                'obstacles. Sans autorisation spécifique de l’autorité, dans quel cas SERA.5015 '
                                'b) permet-il de voler plus bas que 6 300 ft ?',
                    'question_en': 'You are cruising IFR at point E (appendix). For this sector, the State has '
                                   'established a minimum of 6,300 ft AMSL, higher than the calculation made '
                                   'from the obstacles. Without specific authorisation from the authority, in '
                                   'which case does SERA.5015(b) allow flight below 6,300 ft?',
                    'options': ['Quand les obstacles sont en vue et franchis avec 1 000 ft de marge',
                                'Quand un niveau inférieur figure sur le plan de vol accepté',
                                'Quand le calcul à partir des obstacles donne une valeur plus basse',
                                'Quand le décollage ou l’atterrissage rend cette descente nécessaire'],
                    'options_en': ['When the obstacles are in sight and cleared by 1,000 ft',
                                   'When a lower level appears in the accepted flight plan',
                                   'When the calculation from the obstacles gives a lower value',
                                   'When take-off or landing makes this lower level necessary'],
                    'correct_answer': 'Quand le décollage ou l’atterrissage rend cette descente nécessaire',
                    'explanation': 'SERA.5015 b) ne prévoit que deux exceptions au minimum établi par l’État : '
                                   'les besoins du décollage ou de l’atterrissage, et une autorisation '
                                   'spécifique de l’autorité. Au point E, le calcul donnerait 3 150 + 1 000 = 4 '
                                   '150 ft, mais il ne sert qu’en l’absence de minimum établi. Voir les '
                                   'obstacles ne change pas la règle d’un vol IFR, et un plan de vol accepté '
                                   'n’autorise pas à passer sous le minimum.',
                    'explanation_en': 'SERA.5015(b) provides only two exceptions to the State-established '
                                      'minimum: what is necessary for take-off or landing, and specific '
                                      'authorisation by the authority. At point E, the calculation would give '
                                      '3,150 + 1,000 = 4,150 ft, but it is used only where no minimum is '
                                      'established. Seeing the obstacles does not change the rule for an IFR '
                                      'flight, and an accepted flight plan does not authorise flight below the '
                                      'minimum.',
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
                    'question': 'Vous volez en IFR en espace contrôlé. Le minimum applicable au segment suivant '
                                'est 6 100 ft AMSL. Vous avez demandé 6 500 ft ; le contrôle répond : « '
                                'Maintenez 6 000 ft ». Que faites-vous avant ce segment ?',
                    'question_en': 'You are flying IFR in controlled airspace. The minimum applicable to the '
                                   'next segment is 6,100 ft AMSL. You have requested 6,500 ft; ATC replies: '
                                   '“Maintain 6,000 ft”. What do you do before this segment?',
                    'options': ['Refuser 6 000 ft, car ce niveau autorisé est sous le minimum',
                                'Maintenir 6 000 ft, car la clairance remplace le minimum',
                                'Monter à 6 500 ft, car ce niveau figure dans votre demande',
                                'Monter à 6 100 ft, car le minimum l’emporte sur la clairance'],
                    'options_en': ['Decline 6,000 ft, because this cleared level is below the minimum',
                                   'Maintain 6,000 ft, because the clearance replaces the minimum',
                                   'Climb to 6,500 ft, because this level is in your request',
                                   'Climb to 6,100 ft, because the minimum overrides the clearance'],
                    'correct_answer': 'Refuser 6 000 ft, car ce niveau autorisé est sous le minimum',
                    'explanation': 'Il faut un niveau à la fois autorisé et au moins égal au minimum. 6 000 ft '
                                   'est autorisé, mais trop bas : dites que cette clairance ne convient pas et '
                                   'demandez-en une autre, ou une autre route (SERA.8015 b) 4)). Une clairance '
                                   'n’abaisse pas le minimum. Monter à 6 500 ft prend une demande pour une '
                                   'clairance ; monter à 6 100 ft de vous-même respecte le relief, mais quitte '
                                   'le niveau sur lequel compte le contrôle.',
                    'explanation_en': 'You need a level that is both cleared and at least equal to the minimum. '
                                      '6,000 ft is cleared but too low: say that this clearance is not '
                                      'satisfactory and request another one, or another route (SERA.8015(b)(4)). '
                                      'A clearance does not lower the minimum. Climbing to 6,500 ft takes a '
                                      'request for a clearance; climbing to 6,100 ft on your own respects '
                                      'terrain but leaves the level ATC is relying on.',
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
                                'préparée, mais la clairance d’approche n’est pas encore reçue. Sans autre '
                                'message, quelle altitude tenez-vous avant R, puis après R ?',
                    'question_en': 'You are flying IFR between T and R in controlled airspace (appendix). The '
                                   'approach has been briefed, but the approach clearance has not yet been '
                                   'received. With no other message, which altitude do you fly before R, then '
                                   'after R?',
                    'options': ['5 700 ft avant R, puis 3 100 ft après R',
                                '5 700 ft avant R, puis 5 700 ft après R',
                                '6 000 ft avant R, puis 6 000 ft après R',
                                '6 000 ft avant R, puis 3 100 ft après R'],
                    'options_en': ['5,700 ft before R, then 3,100 ft after R',
                                   '5,700 ft before R, then 5,700 ft after R',
                                   '6,000 ft before R, then 6,000 ft after R',
                                   '6,000 ft before R, then 3,100 ft after R'],
                    'correct_answer': '6 000 ft avant R, puis 6 000 ft après R',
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
                    'question': 'Vous partez en IFR d’un aérodrome situé hors espace contrôlé. Votre plan de vol '
                                'accepté prévoit une entrée en espace contrôlé vingt minutes après le décollage. '
                                'Quand devez-vous, au plus tard, avoir obtenu la clairance du contrôle ?',
                    'question_en': 'You depart IFR from an aerodrome outside controlled airspace. Your accepted '
                                   'flight plan includes entry into controlled airspace twenty minutes after '
                                   'take-off. When, at the latest, must you have obtained the ATC clearance?',
                    'options': ['Avant le décollage, pour l’ensemble du vol',
                                'Avant l’entrée dans l’espace contrôlé',
                                'Au dépôt du plan de vol, qui en tient lieu',
                                'Au premier contact radio après l’entrée'],
                    'options_en': ['Before take-off, for the entire flight',
                                   'Before entering controlled airspace',
                                   'On filing the flight plan, which replaces it',
                                   'On first radio contact after entry'],
                    'correct_answer': 'Avant l’entrée dans l’espace contrôlé',
                    'explanation': 'SERA.8015 b) 2) : si le début du vol n’est pas contrôlé, la clairance '
                                   's’obtient avant de pénétrer dans la zone où le vol contrôlé commence. Elle '
                                   'n’est donc pas exigée avant le décollage. Déposer le plan de vol, c’est '
                                   'demander la clairance, pas la recevoir. Appeler après l’entrée, c’est être '
                                   'déjà entré sans autorisation.',
                    'explanation_en': 'SERA.8015(b)(2): if the first part of the flight is uncontrolled, the '
                                      'clearance must be obtained before entering the area where controlled '
                                      'flight begins. It is therefore not required before take-off. Filing the '
                                      'flight plan requests the clearance; it does not grant it. Calling after '
                                      'entry means you have already entered without permission.',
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
                                'durablement. Quelle expression votre message doit-il contenir pour que le '
                                'changement soit accepté ?',
                    'question_en': 'On an IFR flight, you decide to continue under VFR, and conditions will '
                                   'allow it for some time. Which expression must your message contain for the '
                                   'change to be accepted?',
                    'options': ['« Annulons IFR »',
                                '« Poursuivons en VFR »',
                                '« Passons en VMC »',
                                '« Clôturons le plan IFR »'],
                    'options_en': ['“Cancelling my IFR flight”',
                                   '“Continuing my flight under VFR”',
                                   '“Changing to VMC from now”',
                                   '“Closing my IFR flight plan”'],
                    'correct_answer': '« Annulons IFR »',
                    'explanation': 'SERA.5015 c) 3) : le changement n’est accepté que si le message du '
                                   'commandant de bord contient l’expression « ANNULONS IFR » (en anglais « '
                                   'CANCELLING MY IFR FLIGHT »), avec les modifications éventuelles du plan de '
                                   'vol. Annoncer une poursuite en VFR décrit une intention sans employer '
                                   'l’expression exigée. Parler de VMC confond la météo et les règles suivies. '
                                   'Clôturer le plan de vol est une autre formalité. Le contrôle répond « VOL '
                                   'IFR ANNULÉ À (heure) ».',
                    'explanation_en': 'SERA.5015(c)(3): the change is accepted only if the message from the '
                                      'pilot-in-command contains the expression “CANCELLING MY IFR FLIGHT” (in '
                                      'French “ANNULONS IFR”), with any changes to the flight plan. Announcing a '
                                      'continuation under VFR states an intention without the required '
                                      'expression. Mentioning VMC confuses weather with the rules followed. '
                                      'Closing the flight plan is a separate formality. ATC replies “IFR FLIGHT '
                                      'CANCELLED AT (time)”.',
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
                                'rentrer dans la couche dans quelques minutes. Selon SERA.5015 c), que vous '
                                'manque-t-il pour annuler l’IFR ?',
                    'question_en': 'On an IFR flight, you cross a clear patch: you are in VMC, but you expect to '
                                   're-enter cloud in a few minutes. Under SERA.5015(c), what is missing for you '
                                   'to cancel IFR?',
                    'options': ['Dix minutes de vol déjà effectuées en VMC',
                                'La prévision de rester durablement en VMC',
                                'Une invitation du contrôle à passer en VFR',
                                'Une sortie préalable de l’espace contrôlé'],
                    'options_en': ['Ten minutes of flight already completed in VMC',
                                   'The expectation of remaining in VMC for some time',
                                   'An invitation from ATC to change to VFR',
                                   'A prior exit from controlled airspace'],
                    'correct_answer': 'La prévision de rester durablement en VMC',
                    'explanation': 'SERA.5015 c) 2) : on n’annule que si l’on prévoit, et si l’on a l’intention, '
                                   'de poursuivre pendant un temps raisonnable en VMC ininterrompues. Ici la '
                                   'couche revient dans quelques minutes. La règle regarde l’avenir et ne fixe '
                                   'aucune durée en minutes. Le contrôle ne doit jamais inviter un pilote à '
                                   'annuler, et l’annulation reste possible dans un espace contrôlé ouvert au '
                                   'VFR.',
                    'explanation_en': 'SERA.5015(c)(2): cancel only if you expect, and intend, to continue for a '
                                      'reasonable period in uninterrupted VMC. Here cloud returns in a few '
                                      'minutes. The rule looks ahead and sets no number of minutes. ATC must '
                                      'never invite a pilot to cancel, and cancellation is still possible in '
                                      'controlled airspace open to VFR.',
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
                                'le VFR doit avoir une clairance. À quelle condition pouvez-vous y entrer ?',
                    'question_en': 'You have cancelled IFR and are continuing under VFR. Your route crosses '
                                   'airspace where VFR flights need a clearance. On what condition may you enter '
                                   'it?',
                    'options': ['Avoir reçu une clairance IFR avant l’annulation',
                                'Rester en contact radio avec le même contrôleur',
                                'Avoir transmis au contrôle le plan de vol modifié',
                                'Avoir reçu du contrôle une clairance VFR'],
                    'options_en': ['Having received an IFR clearance before cancelling',
                                   'Staying in radio contact with the same controller',
                                   'Having sent the amended flight plan to ATC',
                                   'Having received a VFR clearance from ATC'],
                    'correct_answer': 'Avoir reçu du contrôle une clairance VFR',
                    'explanation': 'L’annulation change les règles suivies, pas les conditions d’accès à '
                                   'l’espace : il faut une clairance VFR avant d’entrer, sinon contourner. La '
                                   'clairance IFR a pris fin avec le régime IFR. Le contact maintenu avec le '
                                   'contrôleur et le plan de vol modifié informent le contrôle, mais '
                                   'n’autorisent rien. Vérifiez aussi les minima VMC de cet espace.',
                    'explanation_en': 'Cancelling changes the rules followed, not the conditions for entering '
                                      'the airspace: a VFR clearance is needed before entering, otherwise avoid '
                                      'it. The IFR clearance ended with the IFR flight. Continued contact with '
                                      'the controller and the amended flight plan inform ATC but authorise '
                                      'nothing. Also check the VMC minima for this airspace.',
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
