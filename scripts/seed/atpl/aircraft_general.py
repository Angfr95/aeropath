"""Bilingual teaching content; independent cases and explained mechanisms."""
import json
from shared.authoring import save
from shared.content import ROOT


def build():
    data = {'metadata': {'module_id': 'ATPL_021_001',
                  'program': 'ATPL',
                  'subject': 'aircraft_general',
                  'chapter_title': 'Turbines : cycle et surveillance',
                  'chapter_title_en': 'Turbines: cycle and monitoring',
                  'reference_checked_on': '2026-10-01',
                  'learning_objective': 'L’élève peut suivre les transferts d’énergie dans une turbine, vérifier '
                                        'un bilan de puissance et interpréter une séquence anormale sans '
                                        'confondre indice, mécanisme et cause certaine.',
                  'learning_objective_en': 'The learner can trace energy transfers through a turbine engine, '
                                           'check a power balance and interpret an abnormal sequence without '
                                           'confusing evidence, mechanism and proven cause.',
                  'estimated_duration_minutes': 35,
                  'difficulty': 'advanced',
                  'prerequisites': ['Pression et température ; débit massique ; différence entre énergie et '
                                    'puissance ; lecture chronologique.'],
                  'exam_subject': '021',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021',
                  'official_subject_format': {'questions': 80,
                                              'minutes': 120,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'FAA PHAK — turbines et systèmes',
                               'url': 'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'},
                              {'title': 'NASA Glenn — thermodynamique du compresseur',
                               'url': 'https://www.grc.nasa.gov/www/k-12/airplane/compth.html'},
                              {'title': 'NASA Glenn — cycle de Brayton',
                               'url': 'https://www.grc.nasa.gov/www/k-12/airplane/brayton.html'},
                              {'title': 'FAA AC 33.65-1 — définitions physiques stall/surge',
                               'url': 'https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC33.65-1.pdf'},
                              {'title': 'FAA — reconnaissance des anomalies de turbofan',
                               'url': 'https://www.faa.gov/sites/faa.gov/files/aircraft/air_cert/design_approvals/engine_prop/engine_malf_report.pdf'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'ATPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['ATPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/atpl-021-001.svg',
                                   'alt': 'Turbines : cycle et surveillance'}},
     'concepts': [{'concept_id': 'ATPL_021_001_C01',
                   'title': 'Suivre le flux gazeux',
                   'title_en': 'Follow the gas path',
                   'content': 'Dans le cœur d’une turbine, l’air passe par compression, combustion, détente dans '
                              'la turbine puis échappement. Le compresseur élève la pression et demande de la '
                              'puissance mécanique ; la turbine extrait de l’énergie des gaz pour entraîner le '
                              'compresseur et, selon le moteur, une soufflante ou une hélice. Le modèle idéal de '
                              'Brayton comporte un apport de chaleur à pression constante ; un moteur réel '
                              'présente des pertes, notamment dans la chambre de combustion.\n'
                              '\n'
                              '### Relier pression, chaleur et travail\n'
                              'Le flux de gaz et le transfert mécanique suivent deux chemins : les gaz '
                              'traversent les organes ; l’arbre transmet du travail de la turbine au '
                              'compresseur. Dans un modèle adiabatique, le compresseur reçoit du travail et '
                              'augmente la température totale Tt ; la turbine fournit du travail et diminue Tt. '
                              'La combustion ajoute de l’énergie thermique ; elle n’entraîne pas directement un '
                              'arbre. La tuyère transforme une partie de l’énergie du gaz en vitesse, sans '
                              'fournir le travail mécanique du compresseur. Pt et Tt désignent ici les grandeurs '
                              'totales ; une baisse de pression statique liée à une accélération ne doit pas '
                              'être confondue avec une perte de pression totale.\n'
                              '\n'
                              '**Exemple guidé fictif :** un compresseur adiabatique reçoit un débit de 12 kg/s '
                              'à Tt = 320 K et le délivre à 530 K. Avec cp constant fourni de 1 kJ/(kg·K), '
                              'travail spécifique reçu = cp × (530 − 320) = 210 kJ/kg ; puissance reçue = 12 × '
                              '210 = 2 520 kW. Contrôle d’unité : kg/s × kJ/kg = kJ/s = kW. Cette énergie vient '
                              'de l’arbre, pas d’une combustion dans le compresseur. Dans un modèle de turbine '
                              'adiabatique, cp × (Tt entrée − Tt sortie) représente au contraire le travail '
                              'spécifique extrait. Les cp, débits de gaz, prélèvements et pertes réels doivent '
                              'être pris en compte si le dossier les impose.\n'
                              '\n'
                              '**Bilan d’arbre :** puissance turbine − puissance compresseur − accessoires − '
                              'pertes = variation d’énergie de rotation par seconde. Un solde positif accélère '
                              'le rotor si aucune autre charge n’est présente ; à régime stabilisé, le solde est '
                              'nul. Exemple séparé : 9 MW fournis, 7 MW absorbés par le compresseur et 0,5 MW '
                              'par les accessoires laissent 1,5 MW avant les autres charges. Ce solde n’est pas '
                              'directement une poussée. Une température ou une pression isolée ne permet pas de '
                              'calculer le rendement global.',
                   'content_en': 'In a turbine core, air undergoes compression, combustion, expansion through '
                                 'the turbine and exhaust. The compressor raises pressure and requires shaft '
                                 'power; the turbine extracts gas energy to drive the compressor and, depending '
                                 'on engine type, a fan or propeller. The ideal Brayton model adds heat at '
                                 'constant pressure; real engines have losses, including in the combustor.\n'
                                 '\n'
                                 '### Connect pressure, heat and work\n'
                                 'Gas flow and mechanical power follow different paths: gas passes through '
                                 'components; the shaft transfers work from turbine to compressor. In an '
                                 'adiabatic model, the compressor receives work and raises total temperature Tt; '
                                 'the turbine delivers work and lowers Tt. Combustion adds thermal energy; it '
                                 'does not directly drive a shaft. The nozzle converts part of the gas energy '
                                 'into velocity without supplying compressor shaft work. Pt and Tt denote total '
                                 'quantities here; falling static pressure during acceleration must not be '
                                 'confused with total-pressure loss.\n'
                                 '\n'
                                 '**Fictional guided example:** an adiabatic compressor receives 12 kg/s at Tt = '
                                 '320 K and delivers it at 530 K. With supplied constant cp = 1 kJ/(kg·K), '
                                 'specific work input = cp × (530 − 320) = 210 kJ/kg; power input = 12 × 210 = '
                                 '2,520 kW. Unit check: kg/s × kJ/kg = kJ/s = kW. This energy comes from the '
                                 'shaft, not combustion inside the compressor. For an adiabatic turbine model, '
                                 'cp × (inlet Tt − outlet Tt) instead represents specific work extracted. Actual '
                                 'cp, gas flows, bleeds and losses must be included when specified.\n'
                                 '\n'
                                 '**Shaft balance:** turbine power − compressor power − accessories − losses = '
                                 'rate of change of rotational energy. A positive balance accelerates the rotor '
                                 'if no other load is present; at steady speed the balance is zero. Separate '
                                 'example: 9 MW supplied, 7 MW absorbed by the compressor and 0.5 MW by '
                                 'accessories leave 1.5 MW before other loads. This balance is not directly '
                                 'thrust. One temperature or pressure cannot establish overall efficiency.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_001_C02',
                   'title': 'Identifier les architectures',
                   'title_en': 'Identify architectures',
                   'content': 'Un turboréacteur utilise principalement le jet pour la poussée. Un turbofan fait '
                              'passer une partie du débit autour du cœur ; le taux de dilution est débit '
                              'secondaire / débit du cœur. Exemple : 800 kg/s autour du cœur pour 100 kg/s dans '
                              'le cœur donnent 8. Un turbopropulseur fournit l’essentiel de sa propulsion par '
                              'l’hélice. Les arbres basse et haute pression peuvent tourner à des vitesses '
                              'différentes ; N1 et N2 désignent des ensembles propres à l’architecture du '
                              'moteur.\n'
                              '\n'
                              '### Ne pas confondre débit, puissance et régime\n'
                              'Débit total = débit du cœur + débit secondaire ; la fraction secondaire est débit '
                              'secondaire / débit total, distincte du taux de dilution. Un grand débit '
                              'secondaire ne donne pas à lui seul sa fraction de poussée : les variations de '
                              'vitesse et les termes de pression comptent aussi. Sur un turbopropulseur à '
                              'turbine libre, le générateur de gaz alimente une turbine de puissance '
                              'mécaniquement indépendante de son arbre ; celle-ci entraîne l’hélice par la '
                              'transmission. Un couplage gazeux n’impose pas l’égalité des régimes.\n'
                              '\n'
                              'Un affichage en pourcentage doit être rapporté à sa propre référence : N = '
                              'pourcentage × régime de référence / 100. Deux valeurs N1/N2 égales en pourcentage '
                              'ne prouvent pas une égalité en tours par minute. La référence et l’organe associé '
                              'dépendent du moteur.',
                   'content_en': 'A turbojet mainly uses its jet for thrust. A turbofan passes part of the '
                                 'airflow around the core; bypass ratio is bypass flow / core flow. Example: 800 '
                                 'kg/s around the core and 100 kg/s through it give 8. A turboprop obtains most '
                                 'propulsion from its propeller. Low- and high-pressure spools may rotate at '
                                 'different speeds; N1 and N2 refer to assemblies specific to engine '
                                 'architecture.\n'
                                 '\n'
                                 '### Separate flow, power and rotational speed\n'
                                 'Total flow = core flow + bypass flow; bypass fraction is bypass flow / total '
                                 'flow, distinct from bypass ratio. A large bypass flow does not alone establish '
                                 'its share of thrust: velocity changes and pressure terms also matter. In a '
                                 'free-turbine turboprop, the gas generator supplies a power turbine '
                                 'mechanically independent of its shaft; the power turbine drives the propeller '
                                 'through the transmission. Gas coupling does not impose equal rotational '
                                 'speeds.\n'
                                 '\n'
                                 'A percentage display uses its own reference: N = percentage × reference speed '
                                 '/ 100. Equal N1/N2 percentages do not prove equal revolutions per minute. The '
                                 'reference and associated assembly depend on the engine.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_001_C03',
                   'title': 'Reconnaître un démarrage anormal',
                   'title_en': 'Recognise an abnormal start',
                   'content': 'Surveiller la séquence et les limites du manuel : rotation, allumage, '
                              'température, accélération et pression d’huile. Un hot start correspond à une '
                              'température de démarrage excessive ; un hung start à une accélération '
                              'insuffisante, le régime restant sous le ralenti autonome attendu. Une absence '
                              'd’allumage après admission de carburant peut accumuler du carburant non brûlé. '
                              'Les seuils, délais et actions d’interruption sont propres au moteur ; ce chapitre '
                              'n’en invente pas.\n'
                              '\n'
                              '### Lire une séquence plutôt qu’un instant\n'
                              'Le démarreur amorce la rotation et donc le débit d’air nécessaire. Après '
                              'allumage, l’énergie ajoutée doit permettre à la turbine d’entraîner les charges '
                              'et d’accélérer jusqu’au régime attendu. Une température sous son plafond ne '
                              'prouve pas que l’accélération est suffisante. Inversement, une accélération '
                              'visible n’annule pas un dépassement de température. Noter l’origine des temps, '
                              'l’allumage constaté, les régimes successifs et les critères du dossier. Un hot '
                              'start et un hung start peuvent coexister : ne pas les traiter comme des causes '
                              'mutuellement exclusives.\n'
                              '\n'
                              'Exemple qualitatif : allumage constaté, température sous plafond, régime sous la '
                              'plage de ralenti et inchangé pendant le délai maximal fourni. Le critère '
                              'd’accélération échoue malgré une température admissible ; on suit l’action prévue '
                              'pour cette séquence. Le dossier ne permet pas de choisir entre alimentation du '
                              'démarreur, débit d’air, commande carburant ou autre cause. Les limites chiffrées '
                              'des QCM sont celles de simulateurs fictifs, jamais celles d’un avion réel.',
                   'content_en': 'Monitor the manual’s sequence and limits: rotation, ignition, temperature, '
                                 'acceleration and oil pressure. A hot start involves excessive starting '
                                 'temperature; a hung start involves insufficient acceleration, with speed '
                                 'remaining below expected self-sustaining idle. Failure to light after fuel '
                                 'admission may accumulate unburned fuel. Limits, timings and abort actions are '
                                 'engine-specific; this chapter does not invent them.\n'
                                 '\n'
                                 '### Read a sequence rather than a snapshot\n'
                                 'The starter establishes rotation and the airflow needed. After light-up, added '
                                 'energy must allow the turbine to drive its loads and accelerate to the '
                                 'required speed. Temperature below its ceiling does not prove adequate '
                                 'acceleration. Conversely, visible acceleration does not cancel a temperature '
                                 'exceedance. Record the time origin, observed light-up, successive speeds and '
                                 'dossier criteria. Hot and hung starts can coexist: they are not mutually '
                                 'exclusive causes.\n'
                                 '\n'
                                 'Qualitative example: light-up confirmed, temperature below ceiling, speed '
                                 'below the idle range and unchanged for the supplied maximum interval. The '
                                 'acceleration criterion fails despite acceptable temperature; follow the '
                                 'specified action for that sequence. The dossier cannot distinguish starter '
                                 'supply, airflow, fuel control or another cause. Numerical MCQ limits belong to '
                                 'fictional simulators, never a real aircraft.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_021_001_C04',
                   'title': 'Distinguer les anomalies en fonctionnement',
                   'title_en': 'Distinguish running abnormalities',
                   'content': 'Un décrochage compresseur est une perturbation aérodynamique de l’écoulement sur '
                              'les aubages ; un pompage peut concerner l’ensemble du système de compression, '
                              'avec oscillations et parfois inversion de débit. Bruits, variations de régime ou '
                              'de température et perte de poussée sont des indices possibles, pas un diagnostic '
                              'exclusif. Une extinction de flamme est distincte. Les corps étrangers peuvent '
                              'endommager les aubes. Un FADEC peut assurer des protections, mais ne supprime pas '
                              'les limitations ni la surveillance du pilote.\n'
                              '\n'
                              '### Différencier mécanisme et indice\n'
                              'Le décrochage correspond au décollement de l’écoulement sur des aubages : la '
                              'compression peut se dégrader localement ou dans une zone tournante. Le pompage '
                              'est une instabilité globale du système, avec fortes fluctuations de pression et '
                              'réduction importante ou inversion transitoire du débit. Une inversion n’est donc '
                              'pas nécessaire pour appeler un phénomène décrochage. Certains documents '
                              'opérationnels regroupent stall/surge : ici, la distinction physique s’appuie sur '
                              'les observations spécifiées. Une extinction décrit la perte de combustion ; un '
                              'bruit isolé ne prouve ni extinction ni rupture mécanique.\n'
                              '\n'
                              'Une distorsion d’entrée ou un dommage d’aube peut modifier les incidences et la '
                              'marge de stabilité. Un retour des indications dans leur plage ne démontre pas '
                              'l’absence de dommage. Mettre en cohérence les indices disponibles, identifier le '
                              'moteur concerné et appliquer les procédures propres au type en conservant la '
                              'maîtrise de l’avion ; aucun geste universel de redémarrage ou d’arrêt n’est '
                              'déduit de ce chapitre.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 021 comporte 80 questions en 120 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Compressor stall is aerodynamic flow breakdown over compressor blades; surge '
                                 'may involve the entire compression system, with oscillations and sometimes '
                                 'flow reversal. Noise, speed or temperature fluctuations and thrust loss are '
                                 'possible indications, not an exclusive diagnosis. Flameout is different. '
                                 'Foreign objects can damage blades. FADEC may provide protections but does not '
                                 'remove limitations or pilot monitoring.\n'
                                 '\n'
                                 '### Separate mechanism from evidence\n'
                                 'Stall is flow separation over compressor airfoils: compression can deteriorate '
                                 'locally or in a rotating region. Surge is a whole-system instability with '
                                 'large pressure fluctuations and major flow reduction or transient reversal. '
                                 'Reversal is therefore not necessary to call a phenomenon stall. Some '
                                 'operational documents group stall/surge; this chapter’s physical distinction '
                                 'relies on the specified observations. Flameout means loss of combustion; one '
                                 'noise proves neither flameout nor mechanical failure.\n'
                                 '\n'
                                 'Inlet distortion or blade damage can alter incidence and stability margin. '
                                 'Indications returning within their bands do not establish absence of damage. '
                                 'Cross-check available evidence, identify the affected engine and follow '
                                 'type-specific procedures while controlling the aircraft; this chapter supplies '
                                 'no universal restart or shutdown action.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 021 has 80 questions in 120 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 021',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_021_001_C01',
                    'concept_title': 'Suivre le flux gazeux',
                    'level': 3,
                    'question': 'Dans un cœur moteur stabilisé, quel bilan décrit correctement le rôle du '
                                'compresseur et de la turbine ?',
                    'question_en': 'In a steady engine core, which balance correctly describes compressor and '
                                   'turbine roles?',
                    'options': ['Le compresseur reçoit du travail ; la turbine en fournit',
                                'Le compresseur fournit du travail ; la turbine en reçoit',
                                'Les deux fournissent du travail par détente des gaz',
                                'Les deux reçoivent du travail pour chauffer les gaz'],
                    'options_en': ['The compressor receives work; the turbine delivers work',
                                   'The compressor delivers work; the turbine receives work',
                                   'Both deliver work through gas expansion',
                                   'Both receive work to heat the gas'],
                    'correct_answer': 'Le compresseur reçoit du travail ; la turbine en fournit',
                    'explanation': 'Le compresseur absorbe du travail pour élever la pression totale ; la '
                                   'turbine extrait de l’énergie du gaz. Inverser les rôles inverse le bilan '
                                   'd’arbre. Attribuer une détente aux deux supprime la compression ; attribuer '
                                   'un travail reçu aux deux laisse sans source mécanique le compresseur. Ce '
                                   'bilan ne chiffre pas la poussée.',
                    'explanation_en': 'The compressor absorbs work to raise total pressure; the turbine extracts '
                                      'gas energy. Reversing roles reverses the shaft balance. Expansion in both '
                                      'removes compression; work input to both leaves the compressor without a '
                                      'shaft-power source. This balance does not quantify thrust.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C01',
                    'concept_title': 'Suivre le flux gazeux',
                    'level': 3,
                    'question': 'Dans un modèle adiabatique, une turbine voit sa température totale diminuer et '
                                'fournit une puissance à l’arbre. Quelle explication distingue ce phénomène de '
                                'celui d’une tuyère ?',
                    'question_en': 'In an adiabatic model, a turbine lowers total temperature and supplies shaft '
                                   'power. Which explanation distinguishes this from a nozzle?',
                    'options': ['La turbine ajoute de la chaleur ; la tuyère entraîne l’arbre',
                                'La turbine comprime le gaz ; la tuyère extrait du couple',
                                'La turbine conserve toute l’énergie du gaz comme la tuyère',
                                'La turbine extrait du travail ; la tuyère accélère le gaz'],
                    'options_en': ['The turbine adds heat; the nozzle drives the shaft',
                                   'The turbine compresses gas; the nozzle extracts torque',
                                   'The turbine retains all gas energy like the nozzle',
                                   'The turbine extracts work; the nozzle accelerates gas'],
                    'correct_answer': 'La turbine extrait du travail ; la tuyère accélère le gaz',
                    'explanation': 'Le travail extrait diminue l’enthalpie totale du gaz ; une tuyère '
                                   'adiabatique sans travail d’arbre convertit enthalpie statique en énergie '
                                   'cinétique. Chauffage inverse le transfert ; compression décrit l’autre '
                                   'organe ; conservation de toute l’énergie dans le gaz oublie le travail '
                                   'fourni. Une baisse de température statique seule ne suffirait pas à '
                                   'identifier une turbine.',
                    'explanation_en': 'Extracted work lowers gas total enthalpy; an adiabatic nozzle without '
                                      'shaft work converts static enthalpy into kinetic energy. Heating reverses '
                                      'the transfer; compression describes the other component; retaining all '
                                      'energy in the gas omits delivered work. Falling static temperature alone '
                                      'would not identify a turbine.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C01',
                    'concept_title': 'Suivre le flux gazeux',
                    'level': 3,
                    'question': 'Rotor fictif : turbine 7,8 MW, compresseur 6,4 MW, accessoires 0,3 MW, pertes '
                                '0,2 MW. Aucune autre charge ; inertie positive. Quel solde et quelle tendance '
                                'instantanée ?',
                    'question_en': 'Fictional rotor: turbine 7.8 MW, compressor 6.4 MW, accessories 0.3 MW, '
                                   'losses 0.2 MW. No other load; positive inertia. Which balance and '
                                   'instantaneous trend?',
                    'options': ['−0,9 MW ; décélération',
                                '0 MW ; régime déjà stabilisé',
                                '+0,9 MW ; accélération',
                                '+1,4 MW ; accélération'],
                    'options_en': ['−0.9 MW; deceleration',
                                   '0 MW; already steady speed',
                                   '+0.9 MW; acceleration',
                                   '+1.4 MW; acceleration'],
                    'correct_answer': '+0,9 MW ; accélération',
                    'explanation': '7,8 − 6,4 − 0,3 − 0,2 = +0,9 MW. Le solde augmente l’énergie de rotation, '
                                   'donc le régime. 1,4 omet accessoires et pertes ; −0,9 inverse le signe ; '
                                   'zéro impose abusivement un régime stabilisé. Sans inertie chiffrée, on ne '
                                   'calcule pas la vitesse d’accélération ni le régime futur.',
                    'explanation_en': '7.8 − 6.4 − 0.3 − 0.2 = +0.9 MW. The balance increases rotational energy '
                                      'and therefore speed. 1.4 omits accessories and losses; −0.9 reverses '
                                      'sign; zero incorrectly assumes steady speed. Without numerical inertia, '
                                      'acceleration rate and future speed cannot be calculated.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C01',
                    'concept_title': 'Suivre le flux gazeux',
                    'level': 3,
                    'question': 'Chambre réelle : Pt entrée 1 500 kPa, sortie 1 440 kPa ; Tt passe de 650 à 1 '
                                '380 K. Quelle lecture respecte le modèle de Brayton et ses limites ?',
                    'question_en': 'Real combustor: inlet Pt 1,500 kPa, outlet 1,440 kPa; Tt rises from 650 to '
                                   '1,380 K. Which interpretation respects the Brayton model and its limits?',
                    'options': ['Absence de combustion puisque la pression totale diminue',
                                'Apport de chaleur avec perte de pression totale de 4 %',
                                'Compression produisant une hausse de pression de 4 %',
                                'Détente de turbine fournissant un travail sur l’arbre'],
                    'options_en': ['No combustion because total pressure decreases',
                                   'Heat addition with a 4% total-pressure loss',
                                   'Compression producing a 4% pressure rise',
                                   'Turbine expansion delivering shaft work'],
                    'correct_answer': 'Apport de chaleur avec perte de pression totale de 4 %',
                    'explanation': '(1 500 − 1 440)/1 500 = 0,04. La température totale augmente tandis que la '
                                   'pression totale subit une perte : le modèle idéal à pression constante '
                                   'néglige cette perte. Compression inverse le sens mesuré ; détente avec '
                                   'travail n’explique pas ce chauffage ; baisse de Pt ne signifie pas '
                                   'extinction. Le rendement de combustion n’est pas fourni.',
                    'explanation_en': '(1,500 − 1,440)/1,500 = 0.04. Total temperature rises while total '
                                      'pressure suffers a loss: ideal constant-pressure heat addition neglects '
                                      'that loss. Compression reverses the measured sign; work-producing '
                                      'expansion does not explain this heating; falling Pt does not mean '
                                      'flameout. Combustion efficiency is not supplied.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C02',
                    'concept_title': 'Identifier les architectures',
                    'level': 3,
                    'question': 'Turbofan fictif sans prélèvement : débit total d’air 690 kg/s, cœur 115 kg/s. '
                                'Quel couple taux de dilution / fraction du débit total passant en secondaire ?',
                    'question_en': 'Fictional turbofan without bleed: total airflow 690 kg/s, core 115 kg/s. '
                                   'Which pair is bypass ratio / fraction of total airflow passing through the '
                                   'bypass?',
                    'options': ['5 / 83,3 %', '6 / 85,7 %', '0,2 / 16,7 %', '5 / 16,7 %'],
                    'options_en': ['5 / 83.3%', '6 / 85.7%', '0.2 / 16.7%', '5 / 16.7%'],
                    'correct_answer': '5 / 83,3 %',
                    'explanation': 'Secondaire = 690 − 115 = 575 ; dilution = 575/115 = 5 ; fraction secondaire '
                                   '= 575/690 = 83,3 %. 6 prend le total pour débit secondaire puis normalise ce '
                                   'faux ratio ; 0,2 inverse le ratio et 16,7 % est la fraction du cœur ; 5/16,7 '
                                   '% mélange un ratio juste et la mauvaise fraction. Le partage de poussée '
                                   'reste inconnu.',
                    'explanation_en': 'Bypass = 690 − 115 = 575; ratio = 575/115 = 5; bypass fraction = 575/690 '
                                      '= 83.3%. 6 uses total flow as bypass flow then normalises that false '
                                      'ratio; 0.2 inverts the ratio and 16.7% is the core fraction; 5/16.7% '
                                      'combines the correct ratio with the wrong fraction. Thrust split remains '
                                      'unknown.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C02',
                    'concept_title': 'Identifier les architectures',
                    'level': 3,
                    'question': 'Un générateur de gaz entraîne son compresseur. Ses gaz alimentent ensuite une '
                                'turbine mécaniquement indépendante qui entraîne une hélice. Quelle conséquence '
                                'découle de cette architecture ?',
                    'question_en': 'A gas generator drives its compressor. Its gases then feed a mechanically '
                                   'independent turbine driving a propeller. Which consequence follows?',
                    'options': ['L’hélice est liée rigidement au régime du compresseur',
                                'Le débit contournant le cœur entraîne seul l’hélice',
                                'La tuyère fournit le couple mécanique à l’hélice',
                                'Les deux arbres peuvent avoir des régimes différents'],
                    'options_en': ['Propeller speed is rigidly tied to compressor speed',
                                   'Flow bypassing the core alone drives the propeller',
                                   'The nozzle supplies mechanical torque to the propeller',
                                   'The two shafts may rotate at different speeds'],
                    'correct_answer': 'Les deux arbres peuvent avoir des régimes différents',
                    'explanation': 'C’est le couplage gazeux d’une turbine libre, pas un arbre rigide commun. Le '
                                   'lien rigide contredit l’énoncé ; un débit secondaire décrit une autre '
                                   'architecture ; la tuyère ne transmet pas ici de couple à l’hélice. Les '
                                   'rapports de réduction et les régimes exacts nécessitent le schéma du moteur.',
                    'explanation_en': 'This is gas coupling to a free turbine, not one rigid common shaft. A '
                                      'rigid link contradicts the stem; bypass flow describes a different '
                                      'architecture; the nozzle does not transmit propeller torque here. Gear '
                                      'ratios and exact speeds require the engine diagram.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C02',
                    'concept_title': 'Identifier les architectures',
                    'level': 3,
                    'question': 'Deux corps : N1 = 90 % d’une référence 10 000 tr/min ; N2 = 85 % d’une '
                                'référence 16 000 tr/min. Quelle comparaison est correcte ?',
                    'question_en': 'Two spools: N1 = 90% of a 10,000 rpm reference; N2 = 85% of a 16,000 rpm '
                                   'reference. Which comparison is correct?',
                    'options': ['N1 = 9 000 ; N2 = 8 500 tr/min, donc N1 plus rapide',
                                'N1 = 90 ; N2 = 85 tr/min, donc N1 plus rapide',
                                'N1 = 9 000 ; N2 = 13 600 tr/min, donc N2 plus rapide',
                                'N1 = 14 400 ; N2 = 8 500 tr/min, donc N1 plus rapide'],
                    'options_en': ['N1 = 9,000; N2 = 8,500 rpm, so N1 is faster',
                                   'N1 = 90; N2 = 85 rpm, so N1 is faster',
                                   'N1 = 9,000; N2 = 13,600 rpm, so N2 is faster',
                                   'N1 = 14,400; N2 = 8,500 rpm, so N1 is faster'],
                    'correct_answer': 'N1 = 9 000 ; N2 = 13 600 tr/min, donc N2 plus rapide',
                    'explanation': '0,90 × 10 000 = 9 000 ; 0,85 × 16 000 = 13 600. 14 400/8 500 échange les '
                                   'références ; 9 000/8 500 utilise une référence commune à tort ; 90/85 '
                                   'confond pourcentages et tr/min. Un pourcentage supérieur ne signifie pas un '
                                   'régime absolu supérieur. Aucune limite de survitesse n’est donnée.',
                    'explanation_en': '0.90 × 10,000 = 9,000; 0.85 × 16,000 = 13,600. 14,400/8,500 swaps '
                                      'references; 9,000/8,500 wrongly uses a common reference; 90/85 confuses '
                                      'percentages with rpm. A higher percentage need not mean higher absolute '
                                      'speed. No overspeed limit is given.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C03',
                    'concept_title': 'Reconnaître un démarrage anormal',
                    'level': 3,
                    'question': 'Simulateur fictif : température maximale de démarrage 790 °C, aucun dépassement '
                                'admis dans le dossier. Après allumage, 812 °C sont atteints pendant que le '
                                'régime augmente. Quel critère est établi ?',
                    'question_en': 'Fictional simulator: maximum starting temperature 790 °C, no exceedance '
                                   'allowed in this dossier. After light-up, temperature reaches 812 °C while '
                                   'speed increases. Which criterion is established?',
                    'options': ['Démarrage acceptable grâce à l’augmentation de régime',
                                'Dépassement de température malgré l’accélération',
                                'Hung start établi par la température seule',
                                'Extinction établie par le dépassement du plafond'],
                    'options_en': ['Acceptable start because rotational speed rises',
                                   'Temperature exceedance despite acceleration',
                                   'Hung start established from temperature alone',
                                   'Flameout established by exceeding the ceiling'],
                    'correct_answer': 'Dépassement de température malgré l’accélération',
                    'explanation': '812 dépasse 790 : le critère thermique échoue. Le hung start exige '
                                   'd’analyser l’accélération et son délai ; un dépassement ne démontre pas une '
                                   'extinction ; l’accélération n’annule pas la limite thermique. Suivre '
                                   'l’action associée dans le simulateur, puis les procédures applicables au '
                                   'type en situation réelle. La cause du dépassement reste indéterminée.',
                    'explanation_en': '812 exceeds 790: the thermal criterion fails. Hung start requires '
                                      'acceleration and timing analysis; an exceedance does not establish '
                                      'flameout; acceleration does not cancel the thermal limit. Follow the '
                                      'simulator’s associated action and type-specific procedures in actual '
                                      'operation. The exceedance cause remains undetermined.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C03',
                    'concept_title': 'Reconnaître un démarrage anormal',
                    'level': 3,
                    'question': 'Lire l’annexe de démarrage. Son critère impose interruption si le régime reste '
                                'sous 52 % et sans augmentation pendant plus de 10 s après allumage ; '
                                'température maximale 780 °C. Quel bilan à t = 24 s ?',
                    'question_en': 'Read the start annex. Its criterion requires interruption if speed remains '
                                   'below 52% without increasing for more than 10 s after light-up; maximum '
                                   'temperature 780 °C. What is the assessment at t = 24 s?',
                    'options': ['Critère d’accélération dépassé ; température sous plafond',
                                'Critère thermique dépassé ; accélération suffisante',
                                'Deux critères respectés puisque l’allumage a eu lieu',
                                'Ralenti atteint parce que le régime est devenu constant'],
                    'options_en': ['Acceleration criterion exceeded; temperature below ceiling',
                                   'Thermal criterion exceeded; adequate acceleration',
                                   'Both criteria met because light-up occurred',
                                   'Idle reached because speed became constant'],
                    'correct_answer': 'Critère d’accélération dépassé ; température sous plafond',
                    'explanation': 'L’allumage est à 8 s ; N2 reste à 32 % jusqu’à 24 s : 16 s sans '
                                   'augmentation, supérieur à 10 s, et 32 < 52. 615 < 780 : pas de dépassement '
                                   'thermique documenté. La réponse thermique inverse les constats ; l’allumage '
                                   'seul ne termine pas le démarrage ; stabilité ne signifie pas ralenti '
                                   'autonome. Le critère fourni impose l’interruption, sans identifier la pièce '
                                   'en cause.',
                    'explanation_en': 'Light-up occurs at 8 s; N2 stays at 32% until 24 s: 16 s without '
                                      'increase, exceeding 10 s, and 32 < 52. 615 < 780: no documented '
                                      'temperature exceedance. The thermal answer reverses the observations; '
                                      'light-up alone does not complete a start; stable speed does not mean '
                                      'self-sustaining idle. The supplied criterion requires interruption '
                                      'without identifying a failed component.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C03',
                    'concept_title': 'Reconnaître un démarrage anormal',
                    'level': 3,
                    'question': 'Une photographie montre un régime inférieur au ralenti et une température '
                                'admissible après allumage. Le délai et l’évolution précédente sont absents. '
                                'Quelle information permet de distinguer accélération en cours et démarrage '
                                'suspendu ?',
                    'question_en': 'A snapshot shows speed below idle and acceptable temperature after light-up. '
                                   'Timing and preceding trend are missing. Which information distinguishes '
                                   'continuing acceleration from a hung start?',
                    'options': ['La limite de température de décollage seulement',
                                'Le régime atteint lors du vol précédent seulement',
                                'La pression d’huile actuelle comme seul critère',
                                'L’évolution du régime et les délais applicables au démarrage'],
                    'options_en': ['Only the take-off temperature limit',
                                   'Only the speed achieved on the previous flight',
                                   'Current oil pressure as the sole criterion',
                                   'Speed history and applicable start timing criteria'],
                    'correct_answer': 'L’évolution du régime et les délais applicables au démarrage',
                    'explanation': 'Il faut un changement dans le temps et le critère du type pour qualifier une '
                                   'accélération insuffisante. La limite de décollage concerne une autre phase ; '
                                   'le vol précédent ne décrit pas cette séquence ; la pression d’huile est à '
                                   'surveiller mais ne remplace pas l’évolution du régime. La photographie seule '
                                   'ne permet pas de conclure hung start.',
                    'explanation_en': 'A time history and type-specific criterion are needed to identify '
                                      'insufficient acceleration. Take-off limits concern another phase; the '
                                      'previous flight does not describe this sequence; oil pressure needs '
                                      'monitoring but cannot replace speed history. The snapshot alone cannot '
                                      'establish a hung start.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C03',
                    'concept_title': 'Reconnaître un démarrage anormal',
                    'level': 3,
                    'question': 'Carburant admis, rotation par démarreur présente, mais aucune indication '
                                'd’allumage avant la limite de temps fournie. Quel mécanisme et quelle limite de '
                                'conclusion retenir ?',
                    'question_en': 'Fuel admitted and starter rotation present, but no light-up indication '
                                   'before the supplied time limit. Which mechanism and limit of inference '
                                   'apply?',
                    'options': ['Pompage établi par la rotation ; cause aérodynamique identifiée',
                                'Ralenti autonome établi par le démarreur ; allumage secondaire',
                                'Carburant non brûlé possible ; cause d’absence d’allumage non établie',
                                'Combustion établie par le débit carburant ; simple défaut de régime'],
                    'options_en': ['Surge established by rotation; aerodynamic cause identified',
                                   'Self-sustaining idle established by starter; ignition secondary',
                                   'Unburned fuel possible; cause of absent light-up unproven',
                                   'Combustion established by fuel flow; speed defect only'],
                    'correct_answer': 'Carburant non brûlé possible ; cause d’absence d’allumage non établie',
                    'explanation': 'Un débit carburant ne démontre pas la combustion : du carburant non brûlé '
                                   'peut s’accumuler. Rotation ne prouve ni pompage ni autonomie sans démarreur. '
                                   'Les autres réponses prennent une indication partielle pour preuve d’un autre '
                                   'mécanisme. Respecter la limite et la procédure du dossier ; ni allumeur ni '
                                   'alimentation ne sont identifiés comme cause certaine.',
                    'explanation_en': 'Fuel flow does not establish combustion: unburned fuel may accumulate. '
                                      'Rotation proves neither surge nor independence from the starter. The '
                                      'other answers treat partial evidence as proof of another mechanism. '
                                      'Respect the dossier limit and procedure; neither igniter nor supply is '
                                      'identified as the proven cause.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C04',
                    'concept_title': 'Distinguer les anomalies en fonctionnement',
                    'level': 3,
                    'question': 'Banc d’essai : décollement mesuré sur une zone d’aubages du compresseur, débit '
                                'moyen restant vers l’aval, sans oscillation globale importante observée. Quelle '
                                'interprétation est la mieux étayée ?',
                    'question_en': 'Test rig: measured separation over a compressor blade region, mean flow '
                                   'still downstream, no major whole-system oscillation observed. Which '
                                   'interpretation is best supported?',
                    'options': ['Fonctionnement sain puisque le débit ne s’inverse pas',
                                'Décrochage local ; pompage global non établi',
                                'Pompage global démontré par tout décollement local',
                                'Extinction de flamme démontrée par le débit aval'],
                    'options_en': ['Healthy operation because flow does not reverse',
                                   'Local stall; global surge not established',
                                   'Global surge proven by any local separation',
                                   'Flameout proven by downstream flow'],
                    'correct_answer': 'Décrochage local ; pompage global non établi',
                    'explanation': 'Le décollement sur les aubages établit le mécanisme de décrochage. Le '
                                   'qualifier automatiquement de pompage confond phénomène local et instabilité '
                                   'globale ; le débit aval ne renseigne pas seul sur la flamme ; l’absence '
                                   'd’inversion n’exclut pas un décrochage. Les observations ne garantissent ni '
                                   'absence de dommage ni stabilité future.',
                    'explanation_en': 'Blade-flow separation establishes the stall mechanism. Automatically '
                                      'calling it surge confuses local breakdown with whole-system instability; '
                                      'downstream flow alone says nothing about the flame; lack of reversal does '
                                      'not exclude stall. These observations guarantee neither absence of damage '
                                      'nor future stability.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C04',
                    'concept_title': 'Distinguer les anomalies en fonctionnement',
                    'level': 3,
                    'question': 'Un enregistrement montre de fortes oscillations globales de pression et des '
                                'inversions transitoires de débit. La combustion reprend entre les événements. '
                                'Quel phénomène décrit le mieux ces données ?',
                    'question_en': 'A recording shows large whole-system pressure oscillations and transient '
                                   'flow reversals. Combustion resumes between events. Which phenomenon best '
                                   'describes the data?',
                    'options': ['Pompage ; extinction permanente non démontrée',
                                'Extinction permanente ; pompage exclu',
                                'Décrochage local seul ; oscillations sans signification',
                                'Survitesse mécanique ; inversion due au régime seul'],
                    'options_en': ['Surge; permanent flameout not demonstrated',
                                   'Permanent flameout; surge excluded',
                                   'Local stall alone; oscillations have no significance',
                                   'Mechanical overspeed; reversal due to speed alone'],
                    'correct_answer': 'Pompage ; extinction permanente non démontrée',
                    'explanation': 'Oscillations globales et inversions de débit soutiennent le pompage. La '
                                   'reprise de combustion contredit une extinction permanente ; réduire le '
                                   'constat à un décollement local ignore la dynamique globale ; aucune limite '
                                   'de régime franchie ne démontre une survitesse. Une extinction transitoire '
                                   'peut être associée sans être synonyme du mécanisme de pompage.',
                    'explanation_en': 'Whole-system oscillations and flow reversals support surge. Resumed '
                                      'combustion contradicts permanent flameout; reducing this to local '
                                      'separation ignores system dynamics; no exceeded speed limit establishes '
                                      'overspeed. Transient flameout may accompany surge without being '
                                      'synonymous with it.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C04',
                    'concept_title': 'Distinguer les anomalies en fonctionnement',
                    'level': 3,
                    'question': 'Après ingestion suspectée, les indications moteur reviennent dans leur plage. '
                                'Quel raisonnement justifie la poursuite de l’évaluation selon les procédures ?',
                    'question_en': 'After suspected ingestion, engine indications return within their bands. '
                                   'Which reasoning justifies continued assessment under the procedures?',
                    'options': ['Le retour des indications prouve que les aubes sont intactes',
                                'Une température normale mesure directement la géométrie des aubes',
                                'Un régime normal établit que le débit d’entrée est uniforme',
                                'Un dommage d’aube peut subsister et modifier la marge de stabilité'],
                    'options_en': ['Recovered indications prove the blades are intact',
                                   'Normal temperature directly measures blade geometry',
                                   'Normal speed establishes uniform inlet flow',
                                   'Blade damage may remain and alter stability margin'],
                    'correct_answer': 'Un dommage d’aube peut subsister et modifier la marge de stabilité',
                    'explanation': 'Un dommage peut affecter les incidences ou les performances sans dépassement '
                                   'visible permanent. Le retour dans les plages n’est pas une inspection ; '
                                   'température et régime sont des indices de fonctionnement, pas des mesures de '
                                   'géométrie ou d’uniformité. Les données ne quantifient ni dommage ni marge '
                                   'restante : suivre l’évaluation prescrite.',
                    'explanation_en': 'Damage may affect incidence or performance without a persistent visible '
                                      'exceedance. Recovery within bands is not an inspection; temperature and '
                                      'speed indicate operation rather than blade geometry or flow uniformity. '
                                      'The data quantify neither damage nor remaining margin: follow the '
                                      'prescribed assessment.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'},
                   {'concept_id': 'ATPL_021_001_C04',
                    'concept_title': 'Distinguer les anomalies en fonctionnement',
                    'level': 3,
                    'question': 'Un moteur équipé de FADEC présente une alerte de température et des '
                                'oscillations de régime. L’autre moteur est stable. Quel principe guide la '
                                'réponse sans présumer la cause ?',
                    'question_en': 'A FADEC-equipped engine shows a temperature alert and speed oscillations. '
                                   'The other engine is steady. Which principle guides the response without '
                                   'assuming the cause?',
                    'options': ['Attribuer l’alerte au capteur car le FADEC protège le moteur',
                                'Appliquer au moteur stable les mêmes actions par symétrie',
                                'Maîtriser l’avion, identifier le moteur et appliquer sa procédure',
                                'Valider l’état moteur par le seul maintien du FADEC actif'],
                    'options_en': ['Attribute the alert to a sensor because FADEC protects the engine',
                                   'Apply identical actions to the steady engine for symmetry',
                                   'Control the aircraft, identify the engine and apply its procedure',
                                   'Validate engine condition solely because FADEC remains active'],
                    'correct_answer': 'Maîtriser l’avion, identifier le moteur et appliquer sa procédure',
                    'explanation': 'Les protections disponibles dépendent du système et ne remplacent pas la '
                                   'surveillance. FADEC actif ne prouve pas l’absence d’anomalie ; une erreur '
                                   'capteur est une hypothèse, pas une cause établie ; la symétrie ne justifie '
                                   'pas d’agir sur un moteur non identifié comme affecté. Le dossier ne prescrit '
                                   'ni arrêt ni redémarrage universel.',
                    'explanation_en': 'Available protections depend on the system and do not replace monitoring. '
                                      'Active FADEC does not prove absence of malfunction; sensor error is a '
                                      'hypothesis, not an established cause; symmetry does not justify acting on '
                                      'an engine not identified as affected. This dossier prescribes no '
                                      'universal shutdown or restart.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:021'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 021'}]}
    save(data)
    path = ROOT / 'content/fr/atpl/aircraft_general/ATPL_021_001_application.json'
    saved = json.loads(path.read_text(encoding='utf-8'))
    annexes = {9: 'atpl-021-001-start-log'}
    for number, stem in annexes.items():
        for field, folder, label in [('question','','Dossier'),('question_en','en/','Dossier')]:
            saved['questions'][number-1][field] += f'\n\n![{label}](/illustrations/{folder}{stem}.svg)'
    path.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
